"""Exact fixed-weight numerator counts and physical shortcut cycle controls."""

import argparse
import itertools
import json
import math
from functools import lru_cache
from pathlib import Path


def require(test, message):
    if not test:
        raise ValueError(message)


def numerator(bits):
    s = 0
    for i, bit in enumerate(bits):
        if bit:
            s = 3 * s + (1 << i)
    return s


def critical_grade(p):
    q = 0
    while 3 ** (q + 1) < 1 << p:
        q += 1
    return q


@lru_cache(maxsize=None)
def histogram(p, q, modulus):
    """Append the next bit in chronological order, retaining feasible weights."""
    rows = {0: [1] + [0] * (modulus - 1)}
    for i in range(p):
        shift = pow(2, i, modulus)
        odd_images = [(3 * x + shift) % modulus for x in range(modulus)]
        next_rows = {}
        for j in range(max(0, q - (p - i - 1)), min(q, i + 1) + 1):
            even = rows.get(j)
            counts = list(even) if even is not None else [0] * modulus
            odd = rows.get(j - 1)
            if odd is not None:
                for index, image in enumerate(odd_images):
                    counts[image] += odd[index]
            next_rows[j] = counts
        rows = next_rows
    require(sum(rows[q]) == math.comb(p, q), 'full histogram mass')
    return tuple(rows[q])


@lru_cache(maxsize=None)
def primitive_histogram(p, q, modulus):
    """Subtract all shorter least periods, each with its exact repeat multiplier."""
    result = list(histogram(p, q, modulus))
    for copies in range(2, math.gcd(p, q) + 1):
        if p % copies or q % copies:
            continue
        m, n = p // copies, q // copies
        factor = ((1 << p) - 3**q) // ((1 << m) - 3**n)
        for x, count in enumerate(primitive_histogram(m, n, modulus)):
            result[x * factor % modulus] -= count
    require(min(result) >= 0 and sum(result) % p == 0, 'primitive rooted count')
    return tuple(result)


def literal(p, q, d):
    total = [0] * d
    primitive = [0] * d
    for positions in itertools.combinations(range(p), q):
        bits = [int(i in positions) for i in range(p)]
        residue = sum(2**i * 3 ** (q - j - 1) for j, i in enumerate(positions)) % d
        total[residue] += 1
        if all(bits[shift:] + bits[:shift] != bits for shift in range(1, p)):
            primitive[residue] += 1
    require(tuple(total) == histogram(p, q, d), 'literal all residues')
    require(tuple(primitive) == primitive_histogram(p, q, d), 'literal primitive residues')


def summarize(counts):
    d = len(counts)
    total = sum(counts)
    return {'words': total, 'zero': counts[0], 'min': min(counts), 'max': max(counts),
            'twice_tv_times_modulus_times_words': sum(abs(d * x - total) for x in counts)}


def prime_powers(d):
    p = 2
    while p * p <= d:
        power = 1
        while d % p == 0:
            d //= p
            power *= p
            yield p, power
        p += 1
    if d > 1:
        yield d, d


def control(b, start):
    bits = []
    x = start
    while not bits or x != start:
        require(len(bits) < 1000, 'control did not return')
        odd = x % 2
        bits.append(odd)
        x = (3 * x + b) // 2 if odd else x // 2
    p, q = len(bits), sum(bits)
    d = (1 << p) - 3**q
    s = numerator(bits)
    require(start * d == b * s, 'cycle numerator equality')
    return {'b': b, 'start': start, 'p': p, 'q': q, 'D': d, 'S': s, 'bits': ''.join(map(str, bits))}


def compute():
    rows = []
    for p, d in [(16, 6487), (30, 35), (64, 65), (96, 455), (118, 175)]:
        q = critical_grade(p)
        denominator = (1 << p) - 3**q
        require(denominator % d == 0, 'test must divide physical denominator')
        if p == 16:
            literal(p, q, d)
        all_counts = histogram(p, q, d)
        primitive = primitive_histogram(p, q, d)
        row = {'p': p, 'q': q, 'modulus': d, 'all': summarize(all_counts),
               'primitive': summarize(primitive)}
        if d == denominator:
            # Each expectation is the sum over these atoms times log(prime).
            exact = []
            gcd_laws = []
            for z in (0, 1, -7):
                laws = [{}, {}, {}]
                for residue in range(d):
                    g = math.gcd(d, residue - z)
                    for table, multiplicity in zip(laws, (all_counts[residue], primitive[residue], 1)):
                        table[g] = table.get(g, 0) + multiplicity
                gcd_laws.append({'z': z, 'outcomes': [
                    {'gcd': g, 'all_words': laws[0][g], 'primitive_words': laws[1][g],
                     'uniform_residues': laws[2][g]} for g in sorted(laws[2])]})
                for prime, power in prime_powers(d):
                    counts = [sum(h[(z % power)::power]) for h in (all_counts, primitive)]
                    exact.append({'z': z, 'prime': prime, 'power': power,
                                  'all_divisible': counts[0], 'primitive_divisible': counts[1]})
            row['log_gcd_prime_power_counts'] = exact
            row['complete_gcd_histograms'] = gcd_laws
        rows.append(row)
    # Also cross-check a composite modulus on a second complete small slice.
    literal(12, 7, 35)
    controls = [control(b, start) for b, start in [(1, 1), (5, 1), (7, 5), (13, 1), (61, 1)]]
    return {'definition': 'rooted shortcut words; q is the greatest integer with 3^q < 2^p',
            'rows': rows, 'cycles': controls}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write-receipt', action='store_true')
    options = parser.parse_args()
    receipt = Path(__file__).with_suffix('.json')
    data = compute()
    if options.write_receipt:
        receipt.write_text(json.dumps(data, sort_keys=True, indent=2) + '\n', encoding='utf-8')
    else:
        require(json.loads(receipt.read_text(encoding='utf-8')) == data, 'committed receipt differs')
    print('Verified five fixed-weight slices, both literal cross-checks, and five shortcut cycles.')


if __name__ == '__main__':
    main()
