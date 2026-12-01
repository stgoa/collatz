"""Exact phase and binomial-displacement audits. The probability theorem is analytical."""

from collections import Counter
from fractions import Fraction
import json
from math import comb
from pathlib import Path


def check(value, message):
    if not value:
        raise RuntimeError(message)


def step(x, d):
    return (3 * x + d) // 2 if x % 2 else x // 2


def dyadic(exponent):
    return Fraction(2**exponent) if exponent >= 0 else Fraction(1, 2**(-exponent))


def phase(numerator, denominator):
    """Return 2^(-fractional_part(log2(numerator/denominator))) exactly."""
    exponent = numerator.bit_length() - denominator.bit_length()
    scale = dyadic(exponent)
    if scale * denominator > numerator:
        scale /= 2
    check(scale * denominator <= numerator < 2 * scale * denominator, "Wrong phase octave")
    return scale * denominator / numerator


def integer_power_two(q):
    a, b = q.numerator, q.denominator
    check(a & (a - 1) == 0 and b & (b - 1) == 0, "Nonintegral dyadic shift")
    return a.bit_length() - b.bit_length()


def per_million(x):
    return (10**6 * x.numerator + x.denominator - 1) // x.denominator


def finite_orbits(k, m, d):
    first = 2**k
    cutoff = 2**m
    budget = 6*k
    absent = nonunit = zero_phase = split_tests = 0
    wraps, split_wraps = Counter(), Counter()
    disjoint_by_divisibility = 0
    max_correction = Fraction(0)
    max_split_correction = Fraction(0)
    correction_limit = Fraction(3*cutoff + d, 3*cutoff)**budget
    for n in range(first, first*2):
        disjoint_by_divisibility += (n % d == 0) != ((n+1) % d == 0)
        y, grade, t = n, 0, 0
        split = None
        while y > cutoff and t < budget:
            # Use the first odd state after two native shortcuts as a finite
            # intermediate root. Its remaining odd steps end at the physical y.
            if split is None and t >= 2 and y % 2:
                split = (y, grade, t)
            grade += y % 2
            y = step(y, d)
            t += 1
        if y > cutoff:
            absent += 1
            continue
        check(cutoff // 2 < y <= cutoff, "Physical first entrance outside its octave")
        nonunit += y % 3 == 0
        three = 3**grade
        p = phase(three, y)
        zero_phase += p == 1
        correction = Fraction((2**t)*y, three*n)
        check(1 <= correction <= correction_limit, "Positive affine correction out of bounds")
        max_correction = max(max_correction, correction - 1)
        # With no endpoint wrap the reweighted raw phase equals the
        # multiplicative correction. A wrap is exactly an integer power of 2.
        wrap = integer_power_two(2*p*first / (n*correction))
        check(1 < dyadic(wrap) * n * correction / first <= 2,
              "Reweighted phase used the wrong source endpoint")
        wraps[wrap] += 1
        if split is not None:
            v, prefix_grade, prefix_clock = split
            rest = grade - prefix_grade
            relative = Fraction((2**(t-prefix_clock))*y, v*3**rest)
            intermediate_phase = phase(2*first*3**prefix_grade, v)
            ticks = integer_power_two(intermediate_phase*relative/p)
            check(dyadic(ticks) <= relative / p < dyadic(ticks + 1),
                  "First-site wrap used the wrong side of its jump")
            split_wraps[ticks] += 1
            max_split_correction = max(max_split_correction, relative - 1)
            check(1 <= relative <= correction_limit, "Wrong terminal correction direction")
            split_tests += 1
        if k == 10:
            # Independent literal product on the original sequence, including
            # a final piece of an even run when the cutoff is reached there.
            value, factor = n, Fraction(1)
            for _ in range(t):
                if value % 2:
                    factor *= Fraction(3*value+d, 3*value)
                value = step(value, d)
            check(value == y and factor == correction, "Stepwise product does not telescope")
    check(sum(wraps.values()) + absent == first, "Incomplete native octave")
    check(sum(split_wraps.values()) == split_tests, "Incomplete intermediate-root audit")
    return dict(k=k, m=m, additive=d, cutoff=cutoff, inclusive_deadline=budget,
                starts=first, no_timely_entrance=absent, timely_nonunit=nonunit,
                native_exact_dyadic_phase=zero_phase,
                source_phase_wrap_histogram=sorted(wraps.items()),
                intermediate_checks=split_tests, intermediate_phase_wrap_histogram=sorted(split_wraps.items()),
                maximum_prelanding_correction_minus_one_ceil_ppm=per_million(max_correction),
                maximum_terminal_correction_minus_one_ceil_ppm=per_million(max_split_correction),
                termwise_product_replayed=(k == 10),
                adjacent_starts_split_by_additive_divisibility=disjoint_by_divisibility)


def log_bracket(z, terms=18):
    """Rational upper and lower bounds for ln((1+z)/(1-z))."""
    lo = sum(2*z**(2*i+1)/(2*i+1) for i in range(terms))
    error = 2*z**(2*terms+1)/((2*terms+1)*(1-z*z))
    return lo, lo + error


def calibrated_size(k, m):
    lo2, hi2 = log_bracket(Fraction(1, 3))
    lod, hid = log_bracket(Fraction(1, 7))
    lo = 8*(k-m)*(lo2/hid)**3 + Fraction(1, 2)
    hi = 8*(k-m)*(hi2/lod)**3 + Fraction(1, 2)
    check(int(lo) == int(hi), "Rounding the calibrated variance is unresolved")
    return int(lo)


def subdivision(k, m):
    n = calibrated_size(k, m)
    check(n < 125*k < 144*k, "Twelve-step variance margin failed")
    base = 1 << (2*n)
    masses = [Counter() for _ in range(12)]
    # An explicit finite central band leaves an exactly counted tail.
    cutoff = 4*k
    retained = 0
    weight = comb(2*n, n-cutoff)
    for g in range(-cutoff, cutoff+1):
        lower, remainder = divmod(g, 12)
        increments = [lower+1]*remainder + [lower]*(12-remainder)
        check(sum(increments) == g and max(increments)-min(increments) <= 1,
              "The circle displacement was not preserved")
        for tally, j in zip(masses, increments):
            tally[j] += weight
        retained += weight
        if g < cutoff:
            weight, rem = divmod(weight*(n-g), n+g+1)
            check(rem == 0, "Binomial recurrence lost a count")
    max_ratio = Fraction(0)
    original_denominator = 1 << (2*k)
    for tally in masses:
        check(sum(tally.values()) == retained, "A subedge lost probability mass")
        for j, value in tally.items():
            check(-k <= j <= k, "A central subedge falls outside the reference support")
            reference = comb(2*k, k+j)
            max_ratio = max(max_ratio, Fraction(value*original_denominator, base*reference))
    return dict(k=k, m=m, calibrated_trials=n, pieces=12, total_displacement_cutoff=cutoff,
                excluded_tail_probability_ceil_ppm=per_million(Fraction(base-retained, base)),
                maximum_central_subedge_likelihood_ceil_ppm=per_million(max_ratio),
                all_twenty_four_clock_budgets_fit_three_k=(24*(k//8) <= 3*k))


def main():
    result = dict(phase_convention="2 to minus the fractional part of the base-two logarithm",
                  complete_native_octaves=[finite_orbits(k, m, d) for k, m in ((10, 5), (13, 8))
                                           for d in (1, 5, 7, 13, 61)],
                  exact_displacement_audit=[subdivision(k, m) for k, m in ((16, 4), (32, 6), (64, 8))])
    Path(__file__).with_suffix(".json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print("Verified ten complete source octaves and three integer displacement comparisons.")


if __name__ == "__main__":
    main()
