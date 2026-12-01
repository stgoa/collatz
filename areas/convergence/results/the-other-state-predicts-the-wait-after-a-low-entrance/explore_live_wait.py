"""Replay the first-cutoff observation and the true independent-clock deadline."""

import hashlib
import json
import math
from pathlib import Path


GAMMA = 1 / (1 - math.log2(3) / 2)


def path(start, addition, cap):
    values = [start]
    for _ in range(cap):
        x = values[-1]
        values.append((3*x+addition)//2 if x % 2 else x//2)
    return values


def measure(n, k, d, cap, cutoff, require_eight):
    arms = [path(n+i, d, cap) for i in (0, 1)]
    first = {}
    for t, x in enumerate(arms[0]):
        first.setdefault(x, t)
    meeting = min((max(t, first[x]) for t, x in enumerate(arms[1]) if x in first),
                  default=cap+1)
    opposite = d > 1 and (n % d == 0 or (n+1) % d == 0)
    if opposite and meeting <= cap:
        raise ValueError("opposite divisibility classes met")
    if meeting <= k:
        return False, opposite, None
    small = [next((t for t, x in enumerate(arm) if x <= cutoff), cap+1) for arm in arms]
    winner = int(small[1] < small[0])
    u = small[winner]
    if not (k <= u <= 6*k and u < meeting and (not require_eight or arms[winner][u] == 8)):
        return True, opposite, None
    x = arms[1-winner][u]
    record = {"U": u, "first_site": arms[winner][u], "other_value": str(x),
              "finite_by_cap": meeting <= cap}
    if meeting <= cap:
        record.update({"M": meeting, "wait": meeting-u,
                       "predicted_wait": round(GAMMA*math.log2(x), 4)})
        if d == 1:
            largest = 0.0
            for s in range(u, meeting+1):
                log_height = math.log2(arms[1-winner][s])
                observed_error = abs(meeting-s-GAMMA*log_height)
                scale = math.sqrt((1+log_height)*math.log2(k))+math.log2(k)
                largest = max(largest, observed_error/scale)
            record["maximum_scaled_error"] = round(largest, 4)
            other = arms[1-winner]
            record["other_first_one"] = other.index(1) if 1 in other else None
    return True, opposite, record


def summarize(values):
    if not values:
        return None
    ordered = sorted(values)
    return {"minimum": ordered[0], "median_lower": ordered[(len(ordered)-1)//2],
            "maximum": ordered[-1]}


def run(rank, addition, count, cutoff, require_eight):
    cap = 12*rank
    width = (1 << rank)//count
    survivors = opposite = 0
    records = []
    for index in range(count):
        data = hashlib.shake_256(f"live-first-eight/1/{rank}/{index}".encode()).digest((rank+7)//8)
        n = (1 << rank) + index*width + int.from_bytes(data, "big") % width
        early, split, record = measure(n, rank, addition, cap, cutoff, require_eight)
        survivors += int(early)
        opposite += int(split)
        if record is not None:
            records.append(record)
    finite = [r for r in records if r["finite_by_cap"]]
    result = {"rank": rank, "addition": addition, "sample": count, "deadline": cap,
              "early_survivors": survivors, "opposite_divisibility": opposite,
              "cutoff": cutoff, "require_eight": require_eight, "unresolved_at_observation": len(records),
              "causal_meetings_by_deadline": len(finite)}
    if addition == 1:
        result["finite_wait"] = summarize([r["wait"] for r in finite])
        result["signed_actual_minus_prediction"] = summarize(
            [round(r["wait"]-r["predicted_wait"], 4) for r in finite])
        result["other_first_one_recorded"] = sum(r["other_first_one"] is not None for r in finite)
        result["max_scaled_error_per_complete_clock_interval"] = summarize(
            [r["maximum_scaled_error"] for r in finite])
    return result


def main():
    rows = [run(k, 1, 512, cutoff, fixed) for k in (64, 256, 1024)
            for cutoff, fixed in ((8, True), (k, False))]
    rows.extend(run(64, d, 128, 64, False) for d in (5, 7, 13, 61))
    n = 24252407856950679195
    early, _, example = measure(n, 64, 1, 768, 8, True)
    if not early or example is None or example["M"] != 302 or example["U"] != 231:
        raise ValueError("previously recorded reference path did not replay")
    output = {"rows": rows, "previous_target_witness": {"n": str(n), **example}}
    Path(__file__).with_suffix(".json").write_text(json.dumps(output, indent=2)+"\n", encoding="utf-8")


if __name__ == "__main__":
    main()
