"""Check signed first-hit identities with an exact finite mask of positive odd sources."""

from collections import Counter, defaultdict
from fractions import Fraction
from pathlib import Path
import json


def require(condition, message):
    if not condition:
        raise ValueError(message)


def trace(x, d, horizon):
    path = [(x, Fraction(1))]
    for _ in range(horizon):
        a = 3*x + d
        divisor = a & -a
        x = a // divisor
        path.append((x, path[-1][1]*Fraction(3, divisor)))
    return path


def mark(x):
    return (x % 3 == 2) - (x % 3 == 0)


def raw_and_first(paths):
    raw, first = Counter(), Counter()
    for x, path in paths.items():
        seen = set()
        for r, (y, weight) in enumerate(path):
            amount = mark(x)*weight
            raw[r, y] += amount
            if y not in seen:
                first[r, y] += amount
            seen.add(y)
    return raw, first


def audit(d, root, horizon):
    seeds = sorted(set(range(1, 64, 2)) | {root, d})
    paths = {x: trace(x, d, horizon) for x in seeds}
    raw, first = raw_and_first(paths)
    roots = sorted({y for _, y in raw})
    target_paths = {y: trace(y, d, horizon) for y in roots}
    returns = {}
    counts = Counter(excluded_cycle_rows_differing=0)
    for y, path in target_paths.items():
        for q, (z, weight) in enumerate(path[1:], 1):
            if z == y:
                returns[y] = q, weight
                break
        for r in range(horizon+1):
            de_lapped = raw[r, y]
            if y in returns and returns[y][0] <= r:
                q, lap = returns[y]
                de_lapped -= lap*raw[r-q, y]
                if de_lapped != raw[r, y]:
                    counts["nonzero_lap_subtractions"] += 1
            require(first[r, y] == de_lapped, "raw/first-hit relation")
            counts["raw_first_comparisons"] += 1
    require(root in returns, "specified control cycle not witnessed")

    for cutoff in (3, 11, 31, 255):
        low = range(1, cutoff+1, 2)
        arrivals, high_residual = Counter(), Counter()
        for x, path in paths.items():
            visited = set()
            first_low = None
            for r, (y, weight) in enumerate(path):
                if first_low is None:
                    if y <= cutoff:
                        first_low = y
                        arrivals[r, y] += mark(x)*weight
                    elif y not in visited:
                        high_residual[r, y] += mark(x)*weight
                visited.add(y)

        last_low = defaultdict(list)
        first_target = defaultdict(list)
        for u in low:
            seen = set()
            returned = False
            for j, (y, weight) in enumerate(trace(u, d, horizon)):
                if y not in seen:
                    first_target[y].append((u, j, weight))
                    seen.add(y)
                if j > 0 and y <= cutoff and not returned:
                    last_low[y].append((u, j, weight))
                    returned = True
        for u in low:
            for r in range(horizon+1):
                subtract = sum(weight*raw[r-t, v] for v, t, weight in last_low[u] if t <= r)
                require(arrivals[r, u] == raw[r, u]-subtract, "last prior low visit")
                counts["last_low_comparisons"] += 1
        for y in roots:
            if y <= cutoff:
                continue
            low_on_cycle = y in returns and any(
                z <= cutoff for z, _ in target_paths[y][:returns[y][0]])
            for r in range(horizon+1):
                via_low = sum(weight*arrivals[r-t, u] for u, t, weight in first_target[y] if t <= r)
                candidate = via_low + high_residual[r, y]
                if low_on_cycle:
                    counts["excluded_cycle_rows_differing"] += (candidate != first[r, y])
                else:
                    require(candidate == first[r, y], "first low visit and first target suffix")
                    counts["first_low_comparisons"] += 1
                    counts["nonzero_high_residuals"] += (high_residual[r, y] != 0)
    require(counts["nonzero_lap_subtractions"] > 0, "untested lap correction")
    require(counts["nonzero_high_residuals"] > 0, "empty residual test")
    return {"sources": len(seeds), "odd_cycle_length": returns[root][0], **dict(counts)}


def main():
    horizon = 45
    controls = {str(d): audit(d, root, horizon)
                for d, root in ((1, 1), (5, 19), (7, 5), (13, 211), (61, 235))}
    require(any(c["excluded_cycle_rows_differing"] > 0 for c in controls.values()),
            "no actual premature-target contamination seen")
    receipt = {"controls": controls, "depth_through": horizon, "cutoffs": [3, 11, 31, 255]}
    text = json.dumps(receipt, sort_keys=True, indent=2) + "\n"
    Path(__file__).with_suffix(".json").write_text(text, encoding="utf-8")
    print(text, end="")


if __name__ == "__main__":
    main()
