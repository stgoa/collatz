"""Recompute finite square, affine-shift, survivor and control checks."""

from itertools import combinations
import json
from math import isqrt, prod
from pathlib import Path


HERE = Path(__file__).resolve().parent


def require(condition, message):
    if not condition:
        raise ValueError(message)


def trace(seed, offset, horizon, additive):
    states = [seed + offset]
    recorded = []
    positions = []
    denominator = 3**horizon
    for clock in range(1, horizon + 1):
        value = states[-1]
        if value % 2:
            positions.append(clock - 1)
            value = 3 * value + additive
        states.append(value // 2)
        if positions and positions[-1] == clock - 1:
            grade = len(positions)
            shift = denominator * offset + additive * sum(
                2**b * 3**(horizon - count)
                for count, b in enumerate(positions, start=1)
            )
            require(2**clock * denominator * states[-1] ==
                    3**grade * (denominator * seed + shift), 'affine shift')
            require(states[-1] % 3 == (2 * additive) % 3, 'odd-step residue')
            require(shift <= (1 + additive) * 6**horizon, 'shift size')
            require(not recorded or shift > recorded[-1][3], 'successive odd outputs')
            recorded.append((states[-1], grade, clock, shift))
    return states, recorded


def square(value):
    return isqrt(value)**2 == value


def rank(records, allowed_relations):
    # Enumerate exact products, including the empty relation. No factorization needed.
    subsets = [(1, 0)]
    for value, grade, clock, _ in records:
        bits = (grade % 2) + 2 * (clock % 2) + 4
        subsets.extend([(product * value, flags ^ bits) for product, flags in subsets])
    relations = [flags for product, flags in subsets if square(product)]
    require(len(relations) == len(set(relations)), 'relation parity map injectivity')
    require(len(relations) <= 2**allowed_relations, 'squareclass rank defect')
    require(len(relations) & (len(relations) - 1) == 0, 'dimension of relation space')
    return len(records) - (len(relations).bit_length() - 1), len(subsets)


def polynomial_checks():
    tested = 0
    for shifts_count in (2, 4, 6):
        for shifts in combinations(range(9), shifts_count):
            horizon = (8 * shifts_count * max(shifts)) ** (shifts_count + 1)
            for value in (horizon + 1, horizon + 2, 2 * horizon, horizon**2 + 1):
                require(not square(prod(value + h for h in shifts)), 'large shifted product')
                tested += 1
    # A genuine small square shows why a height threshold is needed.
    require(square((12 + 0) * (12 + 15)), 'small square control')
    return tested


def compare_shifts():
    rows = []
    for additive in (1, 5, 7, 13, 61):
        survivor_pairs = shared_shifts = 0
        for horizon in range(1, 10):
            for seed in range(1, 257):
                first, records = trace(seed, 0, horizon, additive)
                second, others = trace(seed, 1, horizon, additive)
                overlaps = set(first).intersection(second)
                common_shifts = {r[3] for r in records} & {r[3] for r in others}
                if not overlaps:
                    survivor_pairs += 1
                    require(not common_shifts, 'equal shifts on disjoint traces')
                shared_shifts += len(common_shifts)
        rows.append(dict(additive=additive, survivor_pairs=survivor_pairs,
                         cross_arm_equal_shifts=shared_shifts))
    return rows


def large_seed_checks():
    rows = []
    for additive in (1, 5, 7, 13, 61):
        pairs = subsets = nondescents = single_traces = 0
        largest_rank = 0
        for horizon in (3, 5, 7):
            shift_limit = (1 + additive) * 6**horizon
            cutoff = (16 * horizon * shift_limit) ** (2 * horizon + 1)
            if additive == 1:
                cutoff = max(cutoff, 2**(24 * horizon**2))
            base = 2**cutoff.bit_length()
            for offset in (1, 3, 5, 7, 11, 15, 21, 23, 29, 31):
                seed = base + offset
                first, records = trace(seed, 0, horizon, additive)
                second, others = trace(seed, 1, horizon, additive)
                limit = 2 if additive % 3 == 1 else 3
                for trajectory in (records, others):
                    attained, tested = rank(trajectory, limit)
                    require(attained >= len(trajectory) - limit, 'single rank lower bound')
                    subsets += tested
                    single_traces += 1
                if additive == 1 and first[-1] >= seed:
                    require(3**len(records) >= 2**horizon, 'nondescending grade')
                    nondescents += 1
                if set(first).isdisjoint(second):
                    attained, tested = rank(records + others, limit)
                    largest_rank = max(largest_rank, attained)
                    subsets += tested
                    pairs += 1
        rows.append(dict(additive=additive, large_single_traces=single_traces,
                         large_survivor_pairs=pairs, tested_subsets=subsets,
                         maximum_joint_rank=largest_rank, endpoint_nondescents=nondescents))
    return rows


def actual_control_cycles():
    rows = []
    for additive, seed in ((1, 1), (5, 19), (7, 5), (13, 1), (61, 235)):
        states = trace(seed, 0, 300, additive)[0]
        period = next((k for k in range(1, len(states)) if states[k] == seed), None)
        require(period is not None, 'control seed is periodic')
        rows.append(dict(additive=additive, cycle_seed=seed, shortcut_period=period,
                         maximum=max(states[:period])))
    return rows


if __name__ == '__main__':
    receipt = dict(shifted_product_checks=polynomial_checks(), small_pairs=compare_shifts(),
                   large_seeds=large_seed_checks(), cycles=actual_control_cycles())
    output = HERE / 'check_squareclass_rank.json'
    output.write_text(json.dumps(receipt, indent=2, sort_keys=True) + '\n')
    print('All finite squareclass checks passed.')
