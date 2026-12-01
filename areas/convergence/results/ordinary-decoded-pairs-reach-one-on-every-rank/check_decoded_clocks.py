"""Rebuild the finite decoded first-visit and weighted-merger checks."""
from __future__ import annotations

import json
import random
from decimal import Decimal, localcontext
from pathlib import Path


def check(condition, message):
    if not condition:
        raise ValueError(message)


def step(value, addend=1):
    return (3 * value + addend) // 2 if value % 2 else value // 2


def modulus(rank):
    size = rank.bit_length()
    limit = max(1, 4 * rank // (size * size.bit_length()))
    return 1 << (limit.bit_length() - 1)


def square_root_modulus(rank):
    if rank < 16:
        return 1
    with localcontext() as context:
        context.prec = 60
        size = Decimal(rank)
        threshold = (size * size.ln()).sqrt() * size.ln().ln()
        q = 1
        while q < threshold:
            q *= 2
        check(q / 2 < threshold - Decimal("1e-40") < threshold + Decimal("1e-40") < q,
              "Threshold needs higher precision near a power of two")
        return q


def first_one(value, deadline, addend=1):
    odds = 0
    for elapsed in range(deadline + 1):
        if value == 1:
            return elapsed, odds
        odds += value % 2
        value = step(value, addend)
    return None


BITS = 12
BLOCK = 1 << BITS


def jumps():
    table = []
    for residue in range(BLOCK):
        value = residue
        odds = 0
        for _ in range(BITS):
            odds += value % 2
            value = step(value)
        table.append((3**odds, value, odds))
    return table


def fast_first_one(value, deadline, table):
    elapsed = odds = 0
    while elapsed < deadline and value != 1:
        if value > BLOCK and deadline - elapsed >= BITS:
            slope, intercept, extra = table[value % BLOCK]
            value = slope * (value >> BITS) + intercept
            elapsed += BITS
            odds += extra
        else:
            odds += value % 2
            value = step(value)
            elapsed += 1
    return (elapsed, odds) if value == 1 else None


def stratified(rank, count):
    base = 1 << rank
    check(base % count == 0, "Strata must have equal sizes")
    width = base // count
    generator = random.Random(20261201 + rank)
    for index in range(count):
        yield base + index * width + generator.randrange(width)


def both_weighted_never_meet(upper_record, lower_record, gap):
    upper_time, upper_odds = upper_record
    lower_time, lower_odds = lower_record
    lag = upper_time - lower_time
    return lag % 2 != 0 or gap + upper_odds - lower_odds != lag // 2


def literal_weighted_never_meet(upper, lower, gap, deadline):
    difference = gap
    for _ in range(deadline + 1):
        if upper == lower and difference == 0:
            return False
        difference += upper % 2 - lower % 2
        upper, lower = step(upper), step(lower)
    return True


def median(values):
    ordered = sorted(values)
    return ordered[len(ordered) // 2] if ordered else None


def positive_row(rank, count, q, table):
    powers = [3**gap for gap in range(q)]
    exact = count == 1 << rank
    inputs = range(1 << rank, 2 << rank) if exact else stratified(rank, count)
    both = large_gap = diagonal = diagnostic = never_diagnostic = 0
    positive_never_lags = []
    for index, upper in enumerate(inputs):
        gap = upper % q
        lower = 1 + (upper - 1) // powers[gap]
        upper_record = fast_first_one(upper, 6 * rank, table)
        lower_record = fast_first_one(lower, 6 * rank, table)
        audit = exact or index < 2
        if audit:
            check(upper_record == first_one(upper, 6 * rank), "Upper clock mismatch")
            check(lower_record == first_one(lower, 6 * rank), "Lower clock mismatch")
        diagonal += upper == lower
        large_gap += 4 * gap >= q
        if upper_record is None or lower_record is None:
            continue
        both += 1
        permanent = both_weighted_never_meet(upper_record, lower_record, gap)
        if audit:
            deadline = max(upper_record[0], lower_record[0]) + 2
            direct = literal_weighted_never_meet(upper, lower, gap, deadline)
            check(permanent == direct, "Weighted classification mismatch")
        upper_error = 1000 * upper_record[0] - 4819 * rank
        lower_error = 1000 * lower_record[0] - 4819 * rank + 7638 * gap
        if 4 * gap < q or max(upper_error**2, lower_error**2) > 12000**2 * rank:
            continue
        diagnostic += 1
        never_diagnostic += permanent
        lag = upper_record[0] - lower_record[0]
        if lag > 0 and permanent:
            positive_never_lags.append(lag)
    return {
        "rank": rank, "modulus": q, "count": count, "complete": exact,
        "diagonal": diagonal, "gap_at_least_q_over_4": large_gap,
        "both_first_one_by_6j": both, "clock_diagnostic": diagnostic,
        "diagnostic_and_never_weighted_merge": never_diagnostic,
        "diagnostic_and_never_weighted_merge_and_positive_lag": len(positive_never_lags),
        "median_positive_lag_in_last_class_upper_middle": median(positive_never_lags),
    }


def trace(value, addend, deadline):
    seen = set()
    for _ in range(deadline + 1):
        seen.add(value)
        value = step(value, addend)
    return seen


def control_row(rank, addend):
    q = modulus(rank)
    distinct_divisibility = both = misses = scaled_target = scaled_nonmerger = 0
    for upper in range(1 << rank, 2 << rank):
        lower = 1 + (upper - 1) // 3 ** (upper % q)
        left = trace(upper, addend, 6 * rank)
        right = trace(lower, addend, 6 * rank)
        disjoint = left.isdisjoint(right)
        both += 1 in left and 1 in right
        misses += disjoint
        if upper % addend == 0 and lower % addend == 0:
            top = first_one(upper // addend, 6 * rank)
            bottom = first_one(lower // addend, 6 * rank)
            scaled = top is not None and bottom is not None
            check(scaled == (addend in left and addend in right), "Scaled target mismatch")
            if scaled and upper != lower:
                scaled_target += 1
                scaled_nonmerger += both_weighted_never_meet(top, bottom, upper % q)
        if (upper % addend == 0) != (lower % addend == 0):
            distinct_divisibility += 1
            check(disjoint, "An opposite-divisibility control met")
    check(distinct_divisibility > 0, "No permanent control witness")
    return {"rank": rank, "addend": addend, "count": 1 << rank,
            "both_first_one_by_6j": both, "true_misses_by_6j": misses,
            "permanently_disjoint_by_divisibility": distinct_divisibility,
            "distinct_in_dN_both_visit_d_by_6j": scaled_target,
            "of_which_never_weighted_merge": scaled_nonmerger}


def main():
    table = jumps()
    inputs = [(12, 4096), (16, 65536), (128, 256), (512, 256), (2048, 256), (8192, 256)]
    result = {
        "positive_shortcut": [positive_row(rank, count, modulus(rank), table)
                              for rank, count in inputs],
        "square_root_modulus": [positive_row(rank, count, square_root_modulus(rank), table)
                                for rank, count in inputs if rank >= 128],
        "control_shortcuts": [control_row(12, d) for d in (5, 7, 13, 61)],
        "sample_seed": "20261201 + rank, one per equal contiguous stratum; controls complete",
        "diagnostic": "4g>=q and each integer error from the README clock centers <=12 sqrt(j)",
    }
    path = Path(__file__).with_suffix(".json")
    path.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {path.name} with {len(inputs) + 4} positive rows and 4 control rows.")


if __name__ == "__main__":
    main()
