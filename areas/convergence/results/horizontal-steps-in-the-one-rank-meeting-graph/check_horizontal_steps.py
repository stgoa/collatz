"""Replay the conserved quantity and minimum number of left steps with exact arithmetic."""
from collections import deque
from fractions import Fraction
from math import isqrt
from pathlib import Path
import json
import random


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def step(x, d=1):
    return (3 * x + d) // 2 if x & 1 else x // 2


def centers(x, m, start, end):
    R = 1 << m
    q = Fraction(x, 1 << start)
    while 5 * q < 2 * R:
        q *= 3
    require(5 * q < 6 * R, 'initial row grade')
    values = [q]
    grades = []
    for _ in range(start, end):
        e = int(5 * q < 4 * R)
        q = q * 3 ** e / 2
        require(2 * R <= 5 * q < 6 * R, 'row normalization')
        values.append(q)
        grades.append(e)
    return values, grades


def shortest(edges, initial, target):
    distance = {initial: 0}
    queue = deque([initial])
    while queue:
        u = queue.popleft()
        current = distance[u]
        for v, cost in edges[u]:
            proposed = current + cost
            if v not in distance or proposed < distance[v]:
                distance[v] = proposed
                if cost:
                    queue.append(v)
                else:
                    queue.appendleft(v)
    require(target in distance, 'disconnected terminal')
    return distance[target]


def analyze(values, grades, m, d, sites, width):
    R = 1 << m
    floors = [int(q) for q in values]
    end = len(grades)
    start_site, end_site = sites
    for a, b in zip(sites, (floors[0], floors[-1])):
        require(abs(a - b) <= width, 'endpoint outside row')
    drift = [Fraction(0)]
    for e, q in zip(grades, values[1:]):
        drift.append(drift[-1] + Fraction(d * e * R, 2) / q)

    def potential(t, u):
        return R * (u / values[t] - 1) - drift[t]

    edges = {}
    verticals = 0
    for t, z in enumerate(floors):
        for u in range(z - width, z + width + 1):
            here = (t, u)
            links = edges.setdefault(here, [])
            if u > z - width:
                links.append(((t, u - 1), 1))
            if u < z + width:
                links.append(((t, u + 1), 0))
            if t < end:
                v = step(u, d)
                if abs(v - floors[t + 1]) <= width:
                    require((u & 1) == grades[t], 'unintended parity')
                    require(potential(t, u) == potential(t + 1, v), 'vertical drift')
                    there = (t + 1, v)
                    links.append((there, 0))
                    edges.setdefault(there, []).append((here, 0))
                    verticals += 1
    origin, destination = (0, start_site), (end, end_site)
    minimum = shortest(edges, origin, destination)
    loss = potential(*origin) - potential(*destination)
    bound = max(0, -((-2 * loss) // 5))
    require(minimum >= bound, 'shortest path below potential bound')

    # Count actual pairwise inequalities after each connector advances to the same clock.
    spine = [z + ((e - z) % 2) for z, e in zip(floors, grades)] + [floors[-1]]
    elapsed = end + m // 3
    cache = {}

    def advanced(v, t):
        key = (t, v)
        if key not in cache:
            x = v
            for _ in range(elapsed - t):
                x = step(x, d)
            cache[key] = x
        return cache[key]

    horizontal = leftward = unequal = 0
    walks = [(0, start_site, spine[0]), (end, spine[-1], end_site)]
    walks.extend((t + 1, step(spine[t], d), spine[t + 1]) for t in range(end))
    for t, u, v in walks:
        require(max(abs(u - floors[t]), abs(v - floors[t])) <= width, 'spine outside row')
        leftward += max(0, u - v)
        horizontal += abs(u - v)
        unequal += sum(advanced(w, t) != advanced(w + 1, t) for w in range(min(u, v), max(u, v)))
    require(minimum <= leftward, 'exhibited path below minimum')
    return dict(rows=end + 1, half_width=width, all_vertical_edges=verticals,
                potential_lower_bound=bound, minimum_leftward=minimum, spine_leftward=leftward,
                spine_horizontal=horizontal, spine_unequal_after_advance=unequal)


def target_path(seed, k, m):
    x = seed
    vertices = []
    first = None
    for clock in range(6 * k + 1):
        vertices.append(x)
        if first is None and x <= 1 << m:
            first = (clock, x)
        if x == 1:
            return vertices, first
        x = step(x)
    return None


def positive_case(k, m):
    rng = random.Random(k)
    for trial in range(1, 1001):
        n = (1 << k) + rng.getrandbits(k)
        paths = [target_path(x, k, m) for x in (n, n + 1)]
        if None in paths:
            continue
        if not set(paths[0][0][:k+1]).isdisjoint(paths[1][0][:k+1]):
            continue
        (t0, y0), (t1, y1) = sorted(p[1] for p in paths)
        if t1 - t0 < 3 * isqrt(k):
            continue
        anchor = (n >> (k - m)) << (k - m)
        values, grades = centers(anchor, m, t0, t1)
        width = max(4, abs(y0 - int(values[0])), abs(y1 - int(values[-1])))
        result = analyze(values, grades, m, 1, (y0, y1), width)
        return dict(k=k, m=m, n=str(n), trial=trial, entrances=[list(p[1]) for p in paths],
                    first_one=[len(p[0]) - 1 for p in paths], **result)
    raise ValueError('no qualifying positive witness')


def main():
    positive = [positive_case(256, 24), positive_case(512, 48), positive_case(1024, 64)]
    controls = []
    for d in (1, 5, 7, 13, 61):
        values, grades = centers(5 << 70, 24, 220, 310)
        stats = analyze(values, grades, 24, d, (int(values[0]), int(values[-1])), d // 2 + 5)
        controls.append(dict(d=d, **stats))
    out = dict(positive_survivors=positive, deterministic_center_rows=controls)
    Path(__file__).with_suffix('.json').write_text(json.dumps(out, indent=2) + '\n')
    print('Verified three true survivor pairs and every physical vertical in the five graph checks.')


if __name__ == '__main__':
    main()
