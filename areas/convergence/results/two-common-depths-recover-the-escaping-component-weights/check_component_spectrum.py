"""Replay finite two-depth tests and, on 3x+1, sum complete small inverse layers."""
from fractions import Fraction
from functools import cache
from itertools import combinations, product
import json
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def odd_step(x, offset):
    value = 3 * x + offset
    twos = (value & -value).bit_length() - 1
    return value >> twos, twos


def path(x, offset, length):
    values = [x]
    divisions = [0]
    for _ in range(length):
        x, exponent = odd_step(x, offset)
        values.append(x)
        divisions.append(divisions[-1] + exponent)
    return values, divisions


@cache
def native_raw(depth, residue):
    """Raw 3x+1 weights depend only on the target modulo 3^depth."""
    if depth == 0:
        return Fraction(1)
    period = 2 * 3 ** (depth - 1)
    lower_modulus = 3 ** (depth - 1)
    total = Fraction()
    for exponent in range(1, period + 1):
        numerator = 2**exponent * residue - 1
        if numerator % 3 == 0:
            parent = (numerator // 3) % lower_modulus
            total += Fraction(3, 2**exponent) * native_raw(depth - 1, parent)
    return total / (1 - Fraction(1, 2**period))


def native_first(y, depth):
    raw = native_raw(depth, y % 3**depth)
    values, divisions = path(y, 1, depth)
    if y in values[1:]:
        lap = values.index(y, 1)
        raw -= Fraction(3**lap, 2**divisions[lap]) * native_raw(
            depth - lap, y % 3 ** (depth - lap)
        )
    return raw


def check_native_layers():
    """Independent enumeration omits only words with an exponent above the cap."""
    cap = 16
    cases = 0
    for y, depth in product((1, 5, 17, 35), range(1, 5)):
        frontier = [(y, 0)]
        for _ in range(depth):
            following = []
            for site, used in frontier:
                for exponent in range(1, cap + 1):
                    numerator = (site << exponent) - 1
                    if numerator % 3 == 0 and numerator // 3 != y:
                        following.append((numerator // 3, used + exponent))
            frontier = following
        enumerated = sum(Fraction(3**depth, 2**total) for _, total in frontier)
        unseen_bound = Fraction(depth * 3**depth, 2**cap)
        require(0 <= native_first(y, depth) - enumerated <= unseen_bound,
                "geometric cylinder sum disagrees with inverse-word enumeration")
        cases += 1
    return {"cases": cases, "exponent_cap": cap}


def masked_layers(targets, sources, offset, horizon):
    weights = {y: [Fraction()] * (horizon + 1) for y in targets}
    for source in sources:
        values, divisions = path(source, offset, horizon)
        seen = set()
        for age, (y, total) in enumerate(zip(values, divisions)):
            if y in weights and y not in seen:
                weights[y][age] += Fraction(3**age, 2**total)
            seen.add(y)
    return weights


def admissible_rows(targets, traces, scores, low_traces, earlier, later):
    """Enumerate tuples, testing intersections and the zero-residual charge."""
    spectrum = [Fraction()] * len(targets)
    selected_count = zero_charges = 0
    for size in range(1, len(targets) + 1):
        for group in combinations(targets, size):
            visited = set()
            for y in group:
                if visited.intersection(traces[y]):
                    break
                visited.update(traces[y])
            else:
                selected_count += 1
                spectrum[size - 1] = max(spectrum[size - 1], min(scores[y] for y in group))
                for values in low_traces:
                    hits = set(group).intersection(values)
                    require(len(hits) <= 1, "one seed reaches two disjoint traces")
                    charges = sum(y in values and values.index(y) == d
                                  for y in group for d in range(earlier, later + 1))
                    require(charges <= 1, "repeated zero-residual charge")
                    zero_charges += charges
    return spectrum, selected_count, zero_charges


def conflict_graph_spectrum(targets, traces, scores):
    # Decide intersection independently by testing the two physical clocks.
    conflicts = set()
    asynchronous = 0
    for a, b in combinations(targets, 2):
        clocks = [(i, j) for i, x in enumerate(traces[a])
                  for j, z in enumerate(traces[b]) if x == z]
        if clocks:
            conflicts.add((a, b))
            asynchronous += all(i != j for i, j in clocks)

    @cache
    def capacity(allowed):
        if not allowed:
            return 0
        pivot, *others = allowed
        compatible = tuple(y for y in others if (pivot, y) not in conflicts)
        return max(capacity(tuple(others)), 1 + capacity(compatible))

    output = [Fraction()] * len(targets)
    for threshold in sorted(set(scores.values())):
        eligible = tuple(y for y in targets if scores[y] >= threshold)
        for index in range(capacity(eligible)):
            output[index] = threshold
    return output, asynchronous


def check_rows(offset, scale, earlier, later, complete):
    targets = tuple(y for y in range(scale, (3 * scale + 1) // 2)
                    if y % 2 and y % 3)
    low_traces = [path(u, offset, later)[0] for u in range(1, 32, 2)]
    traces = {y: path(y, offset, later)[0] for y in targets}
    if complete:
        scores = {y: min(native_first(y, earlier), native_first(y, later)) / y
                  for y in targets}
    else:
        weights = masked_layers(targets, range(1, 1024, 2), offset, later)
        scores = {y: min(weights[y][earlier], weights[y][later]) / y for y in targets}
    ranks, tuples, charges = admissible_rows(
        targets, traces, scores, low_traces, earlier, later)
    independent, asynchronous = conflict_graph_spectrum(targets, traces, scores)
    require(ranks == independent, "two computations of the ordered rows disagree")
    return {"X": scale, "K": earlier, "J": later,
            "source_mask": "all positive odds" if complete else "positive odds <= 1023",
            "targets": list(targets), "nonzero_ranks": [str(r) for r in ranks if r],
            "admissible_tuples": tuples, "zero_residual_charges": charges,
            "asynchronous_only_intersections": asynchronous}


def check_cycle(offset, start, period):
    values, _ = path(start, offset, 2 * period)
    require(values[period] == start and len(set(values[:period])) == period,
            "control period differs")
    # Earlier and later positions on a common segment meet within its length.
    for i, j in product(range(period + 1), repeat=2):
        lower, higher = sorted((i, j))
        continuation = path(values[lower], offset, higher - lower)[0]
        require(continuation[-1] == values[higher], "shared-tail clock differs")
    return {"start": start, "period": period, "shared_tail_pairs": (period + 1)**2}


def main():
    fixtures = ((1, 1, 1), (5, 19, 3), (7, 5, 2), (13, 211, 5), (61, 235, 41))
    result = {"native_weight_crosscheck": check_native_layers(), "offsets": {}}
    for offset, start, period in fixtures:
        cases = [check_rows(offset, scale, earlier, later, offset == 1)
                 for scale, earlier, later in ((16, 2, 4), (25, 1, 3), (37, 2, 3))]
        cases.append(check_rows(offset, 16, 8, 9, False))
        result["offsets"][str(offset)] = {"cycle": check_cycle(offset, start, period),
                                           "rows": cases}
    all_rows = [case for fixture in result["offsets"].values() for case in fixture["rows"]]
    require(any(len(case["nonzero_ranks"]) >= 2 for case in all_rows), "second rank untested")
    require(any(case["asynchronous_only_intersections"] for case in all_rows),
            "no asynchronous witness")
    require(any(case["zero_residual_charges"] for case in all_rows), "zero-depth case untested")
    receipt = Path(__file__).with_suffix(".json")
    receipt.write_text(json.dumps(result, indent=2) + "\n")


if __name__ == "__main__":
    main()
