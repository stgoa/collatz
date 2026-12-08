"""Exact finite replay of the greedy parity word and its two evaluations."""

import json
from fractions import Fraction
from pathlib import Path


WORDS = ("1110", "1011")
BETA = Fraction(27, 16)
INITIAL = Fraction(24, 55)


def check(condition, message):
    if not condition:
        raise ValueError(message)


def positive_sum(word):
    terms = (position for position, bit in enumerate(word) if bit == "1")
    return sum((Fraction(2**position, 3**grade)
                for grade, position in enumerate(terms, 1)), Fraction(0))


def residue(value, modulus):
    return value.numerator * pow(value.denominator, -1, modulus) % modulus


def two_valuation(integer):
    check(integer != 0, "valuation of zero")
    return (integer & -integer).bit_length() - 1


def check_cylinder(word):
    modulus = 2**len(word)
    representative = residue(-positive_sum(word), modulus)
    check(representative > 0, "expected a positive representative")
    state = representative
    for bit in word:
        check(state % 2 == int(bit), "positive representative left its cylinder")
        state = (3 * state + 1) // 2 if bit == "1" else state // 2
    return representative


def main():
    offsets = [positive_sum(word) for word in WORDS]
    check(offsets == [Fraction(19, 27), Fraction(29, 27)], "block offsets")
    constant = offsets[0] / (1 - 1 / BETA)
    digit_scale = (offsets[1] - offsets[0]) * BETA
    check(constant + digit_scale * INITIAL == 2, "target value")

    checkpoints = {1, 2, 4, 8, 16, 32, 64}
    rows = []
    residual = INITIAL
    digits = []
    for length in range(1, max(checkpoints) + 1):
        scaled = BETA * residual
        digit = scaled.numerator // scaled.denominator
        residual = scaled - digit
        check(digit in (0, 1) and 0 <= residual < 1, "greedy digit")
        digits.append(digit)
        check(two_valuation(residual.numerator) - two_valuation(residual.denominator)
              == 3 - 4 * length, "residual valuation")
        if length == 1:
            check(residual == Fraction(81, 110), "first residual")
        if length not in checkpoints:
            continue
        word = "".join(WORDS[d] for d in digits)
        check(word.count("1") == 3 * length, "grade count")
        partial = positive_sum(word)
        remainder = (constant + digit_scale * residual) / BETA**length
        check(partial + remainder == 2, "literal series plus exact remainder")
        seed = check_cylinder(word)
        check(seed % 2 == 1, "2-adic first bit")
        rows.append({
            "blocks": length,
            "shortcut_clocks": len(word),
            "ones": word.count("1"),
            "positive_series_partial": str(partial),
            "exact_real_remainder": str(remainder),
            "least_positive_cylinder_seed": seed,
        })

    prepended = []
    for ones in (0, 1, 4, 9, 16):
        extended = "1" * ones + word
        seed = check_cylinder(extended)
        signed_real = -1 - Fraction(2, 3)**ones
        modulus = 2**(ones + 1)
        signed_low = residue(signed_real, modulus)
        check((seed - signed_low) % modulus == 2**ones, "first differing bit")
        prepended.append({
            "prepended_ones": ones,
            "signed_real_value": str(signed_real),
            "signed_real_modulus_residue": signed_low,
            "cylinder_seed_modulus_residue": seed % modulus,
            "modulus": modulus,
        })
    receipt = {
        "block_offsets": list(map(str, offsets)),
        "greedy_digits": "".join(map(str, digits)),
        "finite_prefixes": rows,
        "prepended_prefixes": prepended,
    }
    path = Path(__file__).resolve().with_suffix(".json")
    path.write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
    print(f"Verified {len(rows)} finite prefixes and {len(prepended)} prepended words.")


if __name__ == "__main__":
    main()
