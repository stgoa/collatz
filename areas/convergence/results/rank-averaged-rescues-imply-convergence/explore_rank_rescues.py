"""Enumerate finite adjacent-pair rescue fractions with equal conditional rank weights."""
from fractions import Fraction
import json
from pathlib import Path


def first_visits(seed, budget):
    state = seed
    visits = {}
    for clock in range(budget + 1):
        if state in visits:
            break
        visits[state] = clock
        state = (3 * state + 1) // 2 if state % 2 else state // 2
    return visits


def measure_rank(rank, widths):
    left = 1 << rank
    baseline = 12 * rank
    budget = baseline + max(widths)
    early_survivors = 0
    misses = 0
    rescued = dict.fromkeys(widths, 0)
    first = first_visits(left, budget)
    for seed in range(left, 2 * left):
        second = first_visits(seed + 1, budget)
        deadlines = (max(t, second[state]) for state, t in first.items() if state in second)
        meeting = min(deadlines, default=budget + 1)
        first = second
        if meeting <= rank:
            continue
        early_survivors += 1
        if meeting <= baseline:
            continue
        misses += 1
        for width in widths:
            rescued[width] += meeting <= baseline + width
    return {"k": rank, "pairs": left, "early_survivors": early_survivors,
            "misses_through_12k": misses, "rescued_within_width": rescued}


def measure_block(start):
    widths = (1, start // 2, start)
    rows = [measure_rank(k, widths) for k in range(start, 2 * start)]
    mass = sum(Fraction(row["misses_through_12k"], row["early_survivors"]) for row in rows)
    rescued = {}
    for width in widths:
        rescued_mass = sum(Fraction(row["rescued_within_width"][width], row["early_survivors"])
                           for row in rows)
        rescued[width] = {"sum_of_conditional_rescue_probabilities": str(rescued_mass),
                          "share_of_misses": str(rescued_mass / mass) if mass else None}
    return {"K": start, "sum_of_conditional_miss_probabilities": str(mass),
            "extensions": rescued, "ranks": rows}


if __name__ == "__main__":
    report = {"map": "positive shortcut 3x+1", "clocks": "independent and inclusive",
              "selection": "uniform in each shell, conditioned on disjointness through k",
              "blocks": [measure_block(start) for start in (4, 8)]}
    Path(__file__).with_suffix(".json").write_text(json.dumps(report, indent=2) + "\n")
