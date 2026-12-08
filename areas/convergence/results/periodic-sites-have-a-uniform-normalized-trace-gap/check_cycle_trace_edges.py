"""Verify the residue fan and the physical paths used in the cycle inequality."""

import json
from fractions import Fraction
from pathlib import Path


def require(ok, message):
    if not ok:
        raise ValueError(message)


def odd_edge(x, d):
    n = 3 * x + d
    e = (n & -n).bit_length() - 1
    return e, n >> e


def cycle(start, d):
    sites = []
    seen = set()
    x = start
    while x not in seen:
        require(len(sites) < 1000, "fixture exceeded its period limit")
        seen.add(x)
        sites.append(x)
        _, x = odd_edge(x, d)
    require(x == start, "fixture started outside its cycle")
    return sites


def check_cycle(start, d):
    sites = cycle(start, d)
    product = Fraction(1)
    valuations = []
    even_count = 0
    for i, x in enumerate(sites):
        e, y = odd_edge(x, d)
        require(y == sites[(i + 1) % len(sites)], "cycle edge did not replay")
        q = Fraction(3 * x, 3 * x + d)
        require(Fraction(1, y) >= Fraction(2, d) * (1 - q), "bad forcing factor")
        for ell in range(1, e):
            z = (3 * x + d) >> ell
            require(z % 2 == 0 and Fraction(3 * x, (1 << ell) * z) == q,
                    "wrong intervening even site or normalized coefficient")
            even_count += 1
        valuations.append(e)
        product *= q
    require(product == Fraction(3 ** len(sites), 1 << sum(valuations)) < 1,
            "incorrect return multiplier")
    return {"d": d, "minimum": min(sites), "odd_sites": len(sites),
            "even_sites": even_count, "return_multiplier": str(product)}


def main():
    table = {}
    for r in (1, 2, 4, 5, 7, 8):
        exponents = [e for e in range(1, 7) if (2 ** e * r) % 9 in (4, 7)]
        require(len(exponents) == 2, "expected two short unit parents")
        table[r] = exponents
    edge_count = 0
    for x in range(1, 4096, 2):
        e, y = odd_edge(x, 1)
        for f in table[y % 9]:
            w, rem = divmod((y << f) - 1, 3)
            require(rem == 0 and w > 0 and w % 3 and odd_edge(w, 1) == (f, y),
                    "short predecessor failed")
        require(any(f != e for f in table[y % 9]), "missing alternative predecessor")
        edge_count += 1
    controls = [check_cycle(start, d) for d, start in ((1, 1), (5, 19), (7, 5),
                                                        (13, 131), (61, 235))]
    receipt = {"short_unit_exponents_by_target_mod_9": table,
               "genuine_odd_edges_checked": edge_count, "cycle_controls": controls}
    Path(__file__).with_suffix(".json").write_text(json.dumps(receipt, indent=2) + "\n")


if __name__ == "__main__":
    main()
