"""Exact shortcut tracing in complete small windows and fixed samples of larger windows."""
from collections import Counter
from fractions import Fraction
from itertools import combinations
from pathlib import Path
import hashlib
import json
import math
import random


GAMMA = 1 / (1 - math.log2(3) / 2)
NAMES = ("below_width_center", "width_center", "between_centers",
         "one_arm_center_plus_sqrt_k", "original_deadline")


def horizon_list(rank, width_bits):
    return [math.floor(0.75 * GAMMA * width_bits), math.floor(GAMMA * width_bits),
            math.floor(GAMMA * (width_bits + rank) / 2),
            math.floor(GAMMA * rank + math.sqrt(rank)), 12 * rank]


def orbit(seed, additive, horizons):
    state = seed
    odd_count = 0
    first = {}
    endpoints = {}
    for time in range(horizons[-1] + 1):
        first.setdefault(state, time)
        if time in horizons:
            endpoints[time] = (state, odd_count)
        odd = state & 1
        odd_count += odd
        state = (3 * state + additive) // 2 if odd else state // 2
    return first, endpoints


def minimum(trace1, trace2, infinity):
    if len(trace1) > len(trace2):
        trace1, trace2 = trace2, trace1
    return min((max(i, trace2[value]) for value, i in trace1.items() if value in trace2),
               default=infinity)


def run(rank, width_bits, additive, complete):
    seed_bytes = f"Collatz-window-onset-v1/{rank}/{width_bits}".encode()
    rng = random.Random(int.from_bytes(hashlib.sha256(seed_bytes).digest(), "big"))
    width = 1 << width_bits
    if complete:
        anchors = range(1 << rank, 2 << rank)
    else:
        strata = 32
        step = (1 << rank) // strata
        anchors = [(1 << rank) + i * step + rng.randrange(step) for i in range(strata)]
    horizons = horizon_list(rank, width_bits)
    row = {t: Counter() for t in horizons}
    for n in anchors:
        offsets = list(range(width)) if complete else [rng.randrange(width) for _ in range(12)]
        orbits = [orbit(n + offset, additive, horizons) for offset in offsets]
        paths = [entry[0] for entry in orbits]
        total = len(paths)
        for t in horizons:
            labels = Counter(entry[1][t] for entry in orbits)
            row[t]["classes_total"] += len(labels)
            row[t]["largest_class_total"] += max(labels.values())
            count = sum(v * (v - 1) for v in labels.values())
            row[t]["counted_pairs"] += count + (total if complete else 0)
            row[t]["pairs"] += total * (total - 1) + (total if complete else 0)
            row[t]["genuine_pairs"] += total if complete else 0
        meets = {}
        for i, j in combinations(range(total), 2):
            deadline = minimum(paths[i], paths[j], horizons[-1] + 1)
            meets[i, j] = deadline
            opposite = ((n + offsets[i]) % additive == 0) != ((n + offsets[j]) % additive == 0)
            if opposite and deadline <= horizons[-1]:
                raise ValueError("a contact crosses the divisibility obstruction")
            for t in horizons:
                row[t]["genuine_pairs"] += 2 * (deadline <= t)
                row[t]["opposite_divisibility_pairs"] += 2 * opposite
        for i, j, l in combinations(range(total), 3):
            first = min(meets[i, j], meets[j, l], meets[i, l])
            for t in horizons:
                row[t]["disjoint_triples"] += int(first > t)
                row[t]["triples"] += 1
    for t in horizons:
        if row[t]["counted_pairs"] > row[t]["genuine_pairs"]:
            raise ValueError("counted contact failed to imply a genuine meeting")
    return {"d": additive, "rank": rank, "width_bits": width_bits,
            "sampling": "all anchors, all offsets" if complete else "one anchor per 32 strata, 12 iid offsets",
            "anchors": len(anchors), "offsets_per_anchor": total,
            "horizons": {name: {"clock": t, **dict(row[t])} for name, t in zip(NAMES, horizons)}}


def validate_literal():
    for d in (1, 5, 7, 13, 61):
        for x in range(9, 70):
            for y in (x, x + 1, x + 11):
                def direct(z):
                    values = [z]
                    for _ in range(32):
                        z = (3 * z + d) // 2 if z % 2 else z // 2
                        values.append(z)
                    return values
                left, right = direct(x), direct(y)
                expected = min((max(i, j) for i, a in enumerate(left) for j, b in enumerate(right)
                                if a == b), default=33)
                records = [orbit(z, d, [32]) for z in (x, y)]
                if minimum(records[0][0], records[1][0], 33) != expected:
                    raise ValueError("literal two-clock replay differs")
                for values, record in zip((left, right), records):
                    if record[1][32] != (values[32], sum(v & 1 for v in values[:32])):
                        raise ValueError("literal endpoint grade differs")


def main():
    validate_literal()
    rows = [run(8, 4, d, True) for d in (1, 5, 7, 13, 61)]
    for k in (24, 96, 256):
        for beta in (Fraction(1, 4), Fraction(1, 2), Fraction(3, 4)):
            rows.append(run(k, int(k * beta), 1, False))
    for d in (5, 7, 13, 61):
        rows.append(run(96, 48, d, False))
    result = {"clock": "positive unabsorbed shortcut, includes time zero",
              "complete_pairs": "all ordered offsets with replacement",
              "sample_pairs": "all ordered pairs of distinct iid sample indices",
              "triples": "unordered triples of distinct indices; exact full rows omit repeats",
              "classes": "exact endpoint and accumulated odd count",
              "rows": rows}
    Path(__file__).with_suffix(".json").write_text(json.dumps(result, indent=2) + "\n")


if __name__ == "__main__":
    main()
