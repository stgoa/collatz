"""Exact reciprocal-weighted maxima on finite ordinary Collatz windows."""

from collections import Counter
from fractions import Fraction
import json
from math import gcd
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def window_end(x):
    target = x ** 1001
    low, high = x, 2 * x
    while high ** 1000 <= target:
        high *= 2
    while high - low > 1:
        middle = (low + high) // 2
        if middle ** 1000 <= target:
            low = middle
        else:
            high = middle
    require(low ** 1000 <= target < (low + 1) ** 1000, "window boundary")
    return low


def trace(start, d, gate, deadline):
    seen = set()
    n = start
    for time in range(deadline + 1):
        if n == 1:
            seen.add(1)
            stop = "one"
            break
        if n in seen:
            stop = "repeat"
            break
        seen.add(n)
        if time == deadline:
            stop = "deadline"
            break
        n = 3 * n + d if n % 2 else n // 2
    return {n for n in seen if n >= gate}, stop, time


def replay(start, d, gate, deadline):
    """Expand shortcut words into ordinary states and truncate the full list."""
    path = [start]
    while len(path) <= deadline:
        n = path[-1]
        if n % 2:
            path.extend((3 * n + d, (3 * n + d) // 2))
        else:
            path.append(n // 2)
    first = {}
    for time, n in enumerate(path[:deadline + 1]):
        if n == 1:
            first[n] = time
            return {v for v in first if v >= gate}, "one", time
        if n in first:
            return {v for v in first if v >= gate}, "repeat", time
        first[n] = time
    return {v for v in first if v >= gate}, "deadline", deadline


def exact_score(mask, weights, total):
    selected = [i for i in range(len(weights)) if (mask >> i) & 1]
    weight = sum(weights[i] for i in selected)
    return {
        "support_count": len(selected),
        "support_mask_hex": format(mask, "x"),
        "probability_billionths_floor": 10 ** 9 * weight // total,
    }


def census(x, d, weights):
    gate = (x.bit_length() - 1) // 2
    sites = Counter()
    repeat_weight = 0
    repeat_mask = 0
    stopped = Counter()
    visits = []
    for i, weight in enumerate(weights):
        n = x + i
        deadline = 8 * (n - 1).bit_length()
        observed = trace(n, d, gate, deadline)
        require(observed == replay(n, d, gate, deadline), f"path mismatch at {n}, +{d}")
        marked, reason, _ = observed
        visits.append(marked)
        stopped[reason] += 1
        if reason == "repeat":
            repeat_mask |= 1 << i
            repeat_weight += weight
        for y in marked:
            sites[y] += weight

    best_site_weight = max(sites.values())
    best_sites = sorted(y for y, score in sites.items() if score == best_site_weight)
    best_site = best_sites[0]
    best_mask = sum(1 << i for i, marked in enumerate(visits) if best_site in marked)
    total = sum(weights)
    score = max(best_site_weight, repeat_weight)
    max_mask = best_mask if score == best_site_weight else repeat_mask
    reference = sum((Fraction(1, x + i) for i in range(len(weights))
                     if (max_mask >> i) & 1), Fraction())
    normalization = sum((Fraction(1, x + i) for i in range(len(weights))), Fraction())
    require(reference / normalization == Fraction(score, total), "reciprocal normalization")
    return {
        "d": d,
        "ordinary_stops": {reason: stopped[reason] for reason in ("one", "repeat", "deadline")},
        "best_sites": best_sites,
        "first_best_site_score": exact_score(best_mask, weights, total),
        "repeat_score": exact_score(repeat_mask, weights, total),
        "maximum_billionths_floor": 10 ** 9 * score // total,
        "repeat_is_a_maximizer": repeat_weight == score,
    }


def controls():
    for d in (1, 5, 7, 13, 61):
        require(trace(1, d, 2, 4) == (set(), "one", 0), "absorb at initial 1")
    require(trace(4, 1, 2, 2) == ({4, 2}, "one", 2), "1 takes priority at deadline")
    for d in (5, 7, 13, 61):
        require(trace(d, d, 2 * d, 3) == ({4 * d, 2 * d}, "repeat", 3), "cycle repeat")
        require(trace(d, d, 2 * d, 2) == ({4 * d, 2 * d}, "deadline", 2), "early cutoff")
    return {"native_4_to_1_ordinary_steps": 2, "absorbing_start": 1,
            "control_cycle": ["d", "4d", "2d", "d"], "first_repeat_ordinary_steps": 3}


def main():
    rows = []
    for x in (1024, 16384, 131072):
        end = window_end(x)
        multiple = 1
        for n in range(x, end + 1):
            multiple = multiple // gcd(multiple, n) * n
        weights = [multiple // n for n in range(x, end + 1)]
        rows.append({
            "X": x, "inclusive_last_source": end, "source_count": len(weights),
            "gate": (x.bit_length() - 1) // 2,
            "ordinary_clock_range": [8 * (x - 1).bit_length(), 8 * (end - 1).bit_length()],
            "results": [census(x, d, weights) for d in (1, 5, 7, 13, 61)],
        })
    result = {
        "window": "X <= n <= X^(1001/1000); weight 1/n",
        "statistic": "maximum across separate site labels y >= gate and one shared repeat label",
        "exact_score_encoding": "bit i in the hexadecimal mask selects source X+i; "
            "the score is the sum of its selected reciprocals divided by all window reciprocals",
        "stopping_controls": controls(),
        "windows": rows,
    }
    Path(__file__).with_suffix(".json").write_text(
        json.dumps(result, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
