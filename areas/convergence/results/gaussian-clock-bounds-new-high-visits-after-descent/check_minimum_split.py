"""Finite algebra of ordinary first-entry clocks and stopped target visits."""

import json
from itertools import product
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def step(site, offset):
    return 3*site + offset if site % 2 else site // 2


def complete_trace(seed, offset):
    """Include the first 1 or the first repeated site, whichever occurs first."""
    path = []
    seen = set()
    site = seed
    for _ in range(2000):
        path.append(site)
        if site == 1 or site in seen:
            return path
        seen.add(site)
        site = step(site, offset)
    raise ValueError("finite fixture did not terminate")


def clocks(path, cutoff, offset):
    minimum = min(path)
    entry = next((i for i, x in enumerate(path) if x <= cutoff), None)
    if entry is None:
        return None
    end = path.index(minimum)
    site = path[entry]
    shortcut = odds = 0
    while site != minimum:
        odd = site % 2
        site = (3*site + offset) // 2 if odd else site // 2
        shortcut += 1
        odds += odd
        require(shortcut <= len(path), "shortcut path missed the minimum")
    require(end-entry == shortcut+odds, "ordinary/shortcut clock mismatch")
    return entry, end-entry, minimum


def split_hit(path, entry, residual, offset, targets, delay, deadline):
    """Return the first hit measured from entry, with both cutoffs inclusive."""
    remaining = min(delay, deadline-entry)
    for i in range(min(residual, remaining+1)):
        if path[entry+i] in targets:
            return i
    if remaining < residual:
        return None
    cut = entry+residual
    seen = set(path[:cut])
    site = path[cut]
    for i in range(residual, remaining+1):
        if site in targets:
            return i
        if site == 1 or site in seen:
            break
        seen.add(site)
        site = step(site, offset)
    return None


def compare(path, cutoff, offset, targets, delay, deadline):
    record = clocks(path, cutoff, offset)
    if record is None:
        require(not any(x <= cutoff for x in path[:deadline+1]), "false nonentry")
        return None
    entry, residual, _ = record
    direct = next((i for i, x in enumerate(path[entry:min(entry+delay, deadline)+1])
                   if x in targets), None)
    require(direct == split_hit(path, entry, residual, offset, targets, delay, deadline),
            "direct and split target clocks differ")
    return direct


def census():
    rows = []
    for offset in (1, 5, 7, 13, 61):
        # The four control blocks are native 3x+1 paths scaled by their d.
        # The separate +7 example below uses a cycle disjoint from multiples of 7.
        pairs = visits = cuts = dyadic = 0
        for base in range(65, 97):
            n = base*offset
            path = complete_trace(n, offset)
            padded = [complete_trace(n << p, offset) for p in (1, 3)]
            for r in (4, 8, 17):
                cutoff = r*offset
                entry, residual, minimum = clocks(path, cutoff, offset)
                require(cutoff < 2*path[entry] <= 2*cutoff, "wrong landing octave")
                for p, other in zip((1, 3), padded):
                    require(clocks(other, cutoff, offset) == (entry+p, residual, minimum),
                            "dyadic padding changed the residual or the minimum")
                    dyadic += 1
                pairs += 1
                targets = ({minimum}, {max(path)}, {path[-1]}, {2*max(path)+1},
                           {y for y in path if y >= 2*cutoff})
                delays = sorted({0, max(0,residual-1), residual, residual+1, len(path)})
                deadlines = sorted({entry-1, entry, entry+residual, len(path)-1})
                for group, delay, deadline in product(targets, delays, deadlines):
                    hit = compare(path, cutoff, offset, group, delay, deadline)
                    cuts += 1
                    visits += hit is not None
        rows.append({"offset": offset, "seed_cutoff_pairs": pairs, "dyadic_checks": dyadic,
                     "target_comparisons": cuts, "hits": visits})
    return rows


def witnesses():
    native = complete_trace(19, 1)
    require(clocks(native, 9, 1) == (15, 5, 1), "native witness clock")
    require(compare(native, 9, 1, {16}, 1, 16) == 1, "lost preminimum high visit")
    require(compare(native, 9, 1, {1}, 5, 20) == 5, "lost terminal one")
    require(compare(native, 9, 1, {1}, 5, 19) is None, "global deadline overshoot")
    loop = complete_trace(11, 7)
    require(loop == [11, 40, 20, 10, 5, 22, 11], "wrong cycle control")
    require(clocks(loop, 8, 7) == (4, 0, 5), "wrong cyclic residual")
    require(compare(loop, 8, 7, {11}, 2, 6) == 2, "lost repeat at the endpoint")
    require(compare(loop, 8, 7, {40}, 10, 10) is None, "incorrect restart at minimum")
    require(40 in complete_trace(5, 7), "fresh restart must differ from original")
    require(compare(loop, 4, 7, {40}, 10, 10) is None, "cycle has no entry at 4")
    return {"native": {"seed": 19, "R": 9, "landing": 5, "ordinary_entry_clock": 15,
                       "first_minimum_clock_after_entry": 5, "target_16_clock_after_entry": 1,
                       "target_1_clock_after_entry": 5},
            "plus_seven": {"stopped_path": loop, "R": 8,
                           "terminal_repeat_11_after_entry": 2,
                           "target_40_after_entry": None, "first_entry_at_4": None}}


if __name__ == "__main__":
    data = {"scope": "Exact finite clock and stopping identities", "census": census(),
            "witnesses": witnesses()}
    output = json.dumps(data, indent=2) + "\n"
    Path(__file__).with_suffix(".json").write_text(output, encoding="utf-8")
    print(output, end="")
