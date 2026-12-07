"""Replay physical two-clock transport across three real-octave readouts."""
import hashlib
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
PARAMETERS = (1, 5, 7, 13, 61)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def step(value, d):
    return (3 * value + d) // 2 if value % 2 else value // 2


def path(start, budget, d):
    values = [start]
    for _ in range(budget):
        values.append(step(values[-1], d))
    return values


def first_meeting(left, right):
    first = {}
    for clock, value in enumerate(right):
        first.setdefault(value, clock)
    return min(((max(i, first[value]), i, first[value])
                for i, value in enumerate(left) if value in first), default=None)


def source(rank, index):
    digest = hashlib.sha256(f"clock-transport/{rank}/{index}".encode()).digest()
    return (1 << rank) + int.from_bytes(digest, "big") % (1 << rank)


def scan(rank, d):
    trials = 0
    paired_offsets = 0
    both_edges = 0
    witnessed = 0
    permanent = 0
    maximal_high = 0
    maximal_low = 0
    for index in range(48):
        anchor = source(rank, index)
        common_bottom = None
        accepted = []
        for offset in range(8):
            # The readout uses the literal real position anchor+offset+1/2.
            top = anchor + offset
            numerator, denominator = 2 * top + 1, 2
            levels = [top]
            times = []
            for _ in range(2):
                current = levels[-1]
                release = max(2, 3 * (current.bit_length() - 1))
                multiplier = 3 ** (release // 2)
                central = multiplier * current // (1 << release)
                numerator *= multiplier
                denominator <<= release
                lower = numerator // denominator
                require(lower in (central, central + 1), "central row lost rounded readout")
                levels.append(lower)
                times.append(release)
            top, middle, bottom = levels
            require(bottom > 0, "test left positive integers")
            trials += 1
            if (top % d == 0) != (bottom % d == 0):
                permanent += 1
            if common_bottom is None:
                common_bottom = bottom
            slack = 3 * rank
            upper_arm = path(top, times[0] + slack, d)
            middle_arm = path(middle, times[1] + slack, d)
            lower_arm = path(bottom, slack, d)
            first = first_meeting(upper_arm, middle_arm[:slack + 1])
            second = first_meeting(middle_arm, lower_arm)
            if first is None or second is None:
                continue
            both_edges += 1
            _, a, b = first
            _, c, e = second
            high = a + max(0, c - b)
            low = e + max(0, b - c)
            high_bound = sum(times) + 2 * slack
            require(high <= high_bound and low <= 2 * slack, "separate budget exceeded")
            top_path = path(top, high + 2 * slack - low, d)
            bottom_path = path(bottom, 2 * slack, d)
            require(top_path[high] == bottom_path[low], "two witnesses failed to compose")
            require(top_path[-1] == bottom_path[-1], "common lower mark missed")
            require(len(top_path) - 1 <= high_bound + 2 * slack, "mark clock exceeded")
            maximal_high = max(maximal_high, high)
            maximal_low = max(maximal_low, low)
            if bottom == common_bottom:
                accepted.append(top_path[-1])
                witnessed += 1
        if len(accepted) >= 2:
            require(len(set(accepted)) == 1, "distinct offsets disagree on claimed mark")
            paired_offsets += 1
    require(both_edges > 0 and paired_offsets > 0, "no true chains tested")
    return dict(rank=rank, d=d, trials=trials, two_edge_chains=both_edges,
                offsets_reaching_anchor_mark=witnessed,
                windows_with_multiple_mark_visits=paired_offsets,
                top_bottom_opposite_divisibility=permanent,
                largest_composed_high_clock=maximal_high, largest_composed_low_clock=maximal_low)


def main():
    rows = [scan(rank, d) for rank in (16, 32, 64, 128) for d in PARAMETERS]
    receipt = {"description": "Exact individual traces on deterministic diagnostic windows.",
               "rows": rows}
    (HERE / "check_clock_transport.json").write_text(
        json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
    print(f"Checked {len(rows)} rank/map strata and {sum(row['trials'] for row in rows)} chains.")


if __name__ == "__main__":
    main()
