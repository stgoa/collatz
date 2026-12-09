"""Exact finite endpoint checks for the native ordinary 3x+1 height bands."""

import json
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def ordinary(n):
    return 3 * n + 1 if n % 2 else n // 2


def gate(j):
    return 2 * 3**j - 2


def band(j, q):
    low = gate(j)
    return low, low + low // (100 * q)


def first_gate(j):
    start = 3 * 2**(j - 1) - 1
    target = gate(j)
    clock = 2 * j - 3
    require(start % 6 == 5 and 1 < start < target, f"j={j}: landing")
    n = start
    seen = set()
    for t in range(clock + 1):
        require(n > 1 and n not in seen, f"j={j}: local stop at {t}")
        seen.add(n)
        # Any padding before this landing has only visited 2^a * start (a >= 1).
        quotient, remainder = divmod(n, start)
        require(not (remainder == 0 and quotient >= 2 and quotient.bit_count() == 1),
                f"j={j}: collision with incoming halvings at {t}")
        if t == clock:
            require(n == target, f"j={j}: target missed")
        else:
            require(n < target and n % 2 == (t + 1) % 2, f"j={j}: ascent at {t}")
            n = ordinary(n)
    return {"j": j, "R_j": start, "H_j": target, "first_hit_clock": clock}


def zero_halving_controls(q):
    valid = []
    for j in range(2, 41):
        lo, hi = band(j, q)
        next_lo, next_hi = band(j + 1, q)
        x = lo + 3
        y = ordinary(x)
        require(x % 2 == 1 and y == next_lo + 6, f"j={j}: adjacent-band offset")
        if lo <= x <= hi and next_lo <= y <= next_hi:
            valid.append(j)
    require(valid == list(range(8, 41)), "wrong endpoint of offset example at Q=19")
    j = valid[0]
    return {"Q": q, "j_checked_inclusive": [2, 40], "valid_j_inclusive": [j, valid[-1]],
            "first_example": {"from_band": band(j, q), "to_band": band(j + 1, q),
                              "odd_x": gate(j) + 3, "ordinary_next": gate(j + 1) + 6}}


def spacing_control():
    p, q = 12, 19
    # Exponentiate in base 3 to compare log_3(2) with p/q ± 1/q².
    require(3**(p*q - 1) < 2**(q*q) < 3**(p*q + 1), "rational approximation")
    for b in range(1, (q + 1) // 2):
        lhs = 2**(2*q*b)
        for a in range(b + 1):  # b log_3(2) is between 0 and b.
            rhs = 3**(2*q*a)
            require(3 * lhs < rhs or lhs > 3 * rhs, f"spacing fails at b={b}, a={a}")
    return {"P": p, "Q": q, "b_checked_inclusive": [1, (q - 1) // 2],
            "strict_lower_spacing": "1/38"}


def main():
    witness_rows = [first_gate(j) for j in range(2, 65)]
    result = {
        "scope": "Finite ordinary paths and integer spacing comparisons. Clocks start at landing.",
        "exact_gate_witnesses": {"j_checked_inclusive": [2, 64],
                                "examples": [row for row in witness_rows if row["j"] in (2, 8, 32, 64)]},
        "odd_step_with_no_halving": zero_halving_controls(19),
        "spacing": spacing_control(),
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(result, indent=2) + "\n",
                                                  encoding="utf-8")


if __name__ == "__main__":
    main()
