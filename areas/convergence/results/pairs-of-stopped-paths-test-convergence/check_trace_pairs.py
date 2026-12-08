"""Count ordered pairs with the same recorded cycle or enough common high sites."""

from collections import defaultdict
import json
from pathlib import Path


def trace(n, offset, gate):
    high_sites = set()
    first_seen = {}
    path = []
    value = n
    for clock in range(8 * (n - 1).bit_length() + 1):
        if value == 1:
            return set(), None
        if value in first_seen:
            return high_sites, min(path[first_seen[value]:])
        first_seen[value] = clock
        path.append(value)
        if value >= gate:
            high_sites.add(value)
        value = 3 * value + offset if value % 2 else value // 2
    return high_sites, None


def population(mask):
    return bin(mask).count("1")


def count_pairs(x, offset):
    gate = (x.bit_length() - 1) // 2
    required = (gate + 3) // 4
    traces = [trace(n, offset, gate) for n in range(x, 2 * x)]
    site_members = defaultdict(int)
    cycle_members = defaultdict(int)
    for index, (sites, cycle) in enumerate(traces):
        for site in sites:
            site_members[site] |= 1 << index
        if cycle is not None:
            cycle_members[cycle] |= 1 << index

    ordered = 0
    for sites, cycle in traces:
        # levels[k] marks partners with at least k+1 of this start's high sites.
        levels = [0] * required
        for site in sites:
            members = site_members[site]
            for k in range(required - 1, 0, -1):
                levels[k] |= levels[k - 1] & members
            levels[0] |= members
        ordered += population(levels[-1] | cycle_members.get(cycle, 0))

    upper_numerator = sum(population(mask) ** 2 for mask in site_members.values())
    same_cycle = sum(population(mask) ** 2 for mask in cycle_members.values())
    if ordered < same_cycle or required * (ordered - same_cycle) > upper_numerator:
        raise ValueError("cycle or intersection bound failed")
    if x <= 256:
        direct = sum((left_cycle is not None and left_cycle == right_cycle)
                     or len(left_sites & right_sites) >= required
                     for left_sites, left_cycle in traces for right_sites, right_cycle in traces)
        if direct != ordered:
            raise ValueError("direct enumeration of ordered pairs disagrees")
    return {"X": x, "d": offset, "gate": gate, "required": required,
            "successful_ordered_pairs": ordered, "total_ordered_pairs": x * x,
            "same_recorded_cycle": same_cycle}


def main():
    rows = [count_pairs(x, d) for x in (64, 256, 4096) for d in (1, 5, 7, 13, 61)]
    Path(__file__).with_suffix(".json").write_text(json.dumps(rows, indent=2) + "\n",
                                                   encoding="utf-8")
    print("checked", len(rows), "complete samples of ordered pairs")


if __name__ == "__main__":
    main()
