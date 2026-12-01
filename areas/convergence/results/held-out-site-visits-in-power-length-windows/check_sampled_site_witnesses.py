"""Replay actual first-clock witnesses and count the full anchor mass of their neighborhoods."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent


def require(condition, label):
    if not condition:
        raise ValueError(label)


def first_clocks(start, d, limit):
    clocks = {}
    site = start
    for clock in range(limit + 1):
        if site in clocks:
            break
        clocks[site] = clock
        site = site // 2 if site % 2 == 0 else (3 * site + d) // 2
    return clocks


def meeting(a, b):
    return min((max(a[v], b[v]), v) for v in a.keys() & b.keys())


def check_rank(record):
    k = record["k"]
    size = 1 << k
    width = 1 << (k // 2)
    deadline = 12 * k
    counted = set()
    misses = set()
    distinct_slow = set()
    examples = []
    for witness in record["examples"]:
        n = witness["anchor"]
        u, v = witness["offsets"]
        require(size <= n < 2 * size and 0 <= u < width and 0 <= v < width, "range")
        x, y = n + u, n + v
        a, b = (first_clocks(seed, 1, 48 * k) for seed in (x, y))
        require([a[1], b[1]] == witness["first1"], "root clocks")
        original_m, original_v = meeting(a, b)
        require((original_m, original_v) == (witness["M"], witness["common"]), "first contact")
        require(min(a[1], b[1]) <= deadline < original_m, "one slow genuine miss")
        if a[1] < b[1]:
            x, y, a, b = y, x, b, a
        distinct_slow.add(x)
        examples.append({"slow":x,"fast":y,"first_common":original_v,
                         "clocks":[a[original_v],b[original_v]],"excess":original_m-deadline})
        slow_prefix = {site for site, t in a.items() if t <= deadline}
        for other in range(y, y + 64):
            pair = tuple(sorted((x, other)))
            counted.add(pair)
            fast_prefix = first_clocks(other, 1, deadline)
            if slow_prefix.isdisjoint(fast_prefix):
                misses.add(pair)
    anchor_mass = 0
    for small, large in misses:
        require(small < large, "a missed unordered pair has distinct starts")
        lower = max(size, large - width + 1)
        upper = min(2 * size - 1, small)
        anchor_mass += 2 * max(0, upper - lower + 1)
    require(anchor_mass > 0, "positive ordinary numerator")
    return {"rank": k, "replayed": len(examples), "examples": examples,
            "distinct_slow_starts":len(distinct_slow), "tested_unordered_pairs":len(counted),
            "confirmed_missed_unordered_pairs":len(misses), "ordinary_ordered_miss_numerator_lower":anchor_mass,
            "ordinary_denominator":size * width**2}


def check_controls():
    controls = []
    for d in (5, 7, 13, 61):
        x = ((64 + d - 1) // d) * d
        a, b = (first_clocks(seed, d, 72) for seed in (x, x + 1))
        require(64 <= x < 128 and a.keys().isdisjoint(b), "control window")
        require(all(v % d == 0 for v in a) and all(v % d for v in b), "residue classes")
        controls.append({"d":d,"anchor":x,"offsets":[0,1],"deadline":72})
    return controls


def main():
    records = json.loads((HERE / "explore_tilted_twelve_k.json").read_text())
    outcome = {"ranks":[check_rank(r) for r in records["ranks"]], "controls":check_controls()}
    (HERE / "check_sampled_site_witnesses.json").write_text(json.dumps(outcome,indent=2)+"\n")
    print("Verified both 12k witness ranks, their ordered anchor multiplicities and four controls.")


if __name__ == "__main__":
    main()
