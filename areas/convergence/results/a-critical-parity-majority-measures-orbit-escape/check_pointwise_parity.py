"""Verify the reciprocal sum bound used by the pointwise parity test."""

import argparse
import json
from fractions import Fraction
from math import comb
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def shell_cap(j):
    # The first bit is odd. Longer words represent distinct shell members.
    cutoff = 3 * j // 5 - 2
    high_words = sum(comb(j - 1, a - 1) for a in range(cutoff + 1, j + 1))
    return high_words + 2 * 3**cutoff


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="regenerate the receipt")
    args = parser.parse_args()
    first, last = 11, 350
    ratio = Fraction(63, 64)
    require(Fraction(5**5, 2**5 * 3**3 * 2**2) <= ratio**5,
            "high-weight tail exceeds the geometric envelope")
    require(Fraction(3**3, 2**5) <= ratio**5,
            "low-weight endpoints exceed the geometric envelope")
    finite = sum(Fraction(shell_cap(j), 2**j) for j in range(first, last + 1))
    tail = 3 * ratio**(last + 1) / (1 - ratio)
    unfinished_positions = Fraction(first + 1, 2**(first - 1))
    affine_errors = 4 * Fraction(3, 4)**first
    ceiling = finite + tail + unfinished_positions + affine_errors
    require(ceiling < 18, "reciprocal budget exhausted")
    floor = 2**first
    require(2 * 3**6 < floor, "small endpoint misses the checked range")

    max_steps = 0
    for start in range(1, floor + 1):
        value = start
        steps = 0
        while value != 1 and steps < 1000:
            value = (3 * value + 1) // 2 if value % 2 else value // 2
            steps += 1
        require(value == 1, "small starting value did not reach 1")
        max_steps = max(max_steps, steps)

    def upper_millionths(value):
        return -(-value.numerator * 10**6 // value.denominator)

    result = {
        "finite_shells": [first, last],
        "finite_sum_upper_millionths": upper_millionths(finite),
        "tail_upper_millionths": upper_millionths(tail),
        "unfinished_positions_upper_millionths": upper_millionths(unfinished_positions),
        "affine_errors_upper_millionths": upper_millionths(affine_errors),
        "total_upper_millionths": upper_millionths(ceiling),
        "all_positive_starts_through": floor,
        "maximum_shortcut_steps_to_one_in_range": max_steps,
    }
    receipt = Path(__file__).with_suffix(".json")
    serialized = json.dumps(result, indent=2) + "\n"
    if args.write:
        receipt.write_text(serialized)
    else:
        require(receipt.read_text() == serialized, "reciprocal receipt differs")
    print("Verified the simple-segment bound and every start through", floor)


if __name__ == "__main__":
    main()
