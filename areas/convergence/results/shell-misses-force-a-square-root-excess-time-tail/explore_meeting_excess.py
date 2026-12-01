"""Compute exact adjacent 3x+1 meeting-delay histograms on complete binary shells."""
import argparse
import csv
import io
import json
import math
import subprocess
import tempfile
from collections import Counter
from pathlib import Path


def shortcut(value):
    return (3 * value + 1) // 2 if value % 2 else value // 2


def trace(value, steps):
    values = [value]
    for _ in range(steps):
        value = shortcut(value)
        values.append(value)
    return values


def literal(seed, k):
    left = trace(seed, 12 * k)
    right = trace(seed + 1, 12 * k)
    survivor = set(left[:k + 1]).isdisjoint(right[:k + 1])
    full = set(left).isdisjoint(right)
    seen_left, seen_right = set(left[k:]), set(right[k:])
    if not seen_left.isdisjoint(seen_right):
        return survivor, full, 0
    x, y = left[-1], right[-1]
    for excess in range(1, 10001):
        x, y = shortcut(x), shortcut(y)
        seen_left.add(x)
        seen_right.add(y)
        if x in seen_right or y in seen_left:
            return survivor, full, excess
    raise RuntimeError("an independent replay reached its cutoff")


def verify_small(k, a_count, full_count, hist):
    a = full = 0
    observed = Counter()
    for n in range(2**k, 2**(k + 1)):
        survivor, miss, extra = literal(n, k)
        a += survivor
        full += miss
        if extra:
            observed[extra] += 1
    if (a, full, observed) != (a_count, full_count, hist):
        raise RuntimeError(f"literal trajectory census disagrees in shell {k}")


def summarize(raw, first, last):
    shells = {}
    for row in csv.DictReader(io.StringIO(raw)):
        k, a, full, suffix, extra, count = (int(row[field]) for field in
                                           ("k", "A", "E", "F", "excess", "count"))
        totals, bins = shells.setdefault(k, ((a, full, suffix), {}))
        if totals != (a, full, suffix) or extra in bins or count < 0:
            raise ValueError(f"inconsistent row for shell {k}")
        if count and extra <= 0:
            raise ValueError("a missed pair must have positive excess")
        if count:
            bins[extra] = count
    if set(shells) != set(range(first, last + 1)):
        raise ValueError("incomplete set of shells")
    output = []
    for k, ((a, full, suffix), bins) in sorted(shells.items()):
        if not (0 <= full <= suffix <= a <= 2**k) or sum(bins.values()) != suffix:
            raise ValueError(f"inconsistent shell counts at {k}")
        if k <= 14:
            verify_small(k, a, full, bins)
        cap = 3 * (k // 7) + 1
        quantiles = {}
        cumulative = 0
        for extra, count in sorted(bins.items()):
            cumulative += count
            for percent in (50, 90, 99):
                if percent not in quantiles and 100 * cumulative >= percent * suffix:
                    quantiles[percent] = extra
        root_sum = math.fsum(math.sqrt(min(extra, cap)) * count for extra, count in bins.items())
        output.append({
            "k": k, "shell_size": 2**k, "first_window_survivors": a,
            "full_window_misses": full, "late_window_misses": suffix,
            "cap": cap, "excess_histogram": sorted(bins.items()),
            "uncapped_quantiles_percent": quantiles,
            "mean_sqrt_capped_excess_given_late_miss": round(root_sum / suffix, 12) if suffix else None,
        })
    return output


def main():
    here = Path(__file__).resolve()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--first", type=int, default=8)
    parser.add_argument("--last", type=int, default=34)
    parser.add_argument("--output", type=Path, default=here.with_suffix(".json"))
    parser.add_argument("--compiler", default="c++")
    args = parser.parse_args()
    if not 1 <= args.first <= args.last <= 36:
        parser.error("choose 1 <= first <= last <= 36")
    with tempfile.TemporaryDirectory() as directory:
        executable = Path(directory) / "census"
        subprocess.run([args.compiler, "-std=c++17", "-O3", str(here.with_suffix(".cpp")),
                        "-o", str(executable)], check=True)
        command = [str(executable), str(args.first), str(args.last)]
        raw = subprocess.run(command, check=True, capture_output=True, text=True).stdout
    result = summarize(raw, args.first, args.last)
    args.output.write_text(json.dumps(result, separators=(",", ":")) + "\n")


if __name__ == "__main__":
    main()
