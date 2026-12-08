"""Replay finite candidate-minimum prefixes and their ternary suffix tests."""

from fractions import Fraction
from math import gcd, prod
from pathlib import Path
import json


def require(truth, label):
    if not truth:
        raise ValueError(label)


def step(x, d):
    return (3 * x + d) // 2 if x % 2 else x // 2


def numerator(bits):
    ones = [i for i, odd in enumerate(bits) if odd]
    return sum(2**i * 3 ** (len(ones) - index - 1) for index, i in enumerate(ones))


def inspect(d, n, p):
    states = [n]
    for _ in range(p):
        states.append(step(states[-1], d))
    require(len(set(states[:-1])) == p and min(states[:-1]) == n, "prefix guards")
    bits = [x % 2 for x in states[:-1]]
    q = sum(bits)
    det = 2**p - 3**q
    e = states[-1] - n
    require(q > 0 and det > 0, "contracting word")
    intercept = d * numerator(bits)
    require(intercept - n * det == 2**p * e, "affine identity")
    require(gcd(det, intercept) == gcd(det, e), "full cancellation")
    if d == 1:
        require(3 * n * det <= q * 3**q, "rational perigee cap")
        radius = Fraction(q, 3)
    else:
        ratio = Fraction(3**q, 2**p)
        envelope = prod(1 + Fraction(d, 3 * (n + 2 * i)) for i in range(q))
        radius = n * max(1 - ratio, envelope - 1)
    require(abs(e) < radius, "strict endpoint bound")
    b = 1
    while 3**b < radius:
        b += 1
    require(b <= q, "ternary suffix available")
    start = [i for i, odd in enumerate(bits) if odd][-b]
    suffix = bits[start:]
    modulus = 3**b
    decoded = d * numerator(suffix) * pow(2, -len(suffix), modulus) % modulus
    require(decoded == states[-1] % modulus, "suffix residue")
    require((decoded == n % modulus) == (e == 0), "suffix return test")
    return dict(d=d, start=n, steps=p, odds=q, displacement=e, determinant=det,
                cancellation=gcd(det, e), denominator=det // gcd(det, e),
                suffix_odds=b, suffix_steps=len(suffix), modulus=modulus, residue=decoded)


def enumerate_positive(max_start, max_steps):
    rows = []
    for n in range(1, max_start + 1, 2):
        x = n
        seen = set()
        odd_power = 1
        q = 0
        for p in range(1, max_steps + 1):
            if x < n or x in seen:
                break
            seen.add(x)
            if x % 2:
                q += 1
                odd_power *= 3
            x = step(x, 1)
            det = 2**p - odd_power
            if det > 0 and 3 * n * det <= q * odd_power:
                rows.append(inspect(1, n, p))
    return rows


def main():
    rows = enumerate_positive(4095, 96)
    require([(r["start"], r["steps"], r["displacement"]) for r in rows] ==
            [(1, 2, 0), (27, 59, -4), (47, 54, -1), (63, 54, -2)], "complete scan")
    controls = [inspect(d, n, p) for d, n, p in
                [(5, 19, 5), (7, 5, 4), (13, 211, 8), (61, 235, 66)]]
    require(all(r["displacement"] == 0 for r in controls), "four actual control returns")
    uncapped = [13, step(13, 1), step(step(13, 1), 1)]
    require(uncapped == [13, 20, 10] and uncapped[-1] % 3 == uncapped[0] % 3,
            "without the perigee cap a matching suffix can give a false positive")
    receipt = dict(positive_scan=dict(first_odd_start=1, last_odd_start=4095,
                                      starts=2048, maximum_steps=96, candidates=rows),
                   additive_controls=controls, uncapped_false_positive=uncapped)
    path = Path(__file__).with_suffix(".json")
    path.write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
    print(f"{len(rows)} candidate prefixes and {len(controls)} additive controls verified")


if __name__ == "__main__":
    main()
