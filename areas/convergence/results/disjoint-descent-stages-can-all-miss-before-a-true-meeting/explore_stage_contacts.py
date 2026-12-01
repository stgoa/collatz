"""Replay true adjacent traces at successive disjoint first-passage stages."""

import hashlib
import json
from pathlib import Path


def trajectory(start, addition, horizon):
    values = [start]
    odds = [0]
    for _ in range(horizon):
        value = values[-1]
        odd = value % 2
        values.append((3 * value + addition) // 2 if odd else value // 2)
        odds.append(odds[-1] + odd)
    return values, odds


def times(values, levels):
    start = 0
    result = []
    for level in levels:
        while start < len(values) and values[start] > 1 << level:
            start += 1
        result.append(start)
    return result


def first_at(values, target):
    try:
        return values.index(target)
    except ValueError:
        return len(values)


def draw(k, index, strata):
    width = (1 << k) // strata
    raw = hashlib.shake_256(f"disjoint-descent/1/{k}/{index}".encode()).digest((k + 7) // 8)
    return (1 << k) + index * width + int.from_bytes(raw, "big") % width


def run(k, addition, strata):
    levels = [k // 2]
    while levels[-1] // 2 >= k.bit_length():
        levels.append(levels[-1] // 2)
    horizon = 6 * k
    stages = len(levels) - 1
    groups = {
        key: {"starts": 0, "all_stages_complete": 0, "all_stage_tests_miss": 0,
              "entire_two_prefixes_miss": 0, "successes_given_earlier_failure": [0] * stages,
              "pairs_at_risk": [0] * stages}
        for key in ("survivors", "survivors_meeting_by_6k", "permanent_count_gap_at_one")
    }
    exemplar = None
    durations = [[] for _ in range(stages)]
    residuals = []
    opposite = 0
    for index in range(strata):
        n = draw(k, index, strata)
        pair = [trajectory(n + arm, addition, horizon) for arm in (0, 1)]
        (left, p), (right, q) = pair
        leftset, rightset = set(left), set(right)
        early = set(left[:k+1]).isdisjoint(right[:k+1])
        merged = not leftset.isdisjoint(rightset)
        if addition > 1 and (n % addition == 0 or (n + 1) % addition == 0):
            opposite += 1
            if merged:
                raise ValueError("opposite divisibility classes met")
        if not early:
            continue
        t, u = times(left, levels), times(right, levels)
        complete = max(t[-1], u[-1]) <= horizon
        hits = []
        for i in range(stages):
            ended = max(t[i+1], u[i+1]) <= horizon
            hits.append(ended and not set(left[t[i]:t[i+1]]).isdisjoint(right[u[i]:u[i+1]]))
        prefix_miss = complete and set(left[:t[-1]]).isdisjoint(right[:u[-1]])
        z, zz = first_at(left, 1), first_at(right, 1)
        T = max(z, zz)
        permanent = (addition == 1 and T <= horizon and left[T] == right[T] == 1
                     and p[T] != q[T])
        if permanent:
            if any(left[i] == right[i] and p[i] == q[i] for i in range(T+1)):
                raise ValueError("earlier counted equality could not disappear")
            if complete:
                residuals.extend((z-t[-1], zz-u[-1]))
                if min(z-t[-1], zz-u[-1]) < 0:
                    raise ValueError("a first visit to 1 preceded the high entrance")
                if prefix_miss and exemplar is None:
                    exemplar = {"n": str(n), "left_entrances": t, "right_entrances": u,
                                "first_one_clocks": [z, zz], "odd_counts_at_later_clock": [p[T], q[T]]}
        if complete:
            for i in range(stages):
                durations[i].extend((t[i+1]-t[i], u[i+1]-u[i]))
        eligible = {"survivors": True, "survivors_meeting_by_6k": merged,
                    "permanent_count_gap_at_one": permanent}
        for key, included in eligible.items():
            if not included:
                continue
            group = groups[key]
            group["starts"] += 1
            group["all_stages_complete"] += int(complete)
            group["all_stage_tests_miss"] += int(not any(hits))
            group["entire_two_prefixes_miss"] += int(prefix_miss)
            for i, hit in enumerate(hits):
                group["pairs_at_risk"][i] += 1
                group["successes_given_earlier_failure"][i] += int(hit)
                if hit:
                    break
    def summary(items):
        if not items:
            return None
        items.sort()
        return {"min": items[0], "median_lower": items[(len(items)-1)//2], "max": items[-1]}
    return {"rank": k, "addition": addition, "sample": strata, "deadline": horizon,
            "cutoff_log2": levels, "opposite_divisibility": opposite,
            "cohorts": groups, "stage_length_both_arms_survivors": [summary(z) for z in durations],
            "last_entrance_to_one_permanent_count_gap": summary(residuals),
            "first_positive_witness": exemplar}


def main():
    results = [run(k, d, 256 if d == 1 else 64)
               for k in (64, 256, 1024) for d in (1, 5, 7, 13, 61)]
    target = Path(__file__).with_suffix(".json")
    target.write_text(json.dumps({"rows": results}, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
