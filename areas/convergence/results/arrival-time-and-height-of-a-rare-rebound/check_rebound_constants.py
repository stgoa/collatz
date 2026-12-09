"""Enclose the ladder and ordinary-clock constants with exact rational arithmetic."""

from fractions import Fraction
from itertools import product
from math import isqrt
from pathlib import Path
import json


def require(condition, message):
    if not condition:
        raise ValueError(message)


def log_bounds(n, terms):
    """log n = 2 atanh(t). Bound the positive remainder by a geometric sum."""
    t = Fraction(n - 1, n + 1)
    lower = 2 * sum(t**(2*j + 1) / (2*j + 1) for j in range(terms))
    remainder = 2 * t**(2*terms + 1) / ((2*terms + 1) * (1 - t*t))
    return lower, lower + remainder


def first_crossings(horizon, ascending):
    """Rows (clock, up-steps, number of first-crossing words) under either law."""
    survivors = [1]
    threes = [3**a for a in range(horizon + 1)]
    hits = []
    for clock in range(1, horizon + 1):
        old = survivors
        survivors = [0] * (clock + 1)
        denominator = 1 << clock
        for a in range(clock + 1):
            words = (old[a] if a < clock else 0) + (old[a - 1] if a else 0)
            if words:
                crossed = threes[a] > denominator if ascending else threes[a] < denominator
                if crossed:
                    hits.append((clock, a, words))
                else:
                    survivors[a] = words

    for tilted in (False, True):
        bits = 2 if tilted else 1
        total = sum(words * (threes[a] if tilted else 1) << (bits * (horizon - clock))
                    for clock, a, words in hits)
        remaining = sum(words * (threes[a] if tilted else 1)
                        for a, words in enumerate(survivors))
        require(total + remaining == 1 << (bits * horizon), "prefix masses do not sum to one")
    return hits


def check_small_tree():
    """Independent exhaustive walk, completing each stopped prefix to full length."""
    h = 8
    for up in (False, True):
        leaves = {}
        for word in product((0, 1), repeat=h):
            m, a = Fraction(1), 0
            for j, bit in enumerate(word, 1):
                m *= Fraction(3 if bit else 1, 2)
                a += bit
                if (up and m > 1) or (not up and m < 1):
                    leaves[j, a] = leaves.get((j, a), 0) + 1
                    break
        dynamic = {(j, a): count << (h-j) for j, a, count in first_crossings(h, up)}
        require(dynamic == leaves, "first-crossing count disagrees with literal words")


def ladder_constant(horizon, ascending, ln2, ln3):
    """Truncate E(1−exp(−D)) and E(D), then price the remaining prefix mass."""
    mass = switched_mass = sum_a = sum_j = 0
    for j, a, words in first_crossings(horizon, ascending):
        fair = Fraction(words, 1 << j)
        tilt = Fraction(words * 3**a, 1 << (2*j))
        weight, switched = (tilt, fair) if ascending else (fair, tilt)
        mass += weight
        switched_mass += switched
        sum_a += a * weight
        sum_j += j * weight

    missed = 1 - mass
    if ascending:
        # D = a log 3 − j log 2, bounded above by log(3/2).
        den_lo = sum_a * ln3[0] - sum_j * ln2[1]
        den_hi = sum_a * ln3[1] - sum_j * ln2[0] + missed * (ln3[1] - ln2[0])
        max_loss = Fraction(1, 3)
    else:
        # D = j log 2 − a log 3, bounded above by log 2.
        den_lo = sum_j * ln2[0] - sum_a * ln3[1]
        den_hi = sum_j * ln2[1] - sum_a * ln3[0] + missed * ln2[1]
        max_loss = Fraction(1, 2)

    num_lo = mass - switched_mass
    num_hi = num_lo + missed * max_loss
    require(0 < num_lo <= num_hi and 0 < den_lo <= den_hi, "bad ladder bounds")
    return (num_lo / den_hi, num_hi / den_lo), missed


def decimal_interval(interval, digits, square_root=False):
    """Outward round a rational interval, or its positive square root."""
    lo, hi = interval
    scale = 10**digits
    require(0 < lo <= hi, "interval must be positive")
    if square_root:
        a = isqrt(lo.numerator * scale**2 // lo.denominator)
        b = isqrt(hi.numerator * scale**2 // hi.denominator)
        if b*b*hi.denominator < hi.numerator*scale**2:
            b += 1
    else:
        a = lo * scale // 1
        b = -(-hi * scale // 1)

    def fixed(value):
        return f"{value // scale}.{value % scale:0{digits}d}"

    require(b-a <= 2, "printed interval is too wide")
    return [fixed(a), fixed(b)]


def main():
    horizon, terms, digits = 1024, 48, 12
    ln2, ln3 = log_bounds(2, terms), log_bounds(3, terms)
    check_small_tree()
    plus, missed_up = ladder_constant(horizon, True, ln2, ln3)
    minus, missed_down = ladder_constant(horizon, False, ln2, ln3)
    require(max(missed_up, missed_down) < Fraction(1, 10**15), "ladder tail too large")
    kappa = (2*plus[0]*minus[0], 2*plus[1]*minus[1])

    drift = (3*ln3[0]/4 - ln2[1], 3*ln3[1]/4 - ln2[0])
    require(drift[0] > 0, "upward tilted drift must be positive")
    clock = (Fraction(7, 4)/drift[1], Fraction(7, 4)/drift[0])
    factor = (clock[0]*ln3[0] - 1, clock[1]*ln3[1] - 1)
    require(factor[0] > 0, "squared clock factor crosses zero")
    variance = (3*factor[0]**2/(16*drift[1]), 3*factor[1]**2/(16*drift[0]))
    result = {
        "scope": "Bounds for the walk constants in the ordinary-clock limit law.",
        "ladder_prefix_horizon": horizon,
        "logarithm_series_terms": terms,
        "unhit_probability_each_own_law_less_than": "1e-15",
        "decimal_places_outward": digits,
        "tilted_ascending_c_plus": decimal_interval(plus, digits),
        "fair_descending_c_minus": decimal_interval(minus, digits),
        "rebound_kappa": decimal_interval(kappa, digits),
        "tilted_shortcut_log_drift": decimal_interval(drift, digits),
        "ordinary_clock_center_lambda": decimal_interval(clock, digits),
        "ordinary_clock_variance_sigma_squared": decimal_interval(variance, digits),
        "ordinary_clock_standard_deviation_sigma": decimal_interval(variance, digits, True),
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(result, indent=2) + "\n",
                                                 encoding="utf-8")


if __name__ == "__main__":
    main()
