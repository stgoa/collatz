"""Exact whole-shell calibration for the raw 3x+1 shortcut map. Outside CI."""

import json
from pathlib import Path


def step(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def make_core(height):
    core = {1, 2}
    for seed in range(1, height + 1):
        x = seed
        outside = set()
        while x not in core:
            if x in outside:
                raise ValueError(f"Unexpected cycle from {seed}")
            outside.add(x)
            x = step(x)
        core.update(outside)
    # A first entrance from an initial value >= 2 can occur at any state but 1.
    root_paths = {}
    for y in core - {1}:
        x = y
        arrivals = {x: 0}
        while x != 2:
            x = step(x)
            arrivals[x] = len(arrivals)
        root_paths[y] = arrivals
    costs = {}
    for y, left in root_paths.items():
        for z, right in root_paths.items():
            ancestor = next(x for x in left if x in right)
            costs[y, z] = (left[ancestor], right[ancestor])
    return core, costs


def trace(seed, k, limit, core):
    x = seed
    full = set()
    through_k = set()
    landing = None
    for t in range(limit + 1):
        if x in full:
            break
        full.add(x)
        if t <= k:
            through_k.add(x)
        if landing is None and x in core:
            landing = (x, limit - t)
        x = step(x)
    return through_k, full, landing


def census(k, core, costs):
    size, limit = 2**k, 12 * k
    left = trace(size, k, limit, core)
    survivors = 0
    entry_counts = [0, 0, 0]
    misses = [0, 0, 0]
    unequal_budgets_needed = 0
    for n in range(size, 2 * size):
        right = trace(n + 1, k, limit, core)
        if left[0].isdisjoint(right[0]):
            survivors += 1
            a, b = left[2], right[2]
            entries = int(a is not None) + int(b is not None)
            entry_counts[entries] += 1
            disjoint = left[1].isdisjoint(right[1])
            misses[entries] += disjoint
            if entries == 2:
                y, r = a
                z, s = b
                p, q = costs[y, z]
                in_budget = p <= r and q <= s
                if in_budget == disjoint:
                    raise ValueError(f"Ancestor prediction failed on pair {n},{n+1}")
                unequal_budgets_needed += in_budget and max(p, q) > min(r, s)
        left = right
    return {"k": k, "pairs": size, "steps_per_arm": limit,
            "unmet_at_k": survivors, "unmet_at_full_horizon": sum(misses),
            "survivors_by_number_entering_core": entry_counts,
            "full_misses_by_number_entering_core": misses,
            "survivors_needing_unequal_suffix_budgets": unequal_budgets_needed}


def main():
    height = 31
    core, costs = make_core(height)
    receipt = {"map": "raw 3x+1 shortcut", "height": height,
               "core_size": len(core), "core_maximum": max(core),
               "sample": "adjacent pairs (n,n+1), 2^k <= n < 2^(k+1)",
               "shells": [census(k, core, costs) for k in (19, 20, 22)]}
    output = json.dumps(receipt, indent=2) + "\n"
    Path(__file__).with_suffix(".json").write_text(output, encoding="utf-8")
    print(output, end="")


if __name__ == "__main__":
    main()
