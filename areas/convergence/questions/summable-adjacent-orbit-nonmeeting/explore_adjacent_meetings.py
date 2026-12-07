"""Count adjacent-pair meetings on complete shells of the raw shortcut map."""

import json
from dataclasses import dataclass
from pathlib import Path


SMALL = 31
MULTIPLIERS = (1, 6, 12)


def step(x, d):
    return (3 * x + d) // 2 if x % 2 else x // 2


@dataclass
class Trace:
    arrivals: dict[int, int]
    first_small: int
    checkpoints: list[tuple[int, int]]


def trace(x, d, budgets):
    limit = budgets[-1]
    arrivals = {x: 0}
    first_small = 0 if x <= SMALL else limit + 1
    checkpoints = []
    odd_inputs = 0
    start = 1
    for budget in budgets:
        for t in range(start, budget + 1):
            odd_inputs += x % 2
            x = step(x, d)
            arrivals.setdefault(x, t)
            if x <= SMALL and t < first_small:
                first_small = t
        checkpoints.append((x, odd_inputs))
        start = budget + 1
    return Trace(arrivals, first_small, checkpoints)


def meeting_times(left, right, limit):
    # A common state first qualifies when both first arrivals are in budget.
    earliest = earliest_before_small = limit + 1
    for x, t in left.arrivals.items():
        u = right.arrivals.get(x)
        if u is None:
            continue
        cost = max(t, u)
        earliest = min(earliest, cost)
        if t < left.first_small and u < right.first_small:
            earliest_before_small = min(earliest_before_small, cost)
    return earliest, earliest_before_small


def census(k, d):
    size = 2**k
    budgets = [c * k for c in MULTIPLIERS]
    rows = [
        {"steps_per_arm": t, "no_counted_meeting": 0,
         "no_meeting": 0, "no_meeting_before_small": 0}
        for t in budgets
    ]
    left = trace(size, d, budgets)
    for n in range(size, 2 * size):
        right = trace(n + 1, d, budgets)
        earliest, before_small = meeting_times(left, right, budgets[-1])
        for i, row in enumerate(rows):
            t = budgets[i]
            # Equal states and odd counts persist under subsequent equal times.
            row["no_counted_meeting"] += left.checkpoints[i] != right.checkpoints[i]
            row["no_meeting"] += earliest > t
            row["no_meeting_before_small"] += before_small > t
        left = right
    return {"d": d, "k": k, "pairs": size, "counts": rows}


def check_small_shell(d):
    # Compare all three aggregate counts against direct trajectory lists and
    # prefix intersections. Each d > 1 also has a permanently separated pair
    # whenever exactly one seed is a multiple of d.
    k = 6
    size = 2**k
    rows = census(k, d)["counts"]
    separated = sum((n % d == 0) != ((n + 1) % d == 0)
                    for n in range(size, 2 * size))
    for row in rows:
        budget = row["steps_per_arm"]
        direct = [0, 0, 0]
        for n in range(size, 2 * size):
            a, b = [n], [n + 1]
            for _ in range(budget):
                a.append(step(a[-1], d))
                b.append(step(b[-1], d))
            counted = any(x == y and sum(z % 2 for z in a[:t]) ==
                          sum(z % 2 for z in b[:t])
                          for t, (x, y) in enumerate(zip(a, b)))
            first_a = next((i for i, x in enumerate(a) if x <= SMALL), len(a))
            first_b = next((i for i, x in enumerate(b) if x <= SMALL), len(b))
            direct[0] += not counted
            direct[1] += set(a).isdisjoint(b)
            direct[2] += set(a[:first_a]).isdisjoint(b[:first_b])
        observed = [row[key] for key in
                    ("no_counted_meeting", "no_meeting", "no_meeting_before_small")]
        if direct != observed or row["no_meeting"] < separated:
            raise ValueError(f"Disagreement on d={d}, k={k}, horizon={budget}")
    return {"d": d, "k": k, "pairs": size,
            "separated_by_divisibility": separated, "counts": rows}


def main():
    receipt = {
        "map": "raw shortcut T_d: even x -> x/2, odd x -> (3x+d)/2",
        "sample": "all n in [2^k, 2^(k+1)), paired with n+1",
        "horizons": "each arm includes times 0 through steps_per_arm",
        "no_counted_meeting": "no common state at equal times and equal prior odd-input counts",
        "no_meeting": "no common state at any pair of allowed times",
        "no_meeting_before_small": "no common state strictly before each arm first visits [1,31]",
        "small_shell_cross_checks": [check_small_shell(d) for d in (1, 5, 7, 13, 61)],
        "shells": [census(k, 1) for k in (12, 16, 18)],
    }
    output = json.dumps(receipt, indent=2) + "\n"
    Path(__file__).with_suffix(".json").write_text(output, encoding="utf-8")
    print(output, end="")


if __name__ == "__main__":
    main()
