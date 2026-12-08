"""Replay the two landing clocks and bounded strict records on the positive controls."""

import json
from math import isqrt
from pathlib import Path


def require(test, message):
    if not test:
        raise ValueError(message)


def valuation(n):
    return (n & -n).bit_length() - 1


def ordinary(n, d, budget):
    path = [n]
    for _ in range(budget):
        n = 3 * n + d if n % 2 else n // 2
        path.append(n)
    return path


def shortcut_arrival(n, d, cutoff, budget):
    elapsed = 0
    for steps in range(budget + 1):
        if n <= cutoff:
            return n, elapsed, steps
        if n % 2:
            n = (3 * n + d) // 2
            elapsed += 2
        else:
            n //= 2
            elapsed += 1
        if elapsed > budget:
            break
    return None


def odd_arrival(n, d, cutoff, ordinary_limit):
    initial = valuation(n)
    n >>= initial
    shortcuts = initial
    elapsed = initial
    while elapsed <= ordinary_limit:
        if n <= cutoff:
            return n, elapsed, shortcuts
        expanded = 3 * n + d
        e = valuation(expanded)
        n = expanded >> e
        shortcuts += e
        elapsed += e + 1
    return None


def norm_marks(low, high):
    norms = {a * a + b * b for a in range(isqrt(high) + 1)
             for b in range(isqrt(high - a * a) + 1)}
    return {v for v in norms if low <= v <= high and v % 2 and v % 3}


def tail_record(path, marks):
    """Require the witness to beat the initial physical site and all earlier odds."""
    running = path[0]
    for t, v in enumerate(path[1:], 1):
        if v % 2:
            if v in marks and v < running:
                return t, v
            running = min(running, v)
    return None


def replay(d, cutoff):
    source_low, source_high = 256, 512
    budget = 64
    marks = norm_marks(cutoff // 8, cutoff)
    counts = dict.fromkeys((
        "sources", "odd_part_below_twice_cutoff", "physical_landings_by_budget",
        "even_physical_landings", "odd_landing_after_physical_budget",
        "no_physical_landing_by_budget", "record_by_residual_budget",
        "record_only_with_fresh_budget",
    ), 0)
    witnesses = {}
    for n in range(source_low, source_high):
        counts["sources"] += 1
        e = valuation(n)
        odd_start = n >> e
        counts["odd_part_below_twice_cutoff"] += odd_start < 2 * cutoff
        path = ordinary(n, d, budget)
        require(path[e] == odd_start and all(z % 2 == 0 for z in path[:e]),
                "initial even stripping")
        literal_time = next((t for t, v in enumerate(path) if v <= cutoff), None)
        landing = shortcut_arrival(n, d, cutoff, budget)
        require((landing is None) == (literal_time is None), "physical cutoff presence")
        # The run of halvings after a physical landing takes at most floor(log2 R).
        odd = odd_arrival(n, d, cutoff, budget + cutoff.bit_length() - 1)
        projected = None
        if odd is not None:
            p, odd_time, odd_shortcuts = odd
            lift = (cutoff // p).bit_length() - 1
            y = p << lift
            require(cutoff < 2 * y <= 2 * cutoff, "unique dyadic lift")
            if odd_time - lift <= budget:
                projected = y, odd_time - lift, odd_shortcuts - lift
        require(landing == projected, "stopped odd/physical law with both clocks")
        if landing is None:
            counts["no_physical_landing_by_budget"] += 1
            continue
        y, elapsed, shortcuts = landing
        require(elapsed == literal_time and path[elapsed] == y, "literal entry")
        require(shortcuts + sum(v % 2 for v in path[:elapsed]) == elapsed,
                "ordinary elapsed vs shortcut odd departures")
        counts["physical_landings_by_budget"] += 1
        counts["even_physical_landings"] += y % 2 == 0
        counts["odd_landing_after_physical_budget"] += odd[1] > budget
        if odd_start >= 2 * cutoff:
            stripped = shortcut_arrival(odd_start, d, cutoff, budget - e)
            require(stripped is not None and stripped == (y, elapsed - e, shortcuts - e),
                    "retained odd octave clock after stripping")
        tail = ordinary(y, d, budget)
        residual = budget - elapsed
        local = tail_record(tail[:residual + 1], marks)
        fresh = tail_record(tail, marks)
        # Literal full-history search uses the original odd prefix for every record.
        global_hit = None
        for t in range(elapsed + 1, budget + 1):
            v = path[t]
            if v in marks and v < y and all(v < earlier for earlier in path[:t]
                                            if earlier % 2):
                global_hit = t, v
                break
        expected = None if local is None else (elapsed + local[0], local[1])
        require(expected == global_hit, "global odd record and inherited deadline")
        if local is not None:
            counts["record_by_residual_budget"] += 1
            if "global_record" not in witnesses:
                witnesses["global_record"] = [n, odd_start, y, odd[0], elapsed, *global_hit]
        elif fresh is not None:
            counts["record_only_with_fresh_budget"] += 1
            if "fresh_clock_only" not in witnesses:
                witnesses["fresh_clock_only"] = [n, y, elapsed, fresh[0], fresh[1]]
    return {"d": d, "cutoff": cutoff, "counts": counts, "witnesses": witnesses}


def main():
    rows = [replay(d, cutoff) for d in (1, 5, 7, 13, 61) for cutoff in (32, 64, 128)]
    for column in ("no_physical_landing_by_budget", "even_physical_landings",
                   "record_by_residual_budget", "record_only_with_fresh_budget"):
        require(any(row["counts"][column] for row in rows), "unexercised case: " + column)
    receipt = {"source_integers": "[256,512)", "ordinary_budget": 64,
               "marks": "odd sums of two squares, coprime to 3, in [R/8,R]",
               "rows": rows}
    Path(__file__).with_suffix(".json").write_text(
        json.dumps(receipt, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
