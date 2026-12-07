"""Replay the four 3x+1 witnesses and one positive 3x+d control per parameter."""

import json
from pathlib import Path


def trajectory(x, d, limit):
    path = [x]
    for _ in range(limit):
        x = (3 * x + d) // 2 if x % 2 else x // 2
        path.append(x)
    return path


def first_common_before_root(a, b):
    # Keep all clocks independent. Equality after the first visit to 2 cannot
    # improve on the meeting at 2 itself for paths starting above 2.
    if 2 not in a or 2 not in b:
        raise ValueError("A purported root clock is outside the checked window")
    left = a[:a.index(2) + 1]
    right = b[:b.index(2) + 1]
    z = next(x for x in left if x in right)
    if z != next(x for x in right if x in left):
        raise ValueError("The proposed first common state differs between arms")
    return z, left.index(z), right.index(z)


def replay(n):
    horizon = 312
    left = trajectory(n, 1, 400)
    right = trajectory(n + 1, 1, 400)
    if not ((1 << 26) <= n < (1 << 27)):
        raise ValueError(f"Seed {n} outside shell")
    if 2 in left[:horizon + 1] or 2 in right[:horizon + 1]:
        raise ValueError(f"Seed pair {n} has an on-time arm")
    if not set(left[:horizon + 1]).isdisjoint(right[:horizon + 1]):
        raise ValueError(f"Seed pair {n} meets by the deadline")
    z, i, j = first_common_before_root(left, right)
    if z != 29:
        raise ValueError(f"Unexpected first common state {z}")
    attachment = []
    for p in (left, right):
        matches = [(x, p.index(x)) for x, deadline in ((121623835, 4), (76965086, 11))
                   if x in p[:deadline + 1]]
        if len(matches) != 1:
            raise ValueError(f"Seed pair {n} does not have the stated attachments")
        attachment.append(matches[0])
    if attachment[0][0] == attachment[1][0]:
        raise ValueError("Both arms have the same attachment")
    return {"n": n, "root_clocks": [left.index(2), right.index(2)],
            "first_common_state": z, "meeting_clocks": [i, j],
            "attachments_state_clock": attachment}


def control(d, n):
    k = n.bit_length() - 1
    horizon = 12 * k
    left, right = trajectory(n, d, horizon), trajectory(n + 1, d, horizon)
    if n % d or 2 in left or 2 in right or not set(left).isdisjoint(right):
        raise ValueError(f"Invalid positive control d={d}, n={n}")
    return {"d": d, "n": n, "k": k, "horizon": horizon,
            "both_late": True, "paths_disjoint": True}


def main():
    a, b = 121623835, 76965086
    z, i, j = first_common_before_root(trajectory(a, 1, 400), trajectory(b, 1, 400))
    if (z, i, j) != (29, 301, 313):
        raise ValueError("Incorrect meeting for the shared trajectories")
    receipt = {"d": 1, "target": 2, "k": 26, "horizon": 312,
               "witnesses": [replay(n) for n in (72073382, 108110074, 108110075, 121623835)],
               "shared_trajectories": {"starts": [a, b], "first_common_state": z, "clocks": [i, j]},
               "controls": [control(d, n) for d, n in ((5, 65), (7, 112), (13, 78), (61, 244))]}
    output = json.dumps(receipt, indent=2) + "\n"
    Path(__file__).with_suffix(".json").write_text(output, encoding="utf-8")
    print(output, end="")


if __name__ == "__main__":
    main()
