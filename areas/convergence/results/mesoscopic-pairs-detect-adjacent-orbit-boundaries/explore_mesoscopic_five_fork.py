"""Sample the exact two-offset test and its same-shell adjacent comparison."""
import argparse
from collections import Counter
import hashlib
import json
from math import isqrt
from pathlib import Path

BITS = 14
MASK = (1 << BITS) - 1
# 85 goes to 128 and then to 1, without meeting 5.
TAGS = {1: 0, 5: 1, 85: 0}
CACHE = dict(TAGS)


def step(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def affine_row(r):
    count = 0
    for _ in range(BITS):
        count += r % 2
        r = step(r)
    return 3**count, r, count


TABLE = [affine_row(r) for r in range(1 << BITS)]


def advance(x, length):
    count = 0
    for _ in range(length // BITS):
        a, b, c = TABLE[x & MASK]
        x = a * (x >> BITS) + b
        count += c
    for _ in range(length % BITS):
        count += x % 2
        x = step(x)
    return x, count


def contains(start, length, target):
    """Membership in the closed prefix; each shortcut changes bit length by at most one."""
    x = start
    while length:
        if length >= BITS and abs(x.bit_length() - target.bit_length()) > BITS:
            a, b, _ = TABLE[x & MASK]
            x = a * (x >> BITS) + b
            length -= BITS
        else:
            if x == target:
                return True
            x = step(x)
            length -= 1
    return x == target


def tag(x, k):
    visited = []
    remaining = 50 * k + 10000
    while x not in CACHE and remaining > 0:
        if remaining >= BITS and x > 85 << BITS:
            a, b, _ = TABLE[x & MASK]
            x = a * (x >> BITS) + b
            remaining -= BITS
        else:
            visited.append(x)
            x = step(x)
            remaining -= 1
    if x not in CACHE:
        return None
    value = CACHE[x]
    for y in visited:
        CACHE[y] = value
    return value


def arm(n, k, u, check):
    m, early = advance(n, u)
    x, late = advance(m, k - u)
    mark = tag(x, k)
    if check:
        y = n
        count = 0
        for i in range(k):
            count += y % 2
            y = step(y)
            if i + 1 == u and (y, count) != (m, early):
                raise ValueError("intermediate prefix mismatch")
        if (y, count) != (x, early + late):
            raise ValueError("last prefix mismatch")
        for _ in range(50 * k + 10001):
            if y in TAGS:
                if mark != TAGS[y]:
                    raise ValueError("literal tag mismatch")
                break
            y = step(y)
        else:
            if mark is not None:
                raise ValueError("literal trace did not reach the known tag")
    return n, x, early, early + late, mark


def update(row, left, right, k, check):
    n, x, early_x, a, h = left
    m, y, early_y, b, j = right
    separate = x != y and not contains(n, k, y) and not contains(m, k, x)
    # Advancing the earlier common point along both trajectories puts a tip in the other prefix.
    if check:
        first = set()
        second = set()
        for _ in range(k + 1):
            first.add(n)
            second.add(m)
            n = step(n)
            m = step(m)
        if first.isdisjoint(second) != separate:
            raise ValueError("literal closed-trace mismatch")
    row['draws'] += 1
    row['distinct_states'] += x != y
    row['distinct_counted_labels'] += (x, a) != (y, b)
    row['full_disjoint'] += separate
    row['unresolved_tag_pairs'] += h is None or j is None
    if h is not None and j is not None and h != j:
        row['opposite_tags'] += 1
        row['second_is_five'] += j
        row['larger_count_at_k_is_five'] += (j - h) * (b - a) > 0
        row['smaller_count_at_k_is_five'] += (j - h) * (b - a) < 0
        row['larger_count_at_u_is_five'] += (j - h) * (early_y - early_x) > 0
        row['smaller_count_at_u_is_five'] += (j - h) * (early_y - early_x) < 0
    return separate


def uniform(k, u, stream, j, bits):
    key = f'five-mesoscopic-v1/{k}/{u}/{stream}/{j}'.encode('ascii')
    return int.from_bytes(hashlib.shake_256(key).digest((bits + 7) // 8), 'big') % (1 << bits)


def census(k, u, count):
    adjacent = Counter()
    jitter = Counter()
    conditioned = Counter()
    early_unexcluded = 0
    for j in range(count):
        n = (1 << k) + uniform(k, u, 'source', j, k)
        d = uniform(k, u, 'displacement', j, u)
        e = uniform(k, u, 'displacement-two', j, u)
        check = j < 2
        first, second, probe_left, probe_right = [arm(v, k, u, check) for v in (n, n+1, n+e, n+d)]
        early_unexcluded += any(v[3] <= 3 for v in (first, second, probe_left, probe_right))
        alive = update(adjacent, first, second, k, check)
        update(jitter, probe_left, probe_right, k, check)
        if alive:
            update(conditioned, probe_left, probe_right, k, False)
    return {'k': k, 'u': u, 'adjacent': dict(adjacent), 'two_offsets': dict(jitter),
            'two_offsets_given_adjacent_A': dict(conditioned),
            'draws_where_pre_k_five_not_excluded_by_odd_count': early_unexcluded}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--shells', nargs='+', type=int, default=[128,256,512,1024,2048,4096])
    parser.add_argument('--samples', type=int, default=8192)
    parser.add_argument('--output', type=Path, default=Path(__file__).with_suffix('.json'))
    args = parser.parse_args()
    rows = []
    for k in args.shells:
        lo = (k - 1).bit_length()
        hi = isqrt(k)
        for u in sorted({lo, isqrt(lo * hi), hi}):
            rows.append(census(k, u, args.samples))
    result = {'map': 'positive shortcut 3x+1', 'draws_per_cell': args.samples,
              'sampling': 'Independent deterministic SHAKE256 streams for the k-bit shell coordinate and two uniform u-bit offsets. Both probes use the same anchor n; the control is n,n+1. No wrapping.',
              'tag': 'Ever visits 5 from time-k state. Known avoidance follows from reaching 1 or 85. A tag remaining uncertified after 50k+10000 further steps is unresolved, with previously certified small states cached.',
              'signed_order': 'Positive count orientation means that the endpoint with more accumulated odd inputs is tagged 5. Count ties enter neither signed category.',
              'early_check': 'A visit to 5 by i<=k from v>=2^k requires 2^(k-i)*3^o_i<=5 and therefore o_k<=3.',
              'rows': rows}
    args.output.write_text(json.dumps(result, indent=1) + '\n')


if __name__ == '__main__':
    main()
