"""Measure raw count-gap occupation on real neighboring integer trajectories."""
import hashlib
import json
import math
from pathlib import Path


def trace(seed, horizon, control):
    states = []
    counts = []
    odds = 0
    for _ in range(horizon + 1):
        states.append(seed)
        counts.append(odds)
        if seed % 2:
            odds += 1
            seed = (3 * seed + control) // 2
        else:
            seed //= 2
    return states, counts


def inputs(rank, sample):
    start = 1 << rank
    if sample == start:
        return range(start, 2 * start)
    width = start // sample
    values = []
    for j in range(sample):
        key = f"real-gap-occupation-v1/{rank}/{j}".encode()
        offset = int.from_bytes(hashlib.shake_256(key).digest((rank+7)//8), "big")
        values.append(start + j * width + offset % width)
    return values


def measure(k, control, sample):
    # Integer observation convention: ceil(sqrt(k*ceil(log2(k+1)))).
    radicand = k * k.bit_length()
    w = math.isqrt(radicand - 1) + 1
    center = 481884 * k // 100000
    first, last = center - 2*w, center - w - 1
    cutoffs = (0, 1, 2, 4)
    totals = {name: [0] * len(cutoffs) for name in
              ("live_low_gap_clocks_among_survivors",
               "low_gap_clocks_among_12k_misses",
               "misses_with_entire_window_at_small_gap")}
    survivors = misses = 0
    parent_hits = [0, 0, 0]
    previous = last_path = None
    for n in inputs(k, sample):
        left = last_path if previous == n-1 else trace(n, 12*k, control)
        right = trace(n+1, 12*k, control)
        previous, last_path = n, right
        x, a = left
        y, b = right
        if not set(x[:k+1]).isdisjoint(y[:k+1]):
            continue
        survivors += 1
        miss = set(x).isdisjoint(y)
        misses += miss
        if miss:
            longest = -1
            for t in range(first, last+1):
                h = abs(a[t]-b[t])
                if h == 0:
                    continue
                lower, upper = (x[t], y[t]) if a[t] < b[t] else (y[t], x[t])
                radix = 3**h
                distance = radix*lower - upper
                if 0 < distance < radix:
                    length = 0
                    scaled_distance = distance + 1
                    while length < h and 3*scaled_distance <= radix:
                        scaled_distance *= 3
                        length += 1
                    longest = max(longest, length)
            for level in range(3):
                parent_hits[level] += longest >= level
        live_gaps = [abs(a[t]-b[t]) for t in range(first, last+1)
                     if x[t] != y[t] or a[t] != b[t]]
        for i, threshold in enumerate(cutoffs):
            occupied = sum(h <= threshold for h in live_gaps)
            totals["live_low_gap_clocks_among_survivors"][i] += occupied
            if miss:
                totals["low_gap_clocks_among_12k_misses"][i] += occupied
                totals["misses_with_entire_window_at_small_gap"][i] += occupied == last-first+1
    return dict(rank=k, control=control, sample=sample, w=w, first_clock=first,
                last_clock=last, gap_cutoffs=cutoffs, survivors=survivors,
                genuine_12k_misses=misses,
                misses_with_shifted_parent_and_at_least_0_1_2_leading_twos=parent_hits,
                **totals)


def main():
    rows = [measure(12, d, 1 << 12) for d in (1, 5, 7, 13, 61)]
    rows.extend(measure(k, 1, size) for k, size in ((16,1<<16),(128,512),(512,512)))
    Path(__file__).with_suffix(".json").write_text(json.dumps(rows, indent=2)+"\n")


if __name__ == "__main__":
    main()
