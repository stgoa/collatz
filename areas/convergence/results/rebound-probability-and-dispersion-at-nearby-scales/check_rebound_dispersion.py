"""Exact finite checks for native first-entry cylinders and a multiplier crossing."""

import json
from collections import defaultdict
from fractions import Fraction
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def shortcut(n):
    return (3*n + 1) // 2 if n % 2 else n // 2


def ordinary(n):
    return 3*n + 1 if n % 2 else n // 2


def parity_code(site, length):
    code = 0
    for i in range(length):
        code |= (site % 2) << i
        site = shortcut(site)
    return code


def ceil_div(a, b):
    return -((-a) // b)


def first_entry_sample(R, max_t, next_bits):
    low, high = R+1, 7*R//4
    observed = defaultdict(list)
    misses = source_count = 0
    for n in range(low + (low % 2 == 0), high+1, 2):
        source_count += 1
        x = n
        odd_count = t = 0
        while x > R and t < max_t:
            odd_count += x % 2
            x = shortcut(x)
            t += 1
        if x > R:
            misses += 1
            continue
        raw = n
        for _ in range(t+odd_count):
            require(raw > R, "ordinary first entry occurred too early")
            raw = ordinary(raw)
        require(raw == x and R < 2*x <= 2*R, "physical landing disagrees")
        residue = n % (1 << t)
        observed[t, residue].append(n >> t)

    nonempty = blocks = covered_parameters = 0
    period = 1 << next_bits
    for t in range(1, max_t+1):
        stride = 1 << t
        for residue in range(1, stride, 2):
            lo = ceil_div(low-residue, stride)
            hi = (high-residue) // stride
            slope, constant = stride, residue
            ones = 0
            for _ in range(t):
                # Before entry x_i = slope*u + constant must be strictly above R.
                lo = max(lo, (R-constant)//slope + 1)
                odd = constant % 2
                ones += odd
                slope = (3 if odd else 1)*slope // 2
                constant = shortcut(constant)
            require(slope == 3**ones, "wrong slope at landing")
            hi = min(hi, (R-constant)//slope)
            expected = list(range(lo, hi+1))
            require(expected == observed.get((t, residue), []), "wrong first-entry interval")
            nonempty += bool(expected)
            # Partition every retained complete subinterval independently.
            for start in range(lo, hi-period+2, period):
                words = [parity_code(slope*u + constant, next_bits)
                         for u in range(start, start+period)]
                require(sorted(words) == list(range(period)), "future words not bijective")
                blocks += 1
                covered_parameters += period
    require(nonempty == len(observed) and blocks > 0, "missing populated cylinders")
    return {"R": R, "odd_sources_in": [low, high], "sources": source_count,
            "shortcut_cap": max_t, "misses_at_cap": misses, "nonempty_prefixes": nonempty,
            "future_bits": next_bits, "complete_periods": blocks,
            "parameters_in_complete_periods": covered_parameters}


def stopped_crossings(target, horizon, lower_barrier):
    # Frequency counts at the full horizon, with both fair and 3/4-odd coin weights.
    groups = defaultdict(lambda: [0, 0])
    for word in range(1 << horizon):
        numerator = 1
        for t in range(1, horizon+1):
            numerator *= 3 if word & (1 << (t-1)) else 1
            denominator = 1 << t
            if numerator >= target*denominator:
                prefix = word % denominator
                counts = groups[t, prefix]
                counts[0] += 1
                counts[1] += 3**bin(word).count("1")
                break
            if lower_barrier and numerator <= denominator:
                break
    fair = tilted = returned = Fraction(0)
    overshoots = []
    for (t, prefix), (count, weighted) in groups.items():
        M = Fraction(3**bin(prefix).count("1"), 1 << t)
        p, q = Fraction(count, 1 << horizon), Fraction(weighted, 4**horizon)
        require(p == Fraction(1, 1 << t) and q == M*p, "incorrect tilted cylinder mass")
        require(target <= M < Fraction(3, 2)*target, "incorrect upward overshoot")
        overshoots.append(M)
        fair += p
        tilted += q
        returned += q/M
    require(fair == returned and fair > 0, "stopped change of measure failed")
    return {"target": target, "horizon": horizon, "kill_on_return_to_at_most_1": lower_barrier,
            "successful_prefixes": len(groups), "fair_mass": str(fair), "tilted_mass": str(tilted),
            "tilted_expectation_of_inverse_multiplier_on_success": str(returned),
            "largest_stopped_multiplier": str(max(overshoots))}


def physical_example():
    n, R, Y = 32*31, 32, 100
    path = [n]
    while path[-1] > R:
        path.append(ordinary(path[-1]))
    index = len(path)-1
    reached = set(path)
    while path[-1] < Y:
        nxt = ordinary(path[-1])
        require(path[-1] != 1 and nxt not in reached, "premature stop in example")
        reached.add(nxt)
        path.append(nxt)
    require(path == [992, 496, 248, 124, 62, 31, 94, 47, 142], "physical example changed")
    shortcut_prefix = [path[index]]
    while shortcut_prefix[-1] < Y:
        shortcut_prefix.append(shortcut(shortcut_prefix[-1]))
    require(shortcut_prefix == [31, 47, 71, 107], "wrong shortcut ascent")
    require(len(path)-1 <= 8*(n-1).bit_length(), "global deadline exceeded")
    return {"source": n, "R": R, "Y": Y, "first_entry_clock": index,
            "ordinary_path_through_first_observed_high": path,
            "post_entry_shortcut_path_through_first_high": shortcut_prefix}


if __name__ == "__main__":
    result = {"scope": "Finite native identities; no asymptotic probabilities are estimated",
              "first_entry_cylinders": [first_entry_sample(*args)
                                        for args in ((128, 8, 2), (257, 8, 3), (1024, 9, 5))],
              "stopped_multiplier": [stopped_crossings(a, 12, barrier)
                                     for a in (2, 4, 7) for barrier in (False, True)],
              "ordinary_example": physical_example()}
    output = json.dumps(result, indent=2) + "\n"
    Path(__file__).with_suffix(".json").write_text(output, encoding="utf-8")
    print(output, end="")
