"""Enumerate two genuine late clock bands and check the low-site cover."""

import json
from pathlib import Path


def trace(seed, offset, limit):
    visits = {}
    for clock in range(limit + 1):
        if seed in visits:
            break
        visits[seed] = clock
        seed = (3 * seed + offset) // 2 if seed % 2 else seed // 2
    return visits


def meeting(left, right, limit):
    if len(left) > len(right):
        left, right = right, left
    return min((max(t, right[x]) for x, t in left.items() if x in right),
               default=limit + 1)


def components(vertices, edges):
    adjacency = {x: [] for x in vertices}
    for x, y in edges:
        adjacency[x].append(y)
        adjacency[y].append(x)
    groups = []
    remaining = set(vertices)
    while remaining:
        first = min(remaining)
        pending = [first]
        group = {first}
        remaining.remove(first)
        while pending:
            for y in adjacency[pending.pop()]:
                if y in remaining:
                    remaining.remove(y)
                    group.add(y)
                    pending.append(y)
        groups.append(group)
    return groups


def joining_edges(paths, threshold):
    first_source = {}
    for source, visits in paths.items():
        for value, clock in visits.items():
            if clock > threshold:
                break
            if value in first_source:
                yield source, first_source[value]
            else:
                first_source[value] = source


def low_cover(k, offset, radius, upper):
    vertices = list(range(radius // 2 + 1, radius + 1))
    cap = upper + 6 * k
    paths = {x: trace(x, offset, cap) for x in vertices}
    low = components(vertices, joining_edges(paths, 6 * k // radius))
    high = components(vertices, joining_edges(paths, cap))
    marked = set()
    for group in high:
        children = [part for part in low if part <= group]
        keep = max(children, key=lambda part: (len(part), -min(part)))
        marked.update(group - keep)
    return marked, paths


def landing(path, radius, limit):
    return next((x for x, t in path.items() if t <= limit and x <= radius), None)


def census(k, offset):
    radius = min(1 << (k - 1), 8192)
    upper = {'linear': 24 * k, 'quadratic': k * k}
    covers = {name: low_cover(k, offset, radius, end) for name, end in upper.items()}
    rows = {name: {'deadline': end, 'late_pairs': 0, 'both_low_by_6k': 0,
                   'covered_low_pairs': 0, 'marked_low_sites': len(covers[name][0])}
            for name, end in upper.items()}
    cap = max(upper.values())
    survivors = misses = 0
    right = trace(1 << k, offset, cap)
    for seed in range(1 << k, 1 << (k + 1)):
        left = right
        right = trace(seed + 1, offset, cap)
        deadline = meeting(left, right, cap)
        survivors += deadline > k
        if deadline <= 12 * k:
            continue
        misses += 1
        x = landing(left, radius, 6 * k)
        y = landing(right, radius, 6 * k)
        for name, end in upper.items():
            if deadline > end:
                continue
            row = rows[name]
            row['late_pairs'] += 1
            if x is None or y is None:
                continue
            row['both_low_by_6k'] += 1
            if min(x, y) <= radius // 2 or x == y:
                raise ValueError(('landing or lower deadline', seed, x, y))
            marked, paths = covers[name]
            d = meeting(paths[x], paths[y], end + 6 * k)
            if not (6 * k < d <= end + 6 * k and ({x, y} & marked)):
                raise ValueError(('band or cover', seed, x, y, d))
            row['covered_low_pairs'] += 1
    return {'k': k, 'offset': offset, 'starts': 1 << k, 'survivors_at_k': survivors,
            'misses_at_12k': misses, 'radius': radius, 'bands': rows}


def main():
    cases = [(12, d) for d in (1, 5, 7, 13, 61)] + [(14, 1), (16, 1)]
    result = {'map': 'positive shortcut 3x+d', 'sampling': 'complete binary shells',
              'clock': 'minimum of max(i,j) over common states; both endpoints included',
              'low_tie_break': 'retain a largest lower component, then its smallest vertex',
              'rows': [census(k, d) for k, d in cases]}
    Path(__file__).with_suffix('.json').write_text(json.dumps(result, indent=2) + '\n')


if __name__ == '__main__':
    main()
