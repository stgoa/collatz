"""Exact sample of moving rational punctures from true odd shortcut sites."""

from collections import Counter
from dataclasses import dataclass
from fractions import Fraction
from functools import cache
from itertools import combinations
from math import gcd, prod
from pathlib import Path
import json


def require(test, message):
    if not test:
        raise ValueError(message)


def height(q):
    """Multiplicative height of a reduced rational."""
    return max(abs(q.numerator), q.denominator)


def away(n, primes_in):
    """Remove every power of every prime dividing primes_in."""
    while (common := gcd(n, primes_in)) != 1:
        n //= common
    return n


@cache
def factor(n):
    factors = Counter()
    p = 2
    while p*p <= n:
        while n % p == 0:
            factors[p] += 1
            n //= p
        p = 3 if p == 2 else p+2
    if n > 1:
        factors[n] += 1
    return factors


@dataclass(frozen=True)
class Site:
    time: int
    value: int
    odd_steps: int
    offset: Fraction


def first_sites(x, d):
    first = x
    offset = Fraction(0)
    t = odds = 0
    sites = []
    while len(sites) < 8:
        require(2**t*x == 3**odds*(first+offset), "literal affine lift")
        if x % 2:
            sites.append(Site(t, x, odds, offset))
            offset += Fraction(d*2**t, 3**(odds+1))
            odds += 1
            x = (3*x+d)//2
        else:
            x //= 2
        t += 1
    return sites


def cycle_length(root, d):
    x, seen = root, set()
    while x not in seen:
        require(len(seen) < 128, "specified control did not close")
        seen.add(x)
        x = 3*x+d
        x //= x & -x
    require(x == root, "control only reached the cycle after a transient")
    return len(seen)


def verify(sites, d, counts):
    m, depth = len(sites), sites[-1].time
    x0 = sites[0].value
    offsets = [s.offset for s in sites]
    require(offsets[0] == 0 and offsets[1] > 0, "nonpositive affine origin")
    charged = 6
    budget = d*6**depth
    for earlier, later in combinations(offsets, 2):
        delta = later-earlier
        require(delta > 0 and height(delta) <= budget, "offset difference or height")
        charged *= delta.numerator*delta.denominator
    marks = [u/offsets[1] for u in offsets]
    require(marks[:2] == [0, 1] and len(set(marks)) == m, "distinct punctures")
    require(all(height(k) <= budget**2 for k in marks), "parameter height")
    z = -x0 / offsets[1]
    require(z < 0 and height(z)*height(offsets[1]) >= x0, "point-height comparison")

    prime_powers = Counter()
    values = [s.value for s in sites]
    whole = prod(values)
    # A reduction at infinity occurs exactly at primes dividing the denominator.
    require(away(z.denominator, charged) == 1, "uncharged meeting at infinity")
    boundary = z.denominator
    for mark, s in zip(marks, sites):
        require(z-mark == -Fraction(2**s.time*s.value, 3**s.odd_steps)/offsets[1],
                "normalized affine point")
        # Projective equality mod p iff p divides this nonzero determinant.
        cross = abs(z.numerator*mark.denominator - z.denominator*mark.numerator)
        require(away(cross, charged) == away(s.value, charged),
                "unexpected multiplicity outside the charged primes")
        boundary *= cross
        prime_powers.update(factor(s.value))
    outside_sites = away(boundary, whole)
    require(away(outside_sites, charged) == 1, "uncharged extra boundary prime")
    rad = prod(prime_powers)
    sf = prod(p for p, e in prime_powers.items() if e % 2)
    require(whole == prod(p**e for p, e in prime_powers.items()), "factorizations")
    require(rad**2 <= whole*sf, "radical/squarefree-part comparison")

    counts[str(m)] += 1
    if len(set(values)) < m:
        counts["with_repeated_odd_site"] += 1
    if outside_sites != 1:
        counts["with_extra_charged_boundary_prime"] += 1
    if any(k.denominator > 1 for k in marks):
        counts["with_nonintegral_puncture"] += 1
    if away(rad, charged) > 1:
        counts["with_uncharged_site_prime"] += 1


def main():
    controls = {}
    total = Counter()
    for d, root in ((1, 1), (5, 19), (7, 5), (13, 211), (61, 235)):
        counts = Counter()
        seeds = sorted({root, d, 27, 128-d, 703})
        for x in seeds:
            sites = first_sites(x, d)
            for m in range(3, 8):
                for tail in combinations(sites[1:], m-1):
                    verify((sites[0], *tail), d, counts)
        for key in ("with_repeated_odd_site", "with_extra_charged_boundary_prime",
                    "with_nonintegral_puncture", "with_uncharged_site_prime"):
            require(counts[key] > 0, "a requested finite case was absent")
        controls[str(d)] = {"seeds": seeds, "cycle_root": root,
                            "odd_cycle_length": cycle_length(root, d),
                            "configuration_counts": dict(counts)}
        total.update(counts)
    receipt = {"odd_sites_per_seed": 8, "controls": controls, "total": dict(total)}
    text = json.dumps(receipt, indent=2, sort_keys=True) + "\n"
    Path(__file__).with_suffix(".json").write_text(text, encoding="utf-8")
    print(text, end="")


if __name__ == "__main__":
    main()
