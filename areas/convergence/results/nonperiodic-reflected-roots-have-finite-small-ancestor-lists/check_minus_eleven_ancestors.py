"""Route the complete finite set permitted by the analytic reflected-path bound."""

import argparse
from fractions import Fraction
import json
from pathlib import Path


def require(value, failure):
    if not value:
        raise ValueError(failure)


def certify_analytic_constants():
    # The raw binary word count is at most (5/3)(2r)^k.
    r = Fraction(97, 100)
    require(3**5 < 2**8, "odd-step tilt")
    require(4**8 <= 5**5 * 3**3 * r**8, "binomial growth ratio")
    require(Fraction(5, 4) * r**101 / (1 - r) < 2, "large-site exponential sum")
    require(101 * 102 <= 2**50, "large-site polynomial start")
    require(Fraction(103, 101)**2 < 2, "large-site polynomial induction")
    require(Fraction(3, 8) * 4 * Fraction(1, 2**50) < Fraction(1, 100),
            "large-site polynomial sum")
    # e^(.7)>2 and e<11/4 by a Taylor lower sum and a geometric tail.
    v = Fraction(7, 10)
    require(1 + v + v**2 / 2 + v**3 / 6 > 2, "log two")
    require(Fraction(8, 3) + Fraction(1, 24) / (1 - Fraction(1, 5)) < Fraction(11, 4),
            "exponential one")
    require(Fraction(1, 8) + Fraction(1, 2) + Fraction(1, 14) + Fraction(71, 9)
            + 2 + Fraction(1, 100) < 11, "total logarithmic correction")
    require(4 * 3**2 + 45 > 66 * Fraction(23, 22)**2, "small lift")
    require((4 * 3**3 + 45) * 22 > (4 * 3**2 + 45) * 23, "lift induction")


def odd_step(site):
    numerator = 3 * site + 1
    return numerator // (numerator & -numerator)


def verify_positive_examples():
    checked_targets = 0
    for precision in range(1, 7):
        for cofactor in (1, 2, 3, 4):
            target = 2 * 3**precision * cofactor - 11
            if target < 1:
                continue
            minimum = (4 * target - 1) // 3
            for start in range(1, minimum + 1, 2):
                site = start
                reaches_target = False
                for _ in range(precision):
                    site = odd_step(site)
                    if site == target:
                        reaches_target = True
                        break
                require(reaches_target == (start == minimum),
                        f"unexpected positive ancestor at {target}, {precision}, {start}")
            checked_targets += 1
    path = [763]
    for _ in range(4):
        path.append(odd_step(path[-1]))
    require(path == [763, 1145, 859, 1289, 967], "positive two-dip example")
    require(odd_step(1017) == path[0] and 3 * 1017 == 4 * path[0] - 1,
            "least proper ancestor in the example")
    return {"targets_checked": checked_targets, "maximum_precision": 6,
            "two_dip_orbit": path, "least_proper_ancestor_at_precision_two": 1017}


def verify_periodic_record_phases():
    words = [()]
    checked = 0
    maximum_depth = 8
    for depth in range(1, maximum_depth + 1):
        next_words = []
        for prefix in words:
            exponent = 1
            while 2**(sum(prefix) + exponent) < 3**depth:
                word = prefix + (exponent,)
                next_words.append(word)
                divisions = sum(word)
                intercept = 0
                for index, letter in enumerate(word):
                    intercept = 2**letter * intercept + 3**index
                phase = Fraction(-intercept, 3**depth - 2**divisions)
                modulus = 3**depth
                residue = phase.numerator * pow(phase.denominator, -1, modulus) % modulus
                target = residue + (2 if residue % 2 else 3) * modulus
                source = target
                site = phase
                for letter in word:
                    site = (2**letter * site - 1) / 3
                    require(site < 0 and site.denominator % 3 and site.numerator % 2,
                            "signed cycle phase left the odd ternary-integral lattice")
                    numerator = 2**letter * source - 1
                    require(numerator % 3 == 0, "nonintegral positive record ancestor")
                    parent = numerator // 3
                    require(0 < parent < target and odd_step(parent) == source,
                            "positive lift did not end at a strict record")
                    source = parent
                require(site == phase, "signed word did not close")
                checked += 1
                exponent += 1
        words = next_words
    return {"maximum_word_depth": maximum_depth, "words_checked": checked}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="compare with the committed receipt")
    args = parser.parse_args()
    certify_analytic_constants()
    positive_examples = verify_positive_examples()
    q = 11
    cap = int(2 * q * Fraction(11, 4)**11)
    # A cache entry is None for a proven miss, else (steps to q, total divisions).
    cache = {q: (0, 0)}
    hits = 0
    max_depth = 0
    small = []
    max_chunk = 0
    for origin in range(1, cap + 1, 2):
        site = origin
        trail = []
        seen = set()
        while site not in cache and site not in seen:
            if len(trail) >= 10000:
                raise ValueError(f"finite routing budget exceeded at {origin}")
            seen.add(site)
            numerator = 3 * site - 1
            exponent = (numerator & -numerator).bit_length() - 1
            trail.append((site, exponent))
            site = numerator >> exponent
        # A repetition proves that q is missed, since q was a cached stop.
        label = cache.get(site)
        max_chunk = max(max_chunk, len(trail))
        for site, exponent in reversed(trail):
            if label is not None:
                d, total = label
                label = (d + 1, total + exponent)
            if site <= cap:
                cache[site] = label
        label = cache[origin]
        if label is None:
            continue
        hits += 1
        d, total = label
        max_depth = max(max_depth, d)
        if d and 2**total <= 2 * 3**d:
            small.append({"source": origin, "odd_depth": d, "total_divisions": total})
    require(small == [{"source": 15, "odd_depth": 1, "total_divisions": 2}],
            "unexpected multiplier at most two")
    receipt = {"signed_target_magnitude": q, "endpoint_cap": cap,
               "positive_odd_sources_checked": (cap + 1) // 2, "sources_reaching_target": hits,
               "maximum_hit_depth": max_depth, "maximum_uncached_routing_segment": max_chunk,
               "proper_sources_with_inverse_multiplier_at_most_two": small,
               "positive_forward_checks": positive_examples,
               "periodic_record_phase_checks": verify_periodic_record_phases()}
    receipt_path = Path(__file__).resolve().with_suffix(".json")
    expected = json.dumps(receipt, indent=2) + "\n"
    if args.check:
        require(receipt_path.read_text() == expected, "committed receipt differs")
    else:
        receipt_path.write_text(expected)


if __name__ == "__main__":
    main()
