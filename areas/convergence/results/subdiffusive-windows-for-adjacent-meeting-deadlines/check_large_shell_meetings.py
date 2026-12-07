"""Verify two late positive 3x+1 meetings in each of the three largest sampled shells."""
import json
from pathlib import Path

# Tuples contain the shell, left start, first common value, and its two clocks.
WITNESSES = (
    (80, 1324724683433224858355483, 35, 961, 335),
    (80, 1664738096058304168984575, 47, 1037, 300),
    (88, 396820894391699599730262014, 20, 314, 1059),
    (88, 359613839679449136992486247, 11, 1188, 573),
    (96, 140813163090892884329757019703, 20, 1153, 481),
    (96, 90919001926183897632407027710, 11, 795, 1337),
)


def trace(start, deadline):
    states = [start]
    for _ in range(deadline):
        x = states[-1]
        states.append((3*x + 1)//2 if x % 2 else x//2)
    return states


def verify(k, n, value, left_clock, right_clock):
    if not 2**k <= n < 2**(k+1):
        raise ValueError("seed outside its advertised shell")
    deadline = max(left_clock, right_clock)
    if not (12*k < deadline <= 20*k and min(left_clock, right_clock) >= k):
        raise ValueError("expected a late finite witness on both suffixes")
    left, right = trace(n, deadline), trace(n+1, deadline)
    if left[left_clock] != value or right[right_clock] != value:
        raise ValueError("claimed common state is missing")
    # A common deadline one step earlier includes ALL smaller rectangles.
    if not set(left[:deadline]).isdisjoint(right[:deadline]):
        raise ValueError("a strictly smaller common deadline is possible")
    if set(left[:left_clock]).intersection(right) or set(right[:right_clock]).intersection(left):
        raise ValueError("the displayed site is not the first contact on both recorded paths")
    landings = {}
    for threshold in (k, k*k):
        records = []
        for arm in (left, right):
            t = next(i for i, y in enumerate(arm) if y <= threshold)
            records.append({"value": arm[t], "clock": t, "remaining_at_12k": 12*k-t})
        landings[threshold] = records
    return {"k": k, "n": n, "deadline": 12*k, "meeting": value,
            "meeting_clocks": [left_clock, right_clock], "excess": deadline-12*k,
            "first_entrances_by_threshold": landings}


def main():
    rows = [verify(*example) for example in WITNESSES]
    receipt = {"map": "positive shortcut 3x+1", "scope": "six selected examples; independent arrival times",
               "witnesses": rows}
    Path(__file__).with_suffix(".json").write_text(json.dumps(receipt, indent=2, sort_keys=True) + "\n")
    print(f"Verified {len(rows)} late independently timed meetings.")


if __name__ == "__main__":
    main()
