"""Compare finite first contact with actual entries into the small interval on both arms."""
import json
from math import isqrt
from pathlib import Path
from runpy import run_path


# Reuse the previously specified starts so the two clock measurements are comparable.
SAMPLING = run_path(str(Path(__file__).resolve().parents[1] /
                        "surviving-adjacent-orbits-visit-one-prescribed-target" /
                        "explore_paired_target_clocks.py"))


def read_path(n, d, k):
    states = {}
    prefix = set()
    target = None
    landing = None
    odds = 0
    for t in range(12 * k + 1):
        if n in states:
            break
        states[n] = (t, odds)
        if t <= k:
            prefix.add(n)
        if n <= k * k and landing is None:
            landing = (t, n)
        if n == 1:
            target = (t, odds)
        odd = n % 2
        odds += odd
        n = (3 * n + d) // 2 if odd else n // 2
    return prefix, states, landing, target


def classify(left, right):
    # A common point can be advanced until one encounter reaches the deadline.
    # Using its two earliest occurrences minimizes the deadline for that point.
    shared = left.keys() & right.keys()
    if not shared:
        return None
    deadline, point = min((max(left[v][0], right[v][0]), v) for v in shared)
    # A counted minimizing witness has BOTH endpoints equal at the deadline. That
    # single point is the only possible witness at the minimum in that case.
    return deadline, left[point] != right[point]


def measure(k, d, sample):
    survivors = missed = uncounted = early = late = 0
    one_delay = []
    landing_delay = []
    missing_landings = 0
    center = 481884 * k // 100000
    gap = isqrt(k - 1) + 1
    right = None
    previous_right = None
    for n in SAMPLING["starts"](k, sample):
        left = right if n == previous_right else read_path(n, d, k)
        right = read_path(n + 1, d, k)
        previous_right = n + 1
        if not left[0].isdisjoint(right[0]):
            continue
        survivors += 1
        contact = classify(left[1], right[1])
        if contact is None:
            missed += 1
            continue
        deadline, unequal_label = contact
        if not unequal_label:
            continue
        uncounted += 1
        early += deadline <= center - gap
        late += deadline >= center + gap
        if left[2] is not None and right[2] is not None:
            landing_delay.append(deadline - max(left[2][0], right[2][0]))
        else:
            missing_landings += 1
        if left[3] is not None and right[3] is not None:
            one_delay.append(max(left[3][0], right[3][0]) - deadline)
    return {
        "k": k, "d": d, "pairs": sample or 1 << k,
        "sampling": "stratified" if sample else "complete", "survivors": survivors,
        "misses_by_12k": missed, "uncounted_first_meetings_by_12k": uncounted,
        "uncounted_first_meetings_early_late": [early, late],
        "missing_at_least_one_k_squared_landing": missing_landings,
        "meeting_minus_later_k_squared_entrance_quantiles": SAMPLING["quantiles"](landing_delay),
        "both_visited_one_by_12k_among_uncounted_first": len(one_delay),
        "later_first_one_minus_meeting_quantiles": SAMPLING["quantiles"](one_delay),
    }


def main():
    rows = [measure(12, d, None) for d in (1, 5, 7, 13, 61)]
    rows.append(measure(16, 1, None))
    rows.extend(measure(k, 1, sample) for k, sample in SAMPLING["SAMPLED"].items())
    receipt = {
        "scope": "all reported first contacts must occur by 12k, including both independent clock endpoints",
        "uncounted_first": "a minimizing pair of arrivals differs in clock or accumulated odd-input count",
        "finite_cutoff": "H=k^2; illustrative and not asserted to equal the proof cutoff",
        "early_late": "first common deadline at least ceil(sqrt(k)) below or above floor(4.81884*k)",
        "quantiles": "10th, 50th, 90th empirical quantiles at floor((count-1)*p); empty if no data",
        "rows": rows,
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(receipt, indent=2) + "\n")
    for row in rows:
        print(row["d"], row["k"], row["uncounted_first_meetings_by_12k"],
              row["uncounted_first_meetings_early_late"])


if __name__ == "__main__":
    main()
