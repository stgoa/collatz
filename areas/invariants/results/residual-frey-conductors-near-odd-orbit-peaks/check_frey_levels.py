"""Replay odd orbits and check the Frey model's local factors away from 6*d*ell."""

import json
from pathlib import Path


RESIDUAL_PRIMES = (3, 5, 7, 11)
# (d, cycle minimum, least odd period, independent preperiodic start, tail length)
CONTROLS = (
    (1, 1, 1, 25, 7),
    (5, 19, 3, 27, 10),
    (7, 5, 2, 9, 9),
    (13, 211, 5, 435, 10),
    (61, 235, 41, 963, 10),
)


def check(condition, message):
    if not condition:
        raise ValueError(message)


def odd_step(x, d):
    total = 3 * x + d
    check(x > 0 and x % 2 == 1 and total % 2 == 0, "invalid odd departure")
    return total // (total & -total)


def factor(n):
    powers = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            powers[p] = powers.get(p, 0) + 1
            n //= p
        p = 3 if p == 2 else p + 2
    if n > 1:
        powers[n] = 1
    return powers


def edge(x, d):
    y = odd_step(x, d)
    a = 3 * x
    # X(X-a)(X+d) = X^3 + a2*X^2 + a4*X.
    a2, a4 = d - a, -a * d
    b2, b4, b8 = 4 * a2, 2 * a4, -a4**2
    c4 = b2**2 - 24 * b4
    delta = -b2**2 * b8 - 8 * b4**3
    check(c4 == 16 * (a*a + a*d + d*d), "c4 formula")
    check(delta == 16 * (a * d * (a + d))**2, "discriminant from root differences")
    d_powers = factor(delta)
    xy_powers = factor(x * y)
    result = {}
    for ell in RESIDUAL_PRIMES:
        outside = 6 * d * ell
        local = []
        for p, order in d_powers.items():
            if outside % p == 0:
                continue
            check(c4 % p != 0, "singular reduction must have unit c4")
            check(len({0, a % p, -d % p}) == 2, "exactly one double root")
            check(order == 2 * xy_powers.get(p, 0), "minimal discriminant order")
            if order % ell != 0:
                local.append(p)
        predicted = [p for p, v in xy_powers.items() if outside % p and v % ell]
        check(local == predicted, "away-prime support from the two endpoints")
        result[ell] = local
    return {"d": d, "x": x, "y": y, "c4": c4, "delta": delta, "retained": result}


def main():
    controls = []
    for d, seed, period, tail_seed, tail_length in CONTROLS:
        cycle = set()
        x = seed
        for _ in range(period):
            check(x not in cycle, "shorter period")
            cycle.add(x)
            x = edge(x, d)["y"]
        check(x == seed and min(cycle) == seed, "cycle closure and minimum")
        tail = set()
        x = tail_seed
        for _ in range(tail_length):
            check(x not in tail and x not in cycle, "premature return or entry")
            tail.add(x)
            x = edge(x, d)["y"]
        check(x in cycle, "first entrance to the declared cycle")
        controls.append({"d": d, "cycle_minimum": seed, "odd_period": period,
                         "tail_start": tail_seed, "tail_edges": tail_length, "landing": x})

    # The prime 5 divides the minimal discriminant to order 6 on either side of 125.
    removed = [edge(x, 1) for x in (83, 125)]
    for sample in removed:
        check(5 not in sample["retained"][3] and 5 in sample["retained"][7],
              "multiplicative prime disappears precisely in the indicated comparison")
    adaptive = edge(7, 1)
    check(adaptive["y"] == 11 and adaptive["retained"][7] == [11]
          and adaptive["retained"][11] == [7], "omission of either endpoint prime")

    receipt = {"controls": controls, "residual_primes": RESIDUAL_PRIMES,
               "cycle_and_tail_edges": sum(row[2] + row[4] for row in CONTROLS),
               "valuation_divisible_by_three": removed, "adaptive_residual_prime": adaptive}
    Path(__file__).with_suffix(".json").write_text(json.dumps(receipt, indent=2) + "\n")


if __name__ == "__main__":
    main()
