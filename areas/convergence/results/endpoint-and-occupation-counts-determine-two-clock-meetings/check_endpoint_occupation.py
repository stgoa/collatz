"""Check one-arm endpoint identities against literal trajectories and clock-only decisions."""
from collections import Counter
import json
from pathlib import Path


def require(ok, message):
    if not ok:
        raise ValueError(message)


def step(x, d=1):
    return (3 * x + d) // 2 if x % 2 else x // 2


def prefix(x, d, length, stop_at_one=False):
    out = [x]
    for _ in range(length):
        if stop_at_one and x == 1:
            break
        x = step(x, d)
        out.append(x)
    return set(out), out[-1]


def count_window(paths):
    size = len(paths)
    q = Counter(endpoint for _, endpoint in paths)
    a = Counter(v for trace, _ in paths for v in trace)
    joint = Counter((endpoint, v) for trace, endpoint in paths for v in trace if v in q)
    raw = sum(left.isdisjoint(right) for left, _ in paths for right, _ in paths)
    linear = 2 * sum(q[v] * a[v] for v in q)
    diagonal = sum(value * value for value in q.values())
    correction = sum(frequency * joint[w, v] for (v, w), frequency in joint.items() if v != w)
    require(raw == size * size - linear + diagonal + correction, 'two-clock identity')
    return raw, linear, diagonal, correction


def check_shell(rank, d):
    first = 1 << rank
    width = 1 << (rank // 2)
    native = [prefix(x, d, 12 * rank) for x in range(first, 2 * first + width - 1)]
    stopped = [prefix(x, d, 12 * rank, True) for x in range(first, 2 * first + width - 1)] if d == 1 else None
    totals = [0, 0, 0, 0]
    for offset in range(first):
        original = count_window(native[offset:offset + width])
        totals = [a + b for a, b in zip(totals, original)]
        if stopped is not None:
            smaller = count_window(stopped[offset:offset + width])
            require(smaller[0] == original[0] and smaller[3] == 0, 'one-basin stopping')
    return {'rank': rank, 'd': d, 'ordered_trials': first * width**2, 'summed_counts': totals}


def path_to_one(x):
    out = [x]
    seen = {x}
    while x != 1:
        x = step(x)
        require(x not in seen and len(out) < 2000, 'example unresolved')
        seen.add(x)
        out.append(x)
    return out


def fixed_anchor():
    rank = 14
    anchor = 23529
    paths = [path_to_one(seed) for seed in (anchor, 23552, 23616)]
    rows = []
    for other in paths[1:]:
        right = {site: j for j, site in enumerate(other)}
        contact = min((max(i, right[site]), site, i, right[site])
                      for i, site in enumerate(paths[0]) if site in right)
        rows.append({'other': other[0], 'root_clock': len(other) - 1, 'first_contact': contact})
    require(anchor >> rank == 1 and all(0 <= row['other'] - anchor < 128 for row in rows), 'window')
    require([len(path) - 1 for path in paths] == [178, 21, 21], 'first-1 clocks')
    require([row['first_contact'] for row in rows] == [(165, 92, 165, 8), (172, 20, 172, 15)], 'deadlines')
    return {'rank': rank, 'anchor_and_slow_start': anchor, 'slow_root_clock': 178,
            'slow_endpoint': paths[0][12 * rank], 'partners': rows}


def same_clock_errors(rank):
    """Best one-slow classification given the actual anchor, slow start and partner clock."""
    size = 1 << rank
    width = 1 << (rank // 2)
    stop = 2 * size + width - 1
    deadline = 12 * rank
    depths = {1: 0}
    for seed in range(size, stop):
        x = seed
        trail = []
        while x not in depths:
            require(len(trail) < 2000, 'unresolved root clock')
            trail.append(x)
            x = step(x)
        depth = depths[x]
        for x in reversed(trail):
            depth += 1
            depths[x] = depth
    slow = [x for x in range(size, stop) if depths[x] > deadline]
    one_slow = misses = unavoidable = 0
    clocks_only = {}
    for x in slow:
        slow_sites, _ = prefix(x, 1, deadline)
        start = max(size, x - width + 1)
        finish = min(stop, x + width)
        verdict = {}
        for y in range(start, finish):
            if depths[y] <= deadline:
                verdict[y] = slow_sites.isdisjoint(path_to_one(y))
        for anchor in range(start, min(x, 2 * size - 1) + 1):
            counts = {}
            for y in range(anchor, anchor + width):
                if y not in verdict:
                    continue
                # Include which side of the selected slow integer its partner occupies.
                cell = (depths[y], y < x)
                failures = int(verdict[y])
                hit_miss = counts.setdefault(cell, [0, 0])
                hit_miss[failures] += 1
            for (partner_depth, is_left), hit_miss in counts.items():
                cohort = clocks_only.setdefault((depths[x], partner_depth, is_left), [0, 0])
                for i in (0, 1):
                    cohort[i] += 2 * hit_miss[i]
                one_slow += 2 * sum(hit_miss)
                misses += 2 * hit_miss[1]
                unavoidable += 2 * min(hit_miss)
    require(0 < unavoidable <= min(misses, one_slow - misses), 'clock-only uncertainty')
    return {'rank': rank, 'width': width, 'one_slow_ordered_trials': one_slow,
            'true_one_slow_misses': misses,
            'minimum_errors_root_clocks_and_side': sum(min(counts) for counts in clocks_only.values()),
            'minimum_errors_also_knowing_anchor_and_slow_start': unavoidable}


def main():
    shells = [check_shell(8, d) for d in (1, 5, 7, 13, 61)]
    # Site 1 on the 3x+5 cycle goes to 4, then 2, then 1 again.
    cycle = count_window([prefix(x, 5, 2) for x in (1, 4, 2)])
    require(cycle == (0, 18, 3, 6), 'cyclic control')
    data = {'count_order': ['actual_misses', 'twice_endpoint_occupation', 'equal_endpoints',
                            'distinct_mutual_endpoint_memberships'],
            'complete_shells': shells, 'three_cycle': cycle,
            'same_anchor': fixed_anchor(), 'clock_only': same_clock_errors(14)}
    target = Path(__file__).with_suffix('.json')
    target.write_text(json.dumps(data, indent=2) + '\n')
    print('Verified the full five-map shells, tree specialization and fixed-clock diagnostic.')


if __name__ == '__main__':
    main()
