"""Certify the reciprocal budget and exercise the raw endpoint measurements."""

import argparse
from collections import Counter
from fractions import Fraction
import json
from math import comb, lcm
from pathlib import Path


FLOOR = 1 << 71
LAST_WEIGHT = 600


def require(condition, message):
    if not condition:
        raise ValueError(message)


def shortcut(n):
    return (3 * n + 1) // 2 if n % 2 else n // 2


def units_through(n):
    return n - n // 3


def reciprocal_budget():
    scale = lcm(12, 15, 18, 21) << 2048
    weighted_count = 0
    for h in range(4, 8):
        # First j for which the half-open source interval meets the floor.
        first_j = (FLOOR // (3 * (h + 1))).bit_length()
        for s in range(1, LAST_WEIGHT + 1):
            power = 3**s
            low = max(FLOOR, 3 * h * power)
            high = 3 * (h + 1) * power + (power >> s)
            remaining = max(0, units_through(high) - units_through(low - 1))
            j = max(first_j, s)
            patterns = comb(j - 1, s - 1)
            while remaining:
                occupied = min(remaining, 2 * patterns)
                denominator = max(FLOOR, (3 * h) << j)
                unit, remainder = divmod(scale, denominator)
                require(remainder == 0, "reciprocal exceeds finite common denominator")
                weighted_count += occupied * unit
                remaining -= occupied
                patterns = patterns * j // (j - s + 1)
                j += 1
    finite = Fraction(weighted_count, scale)
    finite_upper = Fraction(953727853, 10**9)
    require(finite < finite_upper, "finite budget comparison")
    rate = Fraction(49, 50)
    eighth_powers = [Fraction(3, 5)**8 * Fraction(4, 3)**13, Fraction(3**8, 2**13)]
    require(max(eighth_powers) < rate**8, "tail rates")
    require(sum(Fraction(1, 3 * h) for h in range(4, 8)) < Fraction(1, 3),
            "tail coefficient")
    total = finite_upper + 2 * rate**(LAST_WEIGHT + 1) / (1 - rate) + Fraction(1, FLOOR)
    cap = Fraction(191, 200)
    require(total < cap, "combined reciprocal budget")
    t = Fraction(3, 19)
    require(cap < 6 * (t + t**3 / 3), "logarithm lower bound")
    width = Fraction(21, 20) * Fraction(11, 8)
    require(width == Fraction(231, 160) and width < min(Fraction(3, 2), 2),
            "band width comparison")
    return {"verified_floor": str(FLOOR), "last_finite_weight": LAST_WEIGHT,
            "finite_upper": str(finite_upper), "tail_upper": "100*(49/50)^601",
            "reciprocal_upper": str(cap), "band_width": str(width)}


def check_parity_and_offsets():
    tested = 0
    for h in range(4, 8):
        for j in range(1, 8):
            counts = Counter()
            for n in range((3 * h) << j, (3 * (h + 1)) << j):
                if not n % 2 or not n % 3:
                    continue
                x, odd = n, 0
                for i in range(j):
                    y = shortcut(x)
                    old_clock = i + (x // 12).bit_length() - 1
                    new_clock = i + 1 + (y // 12).bit_length() - 1
                    # Before the final step x and y are at least 12.
                    require(x >= 12 and y >= 12, "test path left shell range")
                    require(new_clock == old_clock if x % 2 == 0 else new_clock > old_clock,
                            "shifted clock monotonicity")
                    odd += x % 2
                    x = y
                require(x % 3 != 0, "endpoint is a unit modulo three")
                counts[odd] += 1
                offset = (x << j) - n * 3**odd
                require(0 <= offset <= (3**odd - 2**odd) << (j - odd),
                        "affine offset bound")
                tested += 1
            for odd in range(1, j + 1):
                require(counts[odd] == 2 * comb(j - 1, odd - 1), "parity capacity")
    return tested


def in_bands(y, start, clock):
    # Normalize y*2^clock/start to [1,3) by an exact power of three.
    numerator, denominator = y << clock, start
    while numerator < denominator:
        numerator *= 3
    while numerator >= 3 * denominator:
        denominator *= 3
    return 160 * numerator <= 231 * denominator


def enumerate_bands(maximum, start, clock):
    lower = Fraction(start, 1 << clock)
    while lower > 1:
        lower /= 3
    accepted = set()
    while lower <= maximum:
        upper = lower * Fraction(231, 160)
        first = (lower.numerator + lower.denominator - 1) // lower.denominator
        accepted.update(range(max(1, first), min(maximum, int(upper)) + 1))
        lower *= 3
    return accepted


def check_histograms():
    rows = []
    for start in (1, 64, 127, 256, 511, 1024, 4096):
        sources = range(start, (21 * start + 19) // 20)
        for clock in sorted({0, (start**5 - 1).bit_length()}):
            now, after = Counter(), Counter()
            for n in sources:
                x = n
                for _ in range(clock):
                    x = shortcut(x)
                now[x] += 1
                after[shortcut(x)] += 1
            sites = set(now) | set(after)
            enumerated = enumerate_bands(max(sites), start, clock)
            require(all(in_bands(y, start, clock) == (y in enumerated) for y in sites),
                    "integer band lookup disagrees with interval enumeration")
            require(sum(now.values()) == sum(after.values()) == len(sources),
                    "endpoints lost sample mass")
            tv_count = sum(max(0, now[y] - after[y]) for y in sites)
            signed_count = sum(now[y] - after[y] for y in sites & enumerated)
            require(abs(signed_count) <= tv_count <= len(sources), "total variation")
            rows.append({"start": start, "clock": clock, "sample": len(sources),
                         "tv_count": tv_count, "signed_count": signed_count})
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="compare the stored receipt")
    args = parser.parse_args()
    data = {"reciprocal_budget": reciprocal_budget(),
            "finite_parity_paths": check_parity_and_offsets(),
            "finite_histograms": check_histograms()}
    output = json.dumps(data, indent=2, sort_keys=True) + "\n"
    path = Path(__file__).with_suffix(".json")
    if args.check:
        require(path.read_text() == output, "receipt differs from exact replay")
    else:
        path.write_text(output)
    print("Certified the reciprocal bound and checked the physical endpoint histograms.")


if __name__ == "__main__":
    main()
