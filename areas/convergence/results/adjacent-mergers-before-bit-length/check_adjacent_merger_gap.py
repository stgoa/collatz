"""Verify the finite power gaps and replay the small adjacent-orbit examples."""

import json
from pathlib import Path


def power_gaps():
    start, stop = 2, 8192
    for s in range(start, stop):
        power = 3**s
        next_two = 1 << power.bit_length()
        if (next_two - power) * (1 << s) <= power:
            raise ValueError(f"Insufficient gap at odd-count difference {s}")
    if (1 << stop) < (1 << 172) * stop**341:
        raise ValueError("Large-range induction fails at its base")
    return {"first_s": start, "last_s": stop - 1, "verified": stop - start,
            "induction_starts": stop}


def trajectory(n, d, steps):
    values = [n]
    for _ in range(steps):
        x = values[-1]
        values.append((3 * x + d) // 2 if x % 2 else x // 2)
    return values


def meeting(d, n, i, j):
    left = trajectory(n, d, i)
    right = trajectory(n + 1, d, j)
    if max(i, j) > n.bit_length() - 1 or i == j or left[-1] != right[-1]:
        raise ValueError(f"Invalid unequal-clock meeting for d={d}, n={n}")
    return {"d": d, "n": n, "clocks": [i, j], "left": left, "right": right}


def main():
    receipt = {
        "power_gap": power_gaps(),
        "small_3x_plus_1_examples": [meeting(1, n, 0, 2) for n in (4, 5)],
        "controls": [
            meeting(5, 8, 0, 2),
            meeting(7, 10, 0, 2),
            meeting(13, 9, 2, 0),
            meeting(61, 19, 0, 4),
        ],
    }
    output = json.dumps(receipt, indent=2) + "\n"
    Path(__file__).with_suffix(".json").write_text(output, encoding="utf-8")
    print(output, end="")


if __name__ == "__main__":
    main()
