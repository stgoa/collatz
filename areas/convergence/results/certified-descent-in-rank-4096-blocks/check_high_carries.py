"""Verify complete rank-4096 blocks for the positive shortcut Collatz map."""

from array import array
from collections import Counter
from fractions import Fraction
from math import comb
from pathlib import Path
import json


K = 4096
TOP_BITS = 8
T = K - TOP_BITS
N = 1 << 22
CORE = 1 << 16
JUMP = 12
WIDTH = 1 << JUMP
RECEIPT = Path(__file__).with_suffix('.json')


def require(ok, message):
    if not ok:
        raise ValueError(message)


def step(x):
    return (3*x + 1)//2 if x % 2 else x//2


def make_words():
    words = []
    for residue in range(WIDTH):
        value, odd = residue, 0
        for _ in range(JUMP):
            odd += value % 2
            value = step(value)
        words.append((3**odd, value, odd))
    return words


def low_profiles(words):
    """Return first-1 depths and 2*(odd count) minus depth, including N+1."""
    depth = array('H', [0]) * (N+2)
    balance = array('h', [0]) * (N+2)
    for x in range(2, N+2):
        if x % 2 == 0:
            depth[x] = depth[x//2] + 1
            balance[x] = balance[x//2] - 1
            continue
        if x % 4 == 1:
            lower = (3*x+1)//4
            depth[x] = depth[lower] + 2
            balance[x] = balance[lower]
            continue
        y, clock, net = x, 0, 0
        while y >= x:
            if y >= WIDTH:
                # Before JUMP steps the height stays above 1 from y>=2^JUMP.
                slope, offset, odd = words[y % WIDTH]
                y = slope*(y//WIDTH) + offset
                clock += JUMP
                net += 2*odd-JUMP
            else:
                net += 2*(y % 2)-1
                y = step(y)
                clock += 1
            require(clock <= T, f'first descent of {x} exceeds the release clock')
        depth[x] = clock + depth[y]
        balance[x] = net + balance[y]
    require(max(depth) <= T, 'a low start does not reach 1 by release')
    return depth, balance


def native_guard():
    """Minimum multiplicative separation. The two bracketing 3-powers suffice."""
    separation = Fraction(2)
    lower_power = 1
    for h in range(K+1):
        two = 1 << h
        while 3*lower_power <= two:
            lower_power *= 3
        if two != lower_power:
            separation = min(separation, Fraction(two, lower_power))
        separation = min(separation, Fraction(3*lower_power, two))
    for g in range(1, K+1):
        triple_height = 3*(1 << g)
        if triple_height > K:
            distortion = Fraction((1 << K)+1, 1 << K) * Fraction(triple_height, triple_height-K)
            if distortion < separation:
                return g
    raise ValueError('no grade guard')


def high_record(q, net, depth, words):
    phase = (T+net) % 2
    grade = (T+net+phase)//2
    x = q*3**grade + 1+phase
    for _ in range(TOP_BITS):
        grade += x % 2
        x = step(x)
    label = (grade, x)
    clock = K
    while x > CORE:
        slope, offset, _ = words[x % WIDTH]
        x = slope*(x//WIDTH)+offset
        clock += JUMP
        require(clock <= 12*K, 'the low entry deadline failed')
    final = clock + depth[x]
    require(final <= 12*K, 'the first-1 deadline failed')
    return label, clock, final


def control_counts():
    result = {}
    for d in (5, 7, 13, 61):
        count = 0
        for q in range(1 << TOP_BITS, 2 << TOP_BITS):
            base = q << T
            count += (base+N)//d - base//d
            count += (base+N+1)//d - (base+1)//d
        result[str(d)] = count
    return result


def coverage_bounds(guard):
    cap = sum(min(comb(T, a), 1+(1 << (T+1))//3**a) for a in range(T+1))
    require(cap << 1227 < 1 << T, 'cycle-carry coverage exceeds 2^-1227')
    directions = comb(K-1, (K-1)//2)
    rare_grades = sum(comb(K, a) for a in range(guard))
    survivor_lower = Fraction(directions-rare_grades, 1 << (K-1))
    require(survivor_lower > Fraction(1246618, 10**8), 'survivor denominator lower bound')
    require(Fraction(cap, 1 << T)*(1 << 1221) < survivor_lower, 'conditional coverage')
    return {'raw_mass_below_power_of_two': -1227,
            'survivor_mass_below_power_of_two': -1221,
            'whole_shell_survival_above': '0.01246618'}


def literal_checks(depth, balance, words):
    observations = []
    for q, r in ((256, 1), (256, 10), (511, N)):
        starts = ((q << T)+r, (q << T)+r+1)
        traces = []
        grades = []
        first_root = []
        for native, small in zip(starts, (r, r+1)):
            y, grade = native, 0
            seen = {y}
            for _ in range(K):
                grade += y % 2
                y = step(y)
                seen.add(y)
            label, _, root_cap = high_record(q, balance[small], depth, words)
            require((grade, y) == label, 'literal native label differs from the affine release')
            clock = K
            while y != 1 and clock <= root_cap:
                y = step(y)
                clock += 1
            require(y == 1 and clock <= root_cap, 'literal first-1 test failed')
            traces.append(seen)
            grades.append(label)
            first_root.append(clock)
        disjoint = traces[0].isdisjoint(traces[1])
        require(disjoint == (grades[0] != grades[1]), 'literal two-clock test failed')
        observations.append({'q': q, 'r': r, 'genuinely_disjoint_through_rank': disjoint,
                             'first_1': first_root})
    return observations


def main():
    words = make_words()
    depth, balance = low_profiles(words)
    counts = Counter(zip(balance[1:N+1], balance[2:N+2]))
    labels = sorted(set(balance[1:]))
    guard = native_guard()
    require(sum(counts.values()) == N, 'incomplete adjacent histogram')
    early = 0
    min_grade, max_entry, max_root = K, 0, 0
    for q in range(1 << TOP_BITS, 2 << TOP_BITS):
        records = {v: high_record(q, v, depth, words) for v in labels}
        for label, clock, final in records.values():
            min_grade = min(min_grade, label[0])
            max_entry, max_root = max(max_entry, clock), max(max_root, final)
        early += sum(n for (v, w), n in counts.items() if records[v][0] != records[w][0])
    total = (1 << TOP_BITS)*N
    require(min_grade >= guard, 'some early unequal labels cannot be classified')
    require((total, early, max_entry, max_root) == (1073741824, 542488695, 21028, 21130),
            'complete-shell-section claim changed')
    result = {'rank': K, 'q_inclusive': [1 << TOP_BITS, (2 << TOP_BITS)-1],
              'r_inclusive': [1, N], 'release_clock': T, 'deadline': 12*K,
              'total_adjacent_starts': total, 'genuinely_disjoint_through_rank': early,
              'genuinely_disjoint_through_deadline': 0, 'native_minimum_grade': min_grade,
              'grade_guard': guard, 'distinct_low_profiles': len(labels),
              'ordered_low_profile_pairs': len(counts), 'high_records': (1 << TOP_BITS)*len(labels),
              'largest_low_first_1_time': max(depth), 'core': CORE,
              'latest_certified_core_entry': max_entry, 'latest_certified_first_1': max_root,
              'permanently_disjoint_by_divisibility_on_control': control_counts(),
              'literal_replays': literal_checks(depth, balance, words),
              'whole_shell_cycle_carry_ceiling': coverage_bounds(guard)}
    RECEIPT.write_text(json.dumps(result, indent=2, sort_keys=True)+'\n', encoding='utf-8')
    print(f'{early:,} early survivors out of {total:,}; all reach 1 by {max_root:,}')


if __name__ == '__main__':
    main()
