"""Finite checks of parity clocks, physical first passages and inclusive stopping."""

import json
from collections import Counter
from decimal import Decimal, localcontext
from fractions import Fraction
from pathlib import Path


def check(ok, message):
    if not ok:
        raise ValueError(message)


def ordinary(x, offset=1):
    return 3 * x + offset if x % 2 else x // 2


def parity_period(depth):
    codes = set()
    odd_codes = set()
    prefixes = 0
    for n in range(1, 2**depth + 1):
        # Independent literal ordinary orbit long enough for every prefix.
        raw = [n]
        for _ in range(2 * depth):
            raw.append(ordinary(raw[-1]))
        x, odds, code, intercept = n, 0, 0, 0
        for i in range(depth):
            bit = x % 2
            if bit:
                intercept = 3 * intercept + 2**i
            code += bit * 2**i
            odds += bit
            x = (3 * x + 1) // 2 if bit else x // 2
            check(2 ** (i + 1) * x == 3**odds * n + intercept, 'affine prefix')
            check(raw[i + 1 + odds] == x, 'ordinary prefix clock')
            prefixes += 1
        codes.add(code)
        if n % 2:
            odd_codes.add(code)
    check(codes == set(range(2**depth)), 'parity bijection')
    check(odd_codes == set(range(1, 2**depth, 2)), 'conditional odd parity bijection')
    return {'depth': depth, 'residues': len(codes), 'odd_source_codes': len(odd_codes),
            'nonempty_prefixes_checked': prefixes}


def power_floor(n, d, p, q):
    """Integer floor of (n/d)^(p/q), for n/d >= 1 and p,q positive."""
    lhs, scale = n**p, d**p
    lo, hi = 0, 1
    while hi**q * scale <= lhs:
        hi *= 2
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if mid**q * scale <= lhs:
            lo = mid
        else:
            hi = mid
    check(lo**q * scale <= lhs < (lo + 1)**q * scale, 'real cutoff floor')
    return lo


def first_index(values, cap):
    return next((i for i, x in enumerate(values) if x <= cap), None)


def pass_data(n, caps):
    raw = [n]
    while raw[-1] > caps[-1] or raw[-1] % 2 == 0:
        check(len(raw) < 2000, 'finite fixture exceeded ordinary search budget')
        raw.append(ordinary(raw[-1]))
    entries = [first_index(raw, cap) for cap in caps]
    odd_trace = [(0, n)]
    while odd_trace[-1][1] > caps[-1]:
        time, x = odd_trace[-1]
        v = 3 * x + 1
        exponent = (v & -v).bit_length() - 1
        odd_trace.append((time + 1 + exponent, v >> exponent))
    for cap, clock in zip(caps, entries):
        odd_clock, label = next(record for record in odd_trace if record[1] <= cap)
        halves = (cap // label).bit_length() - 1
        lift = label << halves
        check(raw[clock] == lift and 2 * lift > cap, 'physical landing from odd label')
        check(clock + halves == odd_clock, 'remaining halves after physical entry')
    a, b, c = entries
    check(0 <= a <= b <= c, 'nesting of true first entries')
    check(c - a == (b - a) + (c - b), 'two-grid transit clock')
    check(max(raw[a:c + 1]) == max(max(raw[a:b + 1]), max(raw[b:c + 1])), 'grid peak')
    return raw, entries


def moderate_grid(numer, denom):
    caps = [numer // denom, power_floor(numer, denom, 99, 100),
            power_floor(numer, denom, 9801, 10000)]
    # A finite subinterval of [H^1.001,H^(1.001^2)] strictly above H.
    start = power_floor(numer, denom, 1001, 1000) + 1
    stop = power_floor(numer, denom, 1002, 1000) + 1
    clocks = [[], [], []]
    nonodd_lifts = 0
    initial_and_later_same = 0
    for n in range(start | 1, stop, 2):
        raw, (a, b, c) = pass_data(n, caps)
        for sample, duration in zip(clocks, (b - a, c - b, c - a)):
            sample.append(duration)
        nonodd_lifts += sum(raw[i] % 2 == 0 for i in (a, b, c))
        initial_and_later_same += a == c
    check(0 < initial_and_later_same < len(clocks[0]) and nonodd_lifts, 'grid coverage')
    with localcontext() as ctx:
        ctx.prec = 34
        log_height = (Decimal(numer) / denom).ln()
        mu = 3 / (Decimal(4) / 3).ln()
        centers = [format(mu * log_height * loss / 10000, '.6f') for loss in (100, 99, 199)]
    return {'H': f'{numer}/{denom}', 'integer_cutoffs': caps,
            'odd_sources_in_half_open_interval': [start, stop], 'sources': len(clocks[0]),
            'nonodd_physical_landings': nonodd_lifts, 'same_first_and_last_clock': initial_and_later_same,
            'legs': [{'ordinary_clock_sum': sum(sample), 'clock_center': center,
                      'sample_median_lower': sorted(sample)[(len(sample) - 1) // 2]}
                     for sample, center in zip(clocks, centers)]}


def stopped(n, d, cap):
    seen = set()
    raw = []
    x = n
    for clock in range(cap + 1):
        raw.append(x)
        if x == 1:
            return raw, 'one'
        if x in seen:
            return raw, 'repeat'
        if clock == cap:
            return raw, 'deadline'
        seen.add(x)
        x = ordinary(x, d)
    raise ValueError('missing stop')


def bounded_continuation(n, d, H, h, absolute, relative):
    seen = set()
    x = n
    entered = None
    peak = None
    for clock in range(absolute + 1):
        if entered is None and x <= H:
            entered = clock
        if entered is not None:
            peak = x if peak is None else max(peak, x)
            if x <= h:
                return ('complete', clock - entered, peak)
        if x == 1 or x in seen or (entered is not None and clock == entered + relative):
            break
        seen.add(x)
        x = ordinary(x, d)
    return ('unentered', None, None) if entered is None else ('censored', None, peak)


def stopped_cases(d):
    outcomes, terminal_reasons = Counter(), Counter()
    for n in range(33, 129):
        deadline = 8 * (n - 1).bit_length()
        for cap in (0, 3, 12, deadline):
            trace, reason = stopped(n, d, cap)
            terminal_reasons[reason] += 1
            a = first_index(trace, 32)
            for width in (0, 1, 6, deadline):
                if a is None:
                    expected = ('unentered', None, None)
                else:
                    suffix = trace[a:a + width + 1]
                    b = first_index(suffix, 3)
                    expected = (('censored', None, max(suffix)) if b is None else
                                ('complete', b, max(suffix[:b + 1])))
                got = bounded_continuation(n, d, 32, 3, cap, width)
                check(got == expected, 'stopped transit, including terminal site')
                outcomes[got[0]] += 1
    check(set(outcomes) == {'unentered', 'censored', 'complete'}, 'boundary cases')
    return {'offset': d, 'checks': dict(sorted(outcomes.items())),
            'absolute_trace_stops': dict(sorted(terminal_reasons.items()))}


def weighted_bracket():
    # Deliberately short observation on a finite odd interval, with empirical transit bounds.
    W, R, gate, K, prefix = 256, 288, 512, 3, 3
    weights = {n: Fraction(1, n) for n in range(289, 512, 2)}
    denominator = sum(weights.values())
    retained, failed = {}, set()
    direct = {}
    for n in weights:
        raw, _ = stopped(n, 1, 8 * (n - 1).bit_length())
        a = first_index(raw, R)
        direct[n] = set() if a is None else {x for x in raw[a:a + K + 1] if x >= gate}
        site = n
        for _ in range(prefix):
            site = (3 * site + 1) // 2 if site % 2 else site // 2
            if site <= W:
                break
        if site > W:
            failed.add(n)
            continue
        b = first_index(raw, W)
        check(b is not None and raw[b] == site and 0 <= b - a <= 1, 'physical census transit')
        check(max(raw[a:b + 1]) < gate, 'finite prelanding high site')
        suffix, _ = stopped(site, 1, K)
        retained[n] = [{x for x in suffix[:h + 1] if x >= gate} for h in (2, 3)]

    def mass(starts):
        return sum((weights[n] for n in starts), Fraction()) / denominator

    targets = set().union(*direct.values(), *(hits[1] for hits in retained.values()))
    def test(B):
        lower = mass(n for n in retained if retained[n][0] & B)
        kept = mass(n for n in retained if direct[n] & B)
        upper = mass(n for n in retained if retained[n][1] & B)
        full = mass(n for n in weights if direct[n] & B)
        check(lower <= kept <= upper and kept <= full <= upper + miss, 'weighted bracket')
        return lower, kept, upper, full

    miss = mass(failed)
    check(0 < miss < 1 and mass(retained) + miss == 1, 'original normalization')
    for y in targets:
        test({y})
    lower, kept, upper, full = test(targets)
    check(0 < lower < kept < upper and kept < full, 'strict weighted comparisons')
    return {'odd_source_interval': [289, 512], 'weights': '1/n over all odd sources, upper end excluded',
            'R': R, 'W': W, 'high_gate': gate, 'K': K, 'shortcut_prefix_budget': prefix,
            'empirical_transit_range_on_retained': [0, 1], 'suffix_budgets': [2, 3],
            'source_count': len(weights), 'prefix_failures': len(failed), 'singletons_checked': len(targets),
            'exact_mass': {name: str(value) for name, value in zip(
                ('lower_suffix', 'retained_direct', 'upper_suffix', 'all_direct', 'prefix_failure'),
                (lower, kept, upper, full, miss))},
            'scope': 'Finite interval and observed transit bounds. All prefix misses have an empty '
                     'suffix record and remain in the denominator. No analytic error constant is tested.'}


def main():
    raw, times = pass_data(11, [10, 9, 5])
    check([raw[i] for i in times] == [10, 5, 5], 'inclusive integer cutoff')
    raw, times = pass_data(21, [16, 9, 5])
    check([raw[i] for i in times] == [16, 8, 4], 'three lifts of one odd label')
    check(bounded_continuation(21, 1, 16, 4, 4, 2) == ('censored', None, 16), 'before deadline')
    check(bounded_continuation(21, 1, 16, 4, 5, 2) == ('complete', 2, 16), 'both deadlines equal')
    result = {'parity_periods': [parity_period(j) for j in (4, 7, 10)],
              'grid': [moderate_grid(h, 2) for h in (65537, 262145)],
              'grid_scope': 'Exact unweighted odd subintervals; legs H to H^.99, H^.99 to H^.9801, '
                            'and total. Centers are 3 ln(upper/lower)/ln(4/3) at real cutoffs, '
                            'decimal illustrations. No empirical rate or sampling limit is tested.',
              'weighted_census_bracket': weighted_bracket(),
              'stopping': [stopped_cases(d) for d in (1, 5, 7, 13, 61)],
              'stopping_scope': 'Finite checks for starts 33..128, H=32, h=3. Actual stopped '
                                'prefix compared with streaming inclusive clocks; controls test bookkeeping.'}
    Path(__file__).with_suffix('.json').write_text(json.dumps(result, indent=2) + '\n')
    print('Verified parity prefixes, two nested transit grids and five stopped map fixtures.')


if __name__ == '__main__':
    main()
