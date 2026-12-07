"""Replay the shared-real construction, physical survivor test and prescribed targets."""

from hashlib import shake_256
from math import ceil, floor, log2
import json
from pathlib import Path


GAMMA = 1 / (1 - log2(3) / 2)


def drift_clock(k, third_shift=0):
    """Verify floor(gamma*k + third_shift/3) by integer inequalities."""
    guess = floor(GAMMA * k + third_shift / 3)

    def within(clock):
        exponent = 3 * clock - third_shift
        return exponent < 0 or (1 << (2 * exponent)) <= (3**exponent << (6 * k))

    if not within(guess) or within(guess + 1):
        raise ValueError("drift-clock approximation failed its exact inequalities")
    return guess


def scale(k):
    even = 2 * (drift_clock(k) // 2)
    length = ceil(k / log2(k + 2))
    if not (k + 2) ** (length - 1) < 1 << k <= (k + 2) ** length:
        raise ValueError("incorrect target iteration length")
    return 1 << even, 3 ** (even // 2), length, drift_clock(k) + 2 * length, drift_clock(k, length)


def step(n, addition):
    return (3 * n + addition) // 2 if n & 1 else n // 2


def orbit(n, limit, addition):
    result = [n]
    for _ in range(limit):
        result.append(step(result[-1], addition))
    return result


def site(n, k, m, addition, length):
    clock = drift_clock(k - m)
    left = (n >> (k - m)) << (k - m)
    lower = 2 << (m + clock)
    # Floating-point logs only provide a candidate. All grade checks use integers.
    grade = max(0, floor((m + clock - log2(left)) / log2(3)))
    center = left * 3 ** grade
    while 5 * center < lower:
        center *= 3
    while 5 * center >= 3 * lower:
        if center % 3:
            raise ValueError("unexpected negative central grade")
        center //= 3
    if not lower <= 5 * center < 3 * lower:
        raise ValueError("central grade fell outside its ratio-three row")
    value = center >> clock
    for _ in range(length):
        value = step(value, addition)
    return value


def run(ranks, count, addition):
    scales = [scale(k) for k in ranks]
    rows = []
    for j in range(1, len(ranks)):
        rows.append({
            "rank": ranks[j], "native_ranks": ranks[:j], "in_physical_octave": 0,
            "early_survivors": 0, "early_survivors_with_meeting_by_deadline": 0,
            "finite_status_unresolved_at_deadline": 0,
            "survivors_both_visit_one_in_fast_window": 0, "opposite_divisibility": 0,
            "capture_count_histogram_among_survivors": [0] * (j + 1),
            "distinct_sites_histogram_among_survivors": [0] * (j + 1),
            "captures_by_native_rank_among_survivors": [0] * j,
        })
    pieces = (ranks[-1] + 63) // 8
    width = 1 << (8 * pieces)
    for index in range(count):
        key = f"collatz-repeated-targets/v1/{ranks}/{count}/{index}".encode()
        position = index * width + int.from_bytes(shake_256(key).digest(pieces), "big")
        numerator = count * width + 5 * position
        denominator = 2 * count * width
        seeds = [(numerator * num) // (denominator * den) for num, den, *_ in scales]
        for j, row in enumerate(rows, 1):
            k = ranks[j]
            n = seeds[j]
            if not (1 << k) <= n < (2 << k):
                continue
            row["in_physical_octave"] += 1
            length, deadline, fast_end = scales[j][2:]
            left, right = (orbit(n + delta, deadline, addition) for delta in (0, 1))
            split = addition != 1 and (n % addition == 0 or (n + 1) % addition == 0)
            row["opposite_divisibility"] += int(split)
            if not set(left[: k + 1]).isdisjoint(right[: k + 1]):
                if split:
                    raise ValueError("permanently split control paths met early")
                continue
            row["early_survivors"] += 1
            meet = not set(left).isdisjoint(right)
            row["early_survivors_with_meeting_by_deadline"] += int(meet)
            row["finite_status_unresolved_at_deadline"] += int(not meet and not split)
            if split and meet:
                raise ValueError("opposite divisibility classes met")
            row["survivors_both_visit_one_in_fast_window"] += int(
                1 in left[k : fast_end + 1] and 1 in right[k : fast_end + 1]
            )
            shared = set(left[k:]).intersection(right[k:])
            hits = []
            for i, m in enumerate(ranks[:j]):
                target = site(n, k, m, addition, length)
                if target in shared:
                    hits.append(target)
                    row["captures_by_native_rank_among_survivors"][i] += 1
            row["capture_count_histogram_among_survivors"][len(hits)] += 1
            row["distinct_sites_histogram_among_survivors"][len(set(hits))] += 1
    return {"ranks": ranks, "common_real_strata": count, "addition": addition, "high_rows": rows}


def main():
    data = {
        "label": "Deterministic stratified orbit replay; no inference about the unsampled integers.",
        "positive": [run([8, 64, 4096], 256, 1)],
        "controls": [run([8, 64], 512, d) for d in (5, 7, 13, 61)],
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
