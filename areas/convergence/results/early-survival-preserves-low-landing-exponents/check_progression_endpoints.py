"""Check literal Syracuse progression counts against inverse valuation words.

Run from any directory. All distribution distances and conditioning counts
are exact. --write regenerates the neighboring receipt; default verifies it.
"""

import argparse
from collections import Counter
from fractions import Fraction
from itertools import combinations
import json
from math import comb
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def odd_iterates(value, steps, addition):
    total = 0
    for _ in range(steps):
        numerator = 3 * value + addition
        division = (numerator & -numerator).bit_length() - 1
        total += division
        value = numerator >> division
    return total, value


def ceil_div(value, divisor):
    return -((-value) // divisor)


def ratio(value):
    return [value.numerator, value.denominator]


def shifted_endpoints(lo, hi, residue, modulus):
    """All odd M with lo <= M < hi and M congruent to residue."""
    first = lo + (residue - lo) % modulus
    if first % 2 == 0:
        first += modulus
    return range(first, hi, 2 * modulus)


def inverse_counts(rank, steps, depth, addition, residues, last_total):
    source = 1 << rank
    stride = 3 ** steps
    modulus = stride * 3 ** depth
    maps = {r: Counter() for r in residues}
    word_count = 0
    for total in range(steps, last_total + 1):
        binary = 1 << total
        inv = pow(binary, -1, modulus)
        for cuts in combinations(range(1, total), steps - 1):
            # cuts are the cumulative divisions, excluding the final total.
            carry = stride // 3
            for index, cut in enumerate(cuts, 2):
                carry += (3 ** (steps - index)) << cut
            correction = addition * carry
            lo = ceil_div(stride * source + correction, binary)
            hi = ceil_div(2 * stride * source + correction, binary)
            for r in residues:
                shift = (correction + stride * r) * inv % modulus
                for endpoint in shifted_endpoints(lo, hi, shift, modulus):
                    maps[r][total, endpoint] += 1
            word_count += 1
    require(word_count == comb(last_total, steps), "composition count")
    return maps, word_count


def boundary_region(rank, total, endpoint, steps, addition):
    # For a fixed t every cumulative division i is between i and t-b+i.
    # All maps have d>0. Mark lower and upper ambiguities independently.
    power = 3 ** steps
    baseline = power - 2 ** steps
    maximum = power // 3 + ((baseline - power // 3) << (total - steps))
    lower = power << rank
    value = endpoint << total
    return (lower + addition * baseline <= value < lower + addition * maximum,
            2 * lower + addition * baseline <= value < 2 * lower + addition * maximum)


def endpoint_row(rank, steps, depth, addition, final_total):
    size = 1 << rank
    period = 3 ** depth
    whole = Counter()
    rows = [Counter() for _ in range(period)]
    for n in range(size + 1, 2 * size, 2):
        key = odd_iterates(n, steps, addition)
        whole[key] += 1
        rows[n % period][key] += 1
    denom = size // 2
    require(sum(whole.values()) == denom, "odd octave mass")
    chosen = range(period)
    inverse, nwords = inverse_counts(rank, steps, depth, addition, chosen, final_total)
    checked_mass = []
    for r in chosen:
        literal = Counter({key: count for key, count in rows[r].items()
                           if key[0] <= final_total})
        require(literal == inverse[r], "inverse formula failed")
        checked_mass.append([r, sum(literal.values())])

    variation = []
    for r, row in enumerate(rows):
        ap_count = sum(row.values())
        # Using only the support of P_r exactly evaluates 1 - overlap.
        matched = sum(min(count * denom, whole[key] * ap_count)
                      for key, count in row.items())
        tv = 1 - Fraction(matched, denom * ap_count)
        variation.append((tv, r, ap_count))
    minimum = min(variation)
    maximum = max(variation)
    avg = sum(tv * count for tv, _, count in variation) / denom
    strip_mass = Counter()
    for (total, endpoint), count in whole.items():
        left, right = boundary_region(rank, total, endpoint, steps, addition)
        strip_mass["left"] += int(left) * count
        strip_mass["right"] += int(right) * count
        strip_mass["union"] += int(left or right) * count
    return {"d": addition, "k": rank, "b": steps, "s": depth,
            "all_odd_starts": denom, "full_joint_atoms": len(whole),
            "full_TV_min_and_arg_residue": [ratio(minimum[0]), minimum[1]],
            "full_TV_max_and_arg_residue": [ratio(maximum[0]), maximum[1]],
            "full_TV_AP_mass_weighted_mean": ratio(avg),
            "whole_odd_starts_in_word_dependent_boundary_strips": dict(strip_mass),
            "inverse_last_total_inclusive": final_total, "words_per_checked_AP": nwords,
            "inverse_checked_AP_and_retained_mass": checked_mass,
            "whole_starts_above_inverse_total": sum(v for (t, _), v in whole.items()
                                                    if t > final_total)}


def trajectory(value, total, addition):
    trace = [value]
    for _ in range(total):
        value = (3 * value + addition) // 2 if value % 2 else value // 2
        trace.append(value)
    return trace


def counted_live(left, right, horizon):
    gap = 0
    for clock in range(1, horizon + 1):
        gap += (left[clock - 1] % 2) - (right[clock - 1] % 2)
        if gap == 0 and left[clock] == right[clock]:
            return False
    return True


def late_marks(rank, addition):
    size = 1 << rank
    prefix = rank // 2
    cutoff = 1 << (rank // 2)
    counts = {name: [0, 0, 0, 0] for name in ["all", "W_prefix", "A_rank"]}
    flags = {}
    left = trajectory(size, 12 * rank, addition)
    for n in range(size, 2 * size):
        right = trajectory(n + 1, 12 * rank, addition)
        early = set(left[:rank + 1]).isdisjoint(right[:rank + 1])
        live = counted_live(left, right, prefix)
        old = flags.setdefault(n % (1 << prefix), live)
        require(old == live and (not early or live), "prefix cylinder check")
        first_low = next((y for y in left if y <= cutoff), None)
        marks = (True, first_low is not None and first_low % 3 == 1,
                 1 in left, set(left).isdisjoint(right))
        for active, key in [(True, "all"), (live, "W_prefix"), (early, "A_rank")]:
            if active:
                for i, outcome in enumerate(marks):
                    counts[key][i] += int(outcome)
        left = right
    return {"k": rank, "d": addition, "u": prefix, "R": cutoff,
            "live_u_bit_residues": sum(flags.values()), "counts": counts}


def make_receipt():
    configs = [(10, 2, 1, 1, 12), (13, 5, 2, 1, 16),
               (16, 1, 1, 1, 18), (16, 7, 1, 1, 18), (16, 7, 3, 1, 18),
               (16, 12, 1, 1, 18), (16, 20, 1, 1, 25)]
    configs.extend((11, 4, 2, d, 13) for d in [1, 5, 7, 13, 61])
    return {"format": 1, "TV": "numerator,denominator in lowest terms",
            "AP": "all odd n in [2^k,2^(k+1)), restricted to n mod 3^s",
            "late_mark_columns": ["denominator", "first <=R by 12k on left, site =1 mod 3",
                                  "left visits 1 by 12k", "full [0,12k]^2 miss"],
            "endpoint_rows": [endpoint_row(*row) for row in configs],
            "early_conditioning": [late_marks(k, d) for k in [10, 13, 16]
                                   for d in ([1, 5, 7, 13, 61] if k != 16 else [1])]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    path = Path(__file__).with_suffix(".json")
    encoded = json.dumps(make_receipt(), indent=2, sort_keys=True) + "\n"
    if args.write:
        path.write_text(encoded, encoding="utf-8")
    else:
        require(path.read_text(encoding="utf-8") == encoded, "receipt mismatch")
    print(f"Verified 12 progression grids and 11 complete conditioned shells ({path.name}).")


if __name__ == "__main__":
    main()
