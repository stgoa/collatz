"""Replay finite critical parity counts and the binary prefix pairing."""

import argparse
import json
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def shortcut(n):
    return (3 * n + 1) // 2 if n % 2 else n // 2


def trajectory(n, length):
    word = 0
    for index in range(length):
        word |= (n % 2) << index
        n = shortcut(n)
    return n, word


def critical_clock(n):
    # 2 floor(log base 4/3 of n) + 1, including exact powers.
    exponent = 0
    while 4 ** (exponent + 1) <= n * 3 ** (exponent + 1):
        exponent += 1
    return 2 * exponent + 1


BLOCK = 8
MODULUS = 1 << BLOCK
TABLE = [trajectory(residue, BLOCK) for residue in range(MODULUS)]


def odd_count(n, length):
    total = 0
    for _ in range(length // BLOCK):
        quotient, residue = divmod(n, MODULUS)
        target, word = TABLE[residue]
        ones = bin(word).count("1")
        total += ones
        n = target + 3**ones * quotient
    _, suffix = trajectory(n, length % BLOCK)
    return total + bin(suffix).count("1")


def octave(bits):
    low = 1 << bits
    clock = critical_clock(low)
    population = range(low, 2 * low)
    words = {}
    majorities = {}
    post_minimum_count = 0
    post_minimum_threshold = 16**bits
    for n in population:
        _, prefix = trajectory(n, bits)
        require(prefix not in words, "duplicate binary prefix")
        words[prefix] = n
        majorities[n] = (2 * odd_count(n, clock) > clock)
        if 3**odd_count(n, 5 * bits) > post_minimum_threshold:
            post_minimum_count += 1
    require(len(words) == low, "incomplete binary prefix table")
    plus = minus = mixed = 0
    example = None
    for prefix, n in words.items():
        mate = words[prefix ^ (low - 1)]
        if mate <= n:
            continue
        if majorities[n] and majorities[mate]:
            plus += 1
            if example is None:
                example = [n, mate]
        elif not (majorities[n] or majorities[mate]):
            minus += 1
        else:
            mixed += 1
    count = sum(majorities.values())
    require(2 * (plus + minus + mixed) == low, "incomplete pairing")
    require(2 * count - low == 2 * (plus - minus), "signed counts do not agree")
    return {"binary_height": bits, "clock": clock, "sources": low, "odd_majorities": count,
            "both_majorities": plus, "both_minorities": minus, "mixed_pairs": mixed,
            "first_both_majorities": example,
            "five_times_binary_height_count": post_minimum_count}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="regenerate the saved receipt")
    args = parser.parse_args()
    for n in range(1, 65):
        for length in range(40):
            _, word = trajectory(n, length)
            require(odd_count(n, length) == bin(word).count("1"), "block replay disagrees")
    rows = [octave(bits) for bits in range(4, 16)]
    witnesses = [257, 258]
    clock = critical_clock(256)
    traces = [trajectory(n, clock)[1] for n in witnesses]
    require((traces[0] ^ traces[1]) % 256 == 255, "witness prefixes are not complements")
    require(all(2 * bin(word).count("1") > clock for word in traces), "witness lost its majority")
    result = {"octaves": rows, "paired_witness": {"starts": witnesses, "clock": clock,
              "odd_departures": [bin(word).count("1") for word in traces]}}
    serialized = json.dumps(result, indent=2) + "\n"
    receipt = Path(__file__).with_suffix(".json")
    if args.write:
        receipt.write_text(serialized)
    else:
        require(serialized == receipt.read_text(), "finite receipt differs")
    print("Verified", len(rows), "octaves and the complementary-prefix witness.")


if __name__ == "__main__":
    main()
