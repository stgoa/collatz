"""Replay the two positive ordinary Collatz arms and finite preferred-parent tests."""

import json
from decimal import Decimal, ROUND_CEILING, localcontext
from pathlib import Path


def check(condition, message):
    if not condition:
        raise ValueError(message)


def step(n, d=1):
    return n // 2 if n % 2 == 0 else 3 * n + d


def odd_part(n):
    return n // (n & -n)


def stopped_prefix(seed, last_clock, d=1):
    """Include the terminal site, whether the stop is at one, a repeat or the clock."""
    sites, seen = [seed], {seed}
    while sites[-1] != 1 and len(sites) <= last_clock:
        nxt = step(sites[-1], d)
        sites.append(nxt)
        if nxt in seen:
            break
        seen.add(nxt)
    return sites


def floor_root(n, k):
    lo, hi = 0, 1 << ((n.bit_length() + k - 1) // k)
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if mid ** k <= n:
            lo = mid
        else:
            hi = mid
    return lo


def square_log_clock(y):
    with localcontext() as ctx:
        ctx.prec = 50
        value = Decimal(y).ln()
        # ln is correctly rounded. Expand again after multiplying each endpoint.
        lo = (value.next_minus() ** 2).next_minus()
        hi = (value.next_plus() ** 2).next_plus()
        k = int(lo.to_integral_value(rounding=ROUND_CEILING))
        check(k == hi.to_integral_value(rounding=ROUND_CEILING), 'clock not isolated')
        return k


def rising_prefix(end, length):
    """Ordinary-clock expansion of a length-many consecutive odd shortcut word."""
    check((end + 1) % (3 ** length) == 0, 'nonintegral inverse')
    first = (end + 1) // (3 ** length) * 2 ** length - 1
    sites = [first]
    for _ in range(length):
        odd = sites[-1]
        check(odd % 2 == 1, 'even departure')
        sites.extend([3 * odd + 1, (3 * odd + 1) // 2])
    check(sites[-1] == end, 'incorrect end of rise')
    return sites


def first_hit(seed, z, clocks, d):
    """Ungated ordinary orbit, excluding the zero-time start at z."""
    if seed == z:
        return None
    value = seed
    for tick in range(1, clocks + 1):
        previous, value = value, step(value, d)
        if value == z:
            return tick, previous
    return None


def least_witness(z, clocks, d=1):
    # The immediate parent 2z guarantees termination and bounds the search.
    for s in range(1, 2 * z + 1):
        hit = first_hit(s, z, clocks, d)
        if hit is not None:
            return (s, *hit)
    raise ValueError('missing immediate parent')


def inverse_witness(z, clocks, d):
    """Independent first-arrival enumeration backwards, excluding returns to z."""
    layer = {z: None}
    best = None
    for tick in range(1, clocks + 1):
        next_layer = {}
        for value, incoming in layer.items():
            parents = [2 * value]
            if value > d and (value - d) % 6 == 3:
                parents.append((value - d) // 3)
            for parent in parents:
                if parent == z:
                    continue
                last = parent if tick == 1 else incoming
                next_layer[parent] = last
                candidate = (parent, tick, last)
                if best is None or candidate < best:
                    best = candidate
        layer = next_layer
    return best


def check_arm(path, gate, cutoff, clock, literal):
    start = path[0]
    check(start <= cutoff and start % 2 == 1, 'invalid odd start')
    check(path == stopped_prefix(start, len(path) - 1), 'stopped odd arm differs')
    # First R-site of the source obtained by doubling the odd start into [X,2X).
    pad_low = (cutoff // start).bit_length() - 1
    landing = start << pad_low
    check(landing <= cutoff < 2 * landing, 'wrong first physical landing')
    local = [start << i for i in range(pad_low, 0, -1)] + path
    check(len(local) - 1 <= clock, 'square-log deadline')
    check(stopped_prefix(landing, len(local) - 1) == local, 'padded arm stopped early')
    check(len(set(local)) == len(local) and min(local) > 1, 'premature repeat or one')

    # For X=4^gate, these inequalities certify the exact model gate and source band.
    # 2X <= X^(1001/1000) iff 2*gate >= 1000. Neither huge power need be allocated.
    original_pad = 2 * gate - (start.bit_length() - 1)
    check(2 * gate >= 1000 and original_pad > pad_low, 'source window')
    check(start.bit_length() - 1 + original_pad == 2 * gate, 'wrong dyadic octave')
    stop_clock = 8 * ((start - 1).bit_length() + original_pad)
    check(original_pad + len(path) - 1 <= stop_clock, 'global observation deadline')
    check(all(odd_part(v) != start for v in path[1:]), 'original padding intersects suffix')
    if literal:
        original = start << original_pad
        states = stopped_prefix(original, original_pad + len(path) - 1)
        check(states[original_pad:] == path, 'literal original replay')
        position = next(i for i, v in enumerate(states) if v <= cutoff)
        check(states[position:] == local, 'earlier low landing in original replay')
    return local, {'odd_start': start, 'first_physical_landing': landing,
                   'post_landing_clock': len(local) - 1, 'original_halvings': original_pad}


def merger(gate, level, factor, first_length, literal=False):
    # 4u+1=3^level*factor; the common high is z=2u.
    a = 3 ** level * factor
    check(a % 4 == 1, 'high must be even')
    z = (a - 1) // 2
    p = (a - 3) // 6
    check(p % 2 == 1 and 3 * p + 1 == z and z >= gate, 'odd incoming parent')
    # Polynomial cutoff used for these fixtures, R=floor(Y^(7/8)).
    cutoff = floor_root(gate ** 7, 8)
    clock = square_log_clock(gate)
    paths = [rising_prefix(a - 1, first_length) + [z],
             rising_prefix((a - 3) // 3, level - 1) + [p, z]]
    arms = [check_arm(path, gate, cutoff, clock, literal) for path in paths]
    check(set(arms[0][0]) & set(arms[1][0]) == {z}, 'earlier local merger')
    check([path[-2] for path in paths] == [2 * z, p], 'wrong two incoming parents')
    # For a literal full source replay, test intersections with the OTHER dyadic prefix too.
    if literal:
        full = [stopped_prefix(row['odd_start'] << row['original_halvings'],
                               row['original_halvings'] + len(path) - 1)
                for path, (_, row) in zip(paths, arms)]
        check(set(full[0]) & set(full[1]) == {z}, 'earlier original merger')
    witness = least_witness(z, clock + 1)
    check(witness[-1] in (2 * z, p), 'unrecognized preferred parent')
    return {'Y': gate, 'R_floor_Y_pow_7_over_8': cutoff, 'K': clock, 'L': level,
            'odd_factor': factor, 'rise_lengths': [first_length, level - 1],
            'first_common_site': z, 'incoming_parents': [2 * z, p],
            'arms': [row for _, row in arms], 'full_source_replayed': literal,
            'least_seed_clock_parent': list(witness)}


def preference_controls():
    rows = []
    for d, z in ((1, 1), (1, 4), (5, 98), (7, 40), (13, 646), (61, 766)):
        for clocks in (1, 3, 8):
            forward = least_witness(z, clocks, d)
            check(forward == inverse_witness(z, clocks, d), 'forward/backward mismatch')
            rows.append([d, z, clocks, *forward])
    # Here the analytically considered parent is visible; its outgoing step may not be.
    for d, n, clocks, terminal, z in ((1, 2, 9, 1, 4), (1, 7, 2, 11, 34),
                                        (7, 5, 20, 5, 22)):
        prefix = stopped_prefix(n, clocks, d)
        check(prefix[-1] == terminal and step(terminal, d) == z, 'terminal edge control')
    check(stopped_prefix(5, 20, 7) == [5, 22, 11, 40, 20, 10, 5], 'repeat control')
    return rows


def main():
    fixtures = [(1000, 6, 5, 6, True), (3000, 7, 3, 7, True),
                (3100, 8, 1, 7, False), (3200, 8, 1, 8, False),
                (8192, 9, 3, 9, False)]
    receipt = {'scope': 'Finite positive ordinary paths only. All source gates use X=4^Y.',
               'mergers': [merger(*parameters) for parameters in fixtures],
               'preference_fields': ['d', 'z', 'K_plus_1', 'least_seed', 'first_time', 'parent'],
               'preferred_parent_checks': preference_controls(),
               'terminal_checks': ['first one', 'clock cap', 'first repeated site']}
    output = Path(__file__).with_suffix('.json')
    output.write_text(json.dumps(receipt, indent=2) + '\n', encoding='utf-8')


if __name__ == '__main__':
    main()
