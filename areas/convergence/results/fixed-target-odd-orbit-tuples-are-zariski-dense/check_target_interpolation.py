"""Quadratic interpolation on genuine first-hit odd triples."""

from itertools import product
import json
from pathlib import Path


PRIME = 1009


def require(condition, message):
    if not condition:
        raise ValueError(message)


def children(y, d):
    result = []
    for exponent in range(1, 100):
        numerator = (y << exponent) - d
        if numerator % 3 == 0:
            x = numerator // 3
            if x > y and x % 3 and all((x - z) % PRIME for z in result):
                result.append(x)
                if len(result) == 3:
                    return result
    raise ValueError(f"could not produce three children at {y}")


def odd_step(x, d):
    n = 3 * x + d
    return n // (n & -n)


def determinant(rows):
    size = len(rows)
    require(all(len(row) == size for row in rows), "expected square matrix")
    result = 1
    for column in range(size):
        pivot = next((i for i in range(column, size) if rows[i][column]), None)
        require(pivot is not None, "singular evaluation matrix")
        if pivot != column:
            rows[column], rows[pivot] = rows[pivot], rows[column]
            result = -result
        row = rows[column]
        result = (result * row[column]) % PRIME
        inverse = pow(row[column], -1, PRIME)
        for i in range(column + 1, size):
            multiplier = rows[i][column] * inverse % PRIME
            for j in range(column, size):
                rows[i][j] = (rows[i][j] - multiplier * row[j]) % PRIME
    return result


def evaluate(d):
    target = 1
    tuples = [(x, y, z) for z in children(target, d)
              for y in children(z, d) for x in children(y, d)]
    require(len(tuples) == len(set(tuples)) == 27, "tuple count")
    monomials = list(product(range(3), repeat=3))
    rows = []
    for x, y, z in tuples:
        require(x > y > z > target and
                all(t % 2 and t % 3 for t in (x, y, z)), "strict unit trajectory")
        require((odd_step(x, d), odd_step(y, d), odd_step(z, d)) == (y, z, target),
                "incorrect orbit")
        rows.append([pow(x, i, PRIME) * pow(y, j, PRIME) * pow(z, k, PRIME) % PRIME
                     for i, j, k in monomials])
    return {"d": d, "target": target, "triples": tuples,
            "monomials": len(monomials), "determinant_mod_1009": determinant(rows)}


def main():
    require(all(PRIME % j for j in range(2, 32)), "modulus must be prime")
    receipt = {"clock": "positive accelerated odd 3x+d, first hit at clock 3",
               "columns": "x^i y^j z^k ordered lexicographically for 0 <= i,j,k <= 2",
               "cases": [evaluate(d) for d in (1, 5, 7, 13, 61)]}
    Path(__file__).with_suffix(".json").write_text(
        json.dumps(receipt, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
