"""Literal first-entry lags at every cutoff rank in [k/16,k/8]."""

from hashlib import shake_256
from math import isqrt
from pathlib import Path
import json


HERE = Path(__file__).resolve().parent


def trace(n, k, addition):
    """First occurrence of every site before the deadline, including cycles."""
    first = {}
    while n not in first and len(first) <= 12 * k:
        first[n] = len(first)
        n = (3 * n + addition) // 2 if n & 1 else n // 2
    return first


def arrivals(first, low, high):
    clocks = {}
    rank = high
    for value, time in first.items():
        threshold_rank = (value - 1).bit_length()
        while rank >= max(low, threshold_rank):
            clocks[rank] = time
            rank -= 1
        if rank < low:
            break
    return clocks


def max_in_band(items, radius):
    if not items:
        return 0
    ordered = sorted(items)
    begin = maximum = 0
    for end, value in enumerate(ordered):
        while value - ordered[begin] > 2 * radius:
            begin += 1
        maximum = max(maximum, end - begin + 1)
    return maximum


def summarize_seed(n, k, addition):
    low, high = (k + 15) // 16, k // 8
    left, right = (trace(n + i, k, addition) for i in (0, 1))
    split = addition > 1 and (n % addition == 0 or (n + 1) % addition == 0)
    common = left.keys() & right.keys()
    meeting = min((max(left[x], right[x]) for x in common), default=None)
    if split and meeting is not None:
        raise ValueError("opposite divisibility classes met")
    if meeting is not None and meeting <= k:
        return {"survived": False}
    t0, t1 = arrivals(left, low, high), arrivals(right, low, high)
    lags = [t1[m] - t0[m] for m in range(low, high + 1) if m in t0 and m in t1]
    lag_by_rank = {m: t1[m] - t0[m] for m in t0.keys() & t1.keys()}
    local = [lag_by_rank[m] for m in range(max(low, high - isqrt(k)), high + 1) if m in lag_by_rank]
    # Radius floor(k^(3/16)), checked with integer powers.
    radius = round(k ** (3 / 16))
    while radius ** 16 > k**3:
        radius -= 1
    while (radius + 1) ** 16 <= k**3:
        radius += 1
    return {
        "survived": True, "miss_through_12k": meeting is None, "opposite_divisibility": split,
        "cutoffs": high - low + 1, "both_clocks": len(lags), "different_lags": len(set(lags)),
        "signed_lag_extrema": [min(lags), max(lags)] if lags else None,
        "all_lags_present_and_zero": len(lags) == high - low + 1 and not any(lags),
        "local_sqrt_rank_range": max(local) - min(local) if local else None,
        "largest_exact_lag_count": max_in_band(lags, 0),
        "band_radius": radius, "largest_band_count": max_in_band(lags, radius),
    }


def grouped(records):
    if not records:
        return {"pairs": 0}

    def summary(field):
        values = sorted(r[field] for r in records)
        return {"min": values[0], "lower_median": values[(len(values) - 1) // 2],
                "max": values[-1], "at_max": values.count(values[-1])}

    return {"pairs": len(records), "both_clocks_over_all_pairs": sum(r["both_clocks"] for r in records),
            "all_lags_present_and_zero": sum(r["all_lags_present_and_zero"] for r in records),
            "different_lags": summary("different_lags"),
            "largest_exact_lag_count": summary("largest_exact_lag_count"),
            "largest_band_count": summary("largest_band_count")}


def run(k, addition, count):
    retained = []
    for i in range(count):
        raw = shake_256(f"lag-occupation/v1/{k}/{addition}/{i}".encode()).digest((k + 7) // 8)
        left, right = (1 << k) * i // count, (1 << k) * (i + 1) // count
        n = (1 << k) + left + int.from_bytes(raw, "big") % (right - left)
        result = summarize_seed(n, k, addition)
        if result["survived"]:
            retained.append(result)
    return {"rank": k, "addition": addition, "strata": count,
            "cutoffs": k // 8 - (k + 15) // 16 + 1,
            "early_survivors": grouped(retained),
            "misses_through_12k": grouped([r for r in retained if r["miss_through_12k"]]),
            "opposite_divisibility": sum(r["opposite_divisibility"] for r in retained)}


def main():
    inputs = HERE.parent / "subdiffusive-windows-for-adjacent-meeting-deadlines" / "check_large_shell_meetings.json"
    cases = json.loads(inputs.read_text())["witnesses"]
    selected = []
    for case in cases:
        k, n = case["k"], int(case["n"])
        row = summarize_seed(n, k, 1)
        if not row.get("miss_through_12k"):
            raise ValueError("previously selected full miss did not replay")
        selected.append({"k": k, "n": str(n), **row})
    data = {
        "scope": "Separate-clock exact traces through 12k. A missing finite meeting is censored there.",
        "positive_samples": [run(k, 1, 256) for k in (128, 512, 2048, 4096)],
        "controls": [run(512, d, 96) for d in (5, 7, 13, 61)],
        "previously_selected_positive_misses": selected,
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(data, indent=2) + "\n")


if __name__ == "__main__":
    main()
