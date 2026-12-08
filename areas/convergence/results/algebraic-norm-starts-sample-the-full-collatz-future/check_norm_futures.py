"""Exact finite comparisons for norm sampling and marked shortcut trajectories."""

from collections import Counter
from fractions import Fraction
from math import gcd, isqrt
from pathlib import Path
import json


CONTROLS = (5, 7, 13, 61)


def check(condition, message):
    if not condition:
        raise ValueError(message)


def norm_values(limit, coefficient):
    """All positive a^2 + coefficient*b^2 <= limit, counted without multiplicity."""
    return {a*a + coefficient*b*b for b in range(isqrt(limit // coefficient) + 1)
            for a in range(isqrt(limit - coefficient*b*b) + 1)} - {0}


def mark(x, d, t):
    odds = 0
    for _ in range(t):
        if x % 2:
            odds += 1
            x = (3 * x + d) // 2
        else:
            x //= 2
    return (x, odds)


def variation(left, right):
    """Total variation of the normalized counting measures, using integer sums."""
    a, b = sum(left.values()), sum(right.values())
    check(a > 0 and b > 0, "empty sample")
    return Fraction(sum(abs(b * left[v] - a * right[v]) for v in left.keys() | right.keys()),
                    2 * a * b)


def paired_octave(k, width, coefficient, d, times):
    lower = 2**k
    starts = range(lower, 2 * lower)
    values = norm_values(2 * lower - 1 + width, coefficient)
    targets = sorted(set(starts) & values)
    pairs = [(n, m) for n in starts for m in range(n + 1, n + width + 1) if m in values]
    left = Counter(n for n, _ in pairs)
    right = Counter(m for _, m in pairs)
    prefix = [0]
    for n in range(2 * lower + width):
        prefix.append(prefix[-1] + (n in values))
    for n in starts:
        check(left[n] == prefix[n + width + 1] - prefix[n + 1], "left sliding count")
    for m in values:
        exact = max(0, min(2 * lower, m) - max(lower, m - width))
        check(right[m] == exact, "right endpoint multiplicity")
    left_tv = variation(left, Counter(starts))
    right_tv = variation(right, Counter(targets))
    rows = []
    for t in times:
        marks = {n: mark(n, d, t) for n in range(lower, 2 * lower + width)}
        ordinary = Counter(marks[n] for n in starts)
        sampled = Counter(marks[m] for m in targets)
        coupled_n = Counter(marks[n] for n, _ in pairs)
        coupled_m = Counter(marks[m] for _, m in pairs)
        bad_weight = sum(left[n] for n in starts
                         if any(marks[m] != marks[n] for m in range(n + 1, n + width + 1)))
        mismatch = sum(marks[n] != marks[m] for n, m in pairs)
        tv = variation(ordinary, sampled)
        check(variation(coupled_n, ordinary) <= left_tv, "left projection contraction")
        check(variation(coupled_m, sampled) <= right_tv, "right projection contraction")
        check(variation(coupled_n, coupled_m) <= Fraction(mismatch, len(pairs)),
              "pair coupling")
        check(mismatch <= bad_weight, "synchronized-block bound")
        check(tv <= left_tv + Fraction(mismatch, len(pairs)) + right_tv,
              "paired sampling bound")
        if d in CONTROLS:
            check(all((m % d == 0) == (site % d == 0) for m, (site, _) in marks.items()),
                  "divisibility invariance")
            invariant_gap = abs(Fraction(sum(n % d == 0 for n in starts), len(starts))
                                - Fraction(sum(m % d == 0 for m in targets), len(targets)))
            check(invariant_gap <= tv, "divisibility observable lower bound")
        rows.append({"t": t, "marked_tv": str(tv), "mismatched_pairs": mismatch,
                     "pairs_at_bad_blocks": bad_weight})
    return {"k": k, "width": width, "coefficient": coefficient, "d": d,
            "norm_targets": len(targets), "pairs": len(pairs),
            "left_marginal_tv": str(left_tv), "right_marginal_tv": str(right_tv),
            "times": rows}


def inert_controls(k):
    lower = 2**k
    values = norm_values(2 * lower - 1, 2)
    in_shell = {x for x in values if lower <= x < 2 * lower}
    rows = []
    for d in CONTROLS:
        check((-2) % d not in {a*a % d for a in range(d)}, "inert prime")
        coarse = {x for x in in_shell if x % d == 0}
        scaled = {d*d*x for x in values if lower <= d*d*x < 2 * lower}
        check(coarse == scaled, "norm scaling as a set of integers")
        check(bool(coarse), "empty scaled control")
        ordinary = sum(x % d == 0 for x in range(lower, 2 * lower))
        rows.append({"d": d, "norm_multiples": len(coarse), "all_multiples": ordinary,
                     "finite_fraction_gap": str(abs(Fraction(ordinary, lower)
                                                   - Fraction(len(coarse), len(in_shell))))})
    return {"k": k, "norms": len(in_shell), "rows": rows}


def first_returns():
    first, last = 0, 255
    primitive_pairs = 0
    examples = []
    for k in range(first, last + 1):
        a, b, c, e = 12*k + 4, 8*k + 3, 15*k + 5, 3*k + 2
        x, z = a*a + b*b, c*c + e*e
        y = 156*k*k + 108*k + 19
        check(3*x + 1 == 4*y and 3*y + 1 == 2*z and y % 4 == 3 and z % 2 == 1,
              "two actual odd steps with ineligible middle site")
        check(z > x and gcd(a, b) == 1 and ((gcd(c, e) == 1) == (k % 5 != 1)),
              "primitive norm coordinates and increase")
        primitive_pairs += gcd(c, e) == 1
        if k in (0, 2):
            examples.append([x, y, z])
    check(3*857 + 1 == 4*643 and 3*643 + 1 == 2*965 and 643 % 4 == 3,
          "independent primitive first return")
    check(857 == 29**2 + 4**2 and 965 == 26**2 + 17**2, "857 and 965 norms")
    return {"parameters": [first, last], "primitive_pairs": primitive_pairs,
            "examples": examples, "additional_example": [857, 643, 965]}


def main():
    samples = [paired_octave(k, width, coefficient, 1, (2, 4, 8))
               for k, width in ((8, 4), (12, 8)) for coefficient in (1, 2)]
    samples.extend(paired_octave(10, 6, 2, d, (4, 8)) for d in CONTROLS)
    receipt = {"pair_laws": samples, "scaled_norm_octave": inert_controls(14),
               "gaussian_first_returns": first_returns()}
    Path(__file__).with_suffix(".json").write_text(json.dumps(receipt, indent=2) + "\n")


if __name__ == "__main__":
    main()
