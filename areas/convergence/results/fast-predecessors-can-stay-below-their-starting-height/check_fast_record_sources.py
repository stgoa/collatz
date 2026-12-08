"""Exact prefix, clock and padding checks for the fast capped predecessors."""

import json
from fractions import Fraction
from functools import lru_cache
from pathlib import Path


def require(ok, message):
    if not ok:
        raise ValueError(message)


def log_unit(v, terms=14):
    z = (v - 1) / (v + 1)
    lo = 2 * sum(z**(2*i + 1) / (2*i + 1) for i in range(terms))
    hi = lo + 2*z**(2*terms + 1) / ((2*terms + 1)*(1-z*z))
    return lo, hi


@lru_cache(maxsize=None)
def clock(n, t, rate):
    # Use the atanh series after reducing n/t to [1,2]. Endpoints are exact.
    v, k = Fraction(n, t), 0
    require(v >= 1, "clock outside sampled range")
    while v >= 2:
        v /= 2
        k += 1
    lo, hi = log_unit(v)
    a, b = log_unit(Fraction(2))
    lower, upper = int(rate * (lo + k*a)), int(rate * (hi + k*b))
    require(lower == upper, "clock floor not certified")
    return lower


def step(x, d):
    return 3*x + d if x % 2 else x // 2


def path(x, d, t, budget):
    vals = [x]
    while vals[-1] != t and len(vals) <= budget:
        vals.append(step(vals[-1], d))
    return vals


def padding(d, t):
    raw, odd = Fraction(523, 50), Fraction(34881, 10000)
    cores = 0
    levels = {1: 0, 2: 0}
    inputs = set()
    octave_sources = set()
    octave_caps = {1: 0, 2: 0}
    for m in range(t + 2, 514, 2):
        trace = path(m, d, t, clock(m, t, raw))
        if trace[-1] != t:
            continue
        odd_steps = sum(x % 2 for x in trace[:-1])
        if odd_steps > clock(m, t, odd):
            continue
        x = m
        for _ in range(odd_steps):
            z = 3*x + d
            x = z // (z & -z)
        require(x == t, "odd replay missed target")
        cores += 1
        if m < 512:
            n = m
            while n < 512:
                n *= 2
            require(n < 1024 and n not in octave_sources, "octave padding collision")
            octave_sources.add(n)
            actual = path(n, d, t, clock(n, t, raw))
            require(actual[-len(trace):] == trace and odd_steps <= clock(n, t, odd),
                    "octave padding changed the timely suffix")
            for u in octave_caps:
                if max(trace) <= u * 512:
                    require(max(actual) <= u * n, "octave peak transfer failed")
                    octave_caps[u] += 1
        for k in range(6):
            n = 2**k * m
            require(n not in inputs, "two padded cores coincide")
            inputs.add(n)
            actual = path(n, d, t, clock(n, t, raw))
            require(actual[k:] == trace and odd_steps <= clock(n, t, odd),
                    "padded witness lost its clock")
            for u in levels:
                fits = max(trace) <= u*n
                require(fits == (max(actual) <= u*n), "peak transfer")
                levels[u] += int(fits)
    require(cores > 0 and levels[1] > 0, "empty finite fixture")
    return {"d": d, "target": t, "timely_odd_cores": cores,
            "distinct_padded_inputs": len(inputs), "within_cap": levels,
            "padded_into_octave_512": len(octave_sources),
            "octave_sources_certified_from_core_peak": octave_caps}


def fair_prefixes(h=11):
    mod = 2**h
    thresholds = [2, 4, 8, 16]
    crossings = dict.fromkeys(thresholds, 0)
    odd_crossings = dict.fromkeys(thresholds, 0)
    words = set()
    for r in range(mod):
        m = 3**h * mod + r
        x, odd, bits = m, 0, 0
        events = set()
        for j in range(1, h + 1):
            parity = x % 2
            odd += parity
            bits = 2*bits + parity
            intermediate = step(x, 1)
            x = intermediate // 2 if parity else intermediate
            for a in thresholds:
                crossed = 3**odd > (a // 2) * 2**j
                require((x > (a // 2)*m) == crossed, "affine comparison")
                if max(intermediate, x) > a*m:
                    require(crossed, "missed raw crossing")
                if crossed:
                    events.add(a)
        words.add(bits)
        for a in events:
            crossings[a] += 1
            odd_crossings[a] += m % 2
    require(len(words) == mod, "complete period lacks a word")
    require(all(a * count <= 2 * mod for a, count in crossings.items()), "martingale bound")
    require(all(2 * a * count <= 3 * mod for a, count in odd_crossings.items()),
            "odd-first-bit martingale bound")
    return {"prefix_length": h, "words": mod, "slope_crossings_at_half_cap": crossings,
            "slope_crossings_with_first_bit_odd": odd_crossings}


def run():
    l34, u34 = log_unit(Fraction(4, 3))
    l2, u2 = log_unit(Fraction(2))
    require(Fraction(285, 1000) < l34 < u34 < Fraction(3, 10), "drift margins")
    require(Fraction(7, 100) + Fraction(46, 100)*2*u2 < 1, "suffix escape margin")
    require(Fraction(523, 50)*l2 > 1, "padding time margin")
    checks = [padding(d, t) for d, t in [(1, 1), (1, 5), (1, 7), (1, 13),
                                          (1, 61), (5, 5), (7, 7), (13, 13), (61, 61)]]
    return {"odd_core_max": 513, "padding_range": [0, 5], "clock_and_cap_checks": checks,
            "prefix_check": fair_prefixes()}


if __name__ == "__main__":
    Path(__file__).with_suffix(".json").write_text(
        json.dumps(run(), indent=2, sort_keys=True) + "\n", encoding="utf-8")
