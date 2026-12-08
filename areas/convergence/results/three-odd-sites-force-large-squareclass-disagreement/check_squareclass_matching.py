"""Exact finite checks on three and four odd sites of the shortcut 3x+d map."""

from collections import Counter
from dataclasses import dataclass
from fractions import Fraction
from functools import cache
from itertools import combinations
from math import gcd, isqrt, prod
from pathlib import Path
import json


def require(value, message):
    if not value:
        raise ValueError(message)


@cache
def odd_valuation_primes(n):
    factors = set()
    p = 2
    while p * p <= n:
        parity = 0
        while n % p == 0:
            n //= p
            parity ^= 1
        if parity:
            factors.add(p)
        p = 3 if p == 2 else p + 2
    if n > 1:
        factors.add(n)
    return frozenset(factors)


@dataclass(frozen=True)
class Site:
    time: int
    value: int
    odds: int
    offset: Fraction
    signature: int


def odd_sites(start, d, horizon):
    x, odds, intercept = start, 0, 0
    sites = []
    for t in range(horizon + 1):
        require(2**t * x == 3**odds * start + intercept, "affine word identity")
        if x % 2:
            sig = odd_valuation_primes(x) ^ odd_valuation_primes(start)
            if t % 2:
                sig ^= {2}
            if odds % 2:
                sig ^= {3}
            sites.append(Site(t, x, odds, Fraction(intercept, 3**odds), prod(sig)))
            intercept = 3 * intercept + 2**t * d
            odds += 1
            x = (3 * x + d) // 2
        else:
            x //= 2
    return sites


def norm(a, b, c, e, q1, q2):
    # Multiply the four conjugates of a+b*w1+c*w2+e*w1*w2, with wi^2=qi.
    const = a*a + q1*b*b - q2*(c*c + q1*e*e)
    linear = 2*(a*b - q2*c*e)
    return const*const - q1*linear*linear


def check_triple(sites, d, counts):
    x0, x1, x2 = (s.value for s in sites)
    depth = sites[2].time
    require(0 == sites[0].offset < sites[1].offset < sites[2].offset < d*2**depth,
            "chronological offset bound")
    supports = [odd_valuation_primes(x) for x in (x0, x1, x2)]
    r = [prod(supports[(i+1)%3] ^ supports[(i+2)%3]) for i in range(3)]
    disagreement = set.union(*(set(s) for s in supports)) - set.intersection(
        *(set(s) for s in supports))
    require(prod(r) == prod(disagreement)**2, "product of the three labels")
    for i in range(3):
        a, b = r[(i+1)%3], r[(i+2)%3]
        require(a*b == r[i]*gcd(a, b)**2, "opposite label at central vertex")
    counts["triples"] += 1
    counts["three_distinct_sites" if len({x0, x1, x2}) == 3 else "site_repeated"] += 1

    scaled = []
    for s in sites:
        # Direct verification of the squarefree labels avoids factoring products.
        raw = 2**s.time * 3**s.odds * x0 * s.value
        require(raw == s.signature * isqrt(raw // s.signature)**2, "signature")
        scaled.append(3**(2*depth - s.odds) * 2**s.time * s.value)
    repeated = False
    for i, j in combinations(range(3), 2):
        if sites[i].signature != sites[j].signature:
            continue
        repeated = True
        # The two integers 3^(2J)(x0+delta_i) have this common squarefree part.
        common = prod(odd_valuation_primes(x0) ^ odd_valuation_primes(sites[i].signature))
        ni, nj = (isqrt(scaled[v] // common) for v in (i, j))
        require(scaled[i] == common*ni**2 and scaled[j] == common*nj**2,
                "common integral square-root lattice")
        require(nj >= ni + 1 and common >= 1, "lattice separation")
        require(4*x0 <= d*d*36**depth, "equal-signature height bound")
        counts["equal_signature_pairs"] += 1
    if repeated:
        counts["triples_with_repeated_signature"] += 1
        return

    q1, q2 = (1 + s.offset/x0 for s in sites[1:])
    t = 1/(q1 - 1)
    # lambda=(w2-1)(w1+1)/(q1-1).
    require(norm(-t, -t, t, t, q1, q2) == ((q2-1)/(q1-1))**2,
            "biquadratic norm of lambda")
    require(norm(1+t, t, -t, -t, q1, q2) == ((q2-q1)/(q1-1))**2,
            "biquadratic norm of 1-lambda")
    counts["biquadratic_triples"] += 1


def check_four(sites, counts):
    supports = [odd_valuation_primes(s.value) for s in sites]
    parts = [prod(s) for s in supports]
    for earlier, later in combinations(sites, 2):
        intercept = (2**(later.time - earlier.time)*later.value
                     - 3**(later.odds - earlier.odds)*earlier.value)
        require(intercept > 0 and intercept % gcd(earlier.value, later.value) == 0,
                "gcd of sites divides the intervening offset")
    product = prod(parts)
    require(prod(sorted(parts)[:3])**4 <= product**3, "three smallest parts")
    for partner in (1, 2, 3):
        j, k = [i for i in (1, 2, 3) if i != partner]
        labels = prod(supports[0] ^ supports[partner]) * prod(supports[j] ^ supports[k])
        common = gcd(parts[0], parts[partner]) * gcd(parts[j], parts[k])
        require(labels * common**2 == product, "disjoint-pair factorization")
    counts["four_site_configurations"] += 1


def true_cycle(root, d):
    x = root
    path = []
    while x not in path and len(path) < 100:
        path.append(x)
        y = 3*x + d
        x = y // (y & -y)
    require(x == root, "designated cycle failed to return")
    return path


def main():
    horizon = 10
    controls = {}
    total = Counter()
    for d, root in [(1, 1), (5, 19), (7, 5), (13, 211), (61, 235)]:
        cycle = true_cycle(root, d)
        seeds = sorted(set(range(1, 64, 2)) | set(cycle))
        counts = Counter()
        for x0 in seeds:
            sites = odd_sites(x0, d, horizon)
            for middle, last in combinations(sites[1:], 2):
                check_triple((sites[0], middle, last), d, counts)
            for four in combinations(sites, 4):
                check_four(four, counts)
        require(counts["biquadratic_triples"] and counts["equal_signature_pairs"],
                "a field-degree case was untested")
        require(counts["site_repeated"] and counts["three_distinct_sites"],
                "cyclic or simple samples missing")
        controls[str(d)] = {"cycle_root": root, "odd_cycle_length": len(cycle),
                            "tested_starts": len(seeds), **dict(counts)}
        total.update(counts)
    receipt = {"shortcut_horizon": horizon, "controls": controls, "total": dict(total)}
    text = json.dumps(receipt, indent=2, sort_keys=True) + "\n"
    Path(__file__).with_suffix(".json").write_text(text, encoding="utf-8")
    print(text, end="")


if __name__ == "__main__":
    main()
