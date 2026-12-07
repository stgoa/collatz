"""Exact and stratified clock-list incidence checks for five shortcut maps."""

from collections import Counter, defaultdict
import json
from pathlib import Path
import random


def step(value, additive):
    return (3 * value + additive) // 2 if value & 1 else value // 2


def first_entry(start, m, deadline, additive):
    cutoff = 1 << m
    value, clock = start, 0
    while value > cutoff and clock < deadline:
        if value & 1:
            value = step(value, additive)
            clock += 1
        else:
            halves = (value & -value).bit_length() - 1
            safe = max(1, value.bit_length() - m - 1)
            jump = min(halves, safe, deadline - clock)
            value >>= jump
            clock += jump
    return (clock, value) if value <= cutoff else (None, None)


def direct(start, m, deadline, additive):
    for clock in range(deadline + 1):
        if start <= 1 << m:
            return clock, start
        start = step(start, additive)
    return None, None


def candidate(left, m, t, width):
    r = 1 << m
    den = 1 << t
    lo, hi = 0, t + 1
    while lo < hi:
        mid = (lo + hi) // 2
        if 5 * left * 3**mid < 6 * r * den:
            lo = mid + 1
        else:
            hi = mid
    if lo == 0:
        return range(0)
    num = left * 3 ** (lo - 1)
    if 5 * num < 2 * r * den:
        return range(0)
    p = num // den
    return range(max(r // 2 + 1, p), min(r, p + width) + 1)


def run(k, m, additive, exact):
    rng = random.Random(71235 * k + 9901 * m + 83 * additive)
    r = 1 << m
    cell_width = 1 << (k - m)
    if exact:
        tags = list(range(r))
        draws = cell_width
    else:
        tags = [(j * r + rng.randrange(r)) // 16 for j in range(16)]
        draws = 128
    width = (2 * k - 1).bit_length() ** 2
    records = []
    selected = {}
    selected_rows = {}
    site_lists = defaultdict(set)
    hist = Counter()
    same_cell_pairs = 0
    peak_mass_sum = 0
    missing = 0
    for tag in tags:
        left = (1 << k) + tag * cell_width
        local = Counter()
        for j in range(draws):
            offset = j if exact else rng.getrandbits(k - m)
            v = left + offset
            t, y = first_entry(v, m, 12 * k, additive)
            if (exact or j < 2) and (t, y) != direct(v, m, 12 * k, additive):
                raise RuntimeError("The accelerated first entrance disagrees with its literal trace.")
            if t is None:
                missing += 1
                continue
            local[t] += 1
            hist[t] += 1
            records.append((tag, t, y))
        same_cell_pairs += sum(n * (n - 1) for n in local.values())
        peak_mass_sum += max(local.values(), default=0)
        selected[tag] = sorted(local, key=lambda t: (-local[t], t))[:4]
        for t in selected[tag]:
            row = candidate(left, m, t, width)
            selected_rows[tag, t] = row
            for y in row:
                site_lists[y].add(t)
    selected_hits = sum(t in selected[tag] for tag, t, _ in records)
    covered_hits = sum(
        t in selected[tag] and y in selected_rows[tag, t] for tag, t, y in records
    )
    lifted_hits = sum(t in site_lists.get(y, ()) for _, t, y in records)
    incidence = sum(map(len, site_lists.values()))
    if covered_hits > lifted_hits or incidence > (width + 1) * sum(map(len, selected.values())):
        raise RuntimeError("The per-cell clock to site-list incidence bound failed.")
    total = len(tags) * draws
    if len(records) + missing != total:
        raise RuntimeError("Missing entrances did not partition the sample.")
    return dict(
        mode="complete" if exact else "stratified",
        k=k, m=m, d=additive, cells=len(tags), starts=total, missing=missing,
        within_cell_equal_finite_clock_ordered_pairs=same_cell_pairs,
        all_within_cell_distinct_draw_ordered_pairs=len(tags)*draws*(draws-1),
        unrestricted_equal_finite_clock_ordered_pairs=sum(n*(n-1) for n in hist.values()),
        all_distinct_draw_ordered_pairs=total*(total-1),
        maximum_atom_counts_summed=peak_mass_sum, top_four_list_hits=selected_hits,
        top_four_hits_covered_by_own_row=covered_hits,
        hits_in_union_of_lifted_site_lists=lifted_hits, lifted_site_clock_count=incidence,
    )


def uniform_safe_cutoff():
    # 3^5 < 2^8 proves gamma < 5. The chosen m is the cube root of k.
    k, m = 4096, 16
    if not 3**5 < 2**8:
        raise RuntimeError("The drift clock upper bound failed.")
    last_clock = 5 * (k - m) + 64 * (2 * k - 1).bit_length()
    residual = 6 * k - last_clock
    distances = {1: 0}
    maximum = 0
    maximizer = None
    for start in range((1 << (m - 1)) + 1, (1 << m) + 1):
        value = start
        path = []
        while value not in distances and len(path) <= residual:
            path.append(value)
            value = step(value, 1)
        if value not in distances:
            raise RuntimeError("The complete low cutoff did not finish by the budget.")
        distance = distances[value]
        for vertex in reversed(path):
            distance += 1
            distances[vertex] = distance
        if distances[start] > maximum:
            maximum, maximizer = distances[start], start
    if max(maximum, m // 3 + 1) > residual:
        raise RuntimeError("The post-burn first-1 certificate exceeds its remaining time.")
    return dict(k=k, m=m, cutoff=1 << m, cells=1 << m, low_sites=1 << (m - 1),
                drift_band_upper_bound=last_clock, minimum_residual=residual,
                maximum_first_one=maximum, first_maximizer=maximizer,
                unsafe_clock_count_in_every_cell=0)


def main():
    rows = []
    for d in (1, 5, 7, 13, 61):
        for k, m in ((12, 4), (14, 6)):
            rows.append(run(k, m, d, True))
        for k, m in ((64, 8), (256, 32), (1024, 128)):
            rows.append(run(k, m, d, False))
    result = dict(clock_lists=rows, complete_low_cutoff=uniform_safe_cutoff())
    Path(__file__).with_suffix(".json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(f"Checked {len(rows)} parameter sets and {sum(r['starts'] for r in rows)} starts.")


if __name__ == "__main__":
    main()
