"""Replay quartic edge labels, the local arithmetic, and the counting bound."""

from collections import defaultdict
from functools import cache
from itertools import combinations, product
import json
from pathlib import Path


RECEIPT = Path(__file__).with_suffix('.json')


def check(condition, message):
    if not condition:
        raise ValueError(message)


@cache
def prime_exponents(number):
    remaining = number
    result = []
    factor = 2
    while factor * factor <= remaining:
        exponent = 0
        while remaining % factor == 0:
            remaining //= factor
            exponent += 1
        if exponent:
            result.append((factor, exponent))
        factor = 3 if factor == 2 else factor + 2
    if remaining > 1:
        result.append((remaining, 1))
    return tuple(result)


@cache
def edge(x, parameter):
    total = 3 * x + parameter
    power_of_two = total & -total
    y = total // power_of_two
    factors = dict(prime_exponents(x))
    for prime, exponent in prime_exponents(y):
        factors[prime] = factors.get(prime, 0) + exponent
    label = 1
    for prime, exponent in factors.items():
        label *= prime ** (exponent % 4)
    return y, power_of_two.bit_length() - 1, label


def modular_checks():
    candidates = [(1, 1), (5, 1), (1, 7), (5, 7)]
    survivors = [(a, b) for a, b in candidates if a * pow(b, -1, 3) % 3 == 2
                 and a * pow(b, -1, 4) % 4 == 3]
    check(survivors == [(5, 7)], 'wrong supported phase')
    residue = 5 * pow(7, -1, 8) % 8
    check(residue == 3 and ((3 * residue + 1) // 2) % 4 == 1,
          'wrong orientation of the next cheap matched edge')
    terminal = {(49 * a**4 - 50 * b**4) % 16 for a in range(1, 16, 2)
                for b in range(1, 16, 2)}
    check(terminal == {15}, 'modulo-16 contradiction failed')
    return {'admissible_class_at_first_clock': survivors[0],
            'first_arm_modulo_8': residue, 'terminal_bracket_modulo_16': min(terminal)}


def counting_checks():
    # Symbol 0 is a mismatch. Symbols 1 and 2 are matches of cost 3 and >=5.
    tested = 0
    for size in range(1, 10):
        for word in product((0, 1, 2), repeat=size):
            if any(a == b == 1 for a, b in zip(word, word[1:])):
                continue
            cost = sum((2, 3, 5)[value] for value in word)
            check(cost >= 4 * size - 3 * word.count(0) - 1,
                  f'counting inequality failed at {word}')
            tested += 1
    return tested


def scan(parameter, limit):
    groups = defaultdict(list)
    for x in range(1, limit + 1, 2):
        _, _, label = edge(x, parameter)
        groups[label].append(x)
    equal_one = equal_two = forbidden = 0
    for group in groups.values():
        for x, y in combinations(group, 2):
            equal_one += 1
            u, a, _ = edge(x, parameter)
            v, b, _ = edge(y, parameter)
            _, c, label_u = edge(u, parameter)
            _, d, label_v = edge(v, parameter)
            if label_u == label_v:
                equal_two += 1
                if u != v and a + b == c + d == 3:
                    forbidden += 1
    if parameter == 1:
        check(forbidden == 0, 'cheap matched double in the positive map')
        check(groups[1] == [1], 'unexpected source for the trivial label')
    return {'d': parameter, 'distinct_pairs_equal_one_label': equal_one,
            'distinct_pairs_equal_first_two_labels': equal_two,
            'distinct_sources_with_unequal_middle_and_two_cheap_matches': forbidden}


def trace(x, parameter, count):
    rows = []
    for _ in range(count):
        y, exponent, label = edge(x, parameter)
        rows.append({'source': x, 'exponent': exponent, 'label': label, 'next': y})
        x = y
    return rows


def main():
    limit = 8191
    control = [trace(x, 7, 2) for x in (5, 11)]
    check([group[-1]['next'] for group in control] == [5, 11], 'control did not close')
    check(all(row['label'] == 55 for group in control for row in group),
          'control labels differ')
    collision = [trace(x, 1, 2) for x in (23922120145, 422887334375)]
    check(collision[0][0]['label'] == collision[1][0]['label'],
          'known one-edge collision missing')
    check(collision[0][1]['label'] != collision[1][1]['label'],
          'second label in known collision was equal')
    result = {'largest_odd_source_in_each_complete_scan': limit,
              'complete_scans': [scan(d, limit) for d in (1, 5, 7, 13, 61)],
              'local_arithmetic': modular_checks(),
              'admissible_count_words_through_length_9': counting_checks(),
              'one_edge_collision_separated_by_second_edge': collision,
              'two_phases_of_3x_plus_7_cycle': control}
    report = json.dumps(result, indent=2, sort_keys=True) + '\n'
    RECEIPT.write_text(report, encoding='utf-8')
    print(report, end='')


if __name__ == '__main__':
    main()
