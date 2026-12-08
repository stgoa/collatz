"""Verify the complete two-sided neighborhood of the stated shortcut trajectory."""

import json
from math import isqrt
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def shortcut(value):
    return (3 * value + 1) // 2 if value % 2 else value // 2


def neighbors(value):
    predecessors = {2 * value}
    if value % 3 == 2:
        predecessors.add((2 * value - 1) // 3)
    for predecessor in predecessors:
        require(shortcut(predecessor) == value, "Invalid inverse edge")
    return predecessors | {shortcut(value)}


def thin_hits(values):
    return sorted(
        value
        for value in values
        if isqrt(value + 1) ** 2 == value + 1
        or isqrt(6 * (value + 1)) ** 2 == 6 * (value + 1)
    )


def main():
    rank = 60
    seed = 2**rank + 703
    deadline = (101 * (rank + 1) + 99) // 100
    radius = rank // 20

    path = [seed]
    for _ in range(393):
        path.append(shortcut(path[-1]))

    before_deadline = path[: deadline + 1]
    require(min(before_deadline) == seed, "A forward state fell below the seed")
    first_descent = next(t for t, value in enumerate(path) if value < seed)
    first_one = path.index(1)
    require(first_descent == 99 and path[first_descent] == 693981609359882105,
            "First strict descent differs")
    require(first_one == 393, "First visit to 1 differs")

    frontier = set(before_deadline)
    visited = frontier.copy()
    shell_sizes = [len(frontier)]
    for _ in range(radius):
        frontier = {neighbor for value in frontier for neighbor in neighbors(value)} - visited
        visited.update(frontier)
        shell_sizes.append(len(frontier))

    hits = thin_hits(visited)
    require(not hits, "A nearby value belongs to the thin family")
    require(shell_sizes == [63, 49, 49, 97] and len(visited) == 258,
            "The graph neighborhood differs")
    require(thin_hits({3, 5, 7}) == [3, 5], "Square-family controls differ")
    receipt = {
        "rank": rank,
        "seed": seed,
        "last_clock_in_test": deadline,
        "radius": radius,
        "number_at_each_distance": shell_sizes,
        "total_vertices": len(visited),
        "thin_hits": hits,
        "first_strict_descent": {"clock": first_descent, "value": path[first_descent]},
        "first_one_clock": first_one,
    }
    output = json.dumps(receipt, indent=2) + "\n"
    Path(__file__).with_suffix(".json").write_text(output, encoding="utf-8")
    print(output, end="")


if __name__ == "__main__":
    main()
