"""Count genuine disjoint traces and the most visited site at every anchor."""

import json
from collections import Counter
from pathlib import Path


def trace(start, deadline, addition):
    visited = {start}
    value = start
    for _ in range(deadline):
        value = (3 * value + addition) // 2 if value % 2 else value // 2
        if value in visited:
            break
        visited.add(value)
    return visited


def meeting_rows(paths):
    """Row i is a bitset of inputs whose trace is disjoint from path i."""
    owners = {}
    for i, path in enumerate(paths):
        bit = 1 << i
        for value in path:
            owners[value] = owners.get(value, 0) | bit
    universe = (1 << len(paths)) - 1
    rows = []
    for path in paths:
        meeting = 0
        for value in path:
            meeting |= owners[value]
        rows.append(universe ^ meeting)
    return rows


def scan(k, width, addition, paths, rows):
    size = 1 << k
    active = (1 << width) - 1
    missed = sum((row & active).bit_count() for row in rows[:width])
    site_counts = Counter(value for path in paths[:width] for value in path)
    frequency = Counter(site_counts.values())
    peak = max(frequency)
    minima = [width * width + 1, width + 1]
    maxima = [-1, -1]
    min_at = [None, None]
    max_at = [None, None]
    sums = [0, 0]

    for i in range(size):
        if addition != 1:
            left = size + i
            multiples = (left + width - 1) // addition - (left - 1) // addition
            if missed < 2 * multiples * (width - multiples):
                raise ValueError("two different divisibility classes met")
            if peak > max(multiples, width - multiples):
                raise ValueError("a site was shared across divisibility classes")
        if k == 5:
            selected = paths[i:i + width]
            raw_misses = sum(first.isdisjoint(second) for first in selected for second in selected)
            raw_peak = max(Counter(v for path in selected for v in path).values())
            if (raw_misses, raw_peak) != (missed, peak):
                raise ValueError("sliding counts disagree with literal count")
        for j, value in enumerate((missed, peak)):
            if value < minima[j]:
                minima[j], min_at[j] = value, size + i
            if value > maxima[j]:
                maxima[j], max_at[j] = value, size + i
            sums[j] += value
        if i == size - 1:
            break

        active ^= 1 << i
        missed -= 2 * (rows[i] & active).bit_count()
        newcomer = i + width
        missed += 2 * (rows[newcomer] & active).bit_count()
        active |= 1 << newcomer
        for path, change in ((paths[i], -1), (paths[newcomer], 1)):
            for value in path:
                old = site_counts[value]
                if old:
                    frequency[old] -= 1
                new = old + change
                site_counts[value] = new
                if new:
                    frequency[new] += 1
                    peak = max(peak, new)
        while frequency[peak] == 0:
            peak -= 1

    def series(j):
        return {"min": minima[j], "first_min_anchor": min_at[j],
                "max": maxima[j], "first_max_anchor": max_at[j], "sum": sums[j]}

    return {"rank": k, "addition": addition, "width": width, "anchors": size,
            "deadline": 12 * k, "ordered_misses": series(0),
            "most_visited_site_count": series(1)}


def main():
    results = []
    for k in (5, 8, 10, 12):
        size = 1 << k
        for addition in (1, 5, 7, 13, 61):
            paths = [trace(x, 12 * k, addition) for x in range(size, 2 * size + size // 2 - 1)]
            rows = meeting_rows(paths)
            for width in (size // 4, size // 2):
                results.append(scan(k, width, addition, paths, rows))
    output = Path(__file__).with_suffix(".json")
    output.write_text(json.dumps({"rows": results}, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
