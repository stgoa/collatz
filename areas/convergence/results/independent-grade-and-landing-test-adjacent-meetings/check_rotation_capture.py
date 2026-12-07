"""Finite exact site-capture tests for the independent grade and low integer."""

import json
from collections import Counter, defaultdict
from math import comb
from pathlib import Path


ADDITIVES = (1, 5, 7, 13, 61)


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def step(value, additive):
    return (3 * value + additive) // 2 if value % 2 else value // 2


def trace(start, budget, additive):
    """Visited sites at clocks 0..budget, including any site at the deadline."""
    seen = set()
    for _ in range(budget + 1):
        if start in seen:
            break
        seen.add(start)
        start = step(start, additive)
    return seen


def grade_center(k, m):
    """Floor of log(2^(k-m))/log(4/3), using exact integer inequalities."""
    exponent = k - m
    low, high = 0, 3 * exponent + 1
    while high - low > 1:
        mid = (low + high) // 2
        if 1 << (2 * mid) <= (3**mid) << exponent:
            low = mid
        else:
            high = mid
    require(4**low <= (3**low) << exponent and
            4**(low + 1) > (3**(low + 1)) << exponent, "Incorrect grade center")
    return low


def decode(y, power_three, k, h):
    lower = power_three << k
    clock = lower.bit_length() - y.bit_length()
    if (y << clock) < lower:
        clock += 1
    numerator = y << clock
    require(lower <= numerator < 2 * lower, "Decoded mantissa outside the octave")
    return clock, ((numerator - lower) << h) // lower


def unit_sites(m):
    return [y for y in range((1 << (m - 1)) + 1, (1 << m) + 1) if y % 3]


def best(scores):
    if not scores:
        return None, 0
    hits = max(scores.values())
    return min(z for z, count in scores.items() if count == hits), hits


def product(k, m, h, additive):
    """Accumulate integer binomial weights; a repeated visit counts only once."""
    center = grade_center(k, m)
    first = center - k // 2
    require(first >= 0 and h < m < k, "Parameters outside this certificate")
    grades = [(3**(first + i), comb(k, i)) for i in range(k + 1)]
    cells = 1 << h
    sites = unit_sites(m)
    by_cell = [Counter() for _ in range(cells)]
    masses = [0] * cells
    multiple_mass = [0] * cells
    global_scores = Counter()
    for y in sites:
        weights = Counter()
        for power, weight in grades:
            _, cell = decode(y, power, k, h)
            weights[cell] += weight
        visited = trace(y, k // 4, additive)
        for z in visited:
            global_scores[z] += 1
        for cell, weight in weights.items():
            masses[cell] += weight
            if y % additive == 0:
                multiple_mass[cell] += weight
            for z in visited:
                by_cell[cell][z] += weight

    choices = [best(scores) for scores in by_cell]
    hits = sum(count for _, count in choices)
    total = len(sites) << k
    require(sum(masses) == total, "Incomplete product")
    global_target, global_count = best(global_scores)
    require(hits >= global_count << k, "Uniform assignment improves the optimum")
    forced = sum(min(a, b - a) for a, b in zip(multiple_mass, masses))
    require(total - hits >= forced, "Divisibility floor violated")
    return dict(k=k, m=m, h=h, additive=additive, budget=k // 4,
                grade_center=center, units=len(sites), denominator=total,
                optimal_miss_numerator=total - hits,
                shared_target=global_target, shared_target_miss_numerator=total - (global_count << k),
                divisible_class_miss_floor_numerator=forced), choices, masses, by_cell


def brute_check(k, m, h, additive, choices, masses, by_cell):
    """Enumerate individual coin strings and test each candidate site separately."""
    base = 0
    while 4**(base + 1) <= 2**(k - m) * 3**(base + 1):
        base += 1
    instances = defaultdict(list)
    for bits in range(2**k):
        a = base - k // 2 + bin(bits).count("1")
        for y in unit_sites(m):
            clock, numerator = 0, y
            while numerator < 2**k * 3**a:
                numerator *= 2
                clock += 1
            cell = numerator // (2**(k - h) * 3**a) - 2**h
            require(decode(y, 3**a, k, h) == (clock, cell), "Literal decode disagrees")
            path = [y]
            for _ in range(k // 4):
                path.append(step(path[-1], additive))
            instances[cell].append(path)
    for cell in range(2**h):
        paths = instances[cell]
        candidates = {z for path in paths for z in path}
        scores = {z: sum(z in path for path in paths) for z in candidates}
        require(len(paths) == masses[cell] and scores == by_cell[cell] and
                best(scores) == choices[cell], "Literal per-site or optimal cell score differs")


def high_shell(k, m, h, additive, choices):
    """Use the actual source cell and count every start, including censored entrances."""
    cutoff = 1 << m
    total = 1 << k
    budgets = (k, 12 * k)
    previous = [trace(total, budget, additive) for budget in budgets]
    early = late = absent = nonunit = different_cell = different_clock = selected = 0
    selected_survivors = 0
    scores = [Counter() for _ in range(1 << h)]
    for n in range(total, 2 * total):
        following = [trace(n + 1, budget, additive) for budget in budgets]
        survived = previous[0].isdisjoint(following[0])
        missed = previous[1].isdisjoint(following[1])
        require(not missed or survived, "Pair horizons inconsistent")
        early += survived
        late += missed
        previous = following
        cell = (n - total) >> (k - h)
        y, grade, clock = n, 0, 0
        while y > cutoff and clock < 6 * k:
            grade += y % 2
            y = step(y, additive)
            clock += 1
        if y > cutoff:
            absent += 1
            continue
        require(y > cutoff // 2, "First landing below the physical octave")
        nonunit += int(y % 3 == 0)
        decoded_time, decoded_cell = decode(y, 3**grade, k, h)
        different_cell += int(decoded_cell != cell)
        different_clock += int(decoded_time != clock)
        visited = trace(y, k // 4, additive)
        scores[cell].update(visited)
        hit = choices[cell][0] in visited
        selected += hit
        selected_survivors += hit and survived
    optimum = sum(best(counts)[1] for counts in scores)
    require(optimum >= selected, "Transferred assignment beats the physical optimum")
    return dict(k=k, m=m, h=h, additive=additive, denominator=total, entrance_deadline=6*k,
                suffix_budget=k//4, no_timely_entrance=absent, timely_nonunit=nonunit,
                timely_decoded_cell_differs=different_cell, timely_decoded_clock_differs=different_clock,
                optimal_suffix_miss=total - optimum, synthetic_assignment_suffix_miss=total - selected,
                early_pair_misses=early, late_pair_misses=late,
                synthetic_assignment_left_suffix_miss_among_early=early - selected_survivors)


def certified_zero():
    k, m, h = 4096, 16, 8
    dist = {1: 0}
    largest = 0
    first = None
    units = unit_sites(m)
    for y in units:
        z = y
        path = []
        while z not in dist and len(path) < k // 4:
            path.append(z)
            z = step(z, 1)
        require(z in dist, "Uncertified visit to 1")
        for v in reversed(path):
            dist[v] = dist[z] + 1
            z = v
        require(dist[y] <= k // 4, "Visit to 1 after suffix budget")
        if dist[y] > largest:
            largest, first = dist[y], y
    require(1 in trace(first, largest, 1) and 1 not in trace(first, largest - 1, 1),
            "Maximizer clock failed independent literal replay")
    return dict(k=k, m=m, h=h, additive=1, budget=k//4, common_target=1,
                all_bin_counts_and_grades=True, units=len(units),
                grade_center=grade_center(k, m), maximum_first_one=largest,
                least_maximizer=first, optimal_miss_numerator=0, denominator=len(units) << k)


def main():
    rows, genuine = [], []
    for k, m, h in ((8, 4, 2), (12, 6, 3), (64, 8, 4), (96, 12, 5)):
        for additive in ADDITIVES:
            row, choices, masses, scores = product(k, m, h, additive)
            row["literal_coin_string_check"] = k == 8
            row["all_cells_nonempty"] = all(masses)
            if k == 8:
                brute_check(k, m, h, additive, choices, masses, scores)
                row["cell_best"] = [dict(cell=q, target=z, captured=hits, weight=masses[q])
                                    for q, (z, hits) in enumerate(choices)]
            rows.append(row)
            if k in (8, 12):
                genuine.append(high_shell(k, m, h, additive, choices))
    receipt = dict(
        experiment="Uniform units in (2^(m-1),2^m], independent binomial grade; inclusive shortcut suffix.",
        genuine_convention="Actual source cells. Failure to land by 6k counts as a miss; timely entries get k//4 further steps. Pair misses use independently timed full windows [0,k] and [0,12k].",
        tie_break="Smallest maximizing visited integer in each nonempty cell.",
        product=rows, true_complete_shells=genuine, positive_large_certificate=certified_zero())
    Path(__file__).with_suffix(".json").write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
    print(f"Checked {len(rows)} complete products, {len(genuine)} true shells and the rank-4096 zero.")


if __name__ == "__main__":
    main()
