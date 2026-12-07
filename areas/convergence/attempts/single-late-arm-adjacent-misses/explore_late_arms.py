"""Complete finite shells for the root-2 clock and independent-clock meetings."""

from array import array
import json
from pathlib import Path


def step(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def root_depths(bits):
    limit = 1 << bits
    unknown = 65535
    depths = array("H", [unknown]) * limit
    depths[2] = 0
    for seed in range(1, limit):
        if depths[seed] != unknown:
            continue
        trail = []
        x = seed
        while x >= limit or depths[x] == unknown:
            if len(trail) >= 10000:
                raise ValueError(f"Small seed {seed} has an unresolved root clock")
            trail.append(x)
            x = step(x)
        clock = depths[x]
        for v in reversed(trail):
            clock += 1
            if v < limit:
                depths[v] = clock
    return depths


def blocks(length):
    table = []
    for r in range(1 << length):
        x, odd = r, 0
        for _ in range(length):
            odd += x % 2
            x = step(x)
        # T^length(2^length*q + r) = 3^odd*q + T^length(r).
        table.append((3**odd, x))
    return table


def depths_in_shell(k, depths, table, length):
    size = 1 << k
    bound, mask = len(depths), (1 << length) - 1
    if bound >> length <= 2:
        raise ValueError("The grouped steps might pass through 2")
    for seed in range(size, 2 * size + 1):
        x, elapsed = seed, 0
        while x >= bound:
            # Up to this block's endpoint, every iterate is >= bound / 2^length > 2.
            if elapsed >= 10000:
                raise ValueError(f"Seed {seed} has an unresolved root clock")
            coefficient, intercept = table[x & mask]
            x = coefficient * (x >> length) + intercept
            elapsed += length
        yield elapsed + depths[x]


def first_common(n, left_depth, right_depth):
    a, b = n, n + 1
    remaining = min(left_depth, right_depth)
    for _ in range(left_depth - remaining):
        a = step(a)
    for _ in range(right_depth - remaining):
        b = step(b)
    # Equal remaining depth to the common root makes the first shared state visible.
    while a != b:
        if not remaining:
            raise ValueError("Verified paths did not meet at 2")
        a, b = step(a), step(b)
        remaining -= 1
    return a, left_depth - remaining, right_depth - remaining


def census(k, depths, table, length):
    size, horizon = 1 << k, 12 * k
    clocks = depths_in_shell(k, depths, table, length)
    left = next(clocks)
    counts = [0, 0, 0]
    misses = [0, 0, 0]
    two_late_misses = []
    for n, right in enumerate(clocks, start=size):
        late = (left > horizon) + (right > horizon)
        counts[late] += 1
        if late:
            z, i, j = first_common(n, left, right)
            if max(i, j) > horizon:
                misses[late] += 1
                if late == 2:
                    two_late_misses.append({"n": n, "root_clocks": [left, right],
                                            "first_common_state": z, "meeting_clocks": [i, j]})
        left = right
    return {"k": k, "pairs": size, "horizon": horizon,
            "pairs_by_number_late": counts, "unmet_by_number_late": misses,
            "two_late_misses": two_late_misses}


def main():
    length = 12
    cached = root_depths(20)
    table = blocks(length)
    rows = [census(k, cached, table, length) for k in (22, 24, 25, 26)]
    receipt = {"map": "raw 3x+1 shortcut", "target": 2,
               "sample": "each (n,n+1) for 2^k <= n < 2^(k+1)",
               "shells": rows}
    output = json.dumps(receipt, indent=2) + "\n"
    Path(__file__).with_suffix(".json").write_text(output, encoding="utf-8")
    print(output, end="")


if __name__ == "__main__":
    main()
