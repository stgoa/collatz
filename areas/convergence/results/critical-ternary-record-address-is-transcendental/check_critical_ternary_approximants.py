"""Replay finite continued-fraction, ternary congruence and positive-lift claims."""

import argparse
import json
from fractions import Fraction
from math import gcd
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def linear_sign(u, v):
    # u log_2(3) + v has the sign of the following integer difference.
    left = 3**max(u, 0) << max(v, 0)
    right = 3**max(-u, 0) << max(-v, 0)
    return (left > right) - (left < right)


def convergents(count):
    # The Euclidean remainders are pairs encoding u log_2(3) + v.
    left, right = (1, 0), (0, 1)
    previous, current = (0, 1), (1, 0)
    rows = []
    for _ in range(count):
        a = 0
        while linear_sign(left[0] - (a + 1) * right[0],
                          left[1] - (a + 1) * right[1]) > 0:
            a += 1
        remainder = (left[0] - a * right[0], left[1] - a * right[1])
        require(linear_sign(*remainder) > 0, "nonpositive continued-fraction remainder")
        p = previous[0] + a * current[0]
        q = previous[1] + a * current[1]
        require(abs(p * current[1] - q * current[0]) == 1, "convergent determinant")
        rows.append((p, q))
        previous, current = current, (p, q)
        left, right = right, remainder
    return rows


def floor_sequence(length):
    return [(3**j).bit_length() - 1 for j in range(length + 1)]


def critical_residue(totals, m):
    modulus = 3**m
    return sum(3**(j-1) * pow(2, -totals[j], modulus) for j in range(1, m+1)) % modulus


def periodic_tail(word):
    # Compose z -> (1+3z)/2^e from the outside towards the tail.
    numerator, power_three, denominator = 0, 1, 1
    for exponent in word:
        numerator = (numerator << exponent) + power_three
        power_three *= 3
        denominator <<= exponent
    return Fraction(numerator, denominator - power_three)


def residue(value, modulus):
    return value.numerator * pow(value.denominator, -1, modulus) % modulus


def check_approximants():
    convergent_list = convergents(8)
    require(convergent_list[:6] == [(1, 1), (2, 1), (3, 2), (8, 5), (19, 12), (65, 41)],
            "incorrect initial convergents")
    require((5, 3) not in convergent_list, "semiconvergent mislabeled")
    rows = []
    for (p, q), (_, next_q) in zip(convergent_list[2:-1], convergent_list[3:]):
        length = q + next_q - 1
        totals = floor_sequence(length + 2)
        letters = [b - a for a, b in zip(totals, totals[1:])]
        require(all(totals[j + q] == p + totals[j] for j in range(1, next_q)),
                "floor-prefix agreement failed")
        expected = [letters[0]] + [letters[1 + ((i-2) % q)] for i in range(2, length+1)]
        require(letters[:length] == expected, "periodic address failed its overlap")
        block = letters[1:q+1]
        tail = periodic_tail(block)
        value = (1 + 3 * tail) / (2**letters[0])
        require(sum(block) == p and gcd(value.denominator, 3) == 1, "wrong period valuation")
        require(tail.denominator == abs(2**p - 3**q), "unexpected cancellation in period")
        require(value.denominator == tail.denominator,
                "unexpected cancellation after the first letter")
        modulus = 3**length
        require(residue(value, modulus) == critical_residue(totals, length),
                "rational approximant disagrees with the ternary series")
        next_modulus = 3 * modulus
        require(residue(value, next_modulus) != critical_residue(totals, length + 1),
                "rational approximant matched an extra ternary digit")
        expected_negative = linear_sign(q, -p) > 0
        require((value < 0) == expected_negative, "wrong real sign")
        height = max(abs(value.numerator), value.denominator)
        require(height <= 8 * q * 3**q, "displayed height bound failed")
        rows.append({"p": p, "q": q, "next_denominator": next_q, "matched_digits": length,
                     "real_sign": -1 if value < 0 else 1, "height_bits": height.bit_length()})
    return rows


def check_positive_lifts(last_depth):
    totals = floor_sequence(last_depth)
    modulus = 1
    rows = []
    for b in range(1, last_depth + 1):
        # Given the residue at depth b-1 the already known terms still need
        # their next ternary digits. Recompute the truncated series directly.
        modulus *= 3
        value = critical_residue(totals, b)
        target = value if value % 2 else value + modulus
        require(target > 3**((b-1)//2), "positive odd lift below the proved bound")
        site = target
        visited = {site}
        for i in range(1, b+1):
            exponent = totals[i] - totals[i-1]
            numerator = (site << exponent) - 1
            require(numerator % 3 == 0, "nonintegral physical ancestor")
            source = numerator // 3
            require(0 < source < target and source % 2 and source not in visited,
                    "positive lift failed strict terminal record")
            image = 3 * source + 1
            valuation = (image & -image).bit_length() - 1
            require(valuation == exponent and image >> valuation == site,
                    "incorrect forward replay")
            visited.add(source)
            site = source
        if b in (2, 5, 10, 20, last_depth):
            rows.append({"depth": b, "least_odd_lift": str(target)})
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--check", action="store_true", help="compare with the receipt (default)")
    group.add_argument("--write", action="store_true", help="regenerate the receipt")
    args = parser.parse_args()
    receipt = {"periodic_approximants": check_approximants(),
               "positive_lifts_checked_through": 80, "positive_lift_examples": check_positive_lifts(80)}
    expected = json.dumps(receipt, indent=2) + "\n"
    path = Path(__file__).resolve().with_suffix(".json")
    if args.write:
        path.write_text(expected)
    else:
        require(path.read_text() == expected, "receipt differs")


if __name__ == "__main__":
    main()
