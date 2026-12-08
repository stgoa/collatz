"""Finite ordinary 3x+d checks for an observed high followed by a raw low return."""

import json
from math import factorial, isqrt, lcm
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def step(x, d):
    return 3 * x + d if x % 2 else x // 2


def raw_path(start, d, steps):
    path = [start]
    for _ in range(steps):
        path.append(step(path[-1], d))
    return path


def excursion_test(d, low, gate, budget):
    """Return the shortest completed first excursion containing a high."""
    best = None
    for start in range(1, low + 1):
        site = start
        first_high = None
        for clock in range(1, budget + 1):
            site = step(site, d)
            if site >= gate and first_high is None:
                first_high = (clock, site)
            if site <= low:
                if first_high is not None:
                    witness = (clock, start, *first_high, site)
                    if best is None or witness < best:
                        best = witness
                break
    return best


def brute_test(d, low, gate, budget):
    """Scan all high/later-low pairs, including ones after a previous low return."""
    shortest = None
    for start in range(1, low + 1):
        path = raw_path(start, d, budget)
        for end in range(1, budget + 1):
            if path[end] <= low and max(path[:end]) >= gate:
                if shortest is None or end < shortest:
                    shortest = end
                break
    return shortest


def stopped_clock(path, deadline):
    seen = set()
    for clock in range(deadline + 1):
        site = path[clock]
        if site == 1 or site in seen:
            return clock
        seen.add(site)
    return deadline


def events(path, stop, cutoff, low, gate, window, future):
    """Only high observation is censored. The forward return clock is raw."""
    entry = next((i for i in range(stop + 1) if path[i] <= cutoff), None)
    first_low = next((i for i, site in enumerate(path) if site <= low), len(path))
    if entry is None:
        return False, False, False, False
    end = min(stop, entry + window)
    before = returning = after_low = after_stop = False
    for clock in range(entry, end + 1):
        if path[clock] < gate:
            continue
        before |= clock < first_low
        back = next((i for i in range(clock + 1, clock + future + 1)
                     if path[i] <= low), None)
        if back is not None:
            returning = True
            after_low |= clock >= first_low
            after_stop |= back > stop
    return before, returning, after_low, after_stop


def reciprocal_window_end(x):
    """Exact floor of x^(1001/1000)."""
    target = x**1001
    lo, hi = x, 2 * x
    while hi**1000 <= target:
        hi *= 2
    while hi - lo > 1:
        mid = (hi + lo) // 2
        if mid**1000 <= target:
            lo = mid
        else:
            hi = mid
    return lo


def census(d, x, last, cutoff, gate, window, future, lows, budget):
    require(budget >= window + future, "screen must cover both clocks")
    require(all(1 <= low <= cutoff < gate for low in lows), "cutoff order")
    labels = ("pre_low_high", "returning_high", "return_after_prior_low",
              "return_past_original_stop")
    scale = lcm(*range(x, last + 1))
    denominator = sum(scale // n for n in range(x, last + 1))
    counts = [[0] * len(labels) for _ in lows]
    weights = [[0] * len(labels) for _ in lows]
    screens = [excursion_test(d, low, gate, budget) for low in lows]
    passes = [witness is None for witness in screens]
    require(passes == sorted(passes, reverse=True), "safe cutoffs must form an initial segment")
    for low, witness in zip(lows, screens):
        require((witness[0] if witness else None) == brute_test(d, low, gate, budget),
                "first excursion and full raw low-start test disagree")
    for n in range(x, last + 1):
        deadline = 8 * (n - 1).bit_length()
        path = raw_path(n, d, deadline + future)
        stop = stopped_clock(path, deadline)
        for i, low in enumerate(lows):
            flags = events(path, stop, cutoff, low, gate, window, future)
            before, returning, after_low, _ = flags
            if screens[i] is None:
                require(not after_low and (not returning or before), "pre-entry inclusion")
            for index, flag in enumerate(flags):
                if flag:
                    counts[i][index] += 1
                    weights[i][index] += scale // n
    rows = []
    for i, low in enumerate(lows):
        if screens[i] is None:
            require(weights[i][1] <= weights[i][0], "reciprocal-weight inclusion")
        rows.append({"W": low, "screen_passes": screens[i] is None,
                     "counts": counts[i], "mass_floor_ppm":
                         [10**6 * w // denominator for w in weights[i]]})
    return {"d": d, "source_inclusive": [x, last], "sources": last - x + 1,
            "Y": gate, "R": cutoff, "K": window, "F": future,
            "largest_passing_dyadic_cutoff": max((low for low, ok in zip(lows, passes) if ok),
                                                  default=None),
            "screen_budget": budget, "event_columns": labels, "rows": rows}


def main():
    offsets = (1, 5, 7, 13, 61)
    checked = safe = unsafe = 0
    for d in offsets:
        for low in (1, 2, 4, 8, 16):
            for gate in (low + 1, 2 * low + 1, 6 * low + 1):
                for budget in (0, 1, 4, 5, 12, 32):
                    got = excursion_test(d, low, gate, budget)
                    expected = brute_test(d, low, gate, budget)
                    require((got[0] if got else None) == expected, "raw minimum horizon")
                    checked += 1
                    safe += got is None
                    unsafe += got is not None

    # Native boundary. 3 -> 10 -> 5 -> 16 -> 8 -> 4 returns at exactly clock 5.
    require(excursion_test(1, 4, 10, 4) is None, "one clock too few")
    require(excursion_test(1, 4, 10, 5) == (5, 3, 1, 10, 4), "inclusive return")
    # +7 cycle. From 20 the repeat at clock 6 ends observation; 40 returns to 5 at 8.
    control = raw_path(20, 7, 12)
    require(stopped_clock(control, 9) == 6 and control[:9] == [20, 10, 5, 22, 11, 40, 20, 10, 5],
            "cycle stop or raw continuation")
    require(events(control, 6, 10, 5, 40, 4, 3) == (False, True, True, True),
            "terminal repeat must not censor the raw future")
    require(not events(control, 6, 10, 5, 40, 4, 2)[1], "strictly later bounded return")

    x = 3 * 2**17
    gate = (x.bit_length() - 1) // 2
    cutoff = isqrt(gate)
    j = (2 * gate - 1).bit_length()**2
    # e<3 gives 2<ln(9). An exponential-series lower bound gives ln(9)<11/5.
    factor = 5**9 * factorial(9)
    partial_exp = sum(11**i * (factor // (5**i * factorial(i))) for i in range(10))
    require(partial_exp > 9 * factor and 11**2 < 5**3, "ceil(log(9)^2) must be 5")
    # K=5 at Y=9; the screen deliberately uses the larger integer J+F.
    u = gate.bit_length() - 1
    dyadic_lows = tuple(1 << i for i in range(u.bit_length()))
    native = census(1, x, reciprocal_window_end(x), cutoff, gate, 5, j,
                    dyadic_lows, j + j)
    native["U"] = u
    native["J"] = j
    require(gate == 9 and cutoff == 3 and j == 25, "native gate parameters")
    require(all(row["screen_passes"] and row["counts"][1] == 1 for row in native["rows"]),
            "unique positive native lift")
    native_path = raw_path(x, 1, 24)
    require(native_path[17:] == [3, 10, 5, 16, 8, 4, 2, 1], "exact native lift")

    controls = [census(d, 256, 511, 16, 32, 12, 16, (1, 2, 4, 8), 28)
                for d in offsets]
    require(any(row["counts"][2] for record in controls for row in record["rows"]),
            "failed screens must exercise post-low counterexamples")
    receipt = {
        "ordinary_maps": offsets, "universal_screens": {"checked": checked, "safe": safe,
                                                        "unsafe": unsafe},
        "screen_witness_at_inclusive_budget": [3, 10, 5, 16, 8, 4],
        "plus_seven_repeat_and_raw_return": control[:9],
        "fully_matched_native_reciprocal_window": native,
        "native_positive_example": {"source": x, "first_R_clock": 17,
                                    "raw_suffix": native_path[17:]},
        "separate_finite_control_octave": controls,
        "scope": "Every source, including misses, has weight 1/n in its stated interval. "
                 "The ppm entries are exact floors. The control octave tests the same stopping "
                 "and normalization rules at separately chosen cutoffs. No analytic rate is tested."}
    Path(__file__).with_suffix(".json").write_text(json.dumps(receipt, indent=2) + "\n")
    print(f"Checked {checked} raw screens, the full native reciprocal window and five control octaves.")


if __name__ == "__main__":
    main()
