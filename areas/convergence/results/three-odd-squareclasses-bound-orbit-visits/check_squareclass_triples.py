"""Check the radical identities on exact shortcut words and the Pell family."""

from fractions import Fraction
from math import gcd
from pathlib import Path
import json


def require(condition, message):
    if not condition:
        raise ValueError(message)


def split_square(n):
    """Write a positive integer as outside squared times a squarefree radicand."""
    outside = 1
    radicand = 1
    divisor = 2
    while divisor * divisor <= n:
        exponent = 0
        while n % divisor == 0:
            n //= divisor
            exponent += 1
        outside *= divisor ** (exponent // 2)
        if exponent % 2:
            radicand *= divisor
        divisor = 3 if divisor == 2 else divisor + 2
    return outside, radicand * n


def root(n, denominator=1):
    fraction = Fraction(n, denominator)
    u, r = split_square(fraction.numerator)
    v, s = split_square(fraction.denominator)
    return {r * s: Fraction(u, v * s)}


def add(left, right, sign=1):
    result = left.copy()
    for radicand, value in right.items():
        result[radicand] = result.get(radicand, 0) + sign * value
    return {radicand: value for radicand, value in result.items() if value}


def multiply(left, right):
    result = {}
    for a, x in left.items():
        for b, y in right.items():
            common = gcd(a, b)
            radicand = (a // common) * (b // common)
            result[radicand] = result.get(radicand, 0) + common * x * y
    return {radicand: value for radicand, value in result.items() if value}


def odd_block(x, d, count):
    initial = x
    steps = 0
    intercept = 0
    for _ in range(count):
        require(x % 2 == 1, "block must depart from an odd site")
        intercept = 3 * intercept + d * 2**steps
        x = 3 * x + d
        while x % 2 == 0:
            x //= 2
            steps += 1
    require(2**steps * x == 3**count * initial + intercept, "word composition")
    return x, steps, intercept


def check_gaps(x, d, i, j):
    y, a, c1 = odd_block(x, d, i)
    z, b, c2 = odd_block(y, d, j)
    high = root(2**a * y, c1)
    low = root(3**i * x, c1)
    u, u_inverse = add(high, low), add(high, low, -1)
    high = root(2**b * z, c2)
    low = root(3**j * y, c2)
    v, v_inverse = add(high, low), add(high, low, -1)
    one = {1: Fraction(1)}
    require(multiply(u, u_inverse) == multiply(v, v_inverse) == one, "inverses")
    t = root(3**j * c1, 2**a * c2)
    tv = multiply(t, v_inverse)
    triple_sum = add(multiply(v_inverse, v_inverse),
                     add(multiply(tv, u), multiply(tv, u_inverse)))
    require(triple_sum == one, "three positive unit terms sum to one")
    difference = add(u, u_inverse, -1)
    require(multiply(difference, difference) == {1: Fraction(4 * 3**i * x, c1)},
            "recovery of the original odd site")
    return a + b


def main():
    pell = []
    u, v = 1, 1
    for _ in range(12):
        require(u % 2 == v % 2 == 1 and 3*u*u + 1 == 4*v*v, "Pell odd edge")
        pell.append([u*u, v*v])
        u, v = 7*u + 8*v, 6*u + 7*v
    controls = []
    for d, marked in ((1, 1), (5, 19), (7, 5), (13, 211), (61, 235)):
        x = marked
        cycle = []
        while x not in cycle:
            cycle.append(x)
            x = odd_block(x, d, 1)[0]
            require(len(cycle) <= 100, "marked control must return")
        require(x == marked, "marked control must be on its cycle")
        starts = sorted(set(cycle + [1, 9, 27, 97, 255]))
        lengths = [check_gaps(n, d, i, j) for n in starts
                   for i, j in ((1, 1), (1, 3), (3, 2))]
        controls.append(dict(d=d, marked_odd_cycle=cycle, tested_starts=len(starts),
                             exact_identities=len(lengths), max_shortcut_span=max(lengths)))
    path = Path(__file__).with_suffix(".json")
    path.write_text(json.dumps(dict(pell_edges=pell, maps=controls), indent=2) + "\n")
    print(f"Checked {sum(row['exact_identities'] for row in controls)} word pairs "
          f"and {len(pell)} Pell edges")


if __name__ == "__main__":
    main()
