"""Check the finite graph contraction, time budgets and two late native window pairs."""
from functools import lru_cache
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
MAPS = (1, 5, 7, 13, 61)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def step(x, d):
    return (3 * x + d) // 2 if x % 2 else x // 2


def advance(x, t, d):
    for _ in range(t):
        x = step(x, d)
    return x


def release(x, t, d):
    odds = 0
    for _ in range(t):
        odds += x % 2
        x = step(x, d)
    return x, odds


@lru_cache(maxsize=None)
def first_clocks(x, t, d):
    visited = {}
    for i in range(t + 1):
        if x in visited:
            break
        visited[x] = i
        x = step(x, d)
    return visited


def meeting(x, y, t, d):
    left, right = first_clocks(x, t, d), first_clocks(y, t, d)
    return min((max(left[v], right[v]), v, left[v], right[v])
               for v in left.keys() & right.keys()) if left.keys() & right.keys() else None


def graph_case(anchor, d):
    width, t, r, burn, budget = 64, 30, 8, 9, 192
    grades = range(13, 18)
    odd_child = (3 + d) // 2
    last_column = r + max(2, odd_child)
    bases = {a: (3**a * anchor) // 2**t for a in grades}
    edges = []
    for a, base in bases.items():
        edges.extend((base + col, base + col + 1) for col in range(last_column))
        if a + 1 in bases:
            target = 3 * base + odd_child
            require(0 <= target - bases[a + 1] <= last_column, "wrong carry")
            require((step(2 * base, d), step(2 * base + 1, d)) == (base, target),
                    "vertical edge did not come from adjacent starts")
            edges.append((base, target))

    good = []
    for seed in range(anchor, anchor + width):
        x, a = release(seed, t, d)
        if a not in bases or 3**a * width > 2**t:
            continue
        numerator = 2**t * x - 3**a * seed
        if 0 <= numerator <= r * 2**t:
            require(0 <= x - bases[a] <= last_column, "good release outside its row")
            good.append(seed)

    unresolved, failed, maximum = 0, 0, 0
    for x, y in edges:
        xb, yb = advance(x, burn, d), advance(y, burn, d)
        transfer = meeting(x, y, budget, d)
        unresolved += xb != yb
        if transfer is None:
            failed += 1
            continue
        maximum = max(maximum, transfer[0])
        after = meeting(xb, yb, budget, d)
        require(after is not None and after[0] <= transfer[0], "prefix contraction failed")
    row = {"anchor": anchor, "d": d, "edges": len(edges), "good_offsets": len(good),
           "distinct_after_burn_edges": unresolved, "missed_edges": failed}
    if failed == 0:
        radius = unresolved * maximum
        pivot = advance(bases[min(grades)], burn, d)
        marked = advance(pivot, radius, d)
        nodes = {site for edge in edges for site in edge}
        for site in nodes:
            xb = advance(site, burn, d)
            require(marked in first_clocks(xb, 2 * radius, d),
                    "a contracted graph vertex missed the chosen witness")
        for seed in good:
            require(marked in first_clocks(seed, t + burn + 2 * radius, d),
                    "an original accepted offset missed the common witness")
        row.update(maximum_edge_deadline=maximum, radius=radius, verified_site=marked)
    return row


def late_witness(k, n, i, j, expected):
    width = 1 << (k // 2)
    require(1 << k <= n < 1 << (k + 1) and max(i, j) < width and min(i, j) >= 0,
            "misclassified shell or offset")
    result = meeting(n + i, n + j, 24 * k, 1)
    require(result is not None and list(result[:2]) == expected and result[0] > 12 * k,
            "different literal common deadline")
    return {"rank": k, "anchor": n, "offsets": [i, j], "meeting": list(result)}


def main():
    rows = [graph_case(n, d) for n in (4103, 5701, 7993) for d in MAPS]
    require(any(r["good_offsets"] and "verified_site" in r for r in rows),
            "no positive finite witness was exercised")
    require(any(r["missed_edges"] for r in rows), "no failed finite edge was exercised")
    late = [late_witness(64, 18459941244938380821, 174397812, 3492096211, [781, 20]),
            late_witness(128, 589069744197082561267165553754370273219,
                         13938693773296253670, 6425847668361976338, [1543, 8])]
    receipt = {"width": 64, "release": 30, "radius_parameter": 8, "burn": 9,
               "edge_budget": 192, "rows": rows, "positive_late_witnesses": late}
    (HERE / "check_window_scaffold.json").write_text(json.dumps(receipt, indent=2) + "\n")
    print(f"{len(rows)} graph cases and {len(late)} literal late pairs verified")


if __name__ == "__main__":
    main()
