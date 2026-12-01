"""Check the one-shell path construction and complete small visit-to-5 boundaries."""

from collections import Counter
from functools import lru_cache
from math import gcd
from pathlib import Path
import json


def require(condition, message):
    if not condition:
        raise ValueError(message)


def shortcut(x, addend):
    return (3 * x + addend) // 2 if x % 2 else x // 2


@lru_cache(maxsize=4096)
def path(x, steps, addend):
    values = [x]
    for _ in range(steps):
        x = shortcut(x, addend)
        values.append(x)
    return tuple(values)


def row(x, clock, cutoff):
    scaled = x
    grade = 0
    target = cutoff << clock
    while 5 * scaled < 2 * target:
        scaled *= 3
        grade += 1
    require(2 * target <= 5 * scaled < 6 * target, "grade range")
    return grade, scaled >> clock


def lift(u, test_rank):
    exponent = 0
    while (u << exponent) < 1 << test_rank:
        exponent += 1
    start = u << exponent
    stop = (u + 1) << exponent
    require(1 <= exponent <= 3, "native lift length")
    require(1 << test_rank <= start < stop <= 2 << test_rank, "lift left the shell")
    return exponent, range(start, stop)


def check_rows(k, m, first, last):
    cutoff = 1 << m
    test_rank = m + 1
    burn = m // 4
    width = 36
    bins = [(cutoff + b) << (k - m) for b in range(cutoff)]
    max_multiplicity = 0
    for t in range(first, last + 1):
        counts = Counter(row(x, t, cutoff)[1] for x in bins)
        max_multiplicity = max(max_multiplicity, max(counts.values()))
    require(max_multiplicity <= 12, "native center multiplicity")
    results = []
    for addend in (1, 5, 7, 13, 61):
        vertical = checked = unmerged = 0
        lift_sizes = Counter()
        # All bins above are used for the multiplicity. These bins check literal paths.
        for x in bins[::17]:
            rows = [row(x, t, cutoff) for t in range(first, last + 1)]
            for i, (grade, z) in enumerate(rows):
                clock = first + i
                remaining = last - clock + burn
                if i + 1 < len(rows):
                    next_grade, next_z = rows[i + 1]
                    bit = next_grade - grade
                    require(bit in (0, 1), "time increment")
                    parent = z if z % 2 == bit else z + 1
                    child = shortcut(parent, addend)
                    require(abs(child - next_z) <= width, "vertical joined another row")
                    require(path(parent, remaining, addend)[-1] ==
                            path(child, remaining - 1, addend)[-1], "vertical clocks")
                    vertical += 1
                for u in range(z - width, z + width):
                    e, starts = lift(u, test_rank)
                    lift_sizes[e] += 1
                    advanced = [path(v, burn + e, addend)[-1]
                                for v in range(starts.start, starts.stop + 1)]
                    left = path(u, remaining, addend)[-1]
                    right = path(u + 1, remaining, addend)[-1]
                    if len(set(advanced)) == 1:
                        require(left == right, "native equalities did not transfer")
                    unmerged += left != right
                    checked += 1
        results.append(dict(addend=addend, vertical=vertical, horizontal=checked,
                            horizontal_distinct_after_advance=unmerged,
                            numbers_by_lift_exponent=dict(sorted(lift_sizes.items()))))
    return dict(k=k, m=m, test_rank=test_rank, first=first, last=last,
                max_center_multiplicity=max_multiplicity, maps=results)


def five_crossings(last_rank):
    labels = {1: False, 5: True}

    def visits_five(x):
        trail = []
        while x not in labels:
            require(len(trail) < 10000, "undetermined finite trajectory")
            trail.append(x)
            x = shortcut(x, 1)
        label = labels[x]
        for site in trail:
            labels[site] = label
        return label

    rows = []
    previous_count = 0
    for rank in range(6, last_rank + 1):
        lo = 1 << rank
        previous = visits_five(lo)
        count = 0
        for x in range(lo + 1, 2 * lo + 1):
            current = visits_five(x)
            count += current != previous
            previous = current
        require(count >= previous_count, "boundary count fell after doubling")
        previous_count = count
        rows.append(dict(rank=rank, starts=lo, exact_crossings=count))
    return rows


def main():
    crossings = five_crossings(18)
    by_rank = {entry["rank"]: entry for entry in crossings}
    approximants = []
    for p, q in ((19, 12), (84, 53), (485, 306)):
        # This exact inequality gives |log_2(3)-p/q| < 1/(2q^2).
        scale = 2*p*q
        require(gcd(p, q) == 1 and 1 << (scale - 1) < 3**(2*q*q) < 1 << (scale + 1),
                "convergent certificate")
        rank = (q*q).bit_length() - 1
        approximants.append(dict(p=p, q=q, rank=rank,
                                 visit_five_crossings=by_rank[rank]["exact_crossings"]))
    receipt = dict(physical_rows=check_rows(24, 8, 66, 80),
                   complete_visit_five=crossings, convergent_ranks=approximants)
    Path(__file__).with_suffix(".json").write_text(
        json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
    print("Checked native lifts and clock alignment on five maps, and all visit-5 edges at ranks 6–18.")


if __name__ == "__main__":
    main()
