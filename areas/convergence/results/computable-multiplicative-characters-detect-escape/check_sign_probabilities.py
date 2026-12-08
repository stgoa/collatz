"""Exact finite sign probabilities on genuine odd steps and periodic controls."""

from collections import Counter
from fractions import Fraction
from itertools import product
import json
from pathlib import Path


RECEIPT = Path(__file__).with_suffix(".json")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def odd_step(x, d):
    value = 3 * x + d
    return value // (value & -value)


def valuation_residues(value, modulus):
    """Odd-prime exponents reduced modulo the order of the character."""
    while value % 2 == 0:
        value //= 2
    residues = {}
    candidate = 3
    while candidate * candidate <= value:
        exponent = 0
        while value % candidate == 0:
            exponent += 1
            value //= candidate
        if exponent % modulus:
            residues[candidate] = exponent % modulus
        candidate += 2
    if value > 1:
        residues[value] = 1
    return residues


def binary_rank(vectors):
    pivots = {}
    for vector in vectors:
        while vector:
            pivot = vector.bit_length()
            if pivot not in pivots:
                pivots[pivot] = vector
                break
            vector ^= pivots[pivot]
    return len(pivots)


def overlapping_count(bits, word):
    return sum(bits.startswith(word, i) for i in range(len(bits) - len(word) + 1))


def translated_distribution(distribution, states, order):
    prediction = [(1 + (x % 5)) % order for x in states]
    errors = Counter()
    for word, weight in distribution.items():
        letters = [int(letter) for letter in word]
        translated = tuple((v - f) % order for v, f in zip(letters, prediction))
        require([(e + f) % order for e, f in zip(translated, prediction)] == letters,
                "periodic translation did not invert")
        errors[translated] += weight
    require(Counter(errors.values()) == Counter(distribution.values()), "changed coset sizes")
    forced = {}
    for j in range(len(states)):
        values = {word[j] for word in errors}
        if len(values) == 1:
            forced[j] = next(iter(values))
    if order == 3:
        require(forced.get(2) == 2, "cube-letter phase was not translated")
    return {"modulus": 5, "prediction_table": [(1 + r) % order for r in range(5)],
            "predicted_letters": prediction, "distinct_error_words": len(errors),
            "assignments_per_error_word": next(iter(errors.values())),
            "forced_error_letters_at_zero_based_positions": forced}


def finite_distribution(start, length):
    x = start
    states = []
    factors = []
    for _ in range(length):
        shortcut_output = (3 * x + 1) // 2
        x = odd_step(x, 1)
        odd_factors = valuation_residues(x, 2)
        require(odd_factors == valuation_residues(shortcut_output, 2), "strip-2 sign")
        states.append(x)
        factors.append(odd_factors)
    primes = sorted({p for entry in factors for p in entry})
    vectors = [sum(1 << primes.index(p) for p in entry) for entry in factors]
    rank = binary_rank(vectors)
    distribution = Counter()
    assignment_count = 1 << len(primes)
    parity = [str(bin(n).count("1") % 2) for n in range(assignment_count)]
    for signs in range(assignment_count):
        bits = "".join(parity[v & signs] for v in vectors)
        distribution[bits] += 1
    image_size = 1 << rank
    require(len(distribution) == image_size, "incorrect sign image")
    require(set(distribution.values()) == {assignment_count // image_size}, "unequal fibers")
    iid_count = 1 << length
    multiplier = 1 << (length - rank)
    # The support itself attains the sharp universal event domination factor.
    require(Fraction(1, 1) == multiplier * Fraction(len(distribution), iid_count), "sharpness")
    tests = []
    for word in ("1", "00", "010"):
        character_bad = 0
        iid_bad = 0
        for bits_int in range(iid_count):
            bits = format(bits_int, f"0{length}b")
            count = overlapping_count(bits, word)
            # |count/length - 2^(-word length)| > 1/8; no rounding.
            denominator = 1 << len(word)
            if 8 * abs(count * denominator - length) > length * denominator:
                iid_bad += 1
                character_bad += distribution[bits]
        require(character_bad * iid_count <= multiplier * iid_bad * assignment_count,
                "pattern probability exceeds rank bound")
        tests.append({"word": word, "bad_character_assignments": character_bad,
                      "bad_iid_strings": iid_bad})
    return {"d": 1, "starting_odd_input": start, "successive_odd_outputs": states,
            "prime_sign_variables": primes, "assignments": assignment_count,
            "iid_strings": iid_count, "squareclass_rank": rank, "realized_strings": image_size,
            "assignments_per_realized_string": assignment_count // image_size,
            "sharp_probability_multiplier": multiplier, "deviation_tests": tests,
            "periodic_prediction": translated_distribution(distribution, states, 2)}


def cycle_record(d, start, expected_period):
    states = []
    x = start
    for _ in range(expected_period):
        states.append(x)
        x = odd_step(x, d)
    require(x == start and len(set(states)) == expected_period, "incorrect primitive cycle")
    # At distance p the two inputs are identical for every phase and every character.
    # Therefore the sign word +^(p) minus (binary 0^p 1) never appears.
    for x in states:
        y = x
        for _ in range(expected_period):
            y = odd_step(y, d)
        require(y == x, "cycle did not close at every phase")
    return {"d": d, "start": start, "odd_period": expected_period,
            "absent_word_for_every_assignment": "0" * expected_period + "1"}


def ternary_rank(rows):
    pivots = {}
    for row in rows:
        reduced = row.copy()
        for index in range(len(reduced)):
            coefficient = reduced[index]
            if coefficient == 0:
                continue
            if index not in pivots:
                inverse = pow(coefficient, -1, 3)
                pivots[index] = [x * inverse % 3 for x in reduced]
                break
            reduced = [(x - coefficient * y) % 3 for x, y in zip(reduced, pivots[index])]
    return len(pivots)


def cubic_comparison():
    initial, length = 73, 6
    x = initial
    states, factors, divisions = [], [], []
    for _ in range(length):
        raw = 3 * x + 1
        divisions.append((raw & -raw).bit_length() - 1)
        x = odd_step(x, 1)
        states.append(x)
        factors.append(valuation_residues(x, 3))
        require(factors[-1] == valuation_residues(raw // 2, 3), "strip-2 ternary projection")
    primes = sorted({p for entry in factors for p in entry})
    rows = [[entry.get(p, 0) for p in primes] for entry in factors]
    rank = ternary_rank(rows)
    distribution = Counter()
    for assignment in product(range(3), repeat=len(primes)):
        word = tuple(sum(a * b for a, b in zip(assignment, row)) % 3 for row in rows)
        distribution[word] += 1
    total = 3 ** len(primes)
    iid_total = 3 ** length
    multiplier = 3 ** (length - rank)
    require(len(distribution) == 3 ** rank, "incorrect cubic image")
    require(set(distribution.values()) == {total // (3 ** rank)}, "unequal cubic fibers")
    require(multiplier * len(distribution) == iid_total, "cubic sharpness")
    # The third output is a perfect cube; its prescribed zero color attains the bound.
    require(states[2] == 5 ** 3, "wrong cube witness")
    color_zero = sum(count for word, count in distribution.items() if word[2] == 0)
    iid_zero = sum(word[2] == 0 for word in product(range(3), repeat=length))
    require(color_zero * iid_total == multiplier * iid_zero * total, "cube event probability")

    # Distinct from the character above: the fixed unit character sends 2 to 1 mod 3.
    unit_colors = {pow(2, j, 9): j % 3 for j in range(6)}
    require(set(unit_colors) == {1, 2, 4, 5, 7, 8}, "cubic unit group")
    mod9_state = initial % 9
    for x, a in zip(states, divisions):
        mod9_state = ((3 * (mod9_state % 3) + 1) * pow(2, -a, 9)) % 9
        require(mod9_state == x % 9, "wrong fixed-character state")
    lhs, rhs = 8 ** 8, 3 ** 8 * 5 ** 5
    require(lhs < rhs, "geometric entropy contrast")
    require(rhs ** 4 > 2 * lhs ** 4, "one-quarter bit entropy margin")
    return {"d": 1, "starting_odd_input": initial, "successive_odd_outputs": states,
            "odd_prime_variables": primes, "cubeclass_rank": rank, "assignments": total,
            "realized_strings": len(distribution), "strings_under_iid": iid_total,
            "assignments_per_realized_string": total // len(distribution),
            "sharp_probability_multiplier": multiplier,
            "third_color_zero": {"character_assignments": color_zero, "iid_strings": iid_zero},
            "periodic_prediction": translated_distribution(distribution, states, 3),
            "fixed_cubic_character_mod_9": {"color_of_2": 1, "divisions": divisions,
                                           "output_colors": [unit_colors[x % 9] for x in states]},
            "entropy_integer_comparison": {"8^8": lhs, "3^8*5^5": rhs,
                                           "(3^8*5^5)^4": rhs ** 4, "2*(8^8)^4": 2 * lhs ** 4}}


def residues_from_divisions(start, length, modulus):
    """Use only the first odd-modulus residue and the final dyadic residue."""
    states = [start]
    divisions = []
    for _ in range(length):
        raw = 3 * states[-1] + 1
        divisions.append((raw & -raw).bit_length() - 1)
        states.append(odd_step(states[-1], 1))
    dyadic = modulus & -modulus
    odd = modulus // dyadic
    forward = [states[0] % odd]
    for a in divisions:
        forward.append(((3 * forward[-1] + 1) * pow(2, -a, odd)) % odd)
    backward = [states[-1] % dyadic]
    for a in reversed(divisions):
        backward.append(((2 ** a * backward[-1] - 1) * pow(3, -1, dyadic)) % dyadic)
    residues = []
    for u, v in zip(forward, reversed(backward)):
        lifts = [z for z in range(u, modulus, odd) if z % dyadic == v]
        require(len(lifts) == 1, "ambiguous combined residue")
        residues.append(lifts[0])
    require(residues == [x % modulus for x in states], "incorrect even-modulus replay")
    return {"d": 1, "modulus": modulus, "odd_input": start, "valuations": divisions,
            "initial_residue_mod_odd_part": forward[0], "final_residue_mod_dyadic_part": backward[0],
            "recovered_residues": residues}


def main():
    results = {
        "sign_bit": "0 for +1, 1 for -1; the sign of 2 is +1",
        "scope": "Exact finite algebra checks on actual trajectories. No asymptotic height condition is used.",
        "deviation": "Overlapping occurrences wholly in the length-m block, normalized by m. Strict tolerance 1/8.",
        "odd_output_traces": [finite_distribution(start, 12) for start in (27, 63)],
        "order_three_comparison": cubic_comparison(),
        "periodic_readout_replays": [residues_from_divisions(73, 8, modulus) for modulus in (16, 72)],
        "primitive_cycles": [cycle_record(*row) for row in
                             ((1, 1, 1), (5, 19, 3), (7, 5, 2), (13, 211, 5), (61, 235, 41))],
    }
    RECEIPT.write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")
    print("Verified two binary and one ternary distribution, a fixed mod-9 character and five cycles.")


if __name__ == "__main__":
    main()
