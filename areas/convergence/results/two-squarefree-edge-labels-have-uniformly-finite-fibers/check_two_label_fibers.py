"""Check the four unit terms, their proper subsums, and the control-map identity."""

from functools import cache
from math import gcd, isqrt
from pathlib import Path
import json


NODE = Path(__file__).resolve().parent


def require(condition, message):
    if not condition:
        raise ValueError(message)


@cache
def squarefree(n):
    part = 1
    p = 2
    while p*p <= n:
        odd = False
        while n % p == 0:
            n //= p
            odd = not odd
        if odd:
            part *= p
        p = 3 if p == 2 else p+2
    return part*n


def edge(x, additive=1):
    numerator = 3*x + additive
    power = numerator & -numerator
    y = numerator // power
    left, right = squarefree(x), squarefree(y)
    return y, power.bit_length()-1, left*right//gcd(left, right)**2


def unit_term_data(x, h, bit):
    trace = 6*x + 1
    # h is squarefree and odd. Cancel a factor 3 if the radicand contains 3 twice.
    radicand = (h//3 if h % 3 == 0 else 3*h) * 2**bit
    require(radicand > 1, f"rational unit at {x}")
    coefficient = isqrt((trace**2-1)//radicand)
    require(trace**2 - radicand*coefficient**2 == 1, f"wrong norm at {x}")
    return trace, radicand, coefficient


def check_equation(x):
    y, a, h = edge(x)
    _, b, k = edge(y)
    require(k % 3 == (-1)**(a+b) % 3, f"parity correlation at {x}")
    X, r, u = unit_term_data(x, h, a % 2)
    Y, s, v = unit_term_data(y, k, b % 2)
    D = 2**a
    terms = [(D*Y, s, D*v), (D*Y, s, -D*v),
             (-3*X, r, -3*u), (-3*X, r, 3*u)]
    for mask in range(1, 16):
        constant = 0
        radical = {}
        for i, (rational, field, coefficient) in enumerate(terms):
            if mask & (1 << i):
                constant += rational
                radical[field] = radical.get(field, 0) + coefficient
        if mask == 15:
            require(constant == 2*(D+3) and not any(radical.values()), f"unit sum at {x}")
        else:
            # Distinct squarefree r,s>1 give linearly independent 1,sqrt(r),sqrt(s).
            require(constant or any(radical.values()), f"vanishing subsum at {x}, mask {mask}")
    return h, k, a % 2, r == s


def control_rows():
    fixture = NODE.parent / "baseline-obligation-transfer-controls" / "cycle_fixtures.json"
    rows = []
    for row in json.loads(fixture.read_text())["cycles"]:
        additive, states = row["d"], row["states"]
        for index, x in enumerate(states):
            y, a, _ = edge(x, additive)
            require(y == states[(index+1) % len(states)], f"broken control {additive}, {x}")
            require((6*x+additive)**2-additive**2 == 12*2**a*x*y, "control trace identity")
        rows.append({"d": additive, "start": states[0], "period": len(states)})
    require({5, 7, 13, 61} <= {row["d"] for row in rows}, "missing control map")
    for x in (5, 11):
        y, _, h = edge(x, 7)
        _, _, k = edge(y, 7)
        require((h, k) == (55, 55), "3x+7 pair")
    return rows


def main():
    count = 2048
    equal_fields = 0
    pairs = set()
    for x in range(1, 2*count, 2):
        h, k, _, same = check_equation(x)
        equal_fields += same
        pairs.add((h, k))
    shared = {x: check_equation(x)[:3] for x in (1, 225)}
    require(shared == {1: (1, 1, 0), 225: (1, 127, 0)}, "single marked label example")
    receipt = {"odd_starts": count, "proper_subsums_per_start": 14,
               "same_quadratic_field": equal_fields, "distinct_label_pairs": len(pairs),
               "first_label_second_label_first_parity": shared, "control_cycles": control_rows()}
    (NODE / "check_two_label_fibers.json").write_text(json.dumps(receipt, indent=2) + "\n")


if __name__ == "__main__":
    main()
