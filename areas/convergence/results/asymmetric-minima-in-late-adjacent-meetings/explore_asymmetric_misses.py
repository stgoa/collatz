"""Reproduce the finite positive-map exploration using at most two C++17 workers."""
import argparse
import csv
import json
import os
import re
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
RANKS = (12, 16, 35, 36, 37, 38, 39)
SHARD_BITS = 27
TAGS = {
    "excess", "saving8", "two_minimum_bitlengths_sorted",
    "number_reaching_1_by_6k", "number_reaching_k_squared_by_6k",
    "smaller_minimum_bits_left_right_tie", "both_rescue_flags_18k_24k",
    "fast_at_1_and_slow_above_k_squared",
}


def percentiles(histogram):
    result = []
    size = sum(histogram.values())
    cumulative = 0
    for value, count in sorted(histogram.items()):
        cumulative += count
        while len(result) <= 100 and max(1, (size * len(result) + 99) // 100) <= cumulative:
            result.append(value)
    return result


def read_rank(directory, rank):
    width = 1 << min(rank, SHARD_BITS)
    chunks = (1 << rank) // width
    counts = Counter()
    histograms = defaultdict(Counter)
    for chunk in range(chunks):
        first = (1 << rank) + chunk * width
        with (directory / f"k{rank}-{chunk}.csv").open() as stream:
            rows = csv.reader(stream)
            tag, *values = next(rows)
            k, index, start, stop, early, full, suffix = map(int, values)
            if tag != "meta" or (k, index, start, stop) != (rank, chunk, first, first + width):
                raise ValueError(f"Unexpected rank-{rank} shard {chunk}")
            if not 0 <= full <= suffix <= early <= width:
                raise ValueError(f"Inconsistent counts at {rank}, {chunk}")
            counts.update({"shell": width, "A": early, "E": full, "F": suffix})
            seen = set()
            shard_sums = Counter()
            for name, packed, weight in rows:
                key, count = int(packed), int(weight)
                if name not in TAGS or (name, key) in seen or count <= 0:
                    raise ValueError(f"Invalid histogram at {rank}, {chunk}")
                seen.add((name, key))
                histograms[name][key] += count
                shard_sums[name] += count
            if any(shard_sums[name] != full for name in TAGS):
                raise ValueError(f"Incomplete rank-{rank} shard {chunk}")
    first20 = histograms["saving8"][3]
    fast_high = histograms["fast_at_1_and_slow_above_k_squared"][1]
    return {
        "k": rank,
        "late_pair_readout": {
            "denominator_full_misses": counts["E"],
            "first_common_8": histograms["saving8"][0],
            "first_common_20": first20,
            "fast_1_slow_above_k_squared": fast_high,
            "first_20_and_fast_high_lower_bound": max(0, first20 + fast_high - counts["E"]),
            "both_above_k_squared_by_6k": histograms["number_reaching_k_squared_by_6k"][0],
            "meet_by_18k": histograms["both_rescue_flags_18k_24k"][3],
            "meet_by_24k": sum(count for flags, count in histograms["both_rescue_flags_18k_24k"].items() if flags & 2),
        },
        "counts": dict(counts),
        "percentiles_0_through_100": {
            tag: percentiles(histograms[tag]) for tag in ("excess", "saving8")
        },
        "histograms": {
            tag: [[x, freq] for x, freq in sorted(hist.items())]
            for tag, hist in sorted(histograms.items())
        },
    }


def scan_rank(program, workspace, rank, workers):
    chunks = 1 << max(0, rank - SHARD_BITS)
    lanes = min(chunks, workers)
    def scan_lane(first):
        subprocess.run([str(program), str(rank), str(first), str(chunks),
                        str(lanes), str(workspace)], check=True)
    with ThreadPoolExecutor(max_workers=lanes) as pool:
        list(pool.map(scan_lane, range(lanes)))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers", type=int, choices=(1, 2), default=2)
    parser.add_argument("--shards", type=Path, help="optional resumable shard directory")
    parser.add_argument("--aggregate", action="store_true", help="only combine existing full shards")
    args = parser.parse_args()
    if args.aggregate and args.shards is None:
        parser.error("--aggregate requires --shards")
    with tempfile.TemporaryDirectory() as temp:
        workspace = args.shards.resolve() if args.shards else Path(temp)
        workspace.mkdir(parents=True, exist_ok=True)
        if not args.aggregate:
            program = Path(temp) / "census"
            subprocess.run([os.environ.get("CXX", "c++"), "-O3", "-std=c++17",
                            str(HERE / "explore_asymmetric_misses.cpp"), "-o", str(program)], check=True)
            for rank in RANKS:
                scan_rank(program, workspace, rank, args.workers)
        ranks = [read_rank(workspace, k) for k in RANKS]
        large = [r for r in ranks if r["k"] >= 35]
        receipt = {
            "complete_large_shells": {
                "ranks": [r["k"] for r in large],
                "adjacent_pairs": sum(r["counts"]["shell"] for r in large),
                "survivors_through_k": sum(r["counts"]["A"] for r in large),
                "denominator_full_misses": sum(r["counts"]["E"] for r in large),
                "first_20_and_fast_high_lower_bound": sum(
                    r["late_pair_readout"]["first_20_and_fast_high_lower_bound"] for r in large),
            },
            "ranks": ranks,
        }
    # Keep each integer histogram pair on a single line in the human-readable receipt.
    content = re.sub(r"\[\s*(\d+),\s*(\d+)\s*\]", r"[\1, \2]", json.dumps(receipt, indent=2))
    (HERE / "explore_asymmetric_misses.json").write_text(content + "\n")


if __name__ == "__main__":
    main()
