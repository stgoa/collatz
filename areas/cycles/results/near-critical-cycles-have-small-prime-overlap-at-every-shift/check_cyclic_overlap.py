"""Exact checks for the one-ascent cycles and shared prime powers at each shift."""

import json
from math import gcd, prod
from pathlib import Path


def check(ok, reason):
    if not ok:
        raise ValueError(reason)


def odd_step(x, d):
    n = 3 * x + d
    exponent = (n & -n).bit_length() - 1
    return n >> exponent, exponent


def divisors(n):
    return [r for r in range(1, n + 1) if n % r == 0]


def factor(n):
    out = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
        p = 3 if p == 2 else p + 2
    if n > 1:
        out[n] = 1
    return out


def order_classes(q, values):
    """Use differences 3^m-2^m to list all possible shared prime powers."""
    order = {}
    events = 0
    high_powers = 0
    for m in range(1, q):
        n = 3**m - 2**m
        layers = factor(n)
        check(prod(p**v for p, v in layers.items()) == n, 'difference factorization')
        for p, v in layers.items():
            for e in range(1, v + 1):
                pe = p**e
                order.setdefault((p, e), m)
                true_order = order[p, e]
                check(m % true_order == 0, 'order must divide every later gap')
                if true_order != m:
                    continue
                hits = [i for i, x in enumerate(values) if x % pe == 0]
                if hits:
                    expected = list(range(hits[0] % m, q, m))
                    check(hits == expected, 'a prime-power hit must fill one class')
                events += len(hits) * (len(hits) - 1) // 2
                if e > 1:
                    high_powers += len(hits) * (len(hits) - 1) // 2
    literal_events = 0
    for i in range(q):
        for j in range(i + 1, q):
            common = gcd(values[i], values[j])
            check((3**(j-i) - 2**(j-i)) % common == 0, 'complete gcd gap divisibility')
            literal_events += sum(factor(common).values())
    check(events == literal_events, 'order accounting must recover all gcd valuations')
    return events, high_powers


def verify_model(q):
    three = 3**q
    a = three.bit_length() - q
    check(2**(q+a-1) < three < 2**(q+a), 'ceiling of irrational exponent')
    m, s = three - 2**q, 2**a - 1
    g = gcd(m, s)
    d = (2**(q+a) - three) // g
    values = [(m + s * 2**(q-i) * (3**i - 2**i)) // g for i in range(q)]
    check(gcd(m, 2**(q+a) - three) == g, 'reduced denominator')
    check(all(odd_step(x, d) == (values[(i+1) % q], a+1 if i == q-1 else 1)
              for i, x in enumerate(values)), 'native shortcut valuation and closure')
    check(all(x < y for x, y in zip(values, values[1:])), 'strict phase ordering')
    check(all(gcd(x, 6*d) == 1 for x in values), 'cycle sites are primitive units')
    check(values[0] * g == m and 4*values[0] > 2**q, 'perigee formula and floor')

    # Check products as integers, including the wrap at each h.
    for h in range(1, q):
        linear = prod(gcd(values[i], values[i+h]) for i in range(q-h))
        wrap = prod(gcd(values[i], values[i+q-h]) for i in range(h))
        circular = prod(gcd(x, values[(i+h) % q]) for i, x in enumerate(values))
        check(linear*wrap == circular, 'wrapping at the end of the ascent')
        # This uses the exact incidence capacity before replacing its logs by m log(3).
        exact_budget = prod((3**m - 2**m)**(1 + q//m) for m in divisors(h))
        check(linear <= exact_budget, 'prime-order budget')
        check(circular <= 3**(2*q*(len(divisors(h))+len(divisors(q-h)))),
              'uniform shift bound')
    if q % 2 == 0:
        t = 3**(q//2) - 2**(q//2)
        check(gcd(values[0], values[q//2]) == t//gcd(t, s), 'opposite-site lower example')
    row = {'q': q, 'A': a, 'g': g, 'shifts': q-1,
           'closing_ratio_ppm_above_one_floor': (2**(q+a) - three)*10**6//three,
           'min_site_bits': values[0].bit_length(), 'offset_bits': d.bit_length()}
    if q <= 25:
        row['pair_prime_power_visits'], row['visits_at_exponents_above_one'] = order_classes(q, values)
    return row


def control(d, start, expected_length):
    values = []
    x = start
    for _ in range(expected_length):
        check(x not in values, 'premature control cycle closure')
        values.append(x)
        x, _ = odd_step(x, d)
    check(x == start and min(values) == start, 'actual control at minimum')
    return {'d': d, 'minimum': start, 'q': expected_length,
            'pairs_with_shared_prime': sum(gcd(x, y) > 1 for i, x in enumerate(values)
                                            for y in values[i+1:])}


def main():
    rows = [verify_model(q) for q in (*range(2, 26), 41, 106, 306)]
    check(sum(row.get('visits_at_exponents_above_one', 0) for row in rows) > 0,
          'the exact order census must exercise powers above the first')
    data = {'map': 'unabsorbed positive odd-only 3x+d', 'models': rows,
            'combined_shift_checks': sum(row['shifts'] for row in rows),
            'control_cycles': [control(*item) for item in ((1, 1, 1), (5, 19, 3),
                                (7, 5, 2), (13, 211, 5), (61, 235, 41))]}
    target = Path(__file__).with_suffix('.json')
    target.write_text(json.dumps(data, indent=2, sort_keys=True) + '\n', encoding='utf-8')
    print('Verified', len(rows), 'constructed cycles and', data['combined_shift_checks'], 'shifts.')


if __name__ == '__main__':
    main()
