"""Replay finite affine, fixed-grade and first-entry identities for the positive 3x+1 map."""

import json
from collections import Counter
from math import comb
from pathlib import Path


def check(condition, message):
    if not condition:
        raise ValueError(message)


def ordinary(n):
    return 3 * n + 1 if n % 2 else n // 2


def shortcut(n):
    return (3 * n + 1) // 2 if n % 2 else n // 2


def word(n, length):
    bits = []
    for _ in range(length):
        bits.append(n % 2)
        n = shortcut(n)
    return tuple(bits)


def offset(bits):
    positions = [i for i, bit in enumerate(bits) if bit]
    return sum(2**i * 3**j for j, i in enumerate(reversed(positions)))


def positive(bits):
    gain, denominator = 1, 1
    for bit in bits:
        gain *= 3**bit
        denominator *= 2
        if gain <= denominator:
            return False
    return True


def rotation_after_minimum(bits):
    # Compare 3^a/2^j with the smallest earlier ratio using only integers.
    gain, smallest_gain, cut = 1, 1, 0
    for j, bit in enumerate(bits[:-1], 1):
        gain *= 3**bit
        if gain * 2**cut < smallest_gain * 2**j:
            smallest_gain, cut = gain, j
    return bits[cut:] + bits[:cut]


def word_checks(max_length):
    totals = Counter()
    for t in range(1, max_length + 1):
        stride = 2**t
        seen = set()
        offsets = {}
        counts = Counter()
        for m in range(stride, 2 * stride):
            bits = word(m, t)
            seen.add(bits)
            a = sum(bits)
            b = offset(bits)
            offsets.setdefault(a, []).append(b)
            raw = m
            for _ in range(t + a - 1):
                raw = ordinary(raw)
            end = ordinary(raw)
            check(stride * end - b == 3**a * m, "shortcut inverse offset")
            if bits[-1]:
                check(raw == 2 * end, "ordinary intermediate site or clock")
                check(2**(t - 1) * raw - b == 3**a * m, "ordinary inverse offset")
                totals["ordinary_spikes"] += 1
            # Positive total gain is invariant under rotation.
            if 3**a > stride:
                check(positive(rotation_after_minimum(bits)), "minimum rotation")
                totals["words_with_positive_final_gain"] += 1
                if positive(bits):
                    counts[a] += 1
                    totals["words_with_all_prefix_gains_positive"] += 1
            totals["words"] += 1
        check(len(seen) == stride, "parity residue bijection")
        for a, values in offsets.items():
            low = 3**a - 2**a
            check(len(values) == comb(t, a), "fixed-grade count")
            check(min(values) == low and max(values) == 2**(t-a) * low, "offset extrema")
            if 3**a > stride:
                check(counts[a] * t >= comb(t, a), "fixed-grade rotation fraction")
    return {"maximum_length": max_length, **totals}


def landing_interval(R, t, a):
    # Independently enumerate literal odd 3-units for every fixed-grade word.
    lo = (3 * R + 3) // 4
    stride = 2**t
    periods = (R - lo + 1) // (3 * stride)
    candidates = Counter(word(m, t) for m in range(lo, R + 1) if m % 6 in (1, 5))
    good = [bits for bits in (word(m, t) for m in range(stride, 2 * stride))
            if sum(bits) == a and positive(bits)]
    check(periods > 0 and good, "empty CRT test")
    check(all(candidates[bits] >= 2 * periods for bits in good), "unit-landing CRT count")
    return {"R": R, "t": t, "a": a, "complete_periods": periods,
            "positive_words": len(good), "least_unit_landings_per_positive_word":
                min(candidates[bits] for bits in good)}


def unit_parents(m):
    e = next(i for i in range(4, 10) if 2**i * m % 9 == 4)
    return [(k, (2**k * m - 1) // 3) for k in (e, e + 6)]


def guard_example(R, m, Y):
    check(3 * R <= 4 * m <= 4 * R and m % 6 in (1, 5) and Y > R, "landing range")
    rows = []
    for e, parent in unit_parents(m):
        f, source = unit_parents(parent)[0]
        path = [source]
        while path[-1] > R:
            nxt = ordinary(path[-1])
            check(nxt not in path, "repeat before first entry")
            path.append(nxt)
        bridge = [2**k * m for k in range(e, -1, -1)]
        check(path[f + 1:] == [parent] + bridge, "physical bridge")
        check(path[-1] == m and path[-1] % 2 == 1, "different first physical or odd entry")
        entry = len(path) - 1
        while path[-1] < Y:
            nxt = ordinary(path[-1])
            check(nxt not in path and nxt != 1, "stop before first rebound")
            path.append(nxt)
            check(len(path) - 1 <= 8 * (source - 1).bit_length(), "ordinary deadline")
        rows.append({"e": e, "parent": parent, "source": source,
                     "ordinary_clock_at_first_entry": entry,
                     "post_entry_sites_through_first_high": path[entry:]})
    return {"R": R, "m": m, "Y": Y, "parent_witnesses": rows}


def main():
    result = {
        "scope": "Exact finite native arithmetic, word counts, and original stopped paths.",
        "affine_and_rotations": word_checks(10),
        "landing_intervals": [landing_interval(*case) for case in
                              ((4096, 5, 4), (5003, 7, 5), (8193, 8, 6))],
        "first_entry_guards": [guard_example(*case) for case in
                               ((35, 31, 100), (50, 47, 400))],
    }
    output = json.dumps(result, indent=2) + "\n"
    Path(__file__).with_suffix(".json").write_text(output, encoding="utf-8")
    print(output, end="")


if __name__ == "__main__":
    main()
