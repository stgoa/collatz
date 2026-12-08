"""Verify two-edge matches and finite fixed-ratio runs on literal odd trajectories."""

from collections import defaultdict
from functools import lru_cache
from math import gcd
from pathlib import Path
import json


def require(truth, message):
    if not truth:
        raise ValueError(message)


def odd_step(x, d):
    v = 3 * x + d
    a = (v & -v).bit_length() - 1
    return v >> a, a


@lru_cache(maxsize=None)
def squarefree(x):
    r, p = 1, 2
    while p * p <= x:
        odd = False
        while x % p == 0:
            x //= p
            odd = not odd
        if odd:
            r *= p
        p = 3 if p == 2 else p + 2
    return r * x


def product_class(x, y):
    a, b = squarefree(x), squarefree(y)
    return (a // gcd(a, b)) * (b // gcd(a, b))


def census(d, maximum):
    by_edges = defaultdict(list)
    single = defaultdict(int)
    one_matches = two_matches = no_common_clock = 0
    examples = []
    for x in range(1, maximum + 1, 2):
        y, a = odd_step(x, d)
        z, b = odd_step(y, d)
        edges = product_class(x, y), product_class(y, z)
        one_matches += single[edges[0]]
        single[edges[0]] += 1
        for X, Y, Z, A, B in by_edges[edges]:
            two_matches += 1
            for u, v, U, V, c, C in ((x, y, X, Y, a, A), (y, z, Y, Z, b, B)):
                delta = 2**C * u * V - 2**c * U * v
                require(delta == d * (u - U), "paired determinant")
                require(delta % (gcd(u, U) * gcd(v, V)) == 0, "shared divisor")
            packet = product_class(x, X)
            require(packet == product_class(y, Y) == product_class(z, Z), "constant class")
            require(d * (3 + 2**a) * (3 + 2**A) % packet == 0, "two-step prime support")
            if x != X and y != Y and z != Z:
                no_common_clock += 1
                examples.append(dict(left=[X, Y, Z], right=[x, y, z], edges=list(edges)))
        by_edges[edges].append((x, y, z, a, b))
    return dict(d=d, one_edge_matches=one_matches, two_edge_matches=two_matches,
                two_matches_with_no_equal_clock=no_common_clock, examples=examples)


def check_parallel_blocks(count, d):
    z = 2 * 8**count - 1
    x, y = d * 7 * z, d * 5 * z
    start = [x, y]
    for _ in range(count):
        require((x, y) == (d * 7 * z, d * 5 * z), "input ratio")
        for exp_x, exp_y in ((2, 1), (1, 2)):
            x, a = odd_step(x, d)
            y, b = odd_step(y, d)
            require((a, b) == (exp_x, exp_y) and x != y, "parallel valuations")
        z = (9 * z + 1) // 8
    require((x, y) == (d * 7 * z, d * 5 * z), "output ratio")
    return dict(d=d, starts=start, endpoints=[x, y], odd_steps=2 * count,
                certified_ratio_visits=count + 1)


def main():
    maps = (1, 5, 7, 13, 61)
    maximum = 16383
    rows = [census(d, maximum) for d in maps]
    require([row["two_matches_with_no_equal_clock"] for row in rows] == [0, 3, 1, 2, 1],
            "complete two-edge census")
    runs = [check_parallel_blocks(12, d) for d in maps]
    total = (maximum + 1) // 2
    result = dict(largest_odd_start=maximum, starts_per_map=total,
                  unordered_distinct_pairs_per_map=total * (total - 1) // 2,
                  maps=rows, scaled_parallel_blocks=runs)
    Path(__file__).with_suffix(".json").write_text(json.dumps(result, indent=2) + "\n",
                                                    encoding="utf-8")
    print(f"Verified two-edge censuses on {total} odd starts per map and {len(runs)} runs.")


if __name__ == "__main__":
    main()
