"""Exact finite tests of squarefree edge records for the positive odd Collatz map."""

from collections import defaultdict
from functools import cache
from itertools import combinations
from math import gcd, isqrt
from pathlib import Path
import json


def require(test, message):
    if not test:
        raise ValueError(message)


def step(x, additive=1):
    numerator = 3*x + additive
    exponent = (numerator & -numerator).bit_length() - 1
    return numerator >> exponent, exponent


@cache
def squarefree(n):
    result = 1
    divisor = 2
    while divisor * divisor <= n:
        odd = False
        while n % divisor == 0:
            n //= divisor
            odd = not odd
        if odd:
            result *= divisor
        divisor = 3 if divisor == 2 else divisor + 2
    return result * n


def record(x, additive=1):
    y, exponent = step(x, additive)
    a, b = squarefree(abs(x)), squarefree(abs(y))
    h = a*b // gcd(a, b)**2
    return y, exponent, h


def test_readout(last):
    marked, labels = {}, defaultdict(list)
    for x in range(1, last+1, 2):
        y, a, h = record(x)
        s = a % 2
        d = 12 * 2**s * h
        z = isqrt(x*y // h)
        require(h*z*z == x*y, 'invalid squarefree label')
        u_bound = 2**(a//2) * z
        require((6*x+1)**2 - d*u_bound**2 == 1, 'incorrect Pell coordinates')
        if (h, s) not in marked:
            for u in range(1, u_bound+1):
                test = 1 + d*u*u
                if isqrt(test)**2 == test:
                    t = isqrt(test)
                    marked[h, s] = s + 2*((u & -u).bit_length()-1)
                    require(t % 12 == 7, 'incorrect residue of fundamental coordinate')
                    break
        require(marked[h, s] == a, 'Pell readout misses true division exponent')
        labels[h].append(x)
    return marked, labels


def first_difference(n, m):
    x, y = n, m
    horizon = (n*m).bit_length()+4
    for clock in range(1, horizon+1):
        x, _, h = record(x)
        y, _, other = record(y)
        if h != other:
            return clock
    raise ValueError(f'distinct starts {n}, {m} agree to horizon {horizon}')


def test_prefixes(last):
    marked, labels = test_readout(last)
    count = (last+1)//2
    collisions, maximum, examples = 0, 1, {}
    for group in labels.values():
        for x, y in combinations(group, 2):
            collisions += 1
            first = first_difference(x, y)
            maximum = max(maximum, first)
            key = 'same' if step(x)[1] % 2 == step(y)[1] % 2 else 'opposite'
            if key not in examples:
                examples[key] = {'starts': [x, y], 'first_differing_edge': first,
                                 'shared_first_label': record(x)[2],
                                 'first_exponents': [step(x)[1], step(y)[1]]}
    require({'same', 'opposite'} == set(examples), 'expected both kinds of parity collision')
    return {'odd_starts_through': last, 'starts': count, 'marked_labels': len(marked),
            'all_unordered_pairs': count*(count-1)//2, 'pairs_matching_first': collisions,
            'largest_first_differing_edge': maximum, 'one_edge_collision_examples': examples}


def test_congruences():
    # Representatives give exact first two exponents and 2-adic residues when used below.
    words = []
    for x in range(1, 1024, 2):
        y, a = step(x)
        _, b = step(y)
        if a+b < 10:
            words.append((x % 8, y % 8, a, b))
    eligible = 0
    for x, xn, a, an in words:
        if a % 4 != 1 or an % 3 != 2:
            continue
        for y, yn, b, bn in words:
            if b % 3 != 2 or bn % 4 != 1 or a%2 == b%2 or an%2 == bn%2:
                continue
            if (x*y)%8 != 35%8 or (xn*yn)%8 != 35%8:
                continue
            eligible += 1
            require((a, b) == (1, 2), 'unexpected exponents under alternating kernel constraints')
    require(eligible > 0, 'empty congruence test')
    return {'binary_modulus': 1024, 'eligible_ordered_pairs': eligible}


def cycle_row(d, start, period):
    states, labels = [], []
    x = start
    for _ in range(period):
        require(x not in states, 'cycle repeated early')
        states.append(x)
        x, _, h = record(x, d)
        labels.append(h)
    require(x == start, 'cycle failed to close')
    rotations = {tuple(labels[i:] + labels[:i]) for i in range(period)}
    return {'additive': d, 'first': start, 'odd_period': period, 'distinct_record_phases': len(rotations),
            'constant_label': labels[0] if len(rotations) == 1 else None}


if __name__ == '__main__':
    controls = [cycle_row(d, first, length) for d, first, length in
                [(1, 1, 1), (5, 19, 3), (7, 5, 2), (13, 131, 15), (61, 235, 41), (1, -5, 2)]]
    require(controls[2]['constant_label'] == 55 and controls[-1]['constant_label'] == 35,
            'lost control collisions')
    receipt = {'native': test_prefixes(32767), 'congruences': test_congruences(), 'cycles': controls}
    Path(__file__).with_suffix('.json').write_text(json.dumps(receipt, indent=2) + '\n')
    print('Squarefree readout, first-difference bounds, congruences and control cycles verified.')
