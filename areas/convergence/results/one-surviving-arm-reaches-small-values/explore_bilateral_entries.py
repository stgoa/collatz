"""Count one- and two-arm low entries on complete positive shortcut shells."""

import argparse
import json
import math
from pathlib import Path


def step(value, offset):
    return (3 * value + offset) // 2 if value % 2 else value // 2


def profile(seed, k, offset):
    """Initial and full visited sets, and minimum in the specified two-clock window."""
    path = []
    seen = {}
    value = seed
    while len(path) <= 12 * k and value not in seen:
        seen[value] = len(path)
        path.append(value)
        value = step(value, offset)
    first = set(path[:k + 1])
    full = set(path)
    observations = path[k:6 * k + 1]
    if len(path) <= 6 * k:
        cycle = path[seen[value]:]
        first_missing = max(k, len(path))
        count = 6 * k + 1 - first_missing
        if count >= len(cycle):
            observations.extend(cycle)
        else:
            start = (first_missing - len(path)) % len(cycle)
            observations.extend(cycle[(start + j) % len(cycle)] for j in range(count))
    return first, full, min(observations)


def literal_profile(seed, k, offset):
    path = [seed]
    for _ in range(12 * k):
        value = path[-1]
        path.append(value // 2 if value % 2 == 0 else (3 * value + offset) // 2)
    return set(path[:k + 1]), set(path), min(path[k:6 * k + 1])


def shell(k, offset):
    size = 2**k
    a_total = e_total = 0
    cutoffs = (math.isqrt(k), k)
    counts = {y: {"cutoff": y, "one_arm_misses_n": 0, "one_arm_misses_n_plus_one": 0,
                  "given_A_counts_0_1_2_enter": [0, 0, 0], "given_E_counts_0_1_2_enter": [0, 0, 0]}
              for y in cutoffs}
    left = profile(size, k, offset)
    for n in range(size, 2 * size):
        right = profile(n + 1, k, offset)
        if (n - size) % 4093 == 0 or n + 1 == 2 * size:
            if left != literal_profile(n, k, offset) or right != literal_profile(n + 1, k, offset):
                raise RuntimeError(f"literal replay failed at {offset=}, {k=}, {n=}")
        a = left[0].isdisjoint(right[0])
        e = a and left[1].isdisjoint(right[1])
        a_total += a
        e_total += e
        for y, row in counts.items():
            x_hit, y_hit = left[2] <= y, right[2] <= y
            row['one_arm_misses_n'] += not x_hit
            row['one_arm_misses_n_plus_one'] += not y_hit
            if a:
                row['given_A_counts_0_1_2_enter'][x_hit + y_hit] += 1
            if e:
                row['given_E_counts_0_1_2_enter'][x_hit + y_hit] += 1
        left = right
    for row in counts.values():
        if sum(row['given_A_counts_0_1_2_enter']) != a_total or sum(row['given_E_counts_0_1_2_enter']) != e_total:
            raise RuntimeError("marginal count mismatch")
    return {"k": k, "shell_size": size, "A_full_disjoint_through_k": a_total,
            "E_full_disjoint_through_12k": e_total, "cutoffs": list(counts.values())}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--shells', nargs='+', type=int, default=[12, 16, 18])
    parser.add_argument('--offsets', nargs='+', type=int, default=[1, 5, 7, 13, 61])
    parser.add_argument('--output', type=Path, default=Path(__file__).with_suffix('.json'))
    args = parser.parse_args()
    if min(args.shells) < 2 or any(d not in (1, 5, 7, 13, 61) for d in args.offsets):
        parser.error('choose shells ≥2 and one of the five supported odd addends')
    rows = {}
    for offset in args.offsets:
        for n in range(256, 513):
            if profile(n, 8, offset) != literal_profile(n, 8, offset):
                raise RuntimeError(f"small complete replay failed at {offset=}, {n=}")
        rows[str(offset)] = [shell(k, offset) for k in args.shells]
    args.output.write_text(json.dumps(rows, indent=2) + '\n')


if __name__ == '__main__':
    main()
