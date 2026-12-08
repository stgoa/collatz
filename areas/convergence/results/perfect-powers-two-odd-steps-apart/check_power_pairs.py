"""Enumerate the odd perfect powers with a perfect power two odd steps later."""

from math import isqrt
import json
from pathlib import Path


BOUND = 10**8
MAPS = (1, 5, 7, 13, 61)


def odd_powers_through(bound):
    values = {1}
    for base in range(3, isqrt(bound) + 1, 2):
        power = base * base
        while power <= bound:
            values.add(power)
            power *= base
    return values


def is_power(value):
    if value == 1 or isqrt(value) ** 2 == value:
        return True
    # It suffices to test squares and odd exponents; binary search uses only integers.
    for exponent in range(3, value.bit_length(), 2):
        low = 2
        high = 1 << ((value.bit_length() + exponent - 1) // exponent)
        while low <= high:
            middle = (low + high) // 2
            power = middle**exponent
            if power == value:
                return True
            if power < value:
                low = middle + 1
            else:
                high = middle - 1
    return False


def odd_step(value, offset):
    numerator = 3 * value + offset
    return numerator // (numerator & -numerator)


def main():
    sources = sorted(odd_powers_through(BOUND))
    upper = (9 * BOUND + 5 * max(MAPS)) // 4
    targets = odd_powers_through(upper)
    hits = {}
    for offset in MAPS:
        pairs = []
        for start in sources:
            middle = odd_step(start, offset)
            end = odd_step(middle, offset)
            if end > upper or (end in targets) != is_power(end):
                raise ValueError(f"target power membership disagrees for {start}, {offset}")
            if end in targets:
                pairs.append([start, middle, end])
        hits[str(offset)] = pairs
    if [1, 1, 1] not in hits["1"] or [343, 259, 49] not in hits["7"]:
        raise ValueError("expected native or control orbit absent")
    receipt = {"inclusive_start_bound": BOUND, "odd_power_starts": len(sources),
               "includes_one_as_a_power": True, "triples_by_offset": hits}
    output = json.dumps(receipt, indent=2) + "\n"
    Path(__file__).with_suffix(".json").write_text(output, encoding="utf-8")
    print("odd power starts", len(sources), "pairs by offset", {d: len(hits[str(d)]) for d in MAPS})


if __name__ == "__main__":
    main()
