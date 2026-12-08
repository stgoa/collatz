"""Count exact two-clock intersections of finite positive 3x+1 traces."""

from collections import Counter
from fractions import Fraction
import json
from pathlib import Path


def check(condition, message):
    if not condition:
        raise ValueError(message)


def step(n):
    return (3 * n + 1) // 2 if n % 2 else n // 2


def central_clock(k):
    """Largest t with (4/3)^t <= 2^(2k), using integer comparisons."""
    t = 0
    while 4**(t + 1) <= 3**(t + 1) << (2 * k):
        t += 1
    check(4**t <= 3**t << (2 * k), "clock lower bound failed")
    check(4**(t + 1) > 3**(t + 1) << (2 * k), "clock upper bound failed")
    return t


def starts(k):
    return range(2**k + 1, 2**(k + 1), 2)


def trace(start, deadline):
    vertices = {start}
    edges = set()
    n = start
    for _ in range(deadline):
        m = step(n)
        edges.add((min(n, m), max(n, m)))
        if m in vertices:
            break  # All subsequent steps repeat edges already recorded.
        vertices.add(m)
        n = m
    return vertices, edges


def profile(k, deadline):
    vertices, edges = Counter(), Counter()
    for n in starts(k):
        path_vertices, path_edges = trace(n, deadline)
        vertices.update(path_vertices)
        edges.update(path_edges)
    return vertices, edges


def certify_forest(vertices, edges):
    parent = {x: x for x in vertices}

    def root(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for x, y in edges:
        a, b = root(x), root(y)
        check(a != b, f"undirected cycle through {x}, {y}")
        parent[a] = b
    return len(vertices) - len(edges)


def count_pair(k, t, l, s, direct=False):
    v, e = profile(k, t)
    w, f = (v, e) if (k, t) == (l, s) else profile(l, s)
    components = certify_forest(v.keys() | w.keys(), e.keys() | f.keys())
    # The intersection of two connected subgraphs of a forest is empty or a
    # tree. Its vertex count minus its edge count is the meeting indicator.
    count = sum(c * w[z] for z, c in v.items()) - sum(c * f[z] for z, c in e.items())
    total = len(starts(k)) * len(starts(l))
    check(0 <= count <= total, "invalid intersecting-pair count")
    if direct:
        left = [trace(n, t)[0] for n in starts(k)]
        right = [trace(n, s)[0] for n in starts(l)]
        literal = sum(not a.isdisjoint(b) for a in left for b in right)
        check(count == literal, "direct intersection count differs")
    return {
        "ranks": [k, l],
        "shortcut_deadlines": [t, s],
        "ordered_pairs": total,
        "intersecting_pairs": count,
        "exact_fraction": str(Fraction(count, total)),
        "observed_forest_components": components,
        "directly_cross_checked": direct,
    }


def check_branch_clocks():
    x = 5
    y = 85
    left, _ = trace(x, 12)
    right, _ = trace(y, 12)
    check(left & right == {1, 2, 4, 8}, "unexpected common shortcut sites")
    check(step(1) == 2 and step(2) == 1 and 1 in left & right, "cycle closure failed")
    for i in range(13):
        for j in range(13):
            meet = not trace(x, i)[0].isdisjoint(trace(y, j)[0])
            check(meet == (i >= 1 and j >= 5), "5/85 deadline discrepancy")
    return {"odd_parents": [5, 85], "first_common_shortcut_site": 8,
            "individual_shortcut_clocks": [1, 5], "only_common_odd_site": 1}


def main():
    symmetric = [count_pair(k, central_clock(k), k, central_clock(k), direct=(k <= 8))
                 for k in (8, 12, 16)]
    asymmetric = [count_pair(4, 0, 4, 3, direct=True),
                  count_pair(5, 9, 7, 21, direct=True),
                  count_pair(7, 21, 5, 9, direct=True)]
    check(asymmetric[1]["intersecting_pairs"] == asymmetric[2]["intersecting_pairs"],
          "swapping arms changed the count")
    receipt = {
        "sampling": "independent ordered uniform odd starts in half-open dyadic octaves",
        "central_deadline": "largest t such that 4^t <= 2^(2k) * 3^t",
        "central_counts": symmetric,
        "asymmetric_controls": asymmetric,
        "branch_control": check_branch_clocks(),
    }
    Path(__file__).with_suffix(".json").write_text(
        json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
    print("Verified central shortcut clocks, forest counts and independent pair checks.")


if __name__ == "__main__":
    main()
