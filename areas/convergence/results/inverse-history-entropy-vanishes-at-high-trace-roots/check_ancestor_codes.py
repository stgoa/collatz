from __future__ import annotations

import json
from fractions import Fraction
from functools import cache
from pathlib import Path


def require(test: bool, message: str) -> None:
    if not test:
        raise ValueError(message)


def odd_step(value: int, parameter: int = 1) -> int:
    total = 3 * value + parameter
    return total // (total & -total)


@cache
def orbit(start: int, parameter: int = 1) -> tuple[list[int], int]:
    path: list[int] = []
    first: dict[int, int] = {}
    value = start
    while value not in first:
        require(len(path) < 1_000, "finite example exceeded its orbit budget")
        first[value] = len(path)
        path.append(value)
        value = odd_step(value, parameter)
    return path, first[value]


def advance(value: int, steps: int, parameter: int) -> int:
    for _ in range(steps):
        value = odd_step(value, parameter)
    return value


def finite_landings() -> dict:
    root_limit = 255
    depth_limit = 5
    thresholds = (5, 9, 15, 31, 63)
    paths = {v: orbit(v)[0] for v in range(1, root_limit + 1, 2)}
    cases = 0
    internal = 0
    for cutoff in thresholds:
        visited_from_small = {x for v in paths if v <= cutoff for x in paths[v]}
        for path in paths.values():
            first_label = next(v for v in path if v <= cutoff)
            for i, x in enumerate(path):
                if x in visited_from_small:
                    continue
                # Complete orbits of all odd starts through the cutoff certify m(x)>R.
                for j in range(1, min(depth_limit + 1, len(path) - i)):
                    y = path[i + j]
                    endpoint_label = next(z for z in orbit(y)[0] if z <= cutoff)
                    intermediate = any(
                        advance(first_label, t, 1) == y for t in range(j + 1))
                    require(intermediate or first_label == endpoint_label,
                            "first landing escaped its tested label set")
                    if first_label != endpoint_label:
                        require(first_label in path[i + 1:i + j],
                                "a distinct first landing was not intermediate")
                        internal += 1
                    cases += 1
    example = [19, 29, 11, 17, 13]
    require(orbit(19)[0][:5] == example, "intermediate example changed")
    require(29 not in {x for n in range(1, 16, 2) for x in paths[n]},
            "example fails the least-ancestor cutoff")
    require(internal > 0, "the finite audit omitted intermediate landings")
    return {"maximum_odd_start": root_limit, "maximum_depth": depth_limit,
            "thresholds": list(thresholds), "tested": cases,
            "strict_intermediate_landing_cases": internal,
            "example": {"threshold": 15, "path": example,
                        "remote_endpoint": 29, "root": 17,
                        "first_landing": 11, "first_landing_from_root": 13}}


def cycle_control(parameter: int, root: int, expected_period: int) -> dict:
    cycle, first = orbit(root, parameter)
    require(first == 0 and len(cycle) == expected_period, "control lap changed")
    # Extend one positive off-cycle branch long enough for several lap offsets.
    remote = root
    depth = 2 * expected_period + 1
    boundary = max(cycle)
    for _ in range(depth):
        for exponent in range(1, 25):
            numerator = (1 << exponent) * remote - parameter
            if numerator % 3:
                continue
            candidate = numerator // 3
            if candidate > boundary and candidate % 3:
                break
        else:
            raise ValueError("no prescribed off-cycle unit parent found")
        require(candidate % 2 == 1 and odd_step(candidate, parameter) == remote,
                "constructed edge is not an actual odd step")
        remote = candidate
        boundary = candidate
    path, cycle_start = orbit(remote, parameter)
    require(cycle_start == depth and path[depth] == root,
            "off-cycle chain did not first enter at its root")
    rows = []
    for j in sorted({max(0, expected_period - 1), expected_period, depth}):
        visits = [i for i in range(cycle_start) if advance(path[i], j, parameter) == root]
        distances = [cycle_start - i for i in visits]
        require(all(1 <= cost <= j and (j - cost) % expected_period == 0
                    for cost in distances), "off-cycle endpoint at an incorrect clock")
        require(len(visits) <= 1 + j // expected_period, "multiplicity cap exceeded")
        cyclic = [x for x in cycle if advance(x, j, parameter) == root]
        require(len(cyclic) == 1, "cyclic endpoint is not unique at fixed depth")
        if j < expected_period:
            require(len(visits) <= 1, "unexpected repeated shallow off-cycle label")
        rows.append({"depth": j, "off_cycle_visits": len(visits),
                     "distances_to_first_root": distances,
                     "unique_cyclic_endpoint": cyclic[0]})
    require(len(rows[-1]["distances_to_first_root"]) >= 2, "missing repeated endpoint visits")
    return {"d": parameter, "root": root, "odd_period": expected_period, "rows": rows}


def small_period_bounds() -> dict:
    cutoff = 1024
    verified_floor = 1 << 71
    best_bound = Fraction(0)
    best_period = 0
    best_exponent = 0
    for period in range(1, cutoff):
        odd_power = 3 ** period
        exponent = odd_power.bit_length()
        upper_power = 1 << exponent
        require(upper_power // 2 < odd_power < upper_power,
                "incorrect upper power of two")
        bound = Fraction(period * upper_power, 3 * (upper_power - odd_power))
        require(bound < verified_floor, "small-period bound exceeded the verified floor")
        if bound > best_bound:
            best_bound = bound
            best_period = period
            best_exponent = exponent
    require(2 ** cutoff * (2 * cutoff) ** 15 < 3 ** cutoff,
            "large-period base inequality failed")
    best_floor = best_bound.numerator // best_bound.denominator
    require((best_period, best_exponent, best_floor) == (971, 1539, 330911),
            "maximum differs from the stated small-period bound")
    return {"first_odd_period": 1, "last_odd_period": cutoff - 1,
            "verified_floor": verified_floor, "maximizing_odd_period": best_period,
            "upper_power_of_two_exponent": best_exponent,
            "largest_floored_minimum_bound": best_floor,
            "large_period_base_checked": cutoff}


def main() -> None:
    controls = ((1, 1, 1), (5, 19, 3), (7, 5, 2), (13, 211, 5), (61, 235, 41))
    receipt = {"first_landings": finite_landings(),
               "cycle_controls": [cycle_control(*record) for record in controls],
               "full_depth_cycle_bounds": small_period_bounds()}
    output = Path(__file__).with_suffix(".json")
    output.write_text(json.dumps(receipt, indent=2, ensure_ascii=False) + "\n")
    print(f"Checked {receipt['first_landings']['tested']} first landings, {len(controls)} cycles "
          f"and all odd periods from 1 through {receipt['full_depth_cycle_bounds']['last_odd_period']}.")


if __name__ == "__main__":
    main()
