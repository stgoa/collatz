"""Discover sign witnesses, or independently replay them with --verify-only."""

import argparse
from fractions import Fraction
from itertools import groupby
import json
from math import isqrt
from pathlib import Path


def require(test, message):
    if not test:
        raise ValueError(message)


def first_clocks(bound):
    """Every memoized entry has a witnessed path to 1."""
    clocks = {1: 0}
    for start in range(2, bound + 1):
        path = []
        value = start
        while value not in clocks:
            require(len(path) < 2000, f"unresolved trajectory from {start}")
            path.append(value)
            value = value // 2 if value % 2 == 0 else 3 * value + 1
        time = clocks[value]
        for value in reversed(path):
            time += 1
            clocks[value] = time
    for value, time in clocks.items():
        if value != 1:
            successor = value // 2 if value % 2 == 0 else 3 * value + 1
            require(time == 1 + clocks[successor], "incorrect first clock")
    return [clocks.get(n, 0) for n in range(bound + 1)]


def parity_vectors(bound):
    smallest = list(range(bound + 1))
    for prime in range(2, isqrt(bound) + 1):
        if smallest[prime] == prime:
            for multiple in range(prime * prime, bound + 1, prime):
                if smallest[multiple] == multiple:
                    smallest[multiple] = prime
    primes = [p for p in range(2, bound + 1) if smallest[p] == p]
    bit = {p: i for i, p in enumerate(primes)}
    vectors = [0] * (bound + 1)
    for n in range(2, bound + 1):
        p = smallest[n]
        vectors[n] = vectors[n // p] ^ (1 << bit[p])
    return primes, vectors


def insert(pivots, vector):
    """Reduce by largest nonzero column, preserving all earlier pivot rows."""
    while vector:
        index = vector.bit_length() - 1
        if index not in pivots:
            pivots[index] = vector
            return index
        vector ^= pivots[index]
    return None


def exclusion(x, clocks, primes, vectors):
    # At deadline D a pair with first-clock minimum D is already excluded.
    pairs = sorted(
        ((min(clocks[n], clocks[n + 1]), n) for n in range(x + 1, 2 * x)),
        reverse=True,
    )
    pivots = {}
    for deadline, group in groupby(pairs, key=lambda entry: entry[0]):
        additions = []
        for _, n in group:
            index = insert(pivots, vectors[n] ^ vectors[n + 1])
            if index is not None:
                additions.append(index)
        if 0 in pivots:
            # At D−1 the group of rows includes this tie block and spans [2]
            # modulo 2. Undo the block to construct the separating form at D.
            for index in additions:
                del pivots[index]
            break
    else:
        raise ValueError("no transition to test")

    form = 1  # p=2 is negative. Free higher coordinates initially vanish.
    for index, row in sorted(pivots.items()):
        if bin(form & row).count("1") % 2:
            form |= 1 << index
    negative = [p for i, p in enumerate(primes) if form & (1 << i)]
    require(negative[0] == 2, "sign at two")

    unverified = sum(t > deadline for t in clocks[x + 1:2 * x + 1])
    generators = sum(min(clocks[n], clocks[n + 1]) > deadline
                     for n in range(x + 1, 2 * x))
    require(generators > 0, "vacuous witness")
    return {
        "X": x,
        "ordinary_deadline": deadline,
        "unverified": unverified,
        "adjacent_generators": generators,
        "negative_primes": negative,
    }


def bounded_sign_replay(x, deadline, negative):
    """Check opposite signs only, using at most deadline steps per queried start."""
    require(x >= 1 and deadline >= 0, "invalid octave or deadline")
    require(negative == sorted(set(negative)) and 2 in negative, "invalid signs")
    sign = bytearray(2 * x + 1)
    for p in negative:
        require(2 <= p <= 2 * x and all(p % k for k in range(2, isqrt(p) + 1)),
                f"invalid witness prime {p}")
        power = p
        while power <= 2 * x:
            for n in range(power, 2 * x + 1, power):
                sign[n] ^= 1
            power *= p
    require(sign[2] == 1, "sign at two must be negative")

    hits = {}

    def reaches_one(start):
        if start not in hits:
            value = start
            for _ in range(deadline):
                if value == 1:
                    break
                if value % 2:
                    value = 3 * value + 1
                else:
                    value //= 2
            hits[start] = value == 1
        return hits[start]

    opposite = 0
    for n in range(x + 1, 2 * x):
        if sign[n] != sign[n + 1]:
            opposite += 1
            even = n + n % 2
            odd = 2 * n + 1 - even
            require(reaches_one(even) or reaches_one(odd),
                    f"opposite signs without a bounded hit at {n}, {n + 1}")
    return {"opposite_sign_edges": opposite, "distinct_endpoints_traced": len(hits),
            "traced_endpoints_reaching_one": sum(hits.values())}


def first_one_path(start):
    values = [start]
    while values[-1] != 1:
        n = values[-1]
        require(len(values) < 32, "unresolved control")
        values.append(3 * n + 1 if n % 2 else n // 2)
    return values


def incomplete_verifier_control():
    paths = {str(n): first_one_path(n) for n in (5, 85)}
    require(5 not in paths["85"] and 85 not in paths["5"], "overlapping targets")
    require(first_one_path(4) == [4, 2, 1] and 3 * 1 + 1 == 4, "cycle after 1")
    return paths


def inclusion(clocks):
    x, deadline = 32, 7
    intervals = [(42, 63), (45, 60)]
    product = Fraction(1)
    for lo, hi in intervals:
        require(x < lo < hi <= 2 * x, "interval lies outside the octave")
        require(min(clocks[lo:hi + 1]) > deadline, "verified endpoint")
        for n in range(lo, hi):
            product *= Fraction(n + 1, n)
    require(product == 2, "telescoping inclusion")
    return {"X": x, "ordinary_deadline": deadline, "intervals": intervals,
            "exact_product": str(product)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verify-only", action="store_true",
                        help="read the receipt and verify only its separating signs")
    args = parser.parse_args()
    path = Path(__file__).with_suffix(".json")
    octaves = [2 ** k for k in range(4, 17)]
    if args.verify_only:
        receipt = json.loads(path.read_text(encoding="utf-8"))
        require([row["X"] for row in receipt["exclusions"]] == octaves,
                "incomplete or unexpected list of test octaves")
        for row in receipt["exclusions"]:
            checked = bounded_sign_replay(row["X"], row["ordinary_deadline"],
                                          row["negative_primes"])
            require(checked == row["bounded_replay"], "replay count mismatch")
        print(f"Verified {len(receipt['exclusions'])} bounded sign witnesses.")
        return

    bound = 2 * octaves[-1]
    primes, vectors = parity_vectors(bound)
    clocks = first_clocks(bound)
    rows = [exclusion(x, clocks, primes, vectors) for x in octaves]
    for row in rows:
        row["bounded_replay"] = bounded_sign_replay(
            row["X"], row["ordinary_deadline"], row["negative_primes"])
    result = {"map": "3x+1, ordinary clock, first 1 including time zero",
              "octave": "X < n <= 2X", "all_unlisted_prime_signs": 1,
              "exclusions": rows, "inclusion": inclusion(clocks),
              "target_control_first_one_paths": incomplete_verifier_control()}
    path.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
