"""Replay complete first drops and absence from a finite interval for positive 3x+1."""
import json
from pathlib import Path


def require(test, message):
    if not test:
        raise ValueError(message)


def step(n):
    return (3 * n + 1) // 2 if n % 2 else n // 2


def first_one(n):
    values = [n]
    seen = {n}
    while n != 1:
        n = step(n)
        require(n not in seen, "unexpected repeated state before 1")
        values.append(n)
        seen.add(n)
    return values


def find_seed(s, q, ceiling):
    # b=(2^p-1)/3 visits 1 on its next odd step. Invert q, then s ones.
    modulus = 3 ** (s + 3)
    period = 2 * 3 ** (s + 2)
    for p in range(2, 2 * period + 1, 2):
        if ((2 ** q) * (pow(2, p, modulus) - 1) + 6) % modulus:
            continue
        b = (2 ** p - 1) // 3
        y = (2 ** q * b - 1) // 3
        m, remainder = divmod(2 ** s * (y + 1), 3 ** s)
        require(remainder == 0, "nonintegral inverse climb")
        m -= 1
        if m > ceiling and y > ceiling:
            return p, m, y, b
    raise ValueError("no finite witness in the search range")


def odd_word(m, count):
    exponents = []
    sites = [m]
    for _ in range(count):
        even = 3 * sites[-1] + 1
        exponent = (even & -even).bit_length() - 1
        exponents.append(exponent)
        sites.append(even >> exponent)
    return exponents, sites


def main():
    ceiling = 1024
    observed = {2}  # After first hitting 1, only 1 and 2 occur.
    for initial in range(1, ceiling + 1):
        observed.update(first_one(initial))

    rows = []
    for s in range(1, 7):
        expected_drop = (3 ** (s + 1)).bit_length()
        q = expected_drop - s
        p, m, y, b = find_seed(s, q, max(observed))
        require(m % 2 == 1 and m % 3 != 0, "invalid start")
        exponents, sites = odd_word(m, s + 2)
        require(exponents == [1] * s + [q, p], "wrong odd word")
        require(sites[-3:] == [y, b, 1], "incorrect odd endpoint")
        trajectory = first_one(m)
        drop = next((i for i, n in enumerate(trajectory) if n < m), None)
        require(drop == expected_drop, "first strict drop failed")
        require(trajectory[s] == y, "wrong shortcut climb endpoint")
        for h in range(1, q + 1):
            numerator = 3 ** (s + 1) * (m + 1) - 2 ** (s + 1)
            require(trajectory[s + h] * 2 ** (s + h) == numerator,
                    "affine-clock identity failed")
        require(m not in observed and y not in observed, "tree observed in interval")
        rows.append({
            "initial_ones": s,
            "next_odd_exponent": q,
            "last_odd_exponent_to_one": p,
            "start_bit_length": m.bit_length(),
            "climb_endpoint_bit_length": y.bit_length(),
            "first_strict_drop_clock": drop,
            "first_one_clock": len(trajectory) - 1,
        })

    result = {
        "map": "positive 3x+1 shortcut",
        "source_interval_inclusive": [1, ceiling],
        "number_of_distinct_states_on_interval_orbits": len(observed),
        "maximum_state_on_interval_orbits": max(observed),
        "seed_reconstruction": "b=(2^p-1)/3, y=(2^q*b-1)/3, m=2^s*(y+1)/3^s-1",
        "witnesses": rows,
    }
    output = json.dumps(result, indent=2) + "\n"
    Path(__file__).with_suffix(".json").write_text(output, encoding="utf-8")
    print(output, end="")


if __name__ == "__main__":
    main()
