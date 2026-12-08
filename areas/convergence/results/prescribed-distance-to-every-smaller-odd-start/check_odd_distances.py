"""Replay the odd graph distance bounds on explicitly convergent starts."""
import json
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def step(x, d=1):
    value = 3 * x + d
    valuation = (value & -value).bit_length() - 1
    return value >> valuation, valuation


def trace(x, depth, d=1):
    sites = [x]
    for _ in range(depth):
        sites.append(step(sites[-1], d)[0])
    return sites


def terminal_start(r, radius, target):
    modulus = 3 ** (r + 1 + radius)
    requested = (-2 + 3 ** (r + 1) * pow(2, 1 - r, modulus)) % modulus
    power = 2
    for exponent in range(2, 2 * modulus + 1):
        power = 2 * power % modulus
        if power * target % modulus == requested:
            quotient, rem = divmod((target << exponent) + 2, 3 ** (r + 1))
            require(rem == 0, "nonintegral start")
            n = (quotient << r) - 1
            if n > target and 2 ** (r + exponent) > 3 ** (r + 1):
                return exponent, n
    raise ValueError("no terminal exponent in a complete period")


def exclude_smaller(x, floor, depth, d):
    """Visit every inverse branch that could reach below the floor by depth."""
    require(x >= floor, "found a smaller visitor")
    if depth == 0 or (x + d) * 2**depth >= (floor + d) * 3**depth:
        return 1
    visited = 1
    doubled = 2 * x
    while True:
        # A putative first inverse has child+d=(doubled+2d)/3.
        if (doubled + 2 * d) * 2 ** (depth - 1) >= (floor + d) * 3**depth:
            break
        child, remainder = divmod(doubled - d, 3)
        if remainder == 0 and child > 0:
            require(child % 2 == 1 and step(child, d)[0] == x, "invalid inverse")
            visited += exclude_smaller(child, floor, depth - 1, d)
        doubled *= 2
    return visited


def capped_distance(first, second, radius):
    earliest = {}
    for j, site in enumerate(second):
        earliest.setdefault(site, j)
    return min([radius + 1] + [
        i + earliest[site] for i, site in enumerate(first) if site in earliest
    ])


def main():
    records = []
    for target, r, radius in [(1, 1, 2), (1, 1, 4), (1, 2, 4), (5, 2, 4),
                              (7, 2, 5), (85, 3, 5), (1, 4, 6)]:
        exponent, n = terminal_start(r, radius, target)
        sites = trace(n, radius)
        require(n % (2 ** (r + 1)) == 2 ** (r + 1) - 1, "dyadic residue")
        require(n % 3**radius == 1, "ternary residue")
        require([step(x)[1] for x in sites[:r + 1]] == [1] * r + [exponent],
                "incorrect valuation word")
        require(min(sites[1:r + 1]) > n and sites[r + 1] == target, "wrong first descent")
        modulus = (1 << (r + exponent + 1)) * 3**radius
        for lift in (1, 3):
            start = n + lift * modulus
            lifted = trace(start, r + 1)
            require(min(lifted[1:r + 1]) > start, "early drop on progression")
            require(lifted[-1] == target + lift * 2 * 3 ** (r + 1 + radius) < start,
                    "wrong descent on progression")
        counts = {}
        for d in (1, 5, 7, 13, 61):
            physical = trace(d * n, radius, d)
            require(physical == [d * x for x in sites], "scaled map disagrees")
            counts[str(d)] = sum(
                exclude_smaller(physical[i], d * n, i + radius, d)
                for i in range(r + 1)
            )
        tests = (range(1, n, 2) if n < 20000 else
                 sorted(set(range(1, 602, 2)) | {n - 2 * h for h in range(1, 16)}))
        reference = trace(target, radius)
        for z in tests:
            visitor = trace(z, radius)
            distance = capped_distance(reference, visitor, radius)
            require(capped_distance(sites, visitor, radius) ==
                    min(radius + 1, r + 1 + distance), "capped distance mismatch")
        records.append({"target": target, "ascent": r, "radius": radius, "final_exponent": exponent,
                        "start_bit_length": n.bit_length(), "smaller_starts_tested": len(tests),
                        "progression_lifts_replayed": [1, 3],
                        "inverse_search_nodes_by_d": counts})
    cycles = []
    # An independent finite check outside the scaled 3x+1 components.
    # In 3x+7 the target 5 is on 5 -> 11 -> 5. Scaling by 5 gives a 3x+35 cycle.
    for factor in (1, 5):
        d, n, target, radius = 7 * factor, 565 * factor, 5 * factor, 3
        sites = trace(n, radius, d)
        reference = trace(target, radius, d)
        require(sites[:3] == [n, 851 * factor, target], "control corridor")
        require(reference[:3] == [target, 11 * factor, target], "control cycle")
        for z in range(1, n, 2):
            visitor = trace(z, radius, d)
            actual = capped_distance(sites, visitor, radius)
            expected = min(radius + 1, 2 + capped_distance(reference, visitor, radius))
            require(actual == expected, "nontrivial-cycle control disagrees")
        cycles.append({"d": d, "start": n, "target": target, "radius": radius,
                       "cycle": reference[:2], "smaller_starts_tested": n // 2})
    receipt = json.dumps({"terminal_constructions": records, "cycle_controls": cycles}, indent=2) + "\n"
    Path(__file__).with_suffix(".json").write_text(receipt, encoding="utf-8")
    print(receipt, end="")


if __name__ == "__main__":
    main()
