"""Exact finite audits for parity languages, distinct futures and half-drawdowns."""
import argparse
from collections import Counter
from fractions import Fraction
import json
from pathlib import Path


CYCLES = {
    1: [(1, 2)],
    5: [(5, 2), (1, 3), (19, 5), (23, 5), (187, 27), (347, 27)],
    7: [(7, 2), (5, 4)],
    13: [(13, 2), (1, 4), (131, 24), (211, 8)],
    61: [(61, 2), (1, 6), (235, 66)],
}


def require(condition, details):
    if not condition:
        raise ValueError(details)


def step(x, d):
    return (3 * x + d) // 2 if x % 2 else x // 2


def gain_spans(r):
    """Enumerate words and extrema of 2^r times their prefix gains."""
    for word in range(1 << r):
        g = low = high = 1 << r
        for j in range(r - 1, -1, -1):
            g = (g // 2) * (3 if (word >> j) & 1 else 1)
            low, high = min(low, g), max(high, g)
        yield word, low, high


def words_from_intercepts(r, p, q):
    """Enumerate paths inside multiplicative strips of width p/q via open cells."""
    gains = [[3 ** s << (r - j) for s in range(j + 1)] for j in range(r + 1)]
    # An intercept h allows a prefix of scaled gain g iff q*g < h < p*g.
    low, high = q * gains[0][0], p * gains[0][0]
    cuts = sorted({end for row in gains for g in row for end in (q*g, p*g)
                   if low <= end <= high})
    words = set()
    for left, right in zip(cuts, cuts[1:]):
        midpoint_twice = left + right
        paths = [(0, 0)]
        for row in gains[1:]:
            allowed = {s for s, g in enumerate(row) if 2*q*g < midpoint_twice < 2*p*g}
            paths = [(2*word + bit, count + bit) for word, count in paths
                     for bit in (0, 1) if count + bit in allowed]
        words.update(word for word, _ in paths)
    return words


def check_strips():
    widths = ((3, 1), (7, 2), (5, 1))
    counts = {f"{p}/{q}": [] for p, q in widths}
    for r in range(13):
        spans = list(gain_spans(r))
        for p, q in widths:
            words = {w for w, low, high in spans if q * high < p * low}
            require(words == words_from_intercepts(r, p, q), ("intercept cells", r, p, q))
            if (p, q) == (3, 1):
                require(len(words) == r + 1, ("critical complexity", r))
            require(((1 << r) - 1 in words) == (q * 3**r < p * 2**r), ("all odd", r, p, q))
            require((0 in words) == (q * 2**r < p), ("all even", r, p, q))
            counts[f"{p}/{q}"].append(len(words))
    return {"lengths": list(range(13)), "strict_strip_counts": counts}


def future_word(x, d, length):
    word = 0
    for _ in range(length):
        word = 2 * word + x % 2
        x = step(x, d)
    return word


def check_futures():
    rows = []
    for d, controls in CYCLES.items():
        states = set()
        for start in range(1, 257):
            x = start
            for _ in range(96):
                states.add(x)
                x = step(x, d)
        cycles = []
        for start, period in controls:
            x = start
            cycle = []
            for _ in range(period):
                cycle.append(x)
                x = step(x, d)
            require(x == start and len(set(cycle)) == period, ("cycle", d, start, period))
            cycles.append(cycle)
            states.update(cycle)
        checked = 0
        clocks = sorted(set(range(1, 13)) | {max(states).bit_length()})
        for j in clocks:
            words = {}
            for x in states:
                if x < 1 << j:
                    word = future_word(x, d, j)
                    require(word not in words, ("equal future", d, j, x, words.get(word)))
                    words[word] = x
            checked += len(words)
            for cycle in cycles:
                for i, x in enumerate(cycle):
                    word = 0
                    for h in range(j):
                        word = 2 * word + cycle[(i + h) % len(cycle)] % 2
                    if x < 1 << j:
                        require(words.get(word) == x, ("cycle future", d, j, x))
        rows.append({"offset": d, "cycle_phases": sum(map(len, cycles)), "cycles": len(cycles),
                     "clocks": clocks, "distinct_states": len(states), "state_clock_checks": checked})
    return rows


def check_half_drawdowns():
    prefixes = equalities = 0
    for start in range(1, 5001):
        x = peak = start
        seen = set()
        evens = restarts = 0
        for t in range(256):
            if x in seen:
                break
            seen.add(x)
            if 2 * x < peak:
                restarts += 1
                peak = x
            else:
                peak = max(peak, x)
            slack = t + 4 * restarts + 2 - 3 * evens
            require(slack >= 0, ("half-drawdown", start, t, evens, restarts))
            prefixes += 1
            equalities += int(slack == 0)
            evens += int(x % 2 == 0)
            x = step(x, 1)
    return {"starts": 5000, "simple_prefixes": prefixes, "equalities": equalities}


def audit_peak_cap(path, peaks, resets, drop, low, cap, counts):
    clock = low.bit_length()
    end = len(path) - 1
    require(cap > drop * low, (drop, low, cap))
    truncated = [min(peak, cap) for peak in peaks]
    upward = [Fraction(1)]
    for old, new in zip(truncated, truncated[1:]):
        gain = Fraction(new, old) if new > old else 1
        upward.append(upward[-1] * gain)
    local_resets = sum(path[i] <= cap for i in resets)
    require(upward[-1] <= cap * (2 * drop) ** local_resets, ("truncated variation", path, cap))
    counts["resets_above_cap"] += len(resets) - local_resets
    counts["resets_at_cap"] += sum(path[i] == cap for i in resets)
    counts["cap_cases"] += 1

    threshold = Fraction(cap, low) / drop
    complete = clipped = 0
    loads = [0] * len(path)
    for i, x in enumerate(path):
        if x > low:
            continue
        stop = min(i + clock, end)
        hit = next((j for j in range(i + 1, stop + 1) if peaks[j] >= cap), None)
        if hit is None:
            continue
        require(upward[hit] >= threshold * upward[i], ("single cap crossing", i, hit, path))
        for j in range(i + 1, hit + 1):
            loads[j] += 1
        if i + clock <= end:
            complete += 1
        else:
            clipped += 1
        counts["first_hits_on_terminal_state"] += int(hit == end)
        counts["first_hits_exactly_at_cap"] += int(peaks[hit] == cap)
    require(max(loads) <= clock, ("crossing overlap", loads, clock))
    for number in (complete, complete + clipped):
        require(threshold ** number <= upward[-1] ** clock, ("cap crossing count", number, path))
    counts["complete_crossings"] += complete
    counts["terminal_clipped_crossings"] += clipped
    counts["max_simultaneous_charges"] = max(counts["max_simultaneous_charges"], max(loads))
    return upward[-1], local_resets, complete, clipped


def check_localized_counts():
    rows = []
    for d in CYCLES:
        counts = Counter()
        for start in (1, 3, 7, 9, 15, 19, 23, 27, 31, 41, 57, 63):
            x = start
            trajectory = []
            while len(trajectory) < 48 and x not in trajectory:
                trajectory.append(x)
                x = step(x, d)
            for size in sorted({1, min(5, len(trajectory)), min(16, len(trajectory)), len(trajectory)}):
                path = trajectory[:size]
                for drop in (Fraction(3, 2), Fraction(2), Fraction(7, 2)):
                    peaks = [path[0]]
                    resets = []
                    for i, x in enumerate(path[1:], 1):
                        if drop * x < peaks[-1]:
                            resets.append(i)
                            peaks.append(x)
                        else:
                            peaks.append(max(peaks[-1], x))
                    for low in (8, 16, 32):
                        boundary = drop * low
                        caps = {int(boundary) + 1, int(2 * boundary)}
                        first_high = next((x for x in path if x > boundary), None)
                        if first_high is not None:
                            caps.add(first_high)
                        for cap in sorted(caps):
                            audit_peak_cap(path, peaks, resets, drop, low, cap, counts)
        require(counts["complete_crossings"] and counts["terminal_clipped_crossings"]
                and counts["first_hits_exactly_at_cap"] and counts["first_hits_on_terminal_state"]
                and counts["resets_above_cap"] and counts["max_simultaneous_charges"] > 1,
                ("missing cap control", d, counts))
        rows.append({"offset": d, **counts})
    path = [15, 23, 35, 53, 80, 40, 20]
    require(all(step(x, 1) == y for x, y in zip(path, path[1:])), path)
    # Both low starts reach cap 35 at clock two. The reset at 40 lies above the cap.
    fixture = Counter()
    values = audit_peak_cap(path, path, [5, 6], Fraction(4, 3), 24, 35, fixture)
    require(values == (Fraction(7, 3), 1, 2, 0) and fixture["resets_above_cap"] == 1,
            ("explicit crossing", values, fixture))
    return {"by_offset": rows, "witness": {"native_path": path, "drop": [4, 3], "low": 24,
            "cap": 35, "clock": 5, "upward_product": [7, 3], "local_resets": 1, "complete_crossings": 2}}


def main():
    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true")
    mode.add_argument("--stdout-only", action="store_true")
    args = parser.parse_args()
    result = {"strips": check_strips(), "futures": check_futures(),
              "half_drawdowns": check_half_drawdowns(), "local_caps": check_localized_counts()}
    data = json.dumps(result, indent=2, sort_keys=True) + "\n"
    receipt = Path(__file__).resolve().with_suffix(".json")
    if args.check:
        require(receipt.read_text() == data, "receipt differs")
    elif not args.stdout_only:
        receipt.write_text(data)
    print(data, end="")


if __name__ == "__main__":
    main()
