"""Exact small first-feasible cutoff checks in the stopped ordinary Collatz clock."""

import json
from fractions import Fraction
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def ordinary(n, offset=1):
    return 3 * n + offset if n % 2 else n // 2


def ceil_fraction(q):
    return -(-q.numerator // q.denominator)


def log_bounds(z):
    """Bounds for log((1+z)/(1-z)) by a positive series and geometric tail."""
    require(0 <= z <= Fraction(1, 3), "log argument outside the certified range")
    terms = 16
    lower = sum(2 * z ** (2 * j + 1) / (2 * j + 1) for j in range(terms))
    error = 2 * z ** (2 * terms + 1) / ((2 * terms + 1) * (1 - z * z))
    return lower, lower + error


def budgets(gate):
    power = 0
    while 3**power < gate * 2**power:
        power += 1
    exp = gate.bit_length() - 1
    lo2, hi2 = log_bounds(Fraction(1, 3))
    lo, hi = log_bounds(Fraction(gate - 2**exp, gate + 2**exp))
    k = ceil_fraction((exp * lo2 + lo) ** 2)
    require(k == ceil_fraction((exp * hi2 + hi) ** 2), "ambiguous ceiling")
    return 2 * power, k


def local_first_high(m, gate, cap):
    site = m
    visited = set()
    for clock in range(cap + 1):
        if site >= gate:
            return clock, site
        if site == 1 or site in visited:
            break
        visited.add(site)
        site = ordinary(site)
    return None


def observed(start, cutoff, gate, cap, offset=1):
    """Literal original trace, including a high reached exactly at a stop."""
    absolute_limit = 8 * (start - 1).bit_length()
    site = start
    visited = set()
    landing = None
    for clock in range(absolute_limit + 1):
        if landing is None and site <= cutoff:
            landing = (clock, site)
        repeated = site in visited
        if landing is not None and site >= gate:
            return landing, clock - landing[0], site, repeated
        if site == 1 or repeated or (landing is not None and clock - landing[0] == cap):
            break
        visited.add(site)
        site = ordinary(site, offset)
    return None


def lift(m, gate):
    exponent = 2 * gate
    left = 1 << exponent
    padding = max(0, exponent - (m.bit_length() - 1))
    start = m << padding
    require(left <= start < 2 * left, "lift missed the source octave")
    # 2X < X^(1001/1000) exactly when X > 2^1000.
    require(exponent > 1000, "octave not wholly in the reciprocal sample")
    return start, padding


def check_gate(gate):
    base, cap = budgets(gate)
    # For a first landing m the eligible integer cutoffs are m <= r < 2m.
    # Scan m in order. Once the next m exceeds best it cannot improve it.
    best = None
    candidates = []
    m = 1
    while m < gate and (best is None or m <= best):
        hit = local_first_high(m, gate, cap)
        if hit is not None:
            when, site = hit
            cutoff = max(m, when - base)
            if cutoff < 2 * m and cutoff < gate:
                candidates.append((cutoff, m, when, site))
                best = cutoff if best is None else min(best, cutoff)
        m += 1
    require(best is not None, "no feasible cutoff for fixture")
    expected = [(m, when, site) for r, m, when, site in candidates if r == best]

    # Independently enumerate each earlier cutoff and its whole landing shell
    # with its own clock, without the formula for the optimal cutoff.
    tests = 0
    for r in range(1, best + 1):
        shell_hits = []
        for m in range(r // 2 + 1, r + 1):
            tests += 1
            hit = local_first_high(m, gate, min(cap, base + r))
            if hit is not None:
                shell_hits.append((m, *hit))
        require(shell_hits == (expected if r == best else []), "cutoff disagreement")

    witnesses = []
    for m, when, site in expected:
        start, padding = lift(m, gate)
        replay = observed(start, best, gate, min(cap, base + best))
        require(replay is not None and replay[:3] == ((padding, m), when, site),
                "original source did not replay its local first high")
        witnesses.append({"m": m, "padding_halvings": padding, "first_high_clock": when,
                          "first_high_site": site, "terminal_repeat": replay[3]})
    return {"Y": gate, "X_as_power_of_two": 2 * gate, "base_clocks": base,
            "square_log_ceiling": cap, "first_cutoff": best,
            "window_at_first_cutoff": min(cap, base + best),
            "cutoff_and_landing_pairs_checked": tests, "dyadic_witnesses": witnesses}


def main():
    rows = [check_gate(gate) for gate in (512, 729, 2048, 4096, 8192)]
    require(any(r["window_at_first_cutoff"] < r["square_log_ceiling"] for r in rows),
            "missing uncapped-clock fixture")
    require(any(w["m"] < r["first_cutoff"] and
                w["first_high_clock"] == r["window_at_first_cutoff"]
                for r in rows for w in r["dyadic_witnesses"]),
            "missing first-cutoff witness gained on the last clock")
    # On +7 the literal path is 80,40,20,10,5,22,11,40. Its first high
    # after 5 repeats a site in the incoming dyadic prefix and is included.
    repeat = observed(80, 5, 30, 3, offset=7)
    require(repeat == ((4, 5), 3, 40, True), "lost terminal high at a repeated state")
    require(observed(80, 5, 30, 2, offset=7) is None, "credited a late high")
    require(observed(80, 5, 41, 20, offset=7) is None, "continued past original repeat")
    receipt = {"scope": "Finite ordinary 3x+1 frontiers for X=4^Y; one +7 stopping control. "
                        "No original-sample probability or asymptotic estimate is computed.",
               "native": rows, "plus_7_control": {"source": 80, "cutoff": 5, "gate": 30,
               "landing_clock": 4, "postlanding_first_high_clock": 3, "terminal_high": 40,
               "repeated_from_dyadic_prefix": True}}
    Path(__file__).with_suffix(".json").write_text(json.dumps(receipt, indent=2) + "\n",
                                                   encoding="utf-8")


if __name__ == "__main__":
    main()
