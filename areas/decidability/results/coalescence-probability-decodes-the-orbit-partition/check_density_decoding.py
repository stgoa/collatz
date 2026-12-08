"""Check finite odd-orbit models of the two basin-density decoders."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations
import json
from pathlib import Path


R, CUTOFF = 15, 63
ODDS = range(1, R + 1, 2)
UNITS = [u for u in ODDS if u % 3]


def check(condition, message):
    if not condition:
        raise ValueError(message)


def next_odd(x, d):
    n = 3 * x + d
    return n // (n & -n)


def orbit(start, d):
    """First-visit times through the first repeat, and the least cycle site."""
    times = {}
    x = start
    while x not in times:
        check(len(times) < 10_000, f"no certified return for {start}, d={d}")
        times[x] = len(times)
        x = next_odd(x, d)
    return times, min(y for y in times if times[y] >= times[x])


def three_parents(u, d):
    parents = []
    for e in range(1, 19):
        n = 2**e * u - d
        if n > 0 and n % 3 == 0 and n % 9 != 0:
            p = n // 3
            check(p % 2 == 1 and next_odd(p, d) == u, "invalid inverse edge")
            parents.append(p)
            if len(parents) == 3:
                return parents
    raise ValueError(f"fewer than three parents for {u}, d={d}")


def reading(count, size):
    """One dyadic approximation, with error strictly less than 1/(8 size)."""
    scale = 1 << (8 * size).bit_length()
    return Fraction(count * scale // size, scale)


def product_decoder(sample, units, parents, times, cycle, basin, landings):
    size = len(sample)
    joint_size = size * size
    cycle_counts = Counter(cycle.values())
    meeting_count = sum(n * n for n in cycle_counts.values())
    stop = reading(meeting_count, joint_size) - Fraction(1, 2 * joint_size)

    # On pairs with two finite landings, forgetting both initial paths
    # preserves membership in the same component.
    landed = Counter()
    for label, count in landings.items():
        if label is not None:
            landed[cycle[label]] += count
    reset_count = sum(n * n for n in landed.values())
    failures = landings[None]
    check(0 <= meeting_count - reset_count <= joint_size - (size - failures)**2,
          "two-landing reset exceeded the pairs with a failed landing")

    # Masks index actual visited sites. A prefix includes every visited site
    # when the target is missed, and excludes the target when it is hit.
    site_bit = {z: 1 << i for i, z in enumerate(basin)}
    full = {s: sum(site_bit[z] for z in times[s]) for s in sample}
    before = {}
    for a in units:
        before[a] = {
            s: sum(site_bit[z] for z, i in path.items() if i < path.get(a, len(path)))
            for s, path in times.items()
        }

    same = distinct = 0
    minimum_gap = joint_size
    for a, b in combinations(units, 2):
        yes = cycle[a] == cycle[b]
        private_x, private_y = set(), set()
        if yes:
            future = times[a].keys() | times[b].keys()
            available_a = [p for p in parents[a] if p not in future]
            available_b = [q for q in parents[b] if q not in future]
            check(available_a and available_b, "no incomparable private parents")
            private_x, private_y = basin[available_a[0]], basin[available_b[0]]
            check(private_x and private_y, "empty private rectangle")
        race_count = 0
        for x in sample:
            for y in sample:
                in_race = bool((before[a][x] & full[y]) or (full[x] & before[b][y]))
                pair_meets = cycle[x] == cycle[y]
                check(not in_race or pair_meets, "race without an actual meeting")
                if x in private_x and y in private_y:
                    check(pair_meets and not in_race, "private rectangle failed")
                race_count += int(in_race)
        if yes:
            gap = meeting_count - race_count
            check(gap >= len(private_x) * len(private_y), "positive race gap lost")
            minimum_gap = min(minimum_gap, gap)
            same += 1
        else:
            check(race_count == meeting_count, "disjoint case lost a meeting")
            distinct += 1
        check((Fraction(race_count, joint_size) > stop) != yes, "product decoder failed")
    return {
        "ordered_source_pairs": joint_size,
        "meeting_source_pairs": meeting_count,
        "meeting_pairs_with_two_finite_landings": reset_count,
        "tested_unit_pairs_same_distinct": [same, distinct],
        "least_positive_gap_in_pair_counts": minimum_gap,
    }


def run(d):
    product_units = sorted(set(UNITS) | {d})
    parents = {u: three_parents(u, d) for u in product_units}
    # Give every private parent an actual sample atom, even for the controls.
    sample = sorted(set(range(1, 258, 2)).union(*parents.values()))
    size = len(sample)
    traces = {s: orbit(s, d) for s in sample}
    times = {s: trace[0] for s, trace in traces.items()}
    cycle = {s: trace[1] for s, trace in traces.items()}
    basin = defaultdict(set)
    landings = Counter()
    for s, path in times.items():
        for x in path:
            basin[x].add(s)
        first = next((x for x in path if x <= CUTOFF), None)
        if first is not None:
            check(cycle[s] == cycle[first], "finite landing changed component")
        landings[first] += 1
    check(sum(landings.values()) == size, "incomplete landing partition")
    labels = list(range(1, CUTOFF + 1, 2))
    check(all(landings[u] >= 1 for u in labels if u % 3), "missing unit atom")
    gap = Fraction(1, size)
    directed_yes = component_yes = private_tests = outside_tests = 0
    references = sorted(set(ODDS) | {d})
    for v in references:
        mass = len(basin[v])
        stop = reading(mass, size) - gap / 2
        positive = sorted((times[b][v], b) for b in labels if v in times[b])
        check(sum(landings[b] for _, b in positive) == mass, "basin partition")
        reported = set()
        counted = 0
        for _, b in positive:
            if Fraction(counted, size) > stop:
                break
            reported.add(b)
            counted += landings[b]
        check(Fraction(counted, size) > stop, "positive search failed to stop")
        for u in ODDS:
            if u % 3:
                answer = u in reported
            else:
                answer = u == v or next_odd(u, d) in reported
            check(answer == (v in times[u]), "directed table disagrees")
            directed_yes += int(answer)

        component = {s for s in sample if cycle[s] == cycle[v]}
        stop = reading(len(component), size) - gap / 2
        for u in UNITS:
            true_meeting = bool(times[u].keys() & times[v].keys())
            negative = False
            for z in times[v]:
                before = {s for s, path in times.items()
                          if path.get(z, len(path)) < path.get(u, len(path))}
                negative |= Fraction(len(before), size) > stop
                if not true_meeting:
                    check(before == basin[z], "outside race differs from basin")
                    outside_tests += 1
                    continue
                z_path, _ = orbit(z, d)
                candidates = [p for p in parents[u] if p not in z_path
                              and p not in times[u]]
                check(bool(candidates), "no private noncyclic parent")
                private = basin[candidates[0]]
                check(bool(private) and private <= component - before,
                      "private parent failed to exclude a sample atom")
                private_tests += 1
            check(negative != true_meeting, "component decoder disagrees")
            component_yes += int(true_meeting)
    total_pairs = len(references) * len(UNITS)
    directed_pairs = len(references) * len(ODDS)
    check(0 < directed_yes < directed_pairs, "missing directed control")
    if d == 1:
        check(set(cycle.values()) == {1}, "unexpected 3x+1 sample cycle")
    else:
        check(0 < component_yes < total_pairs, "missing split-component control")
    product = product_decoder(sample, product_units, parents, times, cycle, basin, landings)
    if d != 1:
        check(all(product["tested_unit_pairs_same_distinct"]), "missing product control")
    return {
        "sample_size": size,
        "least_sites_of_sample_cycles": sorted(set(cycle.values())),
        "sampled_first_landing_failures": landings[None],
        "reference_sites": references,
        "directed_yes_no": [directed_yes, directed_pairs - directed_yes],
        "component_unit_yes_no": [component_yes, total_pairs - component_yes],
        "private_parent_exclusions": private_tests,
        "outside_component_races": outside_tests,
        "product_decoder": product,
    }


def main():
    result = {
        "measure": "uniform on odd seeds through 257 plus three unit parents per tested unit",
        "tested_odd_bound": R,
        "first_odd_landing_cutoff": CUTOFF,
        "controls": {str(d): run(d) for d in (1, 5, 7, 13, 61)},
    }
    receipt = Path(__file__).with_suffix(".json")
    receipt.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(f"Verified three finite mass decoders on {len(result['controls'])} maps.")


if __name__ == "__main__":
    main()
