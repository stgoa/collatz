"""Finite first-landing and marked-subsequence checks in ordinary Collatz clocks."""

import json
from collections import Counter
from fractions import Fraction
from math import isqrt
from pathlib import Path


LIMIT = 256
DEADLINE = 64
CUTOFFS = tuple(2**j for j in range(8, -1, -1))


def check(test, message):
    if not test:
        raise ValueError(message)


def odd_records(start, d, deadline):
    records = [(0, start)]
    time = 0
    x = start
    while time < deadline:
        total = 3*x + d
        exponent = (total & -total).bit_length() - 1
        time += 1 + exponent
        x = total >> exponent
        if time <= deadline:
            records.append((time, x))
    return records


def ordinary_records(start, d, deadline):
    records = []
    x = start
    for t in range(deadline + 1):
        if x % 2:
            records.append((t, x))
            x = 3*x + d
        else:
            x //= 2
    return records


def longest_chain(records, marks, B):
    """Longest subsequence from the specified first site, with explicit witnesses."""
    times = [records[0]]
    chains = [[records[0]]]
    for entry in records[1:]:
        _, value = entry
        if value not in marks:
            continue
        candidates = [chain for (_, earlier), chain in zip(times, chains)
                      if earlier > B * value]
        if candidates:
            times.append(entry)
            chains.append(max(candidates, key=len) + [entry])
    return max(chains, key=len)


def attainable_depth(records, marks, B):
    # For each length, a larger last value can extend to every next site a
    # smaller one could use. Descend by length to consume each visit just once.
    best = [records[0][1]]
    for _, value in records[1:]:
        if value in marks:
            for length in range(len(best) - 1, -1, -1):
                if best[length] > B * value:
                    if length + 1 == len(best):
                        best.append(value)
                    else:
                        best[length + 1] = max(best[length + 1], value)
    return len(best) - 1


def level_spacing(B):
    q = 1
    while 2**(q - 1) < B:
        q += 1
    return q


def first_landings(records):
    landings = []
    idx = 0
    for cutoff in CUTOFFS:
        while idx < len(records) and records[idx][1] > cutoff:
            idx += 1
        if idx == len(records):
            break
        t, x = records[idx]
        check(0 < t <= DEADLINE and all(y > cutoff for _, y in records[:idx]), "first passage")
        landings.append((cutoff, t, x))
    return landings


def audit(d, name, marks, assign, source_traces):
    failures = set()
    for site in marks:
        k, B = assign(site)
        trace = odd_records(site, d, DEADLINE)
        literal = ordinary_records(site, d, DEADLINE)
        check(trace == literal, "target clock replay")
        chain = longest_chain(trace, marks, B)
        check(chain[0] == (0, site) and len(chain) - 1 == attainable_depth(literal, marks, B),
              "marked chain differs between enumerations")
        if len(chain) <= k:
            failures.add(site)

    counts = Counter()
    total = 0
    largest = {"source": None, "bad_landings": []}
    example = None
    for source, landings in source_traces:
        rows = [(r, t, a) for r, t, a in landings if 2*a > r and a in marks]
        check(all(t < u and r > s for (r, t, _), (s, u, _) in zip(rows, rows[1:])),
              "nesting of qualifying first landings")
        bad = [item for item in rows if item[2] in failures]
        total += len(bad)
        counts.update(a for _, _, a in bad)
        if bad:
            k, B = assign(bad[0][2])
            check(len(bad) <= k * level_spacing(B), "per-source packing at the earliest failure")
            if len(bad) > len(largest["bad_landings"]):
                largest = {"source": source, "bad_landings": bad, "all_landings": landings}
        # Replay the actual every-qth-witness chain, when enough marks occur.
        for i, (_, t, a) in enumerate(rows):
            k, B = assign(a)
            q = level_spacing(B)
            selected = rows[i:i + k*q + 1:q]
            if len(selected) == k + 1:
                check(a not in failures and selected[-1][1] - t <= DEADLINE, "chain deadline")
                check(all(u > B*v for (_, _, u), (_, _, v) in zip(selected, selected[1:])),
                      "factor not strict")
                if example is None:
                    example = {"source": source, "k": k, "B": B, "landings": selected}
    check(total == sum(counts.values()), "incidence count")
    return {"d": d, "marks": name, "marked_targets": len(marks), "failed_targets": len(failures),
            "witnessed_failed_targets": len(counts), "bad_source_target_incidences": total,
            "uniform_packing_bound": max(k * level_spacing(B) for k, B in map(assign, marks)),
            "maximum_actual_count": len(largest["bad_landings"]),
            "maximum_source_example": largest, "packed_chain_example": example}


def main():
    units = {a for a in range(1, LIMIT + 1, 2) if a % 3}
    gaussian = {a*a + b*b for a in range(isqrt(LIMIT) + 1)
                for b in range(isqrt(LIMIT - a*a) + 1)} & units
    primes = {a for a in units if a > 1 and all(a % p for p in range(2, isqrt(a) + 1))}
    samples = []
    for d in (1, 5, 7, 13, 61):
        source_traces = []
        for source in range(2*LIMIT + 1, 8*LIMIT, 2):
            records = odd_records(source, d, DEADLINE)
            check(records == ordinary_records(source, d, DEADLINE), "source clock replay")
            source_traces.append((source, first_landings(records)))
        samples.append(audit(d, "all odd units; k=2 B=2", units,
                             lambda a: (2, 2), source_traces))
        if d == 1:
            samples.append(audit(d, "Gaussian odd units; k=2 B=1", gaussian,
                                 lambda a: (2, 1), source_traces))
            samples.append(audit(d, "primes except 2,3; k=2 B=3", primes,
                                 lambda a: (2, 3), source_traces))
            samples.append(audit(d, "all odd units; (k,B)=(4,1) if 1 mod 4, else (1,8)",
                                 units, lambda a: (4, 1) if a % 4 == 1 else (1, 8),
                                 source_traces))

    interval = {a for a in units if a <= 3**4}
    for a in interval:
        check(len(longest_chain(odd_records(a, 1, DEADLINE), interval, 3)) <= 4,
              "four strict factor-three drops in [1,81]")
    multiples = set(range(3, LIMIT + 1, 6))
    for a in multiples:
        check(all(y % 3 for _, y in odd_records(a, 1, DEADLINE)[1:]), "ternary nonunit hit")

    orbit = odd_records(37, 1, 21)
    check([y for _, y in orbit] == [37, 7, 11, 17, 13, 5, 1], "greedy example orbit")
    greedy = [orbit[0]]
    for t, y in orbit[1:]:
        if y in primes and greedy[-1][1] > 2*y:
            greedy.append((t, y))
    chain = longest_chain(orbit, primes, 2)
    check([y for _, y in greedy] == [37, 7] and
          [y for _, y in chain] == [37, 11, 5], "greedy versus a subsequence")
    receipt = {"source_interval": [2*LIMIT + 1, 8*LIMIT - 1], "odd_sources_per_map": 3*LIMIT,
               "ordinary_deadline": DEADLINE, "dyadic_cutoffs": CUTOFFS,
               "landing_rows": "[cutoff, ordinary time from source, actual odd landing]",
               "samples": samples,
               "sharp_interval": {"B": 3, "k": 4, "max_mark": 81, "marks": len(interval),
                                  "failed_reciprocal_sum": str(sum(Fraction(1, a) for a in interval))},
               "odd_multiples_of_three": {"tested": len(multiples), "positive_time_hits": 0},
               "greedy": {"marks": "odd primes except 3", "B": 2, "orbit": orbit,
                          "greedy_choices": greedy, "longest_chain": chain}}
    Path(__file__).with_suffix(".json").write_text(json.dumps(receipt, indent=2) + "\n")


if __name__ == "__main__":
    main()
