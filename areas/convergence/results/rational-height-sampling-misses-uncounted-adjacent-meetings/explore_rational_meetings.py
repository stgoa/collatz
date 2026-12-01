"""Exhaust adjacent positive rational inputs in small height boxes."""
import json
from math import gcd
from pathlib import Path


def admissible(denominator, horizon):
    """Test the nontrivial 2,3 congruence with both exponents bounded."""
    unit = denominator
    while unit % 3 == 0:
        unit //= 3
    if unit == 1:
        return True
    powers_two = {1}
    positive = negative = 1
    inverse_two = pow(2, -1, unit)
    for _ in range(horizon):
        positive = positive * 2 % unit
        negative = negative * inverse_two % unit
        if positive == 1:
            return True
        powers_two.update((positive, negative))
    power_three = 1
    for _ in range(horizon):
        power_three = power_three * 3 % unit
        if power_three in powers_two:
            return True
    return False


def trace(numerator, denominator, horizon, control):
    odds = 0
    path = []
    for _ in range(horizon + 1):
        path.append((numerator, odds))
        if numerator % 2:
            odds += 1
            numerator = (3 * numerator + control * denominator) // 2
        else:
            numerator //= 2
    return path


def census(height, control):
    rank = height.bit_length() - 1
    horizon = 6 * rank
    totals = dict(roots=0, disjoint_through_rank=0, rescued_through_horizon=0,
                  uncounted_witness_among_survivors=0,
                  synchronized_with_permanent_count_gap_among_survivors=0)
    witness_denominators = set()
    for denominator in range(1, height + 1, 2):
        eligible = admissible(denominator, horizon)
        for numerator in range(1, height + 1):
            if gcd(numerator, denominator) != 1:
                continue
            roots = [trace(start, denominator, horizon, control)
                     for start in (numerator, numerator + denominator)]
            left, right = roots
            totals["roots"] += 1
            first = {x for x, _ in left[:rank + 1]}
            survivor = not any(x in first for x, _ in right[:rank + 1])
            totals["disjoint_through_rank"] += survivor
            first_label = {}
            repeated = set()
            for i, (value, odds) in enumerate(left):
                if value in first_label:
                    repeated.add(value)
                else:
                    first_label[value] = (i, odds)
            contact = uncounted = False
            for j, (value, odds) in enumerate(right):
                if value in first_label:
                    contact = True
                    if value in repeated or first_label[value] != (j, odds):
                        uncounted = True
            if uncounted:
                if not eligible:
                    raise ValueError((height, control, numerator, denominator))
                witness_denominators.add(denominator)
            if survivor:
                totals["rescued_through_horizon"] += contact
                totals["uncounted_witness_among_survivors"] += uncounted
                totals["synchronized_with_permanent_count_gap_among_survivors"] += any(
                    x == y and a != b for (x, a), (y, b) in zip(left, right))
    return dict(height=height, rank=rank, horizon=horizon, control=control,
                denominators_with_uncounted_witness=len(witness_denominators), **totals)


def prefix_counts(height, bits):
    modulus = 1 << bits
    counts = [0] * modulus
    for b in range(1, height + 1, 2):
        inverse = pow(b, -1, modulus)
        for m in range(1, height + 1):
            if gcd(m, b) == 1:
                counts[(m * inverse) % modulus] += 1
    roots = sum(counts)
    return dict(height=height, bits=bits, occupied=sum(v > 0 for v in counts),
                total_variation_numerator=sum(abs(modulus * v - roots) for v in counts),
                total_variation_denominator=2 * modulus * roots)


def main():
    rows = [census(h, d) for h in (64, 128) for d in (1, 5, 7, 13, 61)]
    sieve = []
    for height in (1024, 4096, 16384, 65536):
        rank = height.bit_length() - 1
        for horizon in (rank, 6 * rank):
            sieve.append(dict(height=height, horizon=horizon,
                              odd_denominators=height // 2,
                              admissible_denominators=sum(
                                  admissible(b, horizon)
                                  for b in range(1, height + 1, 2))))
    prefixes = [prefix_counts(h, s) for h in (64, 128)
                for k in (h.bit_length() - 1,) for s in (k, 3*k//2, 2*k, 2*k+1)]
    payload = dict(census=rows, denominator_sieve=sieve, prefix_distribution=prefixes)
    Path(__file__).with_suffix(".json").write_text(json.dumps(payload, indent=2) + "\n")


if __name__ == "__main__":
    main()
