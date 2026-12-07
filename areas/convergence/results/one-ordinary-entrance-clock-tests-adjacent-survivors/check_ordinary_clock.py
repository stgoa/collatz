"""Check the one-clock row test on exact shells and fixed stratified samples."""

from collections import Counter
from pathlib import Path
import json
import random


def step(value, additive):
    if value % 2:
        return (3 * value + additive) // 2
    return value // 2


def trace(start, budget, additive):
    values = set()
    value = start
    for _ in range(budget + 1):
        if value in values:
            break
        values.add(value)
        value = step(value, additive)
    return values


def first_entry(start, cutoff, deadline, additive):
    value = start
    for clock in range(deadline + 1):
        if value <= cutoff:
            return clock, value
        value = step(value, additive)
    return None, None


def row_for_clock(left, cutoff, clock, width):
    # The upper endpoint is strict even at an exact power-of-three boundary.
    denominator = 1 << clock
    stop = 6 * cutoff * denominator
    lo, hi = 0, clock + 1
    while lo < hi:
        mid = (lo + hi) // 2
        if 5 * left * 3**mid < stop:
            lo = mid + 1
        else:
            hi = mid
    if lo == 0:
        return range(0)
    numerator = left * 3 ** (lo - 1)
    if 5 * numerator < 2 * cutoff * denominator:
        return range(0)
    first = numerator // denominator
    return range(max(first, cutoff // 2 + 1), min(first + width, cutoff) + 1)


def row_sites(row, burn, remaining, additive):
    if not row:
        return set()
    common = None
    for value in row:
        for _ in range(burn):
            value = step(value, additive)
        choices = trace(value, remaining - burn, additive)
        common = choices if common is None else common & choices
        if not common:
            break
    return common


def analyze(k, m, additive, draw):
    cutoff = 1 << m
    cell_width = 1 << (k - m)
    burn = m // 3
    width = (2 * k - 1).bit_length() ** 2
    deadline = 6 * k
    totals = Counter()
    if draw is None:
        cells = range(cutoff)
    else:
        rng = random.Random(1000003 * k + 271 * m + 7 * additive)
        cells = sorted({rng.randrange(cutoff) for _ in range(draw[0])})
    for cell in cells:
        left = (1 << k) + cell * cell_width
        if draw is None:
            offsets = range(cell_width)
        else:
            offsets = [rng.randrange(cell_width) for _ in range(draw[1])]
        records = []
        counts = Counter()
        for offset in offsets:
            clock, site = first_entry(left + offset, cutoff, deadline - burn, additive)
            records.append((left + offset, clock, site))
            if clock is not None and clock >= k:
                counts[clock] += 1
        rows = {}
        certified = {}
        weights = Counter()
        for clock, count in counts.items():
            row = row_for_clock(left, cutoff, clock, width)
            rows[clock] = row
            choices = row_sites(row, burn, deadline - clock, additive)
            certified[clock] = choices
            for value in choices:
                weights[value] += count
        best = min(weights, key=lambda value: (-weights[value], value)) if weights else None
        best_weight = weights[best] if weights else 0
        totals["cells"] += 1
        totals["robust_one_arm_hits"] += best_weight
        replayed = 0
        for start, clock, site in records:
            one_arm_hit = best is not None and best in certified.get(clock, ())
            in_row = clock in rows and site in rows[clock]
            replayed += one_arm_hit
            totals["starts"] += 1
            totals["available_left_clocks"] += clock in rows
            totals["actual_left_in_row"] += in_row
            totals["scored_left_outside_row"] += one_arm_hit and not in_row
            primary = trace(start, deadline, additive)
            neighbor = trace(start + 1, deadline, additive)
            early_miss = trace(start, k, additive).isdisjoint(trace(start + 1, k, additive))
            miss = primary.isdisjoint(neighbor)
            late = miss and trace(start, 12 * k, additive).isdisjoint(
                trace(start + 1, 12 * k, additive)
            )
            totals["true_early_survivors"] += early_miss
            totals["true_miss_6k"] += miss
            totals["true_miss_12k"] += late
            if late and not early_miss:
                raise RuntimeError("A late miss passed the early meeting test.")
            if one_arm_hit and in_row:
                arrival = trace(site, deadline - clock, additive)
                if best not in arrival or best not in primary:
                    raise RuntimeError("The physical left path lost a certified target.")
            # Price the neighboring arm at the same cell and target as the first.
            if start - left + 1 == cell_width:
                totals["adjacent_cell_crossings"] += 1
                continue
            right_clock, right_site = first_entry(start + 1, cutoff, deadline - burn, additive)
            right_hit = (
                best is not None
                and right_clock in rows
                and right_site in rows[right_clock]
                and best in certified[right_clock]
            )
            if one_arm_hit and in_row and right_hit:
                if miss or best not in neighbor:
                    raise RuntimeError("Two genuine row certificates must give a physical meeting.")
                totals["both_certified_and_in_rows"] += 1
        if replayed != best_weight:
            raise RuntimeError("The clock histogram and individual one-arm scores differ.")
    return {
        "k": k, "m": m, "d": additive, "mode": "complete" if draw is None else "stratified",
        **dict(sorted(totals.items())),
    }


def main():
    rows = []
    for additive in (1, 5, 7, 13, 61):
        for k, m in ((10, 3), (12, 6), (14, 5)):
            rows.append(analyze(k, m, additive, None))
        for k, m in ((64, 8), (256, 32), (1024, 128)):
            rows.append(analyze(k, m, additive, (4, 12)))
    output = Path(__file__).with_suffix(".json")
    output.write_text(json.dumps(rows, indent=2) + "\n", encoding="utf-8")
    print(f"Checked {len(rows)} parameter sets and {sum(r['starts'] for r in rows)} starts.")


if __name__ == "__main__":
    main()
