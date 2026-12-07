"""Replay the leading-bit decision at the actual two entrance clocks."""
from collections import Counter
import hashlib
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
WITNESSES = HERE.parent / "subdiffusive-windows-for-adjacent-meeting-deadlines" / "check_large_shell_meetings.json"


def require(condition, explanation):
    if not condition:
        raise ValueError(explanation)


def step(x, d):
    return (3 * x + d) // 2 if x % 2 else x // 2


def advance(x, n, d):
    for _ in range(n):
        x = step(x, d)
    return x


def trace(x, budget, d):
    """Inclusive clock budget. A repeated site adds no new values to the trace."""
    seen = set()
    visited = []
    for _ in range(budget + 1):
        if x in seen:
            break
        seen.add(x)
        visited.append(x)
        x = step(x, d)
    return visited


def decoded(mantissa, time, cutoff):
    # Compare integer products at the exact rational ends of the admissible range.
    ceiling = cutoff << time
    low, high = 0, time + 1
    while low < high:
        middle = (low + high) // 2
        if 5 * mantissa * 3**middle >= 2 * ceiling:
            high = middle
        else:
            low = middle + 1
    numerator = mantissa * 3**low
    if low > time or numerator > ceiling:
        return None
    require(2 * ceiling <= 5 * numerator, "decoded grade below lower bound")
    return numerator >> time


def compare(n, k, m, d):
    raw = [trace(v, 12 * k, d) for v in (n, n + 1)]
    if not set(raw[0][:k + 1]).isdisjoint(raw[1][:k + 1]):
        return None
    actual = set(raw[0]).isdisjoint(raw[1])
    cut, burn = 1 << m, m // 3
    mantissa = (n >> (k - m)) << (k - m)
    entrances = [next((i for i, v in enumerate(path[:12 * k - burn + 1]) if v <= cut), None)
                 for path in raw]
    row = dict(actual_miss=actual, decision_miss=True, clock_pair=entrances,
               reason="missing_clock", synchronized=None, carry=None)
    if any(t is None for t in entrances):
        return row
    roots = [decoded(mantissa, t, cut) for t in entrances]
    if any(site is None for site in roots):
        row["reason"] = "undefined_grade"
        return row
    landings = [path[t] for path, t in zip(raw, entrances)]
    true_tip = [advance(y, burn, d) for y in landings]
    decoded_tip = [advance(y, burn, d) for y in roots]
    decoded_paths = [trace(y, 12 * k - t - burn, d) for y, t in zip(decoded_tip, entrances)]
    true_paths = [trace(y, 12 * k - t - burn, d) for y, t in zip(true_tip, entrances)]
    synchronized = true_tip == decoded_tip
    restricted_miss = set(true_paths[0]).isdisjoint(true_paths[1])
    decision = set(decoded_paths[0]).isdisjoint(decoded_paths[1])
    require(not (actual and not restricted_miss), "restriction created an actual contact")
    require(not synchronized or restricted_miss == decision, "equal tips gave different futures")
    row.update(reason="decoded", synchronized=synchronized, decision_miss=decision,
               carry=[y - v for y, v in zip(landings, roots)])
    return row


def sample_rank(k, m, d, seeds):
    counts = Counter()
    largest_carry = 0
    for n in seeds:
        counts["seeds"] += 1
        result = compare(n, k, m, d)
        if result is None:
            continue
        counts["survivors"] += 1
        counts[result["reason"]] += 1
        counts["true_12k_misses"] += int(result["actual_miss"])
        counts["incorrect_decisions"] += int(result["actual_miss"] != result["decision_miss"])
        counts["false_meetings"] += int(result["actual_miss"] and not result["decision_miss"])
        counts["false_misses"] += int(result["decision_miss"] and not result["actual_miss"])
        if result["reason"] == "decoded":
            counts["both_tips_synchronized"] += int(result["synchronized"])
            largest_carry = max(largest_carry, *map(abs, result["carry"]))
    require(counts["survivors"] > 0, "empty conditional sample")
    return dict(k=k, m=m, d=d, counts=dict(counts), maximum_absolute_defined_carry=largest_carry)


def sample(k, index):
    # SHAKE extends across all k bits, including ranks above 256.
    bits = hashlib.shake_256(f"adjacent-clock-decoder/{k}/{index}".encode()).digest((k + 7) // 8)
    return (1 << k) + int.from_bytes(bits, "big") % (1 << k)


def main():
    rows = []
    for d in (1, 5, 7, 13, 61):
        rows.append(sample_rank(12, 3, d, range(1 << 12, 1 << 13)))
    for k in (64, 128, 512, 1024):
        for d in (1, 5, 7, 13, 61):
            rows.append(sample_rank(k, k // 8, d, (sample(k, i) for i in range(128))))
    exceptional = []
    for witness in json.loads(WITNESSES.read_text(encoding="utf-8"))["witnesses"]:
        k, n = witness["k"], witness["n"]
        for m in (k // 8, k // 2):
            row = compare(n, k, m, 1)
            require(row is not None and row["actual_miss"], "selected true miss did not replay")
            exceptional.append(dict(k=k, m=m, n=n, **row))
    payload = {"scope": "Inclusive individual clocks; descriptive finite tests. Rank 12 is exhaustive. "
                        "The half-rank width is an additional diagnostic outside the theorem range.",
               "strata": rows, "selected_genuine_misses": exceptional}
    (HERE / "check_decoded_paths.json").write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print(f"Replayed {len(rows)} strata and {len(exceptional)} selected seed-width combinations.")


if __name__ == "__main__":
    main()
