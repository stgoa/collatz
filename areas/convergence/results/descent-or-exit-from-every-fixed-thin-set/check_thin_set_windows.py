"""Finite checks of rational branch shadows, the sharpness family and true cycles."""

from fractions import Fraction
import json
from math import isqrt
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def shortcut(x, additive=1):
    return (3 * x + additive) // 2 if x % 2 else x // 2


def odd_step(x):
    numerator = 3 * x + 1
    exponent = (numerator & -numerator).bit_length() - 1
    return numerator // 2**exponent, exponent


def check_shadows():
    cycles = ((0,), (-1,), (1, 2), (-5, -7, -10))
    length = 12
    for cycle in cycles:
        require(all(shortcut(x) == cycle[(i + 1) % len(cycle)]
                    for i, x in enumerate(cycle)), 'incorrect signed branch cycle')
        for index, base in enumerate(cycle):
            n = base + 2**length
            x, beta, odds = n, base, 0
            for clock in range(length + 1):
                require(beta == cycle[(index + clock) % len(cycle)], 'branch phase')
                require(2**clock * (x - beta) == 3**odds * (n - base), 'affine shadow')
                if clock < length:
                    require(x % 2 == beta % 2, 'shadow parity')
                    odds += x % 2
                    x, beta = shortcut(x), shortcut(beta)
    require((3 * Fraction(-1, 3) + 1) / 2 == 0 and shortcut(0) == 0,
            'exceptional branch did not enter zero')
    centers = sorted(x for cycle in cycles for x in cycle if x % 2)
    precision = 7
    modulus = 2**precision
    tested, good = 0, 0
    for n in range(1, 8 * modulus, 2):
        tested += 1
        candidates = [beta for beta in centers if (n - beta) % modulus == 0]
        if not candidates:
            continue
        require(len(candidates) == 1, 'first center is ambiguous')
        beta = candidates[0]
        sn, exponent = odd_step(n)
        sb, branch_exponent = odd_step(beta)
        require(exponent == branch_exponent < precision, 'odd jump cost')
        matching = [z for z in centers if (sn - z) % 2**(precision - exponent) == 0]
        require(matching == [sb], 'successor center is ambiguous')
        good += 1
    return {'cycles': cycles, 'physical_shadow_length': length, 'odd_centers': centers,
            'residue_bits': precision, 'tested_positive_odd_starts': tested,
            'starts_shadowing_a_center': good}


def square_lift(n, scale):
    if (n + 1) % scale:
        return None
    z = (n + 1) // scale
    t = isqrt(z)
    return t if t * t == z else None


def check_rising_family(k):
    start = 2**(2 * k) - 1
    x = start
    lifts = []
    for j in range(2 * k):
        require(x == 2**(2 * k - j) * 3**j - 1, 'rising height formula')
        scale = 1 if j % 2 == 0 else 6
        t = square_lift(x, scale)
        require(t is not None and square_lift(x, 7 - scale) is None, 'quadratic cover')
        require(x % 2 == 1 and shortcut(x) > x >= start, 'rising parity')
        lifts.append(t)
        x = shortcut(x)
    return {'k': k, 'start': start, 'last_covered_odd_clock': 2 * k - 1,
            'alternating_square_and_six_square_lifts': lifts}


def check_control(additive, start):
    # This explicit thin union also includes three isolated rational values.
    finite_values = {1, 5, 11}
    n = start
    seen = set()
    odd_sites = []
    for _ in range(256):
        if n in seen:
            break
        seen.add(n)
        if n % 2:
            odd_sites.append(n)
        n = shortcut(n, additive)
    require(n == start, 'control example did not return')
    hits = [x for x in odd_sites if x in finite_values or square_lift(x, 1) is not None
            or square_lift(x, 6) is not None]
    return {'additive': additive, 'minimum_odd_site': min(odd_sites),
            'shortcut_period': len(seen), 'odd_period': len(odd_sites),
            'odd_sites_in_union': hits, 'contained': len(hits) == len(odd_sites)}


def main():
    examples = ((1, 1), (5, 1), (5, 19), (7, 5), (13, 1), (13, 211), (61, 1), (61, 235))
    controls = [check_control(d, x) for d, x in examples]
    require(any(row['contained'] and row['odd_period'] > 1 for row in controls),
            'missing nontrivial contained control')
    require(any(not row['contained'] for row in controls), 'missing outside control')
    result = {'rational_branch_shadows': check_shadows(),
              'sharpness_union': 't^2-1 or 6t^2-1, t rational',
              'rising_family': [check_rising_family(k) for k in (2, 3, 6)],
              'control_union': 'sharpness union together with {1,5,11}',
              'cycles': controls}
    output = Path(__file__).resolve().with_suffix('.json')
    output.write_text(json.dumps(result, indent=2) + '\n', encoding='utf-8')
    print(f'Checked branch phases, three rising segments and {len(controls)} cycles.')


if __name__ == '__main__':
    main()
