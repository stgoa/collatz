"""Replay true adjacent traces at successive disjoint first-passage stages."""

import hashlib
import json
import math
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


def first_meeting(left, right):
    first = {}
    for i, value in enumerate(left):
        first.setdefault(value, i)
    return min((max(first[value], j) for j, value in enumerate(right) if value in first),
               default=len(left))


def draw(k, index, strata):
    width = (1 << k) // strata
    raw = hashlib.shake_256(f"disjoint-descent/1/{k}/{index}".encode()).digest((k + 7) // 8)
    return (1 << k) + index * width + int.from_bytes(raw, "big") % width


def replay_target_witness():
    rank = 64
    index = 191705
    suffix = hashlib.shake_256(f"first-85-witness/{index}".encode()).digest(8)
    n = (1 << rank) + int.from_bytes(suffix, "big")
    paths, counts = zip(*(trajectory(n + arm, 1, 6 * rank) for arm in (0, 1)))
    first_small = [next(i for i, x in enumerate(path) if x <= 8) for path in paths]
    first_85 = [path.index(85) for path in paths]
    first_one = [path.index(1) for path in paths]
    u = min(first_small)
    f = max(first_one)
    meeting = first_meeting(*paths)
    first_sites = sorted(set(paths[0][:meeting+1]) & set(paths[1][:meeting+1]))
    if not (rank < u < meeting <= f and all(path[t] == 8 for path, t in zip(paths, first_small))
            and abs(first_85[0] - first_85[1]) >= 8 and all(path[f] == 1 for path in paths)
            and counts[0][f] != counts[1][f] and all(5 not in path for path in paths)):
        raise ValueError("focused target witness failed literal replay")
    return {"rank": rank, "search_index": index, "n": str(n), "first_small_clocks": first_small,
            "first_85_clocks": first_85, "first_one_clocks": first_one, "U": u,
            "both_values_at_U": [path[u] for path in paths], "M": meeting, "minimizing_sites": first_sites,
            "odd_counts_at_later_first_one": [count[f] for count in counts]}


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
    causal = {"records": 0, "meet_by_6k": 0, "both_85_by_6k": 0,
              "separated_85_with_permanent_count_gap": 0, "example": None}
    waits = []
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
        if addition == 1:
            first_small = [next((i for i, value in enumerate(path) if value <= 8), horizon+1)
                           for path in (left, right)]
            winner = int(first_small[1] < first_small[0])
            observed = first_small[winner]
            winning_path = (left, right)[winner]
            if k <= observed <= horizon and winning_path[observed] == 8:
                meeting = first_meeting(left, right)
                if meeting > observed:
                    causal["records"] += 1
                    if 5 in winning_path:
                        raise ValueError("first-8 arm visited 5")
                    if meeting <= horizon:
                        causal["meet_by_6k"] += 1
                        waits.append(meeting-observed)
                    targets = [first_at(path, 85) for path in (left, right)]
                    if max(targets) <= horizon:
                        causal["both_85_by_6k"] += 1
                        if permanent and abs(targets[0]-targets[1]) >= math.isqrt(k-1)+1:
                            causal["separated_85_with_permanent_count_gap"] += 1
                            if causal["example"] is None:
                                causal["example"] = {"n": str(n), "first_small_clocks": first_small,
                                                     "first_85_clocks": targets, "first_one_clocks": [z, zz],
                                                     "first_meeting_deadline": meeting}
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
    causal["meeting_wait_for_resolved_records"] = summary(waits)
    return {"rank": k, "addition": addition, "sample": strata, "deadline": horizon,
            "cutoff_log2": levels, "opposite_divisibility": opposite,
            "cohorts": groups, "stage_length_both_arms_survivors": [summary(z) for z in durations],
            "last_entrance_to_one_permanent_count_gap": summary(residuals),
            "first_positive_witness": exemplar, "first_8_unresolved": causal if addition == 1 else None}


def main():
    results = [run(k, d, 256 if d == 1 else 64)
               for k in (64, 256, 1024) for d in (1, 5, 7, 13, 61)]
    focused = run(64, 1, 4096)
    causal = {"rank": focused["rank"], "addition": focused["addition"],
              "sample": focused["sample"], "deadline": focused["deadline"],
              "survivors": focused["cohorts"]["survivors"]["starts"],
              "first_8_unresolved": focused["first_8_unresolved"]}
    target = Path(__file__).with_suffix(".json")
    report = {"rows": results, "focused_first_8": causal, "target_witness": replay_target_witness()}
    target.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
