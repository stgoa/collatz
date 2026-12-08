"""Exact finite passage and parity checks for the shortcut map."""

from array import array
from collections import Counter
from fractions import Fraction
from itertools import product
import json
from pathlib import Path


def check(ok, msg):
    if not ok:
        raise ValueError(msg)


def step(n, d):
    return (3*n + d)//2 if n % 2 else n//2


def trace(n, d):
    states = []
    seen = set()
    while n not in seen:
        states.append(n)
        seen.add(n)
        n = step(n, d)
        check(len(states) < 2000, "finite replay exceeded its clock limit")
    return states


def odd_landing(states, cutoff):
    return next((x for x in states if x % 2 and x <= cutoff), None)


def odd_step(x, d):
    x = 3*x + d
    return x // (x & -x)


def syracuse_passage(x, cutoff, d):
    seen = set()
    while x is not None and x > cutoff and x not in seen:
        seen.add(x)
        x = odd_step(x, d)
    return x if x is not None and x <= cutoff else None


def scale_margins():
    alpha = Fraction(1001, 1000)
    rho_upper = Fraction(967, 1000)
    # rho² = (2+sqrt(3))/4. The exact upper bound implies
    # rho^J < 2^(-J/25), up to the harmless floor in J.
    root_upper = 4*rho_upper**2 - 2
    check(root_upper > 0 and root_upper**2 > 3, "square-root moment bound")
    check(2*rho_upper**25 < 1, "twenty-five-clock moment")
    clock = Fraction(1, 4)
    endpoint_drop = Fraction(1, 100)
    saving = clock/25 - endpoint_drop/2
    check(saving > 0, "strict terminal Markov saving")
    gaps = {
        "initial_log_height_drop": alpha - alpha**-4,
        "comparison_log_height_drop": alpha**2 - alpha**-1,
        "later_peak_buffer": alpha**3 - alpha**2,
        "clock_per_binary_digit": clock,
        "endpoint_log_height_drop_budget": endpoint_drop,
        "terminal_markov_power_saving": saving,
        "square_root_moment_upper_bound": rho_upper,
    }
    for key in ("initial_log_height_drop", "comparison_log_height_drop"):
        check(gaps[key] < endpoint_drop, key)
    check(gaps["later_peak_buffer"] > Fraction(1, 1000), "peak buffer")
    return {key: str(val) for key, val in gaps.items()}


def fair_guard(bits, ceiling):
    numerator = denominator = 1
    for i, bit in enumerate(bits, 1):
        numerator *= 3 if bit else 1
        denominator *= 2
        if numerator > ceiling * denominator:
            return i, Fraction(numerator, denominator)
    return None, Fraction(numerator, denominator)


def finite_parity():
    k = 10
    length = 2**k
    words = list(product((0, 1), repeat=k))
    law = [fair_guard(w, 2) for w in words]
    survivor_count = sum(t is None for t, _ in law)
    # Each stopped contribution is still counted with the multiplicity of
    # its unused suffix. This gives an exact finite martingale identity.
    check(sum(v for _, v in law) == length, "stopped gain has mean one")
    check(all(v > 2 for t, v in law if t is not None), "strict crossings")
    padded = {}
    for e in range(5):
        event = [fair_guard(w, 2**(e+1))[0] is not None for w in words]
        numerator = sum(event)
        check(numerator * 2**(e+1) <= length, "dyadic dilution bound")
        for w, crossed in zip(words, event):
            check(crossed == (fair_guard((0,)*e + w, 2)[0] is not None),
                  "halving prefix and threshold disagree")
        padded[str(e)] = numerator
    source = 2**24
    for d in (1, 5, 7, 13, 61):
        observed = set()
        for n in range(source, source+length):
            x = n
            word = []
            first = None
            for j in range(1, k+1):
                word.append(x % 2)
                x = step(x, d)
                if first is None and x > 2*n:
                    first = j
            check(first == fair_guard(word, 2)[0], "actual finite crossing")
            observed.add(tuple(word))
        check(len(observed) == length, "binary parity bijection")
    return {"word_length": k, "words_per_control": length,
            "first_crossings": length-survivor_count, "survivors": survivor_count,
            "crossings_after_prefixed_halvings": padded}


def weighted_residues():
    lo, hi, modulus = 257, 1023, 16
    weights = [sum((Fraction(1, n) for n in range(lo, hi+1, 2)
                    if n % modulus == residue), Fraction())
               for residue in range(1, modulus, 2)]
    harmonic = sum(weights)
    # Monotone weights on successive odd inputs give partial-sum
    # discrepancy at most one per class. Summation by parts costs 1/lo.
    tv = sum(abs(w/harmonic - Fraction(2, modulus)) for w in weights) / 2
    check(all(abs(w - 2*harmonic/modulus) <= Fraction(1, lo) for w in weights),
          "harmonic residue discrepancy")
    check(tv <= Fraction(modulus, 4*lo)/harmonic, "harmonic residue TV")
    return {"inclusive_interval": [lo, hi], "modulus": modulus,
            "odd_terms": (hi-lo)//2+1, "tv_times_million_rounded_up":
            (10**6*tv.numerator + tv.denominator-1)//tv.denominator}


def passages():
    cutoffs = [1, 5, 16, 37, 64]
    result = {}
    for d in (1, 5, 7, 13, 61):
        counts = Counter()
        for n in range(257, 513):
            states = trace(n, d)
            u = n // (n & -n)
            finite = trace(u, d)
            for i, hi in enumerate(cutoffs):
                high = syracuse_passage(u, hi, d)
                check(high == odd_landing(states, hi), "odd/shortcut first cut")
                check(high == odd_landing(finite, hi), "initial valuation stripping")
                for lo in cutoffs[:i]:
                    low = syracuse_passage(u, lo, d)
                    check(low == syracuse_passage(high, lo, d), "killed composition")
                    counts["nested"] += 1
                    if high is None:
                        counts["miss_at_both"] += 1
                    elif low is None:
                        counts["miss_only_at_lower"] += 1
                if high is not None:
                    p = next(j for j, x in enumerate(states) if x <= hi)
                    h = states[p]
                    check(h // (h & -h) == high, "first shortcut cut stripping")
                    while h != high:
                        check(h % 2 == 0, "the bridge to the odd landing must halve")
                        h //= 2
                        counts["even_bridge_halvings"] += 1
            hit = next((j for j, x in enumerate(states) if x == 1), len(states))
            cross = next((j for j, x in enumerate(states) if x > 2*n), len(states))
            label = ("one_before_double" if hit < cross else
                     "double_before_one" if cross < hit else "neither")
            counts[label] += 1
        result[str(d)] = dict(sorted(counts.items()))
    # At +5 divisibility by five is invariant and scaling native states
    # commutes exactly. Compare complete preperiod plus one true period.
    for n in range(1, 513):
        scaled = trace(5*n, 5)
        check(scaled == [5*x for x in trace(n, 1)], "all scaled states")
        check(1 not in scaled, "nonunit control")
    return {"inclusive_seeds": [257, 512], "cutoffs": cutoffs,
            "ordinary_shortcut_controls": result, "scaled_full_plus_five_traces": 512}


def native_census():
    endpoints = {2**16: 37202, 2**20: 602691}
    cap = 2*max(endpoints)
    failed, active = cap+1, cap+2
    peaks = array("I", [0]) * (cap+1)
    peaks[1] = 1
    passing = 0
    rows = []
    for n in range(1, max(endpoints)+1):
        x = n
        path = []
        while x <= cap and peaks[x] == 0:
            peaks[x] = active
            path.append(x)
            x = step(x, 1)
        peak = failed if x > cap or peaks[x] == active else peaks[x]
        for x in reversed(path):
            peak = max(peak, x)
            peaks[x] = peak
        success = peaks[n] <= 2*n
        if n <= 4096:
            seen = set()
            x = n
            while x != 1 and x <= 2*n and x not in seen:
                seen.add(x)
                x = step(x, 1)
            check(success == (x == 1), "independent literal native census")
        passing += success
        if n in endpoints:
            check(passing == endpoints[n], "complete native count")
            rows.append({"inclusive_first": 1, "inclusive_last": n,
                         "one_before_strict_doubling": passing})
    return {"directly_replayed_through": 4096, "rows": rows}


def main():
    receipt = {"scale_margins": scale_margins(), "parity": finite_parity(),
               "harmonic_residues": weighted_residues(), "passage": passages(),
               "native_census": native_census()}
    raw = json.dumps(receipt, indent=2, sort_keys=True) + "\n"
    Path(__file__).with_suffix(".json").write_text(raw, encoding="utf-8")
    print(raw, end="")


if __name__ == "__main__":
    main()
