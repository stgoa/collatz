"""Exact independently timed target visits and meetings on complete or stratified shells."""
from hashlib import shake_256
from math import isqrt
import json
from pathlib import Path


TARGETS = (1, 5, 85)
SAMPLED = {32: 4096, 64: 4096, 96: 4096, 256: 2048, 1024: 1024}


def trajectory(start, d, k):
    deadline = 12 * k
    first = {}
    early = set()
    value = start
    clock = 0
    while clock <= deadline and value not in first:
        first[value] = clock
        if clock <= k:
            early.add(value)
        value = (3 * value + d) // 2 if value % 2 else value // 2
        clock += 1
    arrivals = {}
    for target in TARGETS:
        t = first.get(target)
        if t is None:
            continue
        if k <= t <= deadline:
            arrivals[target] = t
    odds_to_one = None
    if d == 1 and 1 in arrivals:
        odds_to_one = sum(x % 2 for x, t in first.items() if t < arrivals[1])
    return early, first, arrivals, odds_to_one


def starts(k, sample):
    left = 1 << k
    if sample is None:
        yield from range(left, 2 * left)
        return
    width = left // sample
    if width * sample != left or width & (width - 1):
        raise ValueError("strata must have equal power-of-two width")
    for index in range(sample):
        key = f"paired-target-clocks-v1/{k}/{index}".encode()
        bits = shake_256(key).digest((width.bit_length() + 7) // 8)
        offset = int.from_bytes(bits, "big") & (width - 1)
        yield left + index * width + offset


def quantiles(values):
    if not values:
        return []
    ordered = sorted(values)
    return [ordered[(len(ordered) - 1) * numerator // 10] for numerator in (1, 5, 9)]


def measure(k, d, sample=None):
    survivors = 0
    misses = 0
    permanent_by_divisibility = 0
    branches = 0
    phase_classes = {"counted_by_later_visit": 0, "synchronous_with_permanent_count_gap": 0,
                     "forever_opposite_cycle_phase": 0}
    observations = {target: [] for target in TARGETS}
    previous = None
    right = None
    for n in starts(k, sample):
        left = right if n == previous else trajectory(n, d, k)
        right = trajectory(n + 1, d, k)
        previous = n + 1
        if not left[0].isdisjoint(right[0]):
            continue
        survivors += 1
        misses += left[1].keys().isdisjoint(right[1])
        permanent_by_divisibility += (n % d == 0) != ((n + 1) % d == 0)
        branches += ((5 in left[2] and 85 in right[2])
                     or (85 in left[2] and 5 in right[2]))
        if left[3] is not None and right[3] is not None:
            t, s = left[2][1], right[2][1]
            if (t - s) % 2:
                phase_classes["forever_opposite_cycle_phase"] += 1
            else:
                later = max(t, s)
                left_count = left[3] + (later - t) // 2
                right_count = right[3] + (later - s) // 2
                key = ("counted_by_later_visit" if left_count == right_count
                       else "synchronous_with_permanent_count_gap")
                phase_classes[key] += 1
        for target, pairs in observations.items():
            if target in left[2] and target in right[2]:
                pairs.append((left[2][target], right[2][target]))
    by_target = {}
    for target, pairs in observations.items():
        last = [max(t, s) for t, s in pairs]
        # This rational center and integer gap make each finite comparison exact.
        center = 481884 * k // 100000
        gap = isqrt(k - 1) + 1
        by_target[target] = {
            "both_by_5k_6k_12k": [sum(t <= c * k for t in last) for c in (5, 6, 12)],
            "left_steps_left_quantiles": quantiles([12 * k - t for t, _ in pairs]),
            "right_steps_left_quantiles": quantiles([12 * k - s for _, s in pairs]),
            "absolute_clock_difference_quantiles": quantiles([abs(t - s) for t, s in pairs]),
            "both_early_with_separated_clocks": sum(max(t, s) <= center - gap and abs(t - s) >= gap
                                                     for t, s in pairs),
            "both_late_with_separated_clocks": sum(min(t, s) >= center + gap and abs(t - s) >= gap
                                                    for t, s in pairs),
        }
    return {"d": d, "k": k, "sampling": "complete" if sample is None else "stratified",
            "pairs": (1 << k) if sample is None else sample, "survivors": survivors,
            "misses_by_12k": misses, "permanently_separated_by_divisibility": permanent_by_divisibility,
            "opposite_visits_to_5_and_85": branches, "paired_target_visits": by_target,
            "paired_first_one_phase_classes": phase_classes if d == 1 else None}


def main():
    rows = [measure(12, d) for d in (1, 5, 7, 13, 61)]
    rows.append(measure(16, 1))
    rows.extend(measure(k, 1, sample) for k, sample in SAMPLED.items())
    receipt = {"clock": "positive shortcut, inclusive independent clocks",
               "selection": "disjoint paths through k, including starting values",
               "visits": "first ever visit to the target lies in [k,12k] on each arm",
               "early_late": "center=floor(4.81884*k), gap=ceil(sqrt(k)); both at least gap to same side and clocks at least gap apart",
               "quantiles": "empirical 10th, 50th, 90th at floor((count-1)*p); empty if no visits",
               "rows": rows}
    Path(__file__).with_suffix(".json").write_text(json.dumps(receipt, indent=2) + "\n")
    for row in rows:
        print(row["d"], row["k"], row["survivors"], row["paired_target_visits"][1]["both_by_5k_6k_12k"])


if __name__ == "__main__":
    main()
