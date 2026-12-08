"""Finite checks of quartic edge inversion, the collision family and control cycles."""

from collections import Counter
from functools import lru_cache
from math import isqrt
from pathlib import Path
import json


def require(condition, message):
    if not condition:
        raise ValueError(message)


def valuation_two(n):
    return (n & -n).bit_length() - 1


def step(x, additive=1):
    numerator = 3 * x + additive
    exponent = valuation_two(numerator)
    return numerator >> exponent, exponent


def core(n, degree):
    value = 1
    divisor = 2
    while divisor * divisor <= n:
        exponent = 0
        while n % divisor == 0:
            n //= divisor
            exponent += 1
        value *= divisor ** (exponent % degree)
        divisor = 3 if divisor == 2 else divisor + 2
    return value * n


def label(x):
    successor, exponent = step(x)
    return core(x * successor, 4), exponent


def fundamental(d):
    # Continued-fraction convergents of sqrt(d), for positive nonsquare d.
    root = isqrt(d)
    offset, denominator, partial = 0, 1, root
    prev_x, x, prev_y, y = 1, partial, 0, 1
    while x*x - d*y*y != 1:
        offset = denominator * partial - offset
        denominator = (d - offset * offset) // denominator
        partial = (root + offset) // denominator
        prev_x, x = x, partial * x + prev_x
        prev_y, y = y, partial * y + prev_y
    return x, y


def pell_power(x, y, d, index):
    a, b = 1, 0
    while index:
        if index % 2:
            a, b = a*x + d*b*y, a*y + b*x
        x, y = x*x + d*y*y, 2*x*y
        index //= 2
    return a, b


@lru_cache(maxsize=None)
def invert(h, parity):
    d = 12 * 2**parity * h
    if isqrt(d)**2 == d:
        return None
    t1, u1 = fundamental(d)
    # Odd-index Pell real coordinates agree with t1 modulo 12, since 12 divides d
    # and any Pell real coordinate is a unit modulo 12.
    if t1 % 12 != 7:
        return None
    shift = valuation_two(u1)
    exponent = parity + 2 * shift
    if exponent == 0:
        return None
    b = u1 >> shift
    index = core(b, 2)
    xcoord, ycoord = pell_power(t1, b, d * 4**shift, index)
    if xcoord % 12 != 7 or isqrt(ycoord)**2 != ycoord or ycoord % 2 == 0:
        return None
    x = (xcoord - 1) // 6
    y, actual = step(x)
    require(actual == exponent and x*y == h * isqrt(ycoord)**4, 'invalid inverse candidate')
    return x


def check_inverse():
    targets = [h for h in range(1, 90, 2) if core(h, 4) == h]
    occupied = Counter()
    for h in targets:
        roots = [invert(h, parity) for parity in range(2)]
        occupied[sum(x is not None for x in roots)] += 1
    for x in range(1, 1000, 2):
        h, exponent = label(x)
        if h in targets:
            require(invert(h, exponent % 2) == x, 'missing preimage')
    return dict(targets=len(targets), fiber_size_histogram=dict(sorted(occupied.items())))


def check_strings():
    # Forward reconstruction of overlapping edges with the supplied bit in each position.
    checked = 0
    for initial in range(1, 100, 2):
        x, rows = initial, []
        for _ in range(6):
            h, k = label(x)
            next_x, _ = step(x)
            rows.append((x, next_x, h, k % 2))
            x = next_x
        for mark in range(len(rows)):
            parities = [None] * len(rows)
            parities[mark] = rows[mark][3]
            for i in range(mark, 0, -1):
                parities[i-1] = parities[i] ^ (rows[i][2] % 3 == 2)
            for i in range(mark+1, len(rows)):
                parities[i] = parities[i-1] ^ (rows[i][2] % 3 == 2)
            require(parities == [row[3] for row in rows], 'edge parity propagation')
            checked += 1
    return dict(start_count=50, labels_per_string=6, marked_bits_checked=checked)


def collision_examples():
    a, b = pell_power(3, 2, 2, 60)
    require((a % 900, b % 900) == (1, 0), 'wrong Pell congruence period')
    x, y = 71, 47
    first = None
    for j in range(135):
        if j % 60 == 14:
            require((x % 900, y % 900) == (175, 751), 'wrong collision residue')
            n, m = (x//25-1)//6, (y-1)//6
            sn, kn = step(n)
            sm, km = step(m)
            require(m > n > 0 and n%6 == 1 and m%6 == 5 and kn == km+1
                    and 625*n*sn == m*sm, 'collision identity')
            if first is None:
                first = dict(index=j, n=n, m=m, successors=[sn, sm], exponents=[kn, km])
        x, y = 3*x + 4*y, 2*x + 3*y
    return dict(residue_at_14=[175, 751], period_unit_mod_900=[1, 0], first=first)


def control_cycles():
    result = []
    for additive, initial, period in ((1, 1, 1), (5, 19, 3), (7, 5, 2),
                                      (13, 131, 15), (61, 235, 41)):
        x, states = initial, set()
        for _ in range(period):
            require(x not in states, 'premature repetition')
            states.add(x)
            y, k = step(x, additive)
            require((6*x+additive)**2 - 12*(2**k)*x*y == additive**2, 'control norm')
            x = y
        require(x == initial, 'control did not close')
        result.append(dict(additive=additive, initial=initial, odd_period=period))
    return result


if __name__ == '__main__':
    out = dict(inverse=check_inverse(), strings=check_strings(),
               collisions=collision_examples(), controls=control_cycles())
    Path(__file__).with_suffix('.json').write_text(json.dumps(out, indent=2) + '\n')
    print('Fourth-power reconstruction checks passed.')
