"""Exact finite checks of the stopped-word majorization and literal pair clocks."""
from collections import Counter
from fractions import Fraction
from itertools import product
import json
from pathlib import Path
from random import Random


def check(condition, message):
    if not condition:
        raise ValueError(message)


def shortcut(x, d):
    return (3 * x + d) // 2 if x & 1 else x // 2


def trace(x, d, steps):
    path = [x]
    for _ in range(steps):
        x = shortcut(x, d)
        path.append(x)
    return path


def affine(word, d=1):
    # F_e1 o ... o F_en, with one common power-of-two denominator.
    odd_power = 1
    denominator = 1
    offset = 0
    for e in word:
        denominator *= 2 ** e
        offset = (offset << e) + d * odd_power
        odd_power *= 3
    return odd_power, denominator, offset


def finite_kernel(depth, letter_cap):
    """Compare direct enumeration with the pushforward formula at every residue.

    Truncation omits all words with a letter above the cap, retaining their
    original geometric weights on the remaining words. All weights are integers
    in units of 2^(-2*depth*letter_cap).
    """
    modulus = 3 ** (2 * depth)
    half = 3 ** depth
    scale = 2 ** (depth * letter_cap)
    words = []
    suffix = Counter()
    capped = []
    for word in product(range(1, letter_cap + 1), repeat=depth):
        a, den, num = affine(word)
        weight = scale // den
        words.append((den, num, weight))
        suffix[num * pow(den, -1, half) % half] += weight
        if all(3 ** i <= 2 ** sum(word[:i]) for i in range(1, depth + 1)):
            capped.append((den, num, weight))
    direct = Counter()
    for den, num, weight in capped:
        for den2, num2, weight2 in words:
            residue = (half * num2 + num * den2) * pow(den * den2, -1, modulus)
            direct[residue % modulus] += weight * weight2
    for y in range(modulus):
        via_inverse = 0
        for den, num, weight in capped:
            quotient, remainder = divmod(den * y - num, half)
            if remainder == 0:
                via_inverse += weight * suffix[quotient % half]
        check(direct[y] == via_inverse, "ternary cylinder pushforward")
    return {"depth": depth, "letter_cap": letter_cap, "residues_checked": modulus,
            "outer_words_retained": len(capped), "inner_words": len(words)}


def lift_audit(d, R, starts):
    # Follow the whole odd word only through its first landing. A finite censor
    # makes this check applicable even to the split additive controls.
    landed = shortened = prefixes = longest = 0
    for start in starts:
        x = start
        letters = []
        before = []
        while x > R and len(letters) < 40:
            before.append(x)
            total = 3 * x + d
            e = (total & -total).bit_length() - 1
            letters.append(e)
            x = total >> e
        if x > R:
            continue
        j = (R // x).bit_length() - 1
        y = x << j
        word = list(reversed(letters))
        word[0] -= j
        check(R // 2 < y <= R and word[0] >= 1, "invalid shortened word")
        a = den = 1
        num = 0
        for e, parent in zip(word, reversed(before)):
            den <<= e
            num = (num << e) + d * a
            a *= 3
            check(y * den == a * parent + num and a < den, "uncapped prefix")
            prefixes += 1
        check(den * y - num == a * start, "source inverse")
        literal = start
        while literal > R:
            literal = shortcut(literal, d)
        check(literal == y, "literal physical site")
        landed += 1
        shortened += int(j > 0)
        longest = max(longest, len(word))
    return {"starts": len(starts), "landed_by_40_odd_steps": landed,
            "nonzero_removed_valuation": shortened, "prefixes_checked": prefixes,
            "maximum_odd_steps_checked": longest}


def clock_census(k, m, d, starts, complete):
    R = 1 << m
    clocks = Counter()
    clocks_surviving = Counter()
    site_counts = Counter()
    early = late = visits = 0
    cached_start = None
    previous = None
    for n in starts:
        left = previous if cached_start == n else trace(n, d, 12 * k)
        right = trace(n + 1, d, 12 * k)
        cached_start, previous = n + 1, right
        survive = set(left[:k + 1]).isdisjoint(right[:k + 1])
        missed = set(left).isdisjoint(right)
        check(not missed or survive, "nested complete deadlines")
        early += survive
        late += missed
        t = next((i for i, x in enumerate(left) if x <= R), None)
        if t is not None:
            y = left[t]
            check(R // 2 < y <= R, "first-site octave")
            visits += 1
            cell = (n - (1 << k)) >> (k - m)
            clocks[cell, t] += 1
            site_counts[y] += 1
            if survive:
                clocks_surviving[cell, t] += 1
        if d > 1 and (n % d == 0 or (n + 1) % d == 0):
            check(missed, "separated control divisibility classes met")

    def modal_count(entries):
        maxima = {}
        for (cell, _), count in entries.items():
            maxima[cell] = max(maxima.get(cell, 0), count)
        return sum(maxima.values())

    return {"d": d, "k": k, "m": m, "complete_shell": complete, "starts": len(starts),
            "early_survivors": early, "late_misses": late, "left_landings": visits,
            "distinct_left_sites": len(site_counts),
            "sum_squared_left_site_counts": sum(v * v for v in site_counts.values()),
            "best_finite_clock_hits_summed_over_occupied_cells": modal_count(clocks),
            "same_count_among_early_survivors": modal_count(clocks_surviving)}


def main():
    output = {"kernel": [finite_kernel(b, 4) for b in (1, 2, 3)],
              "lift_checks": {}, "clock_checks": []}
    for d in (1, 5, 7, 13, 61):
        output["lift_checks"][d] = lift_audit(d, 256, range(1025, 8192, 2))
        for k, m in ((12, 5), (16, 7)):
            output["clock_checks"].append(clock_census(k, m, d, range(1 << k, 2 << k), True))
        rng = Random(739151)
        k, m = 512, 64
        cell_width = 1 << (k - m)
        # Multiple starts per selected cell, with a fixed seed on every map.
        starts = []
        for i in range(16):
            cell = (i << (m - 4)) + rng.randrange(1 << (m - 4))
            base = (1 << k) + cell * cell_width
            starts.extend(base + rng.randrange(cell_width) for _ in range(8))
        output["clock_checks"].append(clock_census(k, m, d, sorted(starts), False))
    path = Path(__file__).with_suffix(".json")
    path.write_text(json.dumps(output, sort_keys=True, indent=2) + "\n")
    print(f"Checked {len(output['kernel'])} cylinder depths, 5 landing lifts and "
          f"{len(output['clock_checks'])} pair populations.")


if __name__ == "__main__":
    main()
