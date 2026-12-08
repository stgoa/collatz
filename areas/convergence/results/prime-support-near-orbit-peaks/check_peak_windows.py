"""Replay prime-power return costs at genuine odd peaks using integer arithmetic."""

import json
from math import gcd, prod
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def ceil_log2(value):
    return (value - 1).bit_length()


def odd_step(value, additive):
    total = 3 * value + additive
    exponent = (total & -total).bit_length() - 1
    return total >> exponent, exponent


def factor_primes(value):
    primes = []
    divisor = 3
    while divisor * divisor <= value:
        if value % divisor == 0:
            primes.append(divisor)
            while value % divisor == 0:
                value //= divisor
        divisor += 2
    if value > 1:
        primes.append(value)
    return primes


def valuation(value, prime):
    exponent = 0
    while value % prime == 0:
        value //= prime
        exponent += 1
    return exponent


def audit_short_pairs(sites, clocks, primes, price):
    span = clocks[-1]
    receipt = []
    for gap in (1, 2, 4, 8):
        short = {}
        long_count = 0
        for prime in primes:
            previous = None
            long_for_prime = 0
            for index, value in enumerate(sites):
                if value % prime:
                    continue
                if previous is None or clocks[index] - clocks[previous] > gap:
                    long_for_prime += 1
                else:
                    pair = (previous, index)
                    short[pair] = short.get(pair, 1) * prime
                previous = index
            require(long_for_prime <= 1 + span // gap, "long-hit bound failed")
            long_count += long_for_prime
        total_short_distance = 0
        for (left, right), contribution in short.items():
            distance = clocks[right] - clocks[left]
            require(gcd(sites[left], sites[right]) % contribution == 0, "short pair lost divisibility")
            require(contribution <= 2 ** (price * distance), "short pair exceeded intercept price")
            total_short_distance += distance
        allowance = span * gap * (gap + 1) // 2
        require(total_short_distance <= allowance, "sum of short-pair distances exceeded budget")
        require(prod(short.values()) <= 2 ** (price * allowance), "aggregate short product failed")
        receipt.append([gap, long_count, len(short)])
    return receipt


def audit(sites, additive, primes, standard_window):
    height = sites[-1]
    length = len(sites)
    division_bound = ceil_log2(3 + additive)
    price = ceil_log2(6 * additive)
    clocks = [0]
    require(max(sites) == height, "last odd state is not a peak")
    for first, second in zip(sites, sites[1:]):
        expected, divisions = odd_step(first, additive)
        require(expected == second, "odd transition is not genuine")
        clocks.append(clocks[-1] + divisions)
    span = clocks[-1]
    require(span <= division_bound * (length - 1), "division budget exceeded")
    if standard_window:
        require(length == 1 + (height.bit_length() - 1) // (8 * division_bound),
                "peak-window length mismatch")
        require(min(sites) ** 8 >= height ** 7, "site fell below the peak floor")

    active_primes = []
    level_gaps = 0
    max_hit_level = 0
    squarefree_kernel_hits = 0
    for prime in sorted(primes):
        levels = [valuation(value, prime) for value in sites]
        highest = max(levels)
        if not highest:
            continue
        active_primes.append(prime)
        max_hit_level = max(max_hit_level, highest)
        for level in range(1, highest + 1):
            times = [clock for clock, exponent in zip(clocks, levels) if exponent >= level]
            power = prime ** level
            for left, right in zip(times, times[1:]):
                require(power <= 2 ** (price * (right - left)), "prime-power gap failed")
                level_gaps += 1
            require(power ** (len(times) - 1) <= 2 ** (price * span),
                    "summed prime-power gap failed")
        # The harmonic sum through E is at most 1+ceil(log2 E).
        require(prime ** sum(levels) <= height * 2 ** (price * span * (1 + ceil_log2(highest))),
                "total valuation bound failed")
        once = sum(exponent % 2 for exponent in levels)
        squarefree_kernel_hits += once
        require(prime ** once <= prime ** sum(exponent > 0 for exponent in levels)
                <= height * 2 ** (price * span), "squarefree contribution bound failed")

    return {"odd_sites": length, "shortcut_span": span, "active_tested_primes": active_primes,
            "largest_valuation_tested": max_hit_level, "checked_consecutive_level_gaps": level_gaps,
            "squarefree_kernel_hits": squarefree_kernel_hits,
            "short_pair_checks_g_long_hits_pairs": audit_short_pairs(sites, clocks, active_primes, price)}


def cycle_row(additive, initial, period):
    cycle = []
    current = initial
    for _ in range(period):
        require(current not in cycle, "control repeats early")
        cycle.append(current)
        current, _ = odd_step(current, additive)
    require(current == initial, "control does not close")
    peak = max(cycle)
    peak_at = cycle.index(peak)
    length = 1 + (peak.bit_length() - 1) // (8 * ceil_log2(3 + additive))
    require(length <= period, "control window exceeds period")
    primes = {prime for value in cycle for prime in factor_primes(value)}
    def ending_at_peak(count):
        return [cycle[(peak_at - offset) % period] for offset in reversed(range(count))]

    return {"additive": additive, "least_odd_period": period, "odd_peak": peak,
            "peak_window": audit(ending_at_peak(length), additive, primes, True),
            "two_full_laps": audit(ending_at_peak(2 * period + 1), additive, primes, False)}


def rising_row():
    initial = 2 ** 128 - 1
    states = [initial]
    for _ in range(127):
        value, exponent = odd_step(states[-1], 1)
        require(exponent == 1 and value > states[-1], "expected rising odd step")
        states.append(value)
    peak = 2 * 3 ** 127 - 1
    require(states[-1] == peak, "Mersenne peak formula failed")
    length = 1 + (peak.bit_length() - 1) // (8 * ceil_log2(4))
    primes = [p for p in range(3, 98, 2) if factor_primes(p) == [p]]
    return {"initial": initial, "odd_record": peak, "tested_prime_limit": 97,
            "peak_window": audit(states[-length:], 1, primes, True)}


def main():
    controls = [(1, 1, 1), (5, 19, 3), (7, 5, 2), (13, 211, 5), (61, 235, 41)]
    receipt = {"control_cycles": [cycle_row(*row) for row in controls],
               "finite_rising_orbit": rising_row()}
    path = Path(__file__).with_suffix(".json")
    path.write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
    print("Verified five cycles, closed-lap returns and one rising odd record.")


if __name__ == "__main__":
    main()
