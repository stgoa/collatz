"""Certify the fair-parity crossing probability and replay physical examples."""
from collections import Counter
from fractions import Fraction
from itertools import product
import json
from pathlib import Path


HORIZON = 800
RATIO = Fraction(967, 1000)
PLACES = 12


def require(condition, explanation):
    if not condition:
        raise RuntimeError(explanation)


def killed_counts(horizon, factor=2):
    """Group surviving words by odd count. Absorb strict crossings immediately."""
    powers = [3**s for s in range(horizon + 1)]
    alive = [1]
    hit_by = [0]
    for k in range(1, horizon + 1):
        threshold = factor << k
        next_alive = [0] * (len(alive) + 1)
        newly_hit = 0
        for s, count in enumerate(alive):
            next_alive[s] += count  # appending an even step halves the slope
            if powers[s + 1] > threshold:
                newly_hit += count
            else:
                next_alive[s + 1] += count
        hit_by.append(2 * hit_by[-1] + newly_hit)
        require(sum(next_alive) + hit_by[-1] == 1 << k, "lost parity strings")
        alive = next_alive
    return hit_by


def brute_binary_words(length):
    count = 0
    for bits in product((0, 1), repeat=length):
        threes = 1
        for k, bit in enumerate(bits, 1):
            if bit:
                threes *= 3
            if threes > 1 << (k + 1):
                count += 1
                break
    return count


def check_two_rung_convolution(counts, horizon=15):
    """Enumerate the restarted experiment and compare exact completion clocks."""
    first_at = [0] + [counts[k] - 2 * counts[k - 1] for k in range(1, horizon + 1)]
    observed = Counter()
    for bits in product((0, 1), repeat=horizon):
        numerator = denominator = 1
        successes = 0
        for k, bit in enumerate(bits, 1):
            numerator *= 3 if bit else 1
            denominator *= 2
            if numerator > 2 * denominator:
                successes += 1
                if successes == 2:
                    observed[k] += 1
                    break
                numerator = denominator = 1
    for k in range(1, horizon + 1):
        two_at = sum(first_at[j] * first_at[k - j] for j in range(1, k))
        require(observed[k] == two_at * 2**(horizon - k), "two-rung convolution failed")
    return {
        "horizon": horizon,
        "full_words": 2**horizon,
        "words_completing_at_least_two_climbs": sum(observed.values()),
        "completion_clock_counts_among_full_words": dict(sorted(observed.items())),
    }


def outward_fraction(value, upward):
    scaled = value * 10**PLACES
    units = -(-scaled.numerator // scaled.denominator) if upward else (
        scaled.numerator // scaled.denominator
    )
    return f"{units // 10**PLACES}.{units % 10**PLACES:0{PLACES}d}"


def certify_walk():
    counts = killed_counts(HORIZON)
    for k in range(1, 13):
        require(brute_binary_words(k) == counts[k], "literal word count disagrees")
    # E[sqrt(3^S_k / 2^k)] = rho^k, rho^2 = (2+sqrt(3))/4.
    # Markov and a union bound give sum_{k>HORIZON} rho^k / sqrt(2).
    radical_bound = 4 * RATIO**2 - 2
    require(radical_bound > 0 and radical_bound**2 > 3, "invalid Chernoff ratio")
    tail = RATIO ** (HORIZON + 1) / (1 - RATIO)
    lower = Fraction(counts[-1], 1 << HORIZON)
    lo = outward_fraction(lower, False)
    hi = outward_fraction(lower + tail, True)
    require(Fraction(hi) - Fraction(lo) < Fraction(1, 10**8), "interval too wide")
    return counts, {
        "horizon": HORIZON,
        "finite_crossing_word_count": str(counts[-1]),
        "finite_total_word_count": f"2^{HORIZON}",
        "chernoff_ratio_upper": str(RATIO),
        "tail_upper_formula": f"(967/1000)^{HORIZON + 1}/(1-967/1000)",
        "tail_upper_rounded_up": outward_fraction(tail, True),
        "infinite_probability_interval_outward": [lo, hi],
        "two_successes_infinite_probability_interval_outward": [
            outward_fraction(Fraction(lo)**2, False), outward_fraction(Fraction(hi)**2, True)
        ],
        "two_rung_finite_convolution": check_two_rung_convolution(counts),
        "crossing_by_horizon_counts_verified_by_enumeration_through": 12,
    }


def step(x, offset):
    return (3 * x + offset) // 2 if x % 2 else x // 2


def physical_crossing(n, offset):
    """Before a strict crossing, at most 2n distinct positive states occur."""
    visited = {n}
    x = n
    for k in range(1, 2 * n + 1):
        x = step(x, offset)
        if x > 2 * n:
            return True, k
        if x in visited:
            return False, k
        visited.add(x)
    raise RuntimeError("neither a crossing nor a repeat within 2n steps")


def physical_ladder(n, offset, cap):
    """Decide at least cap climbs, or identify the cycle at the first failure."""
    base = n
    bases = []
    arrival_clocks = []
    elapsed = 0
    for rung in range(1, cap + 1):
        x = base
        segment = [base]
        index = {base: 0}
        for k in range(1, 2 * base + 1):
            x = step(x, offset)
            if x > 2 * base:
                require(x <= (3 * (2 * base - 1) + offset) // 2, "overshoot bound")
                elapsed += k
                base = x
                bases.append(base)
                arrival_clocks.append(elapsed)
                break
            if x in index:
                cycle = segment[index[x]:]
                require(step(cycle[-1], offset) == x, "terminal cycle did not close")
                require(max(cycle) <= 2 * base, "cycle permits another climb")
                elapsed += k
                if offset == 1:
                    require(elapsed <= n * (3**rung - 1), "decision exceeded clock bound")
                return bases, arrival_clocks, (min(cycle), len(cycle))
            index[x] = len(segment)
            segment.append(x)
        else:
            raise RuntimeError("no rung decision within its physical deadline")
        if offset == 1:
            require(elapsed <= n * (3**rung - 1), "decision exceeded clock bound")
    return bases, arrival_clocks, None


def compare_prefix(n, offset, length):
    x = n
    threes = 1
    intercept = 0
    word = 0
    physical_hit = slope_hit = None
    for k in range(1, length + 1):
        if x % 2:
            word |= 1 << (k - 1)
            threes *= 3
            intercept = 3 * intercept + (1 << (k - 1)) * offset
        x = step(x, offset)
        require((x << k) == threes * n + intercept, "affine word identity failed")
        require(0 <= intercept <= offset * (3**k - 2**k), "intercept bound failed")
        if threes > 1 << (k + 1) and slope_hit is None:
            slope_hit = k
        if x > 2 * n and physical_hit is None:
            physical_hit = k
        require(threes <= 1 << (k + 1) or x > 2 * n, "positive offset comparison")
    if n > offset * (3**length - 2**length):
        require(physical_hit == slope_hit, "fixed-length exact comparison failed")
    return word, physical_hit, slope_hit


def octave_row(start, counts, offset=1, length=7):
    parity_distribution = Counter()
    slope_hits = prefix_hits = total_hits = latest_stop = 0
    cap = 3
    at_least = [0] * cap
    failed_at = Counter()
    for n in range(start, 2 * start):
        word, physical, slope = compare_prefix(n, offset, length)
        parity_distribution[word] += 1
        slope_hits += slope is not None
        prefix_hits += physical is not None
        ever, stop = physical_crossing(n, offset)
        total_hits += ever
        latest_stop = max(latest_stop, stop)
        bases, clocks, cycle = physical_ladder(n, offset, cap)
        require(bool(bases) == ever, "one-rung and ladder decisions differ")
        if ever:
            require(clocks[0] == stop, "rung reset was at the wrong clock")
        for j in range(len(bases)):
            at_least[j] += 1
        if cycle is not None:
            failed_at[(len(bases) + 1, *cycle)] += 1
        require((physical is not None) == (ever and stop <= length), "prefix mismatch")
        if physical is not None:
            require(physical == stop, "first crossing clock mismatch")
    require(start % (1 << length) == 0, "incomplete parity period")
    require(len(parity_distribution) == 1 << length, "missing parity word")
    require(set(parity_distribution.values()) == {start >> length}, "parity not balanced")
    require(slope_hits == counts[length] * (start >> length), "slope count mismatch")
    require(at_least[-1] + sum(failed_at.values()) == start, "lost terminal outcome")
    return {
        "d": offset, "start_inclusive": start, "end_exclusive": 2 * start,
        "prefix_clock": length, "slope_prefix_strict_crossings": slope_hits,
        "physical_prefix_strict_crossings": prefix_hits,
        "physical_all_time_strict_crossings": total_hits,
        "physical_no_crossing_certified_by_repeat": start - total_hits,
        "largest_crossing_or_repeat_clock": latest_stop,
        "at_least_one_two_three_relative_climbs": at_least,
        "first_failed_rung_and_terminal_cycle": [
            {"rung": j, "cycle_minimum": m, "shortcut_period": p, "starts": v}
            for (j, m, p), v in sorted(failed_at.items())
        ],
    }


def cycle_row(offset, seed, odd_period):
    states = []
    seen = set()
    x = seed
    while x not in seen:
        require(len(states) < 1000, "cycle control exceeded its verification window")
        seen.add(x)
        states.append(x)
        x = step(x, offset)
    require(x == seed, "fixture started before its cycle")
    require(sum(v % 2 for v in states) == odd_period, "incorrect odd period")
    peak = max(states)
    crossing_starts = 0
    for n in states:
        crossed, _ = physical_crossing(n, offset)
        require(crossed == (peak > 2 * n), "cycle maximum disagrees with event")
        crossing_starts += crossed
    return {
        "d": offset, "seed": seed, "odd_period": odd_period, "shortcut_period": len(states),
        "maximum": peak, "rotations_with_strict_crossing": crossing_starts,
    }


def completed_example(n, offset=1):
    bases, clocks, cycle = physical_ladder(n, offset, 16)
    require(cycle is not None, "example did not reach a terminal cycle")
    return {
        "d": offset, "start": n, "successful_climbs": len(bases),
        "first_crossing_heights": bases, "first_crossing_shortcut_clocks": clocks,
        "terminal_cycle_minimum_and_shortcut_period": cycle,
    }


def main():
    counts, walk = certify_walk()
    offsets = [(1, 1, 1), (5, 19, 3), (7, 5, 2), (13, 211, 5), (61, 235, 41)]
    receipt = {
        "threshold": "strictly greater than twice the current base; reset at the actual crossing height; shortcut clock",
        "walk": walk,
        "literal_integer_octaves": [octave_row(x, counts) for x in (128, 512, 4096)],
        "other_offset_octave_controls": [octave_row(128, counts, d) for d in (5, 7, 13, 61)],
        "literal_periodic_controls": [cycle_row(*fixture) for fixture in offsets],
        "complete_relative_climbs": [completed_example(n) for n in (1, 3, 27, 703)],
        "scope": "The integer rows are exact finite counts; the probability enclosure concerns the independent fair-parity walk.",
    }
    target = Path(__file__).with_suffix(".json")
    target.write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
