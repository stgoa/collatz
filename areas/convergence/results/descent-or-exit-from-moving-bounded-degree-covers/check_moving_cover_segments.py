"""Exact finite replays of the last-return decomposition on shortcut paths."""

import json
from fractions import Fraction
from math import isqrt
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def step(x, additive):
    return (3 * x + additive) // 2 if x % 2 else x // 2


def trace(start, additive, length):
    values = [start]
    slopes = [Fraction(1)]
    shifts = [Fraction(0)]
    for _ in range(length):
        x = values[-1]
        factor = Fraction(3 if x % 2 else 1, 2)
        increment = Fraction(additive if x % 2 else 0, 2)
        slopes.append(slopes[-1] * factor)
        shifts.append(shifts[-1] * factor + increment)
        values.append(step(x, additive))
        require(values[-1] == slopes[-1] * start + shifts[-1], 'affine trace')
    return values, slopes, shifts


def replay(start, additive, length, assignments):
    # The quadratic patch (a,b) denotes Y^2=a Z+b, finite branch value -b/a.
    values, slopes, shifts = trace(start, additive, length)
    odd = [i for i in range(length) if values[i] % 2]
    require(sorted(assignments) == odd, 'wrong set of assigned odd departures')
    colors = {}
    for i, (a, b) in assignments.items():
        square = a * values[i] + b
        require(square >= 0 and isqrt(square) ** 2 == square, 'missing integral lift')
        beta = Fraction(-b, a)
        colors[i] = ((a, b), (beta - shifts[i]) / slopes[i])

    pieces = []
    pairs = []
    nonfixed_returns = 0
    cursor = 0
    while cursor < length:
        if not values[cursor] % 2:
            end = cursor + 1
            while end < length and not values[end] % 2:
                end += 1
            pieces.append((cursor, end, Fraction(0)))
            cursor = end
            continue
        j = max(i for i in odd if i >= cursor and colors[i] == colors[cursor])
        pairs.append([cursor, j])
        if j > cursor:
            a, b = assignments[cursor]
            beta = Fraction(-b, a)
            require(beta.denominator % 2 == 1, 'long segment with 2-adically nonintegral center')
            require(slopes[j] * (beta - shifts[cursor]) / slopes[cursor] + shifts[j] == beta,
                    'the intervening word fails to fix its center')
            pieces.append((cursor, j, beta))
            nonfixed_returns += values[cursor] != beta
        pieces.append((j, j + 1, Fraction(-additive)))
        cursor = j + 1

    end = 0
    total = Fraction(0)
    for i, j, beta in pieces:
        require(i == end and i < j, 'nonconsecutive piece endpoints')
        increment = beta * (1 / slopes[j] - 1 / slopes[i])
        require(increment == values[j] / slopes[j] - values[i] / slopes[i],
                'fixed-center S-unit identity')
        total += increment
        end = j
    require(end == length and values[-1] / slopes[-1] == start + total, 'full telescope')
    require(len(pairs) <= len(set(colors.values())), 'color survived its last occurrence')
    return {'start': start, 'additive': additive, 'shortcut_clocks': length,
            'assigned_odd_departures': len(odd), 'different_covers': len(set(assignments.values())),
            'different_colors': len(set(colors.values())), 'first_last_pairs': pairs,
            'pieces': len(pieces), 'nonfixed_long_returns': nonfixed_returns}


def rising_shadow(beta, precision, multiplier, painted_pair=None):
    start = beta + 2**precision * multiplier
    length = precision
    values, _, _ = trace(start, 1, length)
    assignments = {}
    odds = 0
    center = beta
    for i in range(length):
        x = values[i]
        require(x % 2 == center % 2, 'signed branch shadow failed')
        require(x - center == 2**(precision - i) * 3**odds * multiplier,
                'incorrect shadow displacement')
        if x % 2:
            a = multiplier * 2**((precision - i) % 2) * 3**(odds % 2)
            assignments[i] = (a, -a * center)
            odds += 1
        center = step(center, 1)
    if painted_pair:
        i, j = painted_pair
        require(i in assignments and j in assignments, 'non-odd extra cover sites')
        gap = values[j] - values[i]
        # Both x and x+gap lift, at gap-1 and gap+1 respectively.
        b = (gap - 1)**2 - 4 * values[i]
        assignments[i] = assignments[j] = (4, b)
        require(Fraction(-b, 4).denominator == 4, 'new branch unexpectedly 2-integral')
    row = replay(start, 1, length, assignments)
    require(row['nonfixed_long_returns'] > 0, 'missing genuine nonfixed stretch')
    if painted_pair:
        require(row['different_colors'] > row['different_covers'], 'failed pullback separation')
    return row


def cycle_control(additive, start):
    x = start
    period = 0
    assignments = {}
    for i in range(128):
        x = step(x, additive)
        if x == start:
            period = i + 1
            break
    require(period != 0, 'control did not return')
    values, _, _ = trace(start, additive, 2 * period)
    for i, x in enumerate(values[:-1]):
        if x % 2:
            assignments[i] = (1, -x)
    row = replay(start, additive, 2 * period, assignments)
    require(row['nonfixed_long_returns'] == 0, 'true fixed control changed its center')
    return {'additive': additive, 'start': start, 'shortcut_period': period,
            'odd_departures_per_period': row['assigned_odd_departures'] // 2,
            'last_return_groups': len(row['first_last_pairs']), 'pieces': row['pieces']}


def main():
    rows = [rising_shadow(-1, 12, 1), rising_shadow(-5, 15, 11, (0, 4)),
            rising_shadow(-5, 18, 13, (0, 4))]
    require(any(i == j for row in rows for i, j in row['first_last_pairs']),
            'missing singleton group')
    result = {'quadratic_cover_model': 'Y^2=a Z+b', 'positive_shadow_examples': rows,
              'two_period_controls': [cycle_control(d, x) for d, x in
                                      ((1, 1), (5, 19), (7, 5), (13, 211), (61, 235))]}
    target = Path(__file__).resolve().with_suffix('.json')
    target.write_text(json.dumps(result, indent=2) + '\n', encoding='utf-8')
    print(f'Checked {len(rows)} genuine positive shadow segments and five complete two-period controls.')


if __name__ == '__main__':
    main()
