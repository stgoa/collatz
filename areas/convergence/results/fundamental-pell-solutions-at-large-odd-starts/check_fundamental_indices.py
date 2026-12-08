"""Finite checks of quartic coordinates in the specified integer Pell orders."""

import json
from collections import Counter
from math import isqrt
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def split_powers(n, degree):
    """Return k,r with n=k*r**degree and k free of nontrivial degree-th powers."""
    core, root = 1, 1
    p = 2
    while p * p <= n:
        exponent = 0
        while n % p == 0:
            n //= p
            exponent += 1
        core *= p ** (exponent % degree)
        root *= p ** (exponent // degree)
        p = 3 if p == 2 else p + 2
    return core * n, root


def fundamental_up_to(d, y_bound):
    """Given an upper bound attained by a Pell solution, find the first one."""
    for y in range(1, y_bound + 1):
        n = 1 + d * y * y
        x = isqrt(n)
        if x * x == n:
            return x, y
    raise ValueError(f'No norm-one solution for D={d} with ordinate at most {y_bound}')


def index_of(d, x, y):
    require(x*x - d*y*y == 1, 'invalid Pell coordinates')
    t, u = fundamental_up_to(d, y)
    a, b = 1, 0
    index = 0
    while a < x:
        a, b = t*a + d*u*b, u*a + t*b
        index += 1
    require((a, b) == (x, y), 'Pell power overshot the requested solution')
    return index


def valuation_two(n):
    return (n & -n).bit_length() - 1


def native_rows(last):
    full, stripped, different = Counter(), Counter(), 0
    for n in range(1, last + 1, 2):
        departure = 3*n + 1
        k = valuation_two(departure)
        g, z = split_powers(n * departure, 4)
        h, w = split_powers(n * (departure >> k), 4)
        d = 12*g
        tagged = 12 * 2**(k % 2) * h
        y_tagged = 2**(k // 2) * w*w
        x = 6*n + 1
        require(x*x - tagged*y_tagged**2 == 1, 'invalid tagged solution')
        t, u = fundamental_up_to(tagged, y_tagged)
        require(valuation_two(u) == k // 2, 'recovered division exponent mismatch')
        e = 4**valuation_two(u) * tagged
        require(fundamental_up_to(e, w*w)[0] == t, 'normalization changed first coordinate')
        full[index_of(d, x, z*z)] += 1
        stripped[index_of(e, x, w*w)] += 1
        different += (e != d)
    expected = {1: (last + 1) // 2}
    require(full == expected and stripped == expected, 'nonfundamental solution in the finite test')
    return {'odd_start_range_inclusive': [1, last], 'full_index_counts': dict(full),
            'normalized_index_counts': dict(stripped), 'differing_coefficients': different}


def scope_examples():
    d, t, u = 3640, 181, 3
    require(fundamental_up_to(d, u) == (t, u), 'incorrect index-three base')
    x, z = 4*t**3 - 3*t, 627
    require(u * (4*t*t-1) == z*z and x*x - d*z**4 == 1 and x % 4 == 1,
            'incorrect cube of fundamental unit')
    for s in range(1, 33):
        a = 2*s*s
        require(index_of(a*a - 1, 2*a*a - 1, 4*s*s) == 2,
                'odd coefficient counterexample lost its square index')
    prefix = [31]
    for _ in range(4):
        value = 3 * prefix[-1] + 1
        require(valuation_two(value) == 1, 'ascent unexpectedly stopped')
        prefix.append(value // 2)
    for n in prefix:
        require(split_powers(n, 2) == (n, 1), 'ascent has a square divisor')
    for n, successor in zip(prefix, prefix[1:]):
        require(index_of(24*n*successor, 6*n + 1, 1) == 1, 'nonfundamental ascent edge')
    return {'nonfundamental_odd_index': {'coefficient': d, 'fundamental': [t, u],
                                         'index': 3, 'quartic_solution': [x, z]},
            'odd_coefficient_index_two_parameter_range': [1, 32],
            'rising_squarefree_odd_sites': prefix}


def control_cycles():
    rows = []
    for d, first, period in [(5, 19, 3), (7, 5, 2), (13, 131, 15), (61, 235, 41)]:
        n, seen = first, set()
        for _ in range(period):
            require(n not in seen, 'control cycle repeated early')
            seen.add(n)
            numerator = 3*n + d
            g, z = split_powers(n * numerator, 4)
            require((6*n + d)**2 - 12*g*z**4 == d*d, 'wrong control right side')
            n = numerator >> valuation_two(numerator)
        require(n == first, 'control cycle did not close')
        rows.append({'additive': d, 'first': first, 'odd_period': period, 'norm': d*d})
    return rows


if __name__ == '__main__':
    receipt = {'native': native_rows(4095), 'examples': scope_examples(), 'controls': control_cycles()}
    Path(__file__).with_suffix('.json').write_text(json.dumps(receipt, indent=2) + '\n')
    print('Native Pell orders, scope examples and control norms verified.')
