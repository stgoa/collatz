"""Replay the odd-orbit identity and construct exactly prescribed delays."""

import json
from fractions import Fraction
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def v2(n):
    require(n > 0, "valuation requires a positive argument")
    return (n & -n).bit_length() - 1


def odd_step(state, parameter=1):
    numerator = 3 * state + parameter
    return numerator >> v2(numerator)


def measure(square_root):
    start = square_root**2
    state = odd_step(start)
    require(state == (3 * start + 1) // 4, "wrong first odd step")
    observed = 0
    while state % 4 == 3:
        next_state = odd_step(state)
        require(2 * (next_state + 1) == 3 * (state + 1), "wrong rising step")
        state = next_state
        observed += 1
    require(state % 4 == 1, "wrong first unobstructed residue")
    expected = v2(3 * start + 5) - 3
    require(observed == expected, "delay differs from the valuation")
    return observed


def lifted_examples():
    roots = [1, 3, 5, 7]
    rows = []
    for level in range(3, 65):
        modulus = 1 << level
        require(len(roots) == 4, "unexpected number of dyadic roots")
        r = next(x for x in roots if v2(3 * x * x + 5) == level)
        s = r + modulus
        if s % 3 == 0:
            s += modulus
        require(modulus < s < 3 * modulus and s % 3 != 0, "invalid unit lift")
        delay = measure(s)
        require(delay == level - 3, "wrong exact delay on lower family")
        if level in (3, 8, 16, 32, 64):
            rows.append({"level": level, "unit_square_root": s, "delay": delay})
        roots = [
            x + shift for x in roots for shift in (0, modulus)
            if (3 * (x + shift)**2 + 5) % (2 * modulus) == 0
        ]
    return rows


def cycle_controls():
    rows = []
    for parameter, seed, period in ((1, 1, 1), (5, 49, 3), (7, 5, 2),
                                    (13, 211, 5), (61, 235, 41)):
        state = seed
        states = []
        while state not in states:
            states.append(state)
            require(len(states) <= period, "native period exceeds expected value")
            state = odd_step(state, parameter)
        require(state == seed and len(states) == period, "wrong native cycle")
        rows.append({"parameter": parameter, "start": seed, "odd_period": period})
    numerators = [49, 19, 31]
    for i, a in enumerate(numerators):
        z = Fraction(a, 5)
        raw = 3 * z + 1
        require(raw.denominator % 2 == 1, "denominator is even")
        power = v2(raw.numerator)
        require(power == (3, 1, 1)[i], "wrong rational exponent")
        require(raw / (1 << power) == Fraction(numerators[(i + 1) % 3], 5),
                "wrong rational successor")
    require(Fraction(14, 5)**2 + Fraction(7, 5)**2 == Fraction(49, 5),
            "rational Gaussian representation fails")
    for p in (19, 31):
        require(all(p % divisor for divisor in range(2, 6)) and p % 4 == 3,
                "inert numerator control fails")
    return rows


def main():
    histogram = {}
    for s in range(1, 8192, 2):
        delay = measure(s)
        histogram[delay] = histogram.get(delay, 0) + 1
    report = {
        "odd_square_roots_through": 8191,
        "initial_delay_histogram": dict(sorted(histogram.items())),
        "unit_lift_levels_checked": [3, 64],
        "selected_exact_lifts": lifted_examples(),
        "native_cycle_controls": cycle_controls(),
        "rational_cycle_numerators_over_five": [49, 19, 31],
        "rational_cycle_division_exponents": [3, 1, 1],
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(report, indent=2) + "\n",
                                                  encoding="utf-8")


if __name__ == "__main__":
    main()
