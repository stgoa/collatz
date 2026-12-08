"""Literal positive odd-orbit and additive-control checks for the return criterion."""
from functools import cache
from math import gcd, isqrt
from pathlib import Path
import json


def require(condition, message):
    if not condition:
        raise ValueError(message)


def step(x, additive=1):
    n = 3*x + additive
    a = (n & -n).bit_length() - 1
    return n >> a, a


@cache
def squarefree(n):
    h, p = 1, 2
    while p*p <= n:
        parity = 0
        while n % p == 0:
            n //= p
            parity ^= 1
        if parity:
            h *= p
        p = 3 if p == 2 else p + 2
    return h*n


def marked(x, additive=1):
    y, a = step(x, additive)
    f, g = squarefree(x), squarefree(y)
    return f*g // gcd(f, g)**2, a % 2


def marked_return(x, t):
    y, A, D, C = x, 1, 1, 0
    for _ in range(t):
        y, a = step(y)
        A, D, C = 3*A, (1 << a)*D, 3*C + D
    require(D*y == A*x + C, 'affine return')
    require(marked(x) == marked(y), 'marked return')
    u, v = 6*x + 1, 6*y + 1
    product = (u*u-1)*(v*v-1)
    root = isqrt(product)
    require(root*root == product, 'quartic square')
    z, B = u*v - root, 6*C + D - A
    norm = 2*A*D*z - A*A - D*D
    require(z > 0 and B > 0 and norm % 2 == 1, 'odd norm certificate')
    P = D.bit_length() - 1
    require(x <= 3*9**P, 'height bound')
    return {'start': x, 'steps': t, 'end': y, 'P': P,
            'mark': list(marked(x)), 'integer_norm': norm}


def cycle_control(d, x):
    orbit, word = [], []
    start = x
    while x not in orbit and len(orbit) <= 64:
        orbit.append(x)
        word.append(marked(x, d)[0])
        x = step(x, d)[0]
    require(x == start, 'control failed to return to its chosen start')
    p = next(i for i in range(1, len(word)+1)
             if all(word[j] == word[(j+i) % len(word)] for j in range(len(word))))
    return {'d': d, 'states': orbit, 'labels': word, 'least_label_period': p}


def complete_prefixes(limit, max_period):
    accepted = [0]*max_period
    starts = range(1, limit + 1, 2)
    for start in starts:
        sites = [start]
        labels = []
        for _ in range(6*max_period):
            x = sites[-1]
            labels.append(marked(x)[0])
            sites.append(step(x)[0])
        for p in range(1, max_period + 1):
            repeats = labels[:6*p] == labels[:p]*6
            require(repeats == (sites[p] == start), ('return', start, p))
            accepted[p-1] += int(repeats)
    return {'odd_starts': len(starts), 'largest_start': starts[-1],
            'periods_from_one': max_period, 'six_copy_acceptances_by_period': accepted}


def main():
    cases = [cycle_control(d, x) for d, x in [(1, 1), (5, 1), (7, 5),
                                              (13, 1), (61, 1)]]
    require(cases[2]['states'] == [5, 11] and cases[2]['least_label_period'] == 1,
            'the positive additive control must separate label and state periods')
    receipt = {'full_prefixes': complete_prefixes(8191, 8),
               'marked_returns': [marked_return(1, 2), marked_return(225, 17)],
               'actual_periodic_controls': cases}
    output = Path(__file__).with_suffix('.json')
    output.write_text(json.dumps(receipt, indent=2) + '\n', encoding='utf-8')
    print('Checked 4,096 odd starts, eight candidate periods per start, '
          'two marked returns and five cycles.')


if __name__ == '__main__':
    main()
