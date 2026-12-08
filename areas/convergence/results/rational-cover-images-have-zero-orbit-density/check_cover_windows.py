"""Replay finite cubic branch loci and actual odd cycles for five shortcut maps."""

import json
from math import gcd, isqrt
from pathlib import Path


WIDTH = 9
CYCLE_STARTS = {1: (1,), 5: (1, 19), 7: (5,), 13: (1, 211), 61: (1, 235)}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def shortcut(n, additive):
    return (3 * n + additive) // 2 if n % 2 else n // 2


def cubic(t):
    return t**3 - t + 1


def integer_lift(n):
    # A rational root of this monic cubic is integral. For t < -1 its
    # value is negative, and the value at -1 and 0 is already cubic(1).
    lo, hi = 1, 2
    while cubic(hi) < n:
        hi *= 2
    while lo < hi:
        mid = (lo + hi) // 2
        if cubic(mid) < n:
            lo = mid + 1
        else:
            hi = mid
    return lo if cubic(lo) == n else None


def primitive_critical_polynomial(slope, intercept, denominator):
    # Evaluate 27(z-1)^2 - 4 at z = (slope X + intercept)/denominator.
    shift = intercept - denominator
    poly = (27 * slope**2, 54 * slope * shift, 27 * shift**2 - 4 * denominator**2)
    content = gcd(*poly)
    a, b, c = (coefficient // content for coefficient in poly)
    disc = b**2 - 4 * a * c
    require(disc > 0 and isqrt(disc) ** 2 != disc, 'critical pair is reducible')
    return a, b, c


def check_parities(additive):
    words = set()
    for start in range(1, 2**WIDTH + 1):
        n = start
        slope, intercept, denominator = 1, 0, 1
        word = 0
        polynomials = set()
        for clock in range(WIDTH):
            require(slope * start + intercept == denominator * n, 'affine iterate')
            polynomials.add(primitive_critical_polynomial(slope, intercept, denominator))
            if n % 2:
                word += 1 << clock
                slope *= 3
                intercept = 3 * intercept + additive * denominator
            denominator *= 2
            n = shortcut(n, additive)
        require(len(polynomials) == WIDTH, 'a pulled-back branch pair repeats')
        words.add(word)
    require(len(words) == 2**WIDTH, 'missing parity word')
    return len(words)


def check_cycle(start, additive):
    n = start
    states = set()
    hits = []
    odd_period = 0
    while n not in states and len(states) < 256:
        states.add(n)
        if n % 2:
            odd_period += 1
            lift = integer_lift(n)
            if lift is not None:
                hits.append({'odd_site': n, 'cubic_argument': lift})
        n = shortcut(n, additive)
    require(n == start, 'example failed to close at its first site')
    # All positive values of this cubic are odd.
    require(all(x % 2 or integer_lift(x) is None for x in states), 'even image')
    return {'start': start, 'odd_period': odd_period, 'shortcut_period': len(states),
            'odd_hits': hits}


def main():
    require(cubic(1) == 1, 'missing positive fixed point')
    # [Q(zeta_3, cbrt(2), cbrt(3)):Q] <= 2*3*3, and e=3.
    local_bound = 3 * 2 * 3 * 3
    first_sufficient = next(r for r in range(1, 12) if 2**r > local_bound)
    rows = []
    for additive, cycle_starts in CYCLE_STARTS.items():
        rows.append({'additive': additive, 'complete_parity_words': check_parities(additive),
                     'cycles': [check_cycle(n, additive) for n in cycle_starts]})
    receipt = {'cubic': 't^3-t+1', 'clocks_per_word': WIDTH,
               'critical_pair': '27(z-1)^2-4', 'uniform_local_degree_upper_bound': local_bound,
               'hits_sufficing_by_degree_doubling': first_sufficient, 'maps': rows}
    target = Path(__file__).resolve().with_suffix('.json')
    target.write_text(json.dumps(receipt, indent=2) + '\n', encoding='utf-8')
    print(f'Checked {len(rows)} complete {WIDTH}-clock parity censuses; wrote {target.name}.')


if __name__ == '__main__':
    main()
