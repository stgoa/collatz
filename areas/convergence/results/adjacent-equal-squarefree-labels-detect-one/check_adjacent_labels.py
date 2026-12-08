"""Replay exact two-step square tests and signed and positive cycle controls."""

import json
from math import isqrt
from pathlib import Path


NODE = Path(__file__).resolve().parent


def require(condition, message):
    if not condition:
        raise ValueError(message)


def step(x, additive=1):
    numerator = 3 * x + additive
    power_of_two = numerator & -numerator
    return numerator // power_of_two, power_of_two.bit_length() - 1


def square(product):
    return product >= 0 and isqrt(product) ** 2 == product


def census(bound):
    matches = []
    for x in range(1, bound, 2):
        y, a = step(x)
        z, b = step(y)
        require(2**(a+b) * z == 9*x + 3 + 2**a, f"two-step identity at {x}")
        if square(x*z):
            matches.append(x)
    require(matches == [1], "unexpected positive two-step square")
    return {"start_bound_exclusive": bound, "odd_starts": bound // 2, "matches": matches}


def cycle_control(additive, states):
    adjacent_matches = []
    for index, x in enumerate(states):
        y, _ = step(x, additive)
        z, _ = step(y, additive)
        require(y == states[(index+1) % len(states)], f"cycle closure at {x}")
        if square(x*z):
            adjacent_matches.append(x)
    return {"d": additive, "start": states[0], "period": len(states),
            "adjacent_matches": adjacent_matches}


def main():
    fixture = NODE.parent / "baseline-obligation-transfer-controls" / "cycle_fixtures.json"
    controls = [cycle_control(row["d"], row["states"])
                for row in json.loads(fixture.read_text())["cycles"]]
    require({5, 7, 13, 61} <= {row["d"] for row in controls}, "missing control parameter")
    pair = cycle_control(7, [5, 11])
    require(pair["adjacent_matches"] == [5, 11] and 5*11 == 55, "positive two-cycle")
    signed = cycle_control(1, [-5, -7])
    require(signed["adjacent_matches"] == [-5, -7] and (-5)*(-7) == 35, "signed two-cycle")

    path = [65]
    for _ in range(7):
        successor, _ = step(path[-1])
        path.append(successor)
    require(path == [65, 49, 37, 7, 11, 17, 13, 5], "separated repeat itinerary")
    require(path[0]*path[1] == (5*13)*7**2 and path[6]*path[7] == 5*13,
            "separated labels")

    receipt = {"positive_census": census(2**17), "positive_cycle_controls": controls,
               "signed_cycle_control": signed, "separated_repeat": {"states": path, "label": 65}}
    (NODE / "check_adjacent_labels.json").write_text(json.dumps(receipt, indent=2) + "\n")


if __name__ == "__main__":
    main()
