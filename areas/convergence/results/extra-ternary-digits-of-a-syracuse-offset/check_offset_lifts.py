"""Exact finite checks of forward/reversed Syracuse offsets at extra ternary digits."""

from collections import Counter
from functools import cache
from itertools import combinations
from math import comb
from pathlib import Path
import json


def require(condition, description):
    if not condition:
        raise ValueError(description)


def words(length, total):
    for cuts in combinations(range(1, total), length - 1):
        ends = (*cuts, total)
        yield tuple(end - start for start, end in zip((0, *cuts), ends))


def numerator(word):
    """Direct reversed offset times 2^total, without modular arithmetic."""
    remaining = sum(word)
    result = 0
    for index, letter in enumerate(word):
        remaining -= letter
        result += 3**index * 2**remaining
    return result


def forward_counts(length, total, modulus, offset):
    """Add chronological letters by composing their affine maps modulo modulus."""
    @cache
    def count(size, weight):
        if size == 0:
            return Counter({0: 1}) if weight == 0 else Counter()
        counts = Counter()
        for last in range(1, weight - size + 2):
            inverse = pow(2, -last, modulus)
            for previous, multiplicity in count(size - 1, weight - last).items():
                counts[(3 * previous + offset) * inverse % modulus] += multiplicity
        return counts

    return count(length, total)


def oscillation_numerator(fine, native, base, lifts):
    return sum(abs(lifts * fine[site] - native[site % base])
               for site in range(base * lifts))


def check_case(length, total, extra):
    base, lifts = 3**length, 3**extra
    modulus = base * lifts
    controls = (1, 5, 7, 13, 61)
    weights = [numerator(word) for word in words(length, total)]
    size = comb(total - 1, length - 1)
    require(len(weights) == size, "wrong number of words in total fiber")
    unit_fine = None
    unit_error = None
    for offset in controls:
        fine = Counter()
        native = Counter()
        for weight in weights:
            residue = offset * weight * pow(2, -total, modulus) % modulus
            fine[residue] += 1
            native[residue % base] += 1
            # Test every possible initial ternary class at this total. The
            # chosen terminal representative is odd, positive and large enough.
            for initial_class in range(lifts):
                terminal = (residue + base * pow(2, -total, lifts)
                            * initial_class) % modulus
                terminal += modulus * (offset * weight + 1)
                if terminal % 2 == 0:
                    terminal += modulus
                scaled = 2**total * terminal - offset * weight
                require(scaled % base == 0, "nonintegral inverse word")
                require((scaled // base) % lifts == initial_class,
                        "incorrect inverse-word ternary class")
        require(fine == forward_counts(length, total, modulus, offset),
                "forward and reversed fine offsets disagree")
        require(native == forward_counts(length, total, base, offset),
                "forward and reversed native offsets disagree")
        error = oscillation_numerator(fine, native, base, lifts)
        if offset == 1:
            unit_fine, unit_error = fine, error
        else:
            expected = Counter({offset * site % modulus: count
                                for site, count in unit_fine.items()})
            require(expected == fine, "control offset permutation failed")
            require(unit_error == error, "control discrepancy changed")

    return {"letters": length, "valuation_total": total, "extra_digits": extra,
            "words": size, "occupied_residues": len(unit_fine),
            "total_variation_numerator": unit_error,
            "total_variation_denominator": 2 * size * lifts}


def main():
    cases = [(3, 6, 1), (4, 7, 2), (5, 10, 2),
             (6, 12, 1), (7, 14, 1)]
    receipt = {"offsets_checked": [1, 5, 7, 13, 61],
               "cases": [check_case(*case) for case in cases]}
    result = json.dumps(receipt, indent=2) + "\n"
    Path(__file__).with_suffix(".json").write_text(result, encoding="utf-8")
    print(result, end="")


if __name__ == "__main__":
    main()
