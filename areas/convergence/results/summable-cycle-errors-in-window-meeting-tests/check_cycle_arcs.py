"""Exact physical cycle-arc costs and single-site deficits on small complete windows."""
import json
from collections import Counter
from fractions import Fraction
from pathlib import Path


def check(condition, message):
    if not condition:
        raise ValueError(message)


def step(n, addend):
    return (3 * n + addend) // 2 if n % 2 else n // 2


def orbit_record(start, addend, deadline):
    order = []
    clock = {}
    n = start
    while n not in clock:
        check(len(order) < 25000, "finite orbit closure not certified")
        clock[n] = len(order)
        order.append(n)
        n = step(n, addend)
    entry = clock[n]
    cycle = order[entry:]
    check(step(cycle[-1], addend) == cycle[0], "incorrect cycle closure")
    period = len(cycle)
    trace = frozenset(order[:deadline + 1])
    touched = max(0, min(period, deadline - entry + 1))
    check(len(trace.intersection(cycle)) == touched, "incorrect circular segment size")
    charge = Fraction(touched - 1, period) if 1 <= touched < period else Fraction(0)
    return trace, min(cycle), period, touched, charge


def exact(value):
    return [value.numerator, value.denominator]


def census(k, addend):
    left = 2 ** k
    width = 2 ** (k // 2)
    deadline = 12 * k
    records = [orbit_record(n, addend, deadline)
               for n in range(left, 2 * left + width - 1)]
    sum_charge = Fraction(0)
    sum_misses = 0
    sum_deficit = 0
    sum_phase = 0
    phase_weight = Fraction(0)
    for anchor in range(left):
        window = records[anchor:anchor + width]
        visits = Counter(v for trace, *_ in window for v in trace)
        deficit = width - max(visits.values())
        charge = sum((row[4] for row in window), Fraction(0))
        misses = 0
        for i, (first, component, period, first_touched, _) in enumerate(window):
            for second, other_component, _, second_touched, _ in window[i + 1:]:
                if first.isdisjoint(second):
                    misses += 2
                    if component == other_component and first_touched and second_touched:
                        sum_phase += 2
                        phase_weight += 2 * min(1, Fraction(k, period))
        check(max(0, deficit - charge) ** 2 <= misses,
              "single-site deficit exceeds cycle-corrected forest bound")
        check(misses <= width ** 2 - (width - deficit) ** 2,
              "single-site capture bound failed")
        sum_charge += charge
        sum_deficit += deficit
        sum_misses += misses
    return {
        "rank": k, "addend": addend, "width": width, "deadline": deadline,
        "one_arm_denominator": left * width,
        "two_arm_denominator": left * width ** 2,
        "trace_cycle_cost_sum": exact(sum_charge),
        "best_site_misses": sum_deficit,
        "ordered_pair_misses": sum_misses,
        "ordered_same_cycle_misses_with_both_cycle_entrances": sum_phase,
        "ordered_same_cycle_miss_weight_sum_exponent_one": exact(phase_weight),
    }


def main():
    rows = [census(k, d) for k in (6, 8) for d in (1, 5, 7, 13, 61)]
    # This actual cycle produces three proper arcs, each of one edge in three.
    cycle = [1, 4, 2]
    records = [orbit_record(n, 5, 1) for n in cycle]
    check(all(row[4] == Fraction(1, 3) for row in records), "incorrect control cost")
    check(all(a[0] & b[0] for a in records for b in records), "control pair failed")
    check(not set.intersection(*(set(row[0]) for row in records)), "control common site")
    result = {"fraction_encoding": "[numerator, denominator]",
              "complete_positive_integer_shortcut_shells": rows,
              "three_site_control": {"addend": 5, "cycle": cycle, "deadline": 1,
                                     "mean_cost": exact(Fraction(1, 3)),
                                     "ordered_misses": 0, "single_site_deficit": 1}}
    output = json.dumps(result, indent=2) + "\n"
    Path(__file__).with_suffix(".json").write_text(output, encoding="utf-8")
    print(output, end="")


if __name__ == "__main__":
    main()
