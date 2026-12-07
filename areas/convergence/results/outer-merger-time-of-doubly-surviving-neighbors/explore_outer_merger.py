"""Enumerate genuine early double misses and their counted outer merger clocks."""

import json
from collections import Counter
from pathlib import Path


def step(value, d):
    return (3 * value + d) // 2 if value % 2 else value // 2


def trace(start, horizon, d):
    path = [(start, 0)]
    for _ in range(horizon):
        value, count = path[-1]
        path.append((step(value, d), count + value % 2))
    return path


def prefix_tree(depth):
    """Keep integer intercepts and exponents as functions of a shared high bit."""
    frontier = [(((0, 0), (2, 1), (1, 0)), 0)]
    leaves = {}
    for time in range(depth + 1):
        active = []
        for states, residue in frontier:
            outer_equal = states[0] == states[2]
            middle_equal = states[1] in (states[0], states[2])
            if outer_equal or middle_equal:
                if outer_equal and not middle_equal:
                    leaves[time, residue] = states[0], states[1]
                continue
            if time == depth:
                continue
            for bit in (0, 1):
                next_states = []
                for intercept, grade in states:
                    current = intercept + 3**grade * bit
                    next_states.append((step(current, 1), grade + current % 2))
                active.append((tuple(next_states), residue + (bit << time)))
        frontier = active
    return leaves


def shell(rank, d):
    leaves = prefix_tree(rank - 1) if d == 1 else {}
    observed = Counter()
    prefix_hist = Counter()
    double_count = 0
    forced = 0
    for v in range(1 << (rank - 1), 1 << rank):
        paths = [trace(2 * v + i, rank, d) for i in range(3)]
        sites = [{value for value, _ in path} for path in paths]
        disjoint = sites[0].isdisjoint(sites[1]) and sites[2].isdisjoint(sites[1])
        if (2 * v + 1) % d == 0 and d > 1:
            if not disjoint:
                raise ValueError("divisible middle reached an outer arm")
            forced += 1
        clock = next((i for i in range(1, rank + 1)
                      if paths[0][i] == paths[2][i]), None)
        if d > 1 and clock is not None:
            raise ValueError("control outer counted merger")
        if not disjoint:
            continue
        double_count += 1
        observed[str(clock) if clock is not None else "unseen"] += 1
        if d == 1:
            tree_clock = None
            for time in range(rank):
                residue = v % (1 << time)
                if (time, residue) in leaves:
                    tree_clock = time + 1
                    break
            if tree_clock != clock:
                raise ValueError((rank, v, tree_clock, clock))
            if tree_clock is not None:
                prefix_hist[str(tree_clock)] += 1
    return {"rank": rank, "d": d, "triples": 1 << (rank - 1),
            "genuine_double_survivors": double_count,
            "global_counted_outer_merger": dict(sorted(observed.items())),
            "prefix_tree_confirmed": dict(sorted(prefix_hist.items())),
            "divisible_middle_control": forced}


def main():
    data = [shell(k, 1) for k in (10, 14, 18)]
    data.extend(shell(12, d) for d in (5, 7, 13, 61))
    output = Path(__file__).with_suffix(".json")
    output.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n")
    for row in data:
        print(row["rank"], row["d"], row["genuine_double_survivors"],
              row["global_counted_outer_merger"].get("4", 0),
              row["global_counted_outer_merger"].get("unseen", 0))


if __name__ == "__main__":
    main()
