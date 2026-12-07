"""Reproduce the stratified positive-map samples, using C++17 with unsigned 128-bit integers."""
import argparse
import csv
import hashlib
import json
from collections import Counter, defaultdict
from pathlib import Path
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
RANKS = (35, 40, 48, 56, 64, 72, 80, 88, 96)
DESIGNS = ((22, 216271399), (23, 240197911))
COUNT_KEYS = ("total", "A", "E", "F", "full_band_floor_cuberoot", "full_band_floor_sqrt",
              "late_excess_le_floor_sqrt")


def percentile(histogram, num, den):
    target = (sum(histogram.values()) * num + den - 1) // den
    if target == 0:
        return None
    accumulated = 0
    for value, count in sorted(histogram.items()):
        accumulated += count
        if accumulated >= target:
            return value
    raise ValueError("inconsistent histogram")


def integer_rows(path):
    with path.open() as stream:
        for row in csv.DictReader(stream):
            yield {key: int(value) for key, value in row.items()}


def collect(folder, designs):
    pooled = defaultdict(Counter)
    combined_hist = defaultdict(Counter)
    result = {"sampling": "One deterministic start per equal-width shell stratum and key. Each window uses independent arrival times. Pooled counts are counts of draws.",
              "runs": []}
    for bits, key in designs:
        summary = folder / f"s{bits}.csv"
        missed = folder / f"missed{bits}.csv"
        by_rank = {}
        hist = defaultdict(Counter)
        for row in integer_rows(summary):
            k = row["k"]
            counts = {field: row[field] for field in COUNT_KEYS}
            if (row["strata_bits"], row["key"], row["total"]) != (bits, key, 1 << bits):
                raise ValueError("sample design mismatch")
            if k in by_rank and by_rank[k] != counts:
                raise ValueError("inconsistent shell denominators")
            by_rank[k] = counts
            hist[k][row["excess"]] += row["count"]
        landing = defaultdict(Counter)
        witnesses = {}
        for row in integer_rows(missed):
            k, threshold = row["k"], row["R"]
            early_entries = sum(row[arm + "_clock"] <= 12*k for arm in ("left", "right"))
            landing[k, threshold][early_entries] += 1
            if row["suffix_deadline"] <= 12*k or row["full_deadline"] > row["suffix_deadline"]:
                raise ValueError("invalid meeting window")
            if min(row["left_landing"], row["right_landing"]) < 1 or max(
                    row["left_landing"], row["right_landing"]) > threshold:
                raise ValueError("invalid threshold crossing")
            if threshold == k and k not in witnesses:
                witnesses[k] = {field: value for field, value in row.items() if field not in ("R", "k")}
        shells = {}
        for k, counts in sorted(by_rank.items()):
            if sum(hist[k].values()) != counts["F"]:
                raise ValueError("excess histogram does not count all suffix misses")
            landed = {}
            for threshold in (k, k*k):
                sides = landing[k, threshold]
                if sum(sides.values()) != counts["F"]:
                    raise ValueError("landing record missing for a sampled suffix miss")
                landed[threshold] = [sides[i] for i in range(3)]
            shells[k] = {**counts, "extra_steps_percentiles_50_90_99": [
                percentile(hist[k], i, 100) for i in (50, 90, 99)],
                "on_time_low_entries_on_suffix_misses_0_1_2_by_threshold": landed}
            if k in witnesses:
                shells[k]["first_suffix_miss_at_cutoff_k"] = witnesses[k]
            pooled[k].update(counts)
            combined_hist[k].update(hist[k])
        result["runs"].append({"strata_bits": bits, "key": key, "shells": shells,
                               "summary_csv_sha256": hashlib.sha256(summary.read_bytes()).hexdigest(),
                               "missed_csv_sha256": hashlib.sha256(missed.read_bytes()).hexdigest()})
    result["pooled_draws"] = {k: {**counts, "extra_steps_percentiles_50_90_99": [
        percentile(combined_hist[k], i, 100) for i in (50, 90, 99)]} for k, counts in sorted(pooled.items())}
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--smoke", action="store_true", help="use 1024 strata on six ranks")
    parser.add_argument("--out", type=Path, default=None)
    args = parser.parse_args()
    designs = ((10, 1796),) if args.smoke else DESIGNS
    ranks = (10, 14, 21, 26, 40, 72) if args.smoke else RANKS
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        binary = folder / "sample"
        subprocess.run(["c++", "-std=c++17", "-O3", str(HERE / "explore_late_shell_samples.cpp"),
                        "-o", str(binary)], check=True)
        for bits, key in designs:
            subprocess.run([str(binary), str(bits), str(key), str(folder / f"s{bits}.csv"),
                            str(folder / f"missed{bits}.csv"), *map(str, ranks)], check=True)
        result = collect(folder, designs)
    output = args.out or HERE / ("explore_late_shell_samples_smoke.json" if args.smoke else "explore_late_shell_samples.json")
    output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")


if __name__ == "__main__":
    main()
