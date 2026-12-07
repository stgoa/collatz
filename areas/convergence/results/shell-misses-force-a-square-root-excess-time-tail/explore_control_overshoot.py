"""Independent-clock upper overshoot on complete positive 3x+D shortcut shells."""

import argparse
from array import array
from collections import Counter
import json
import math
from pathlib import Path


def step(x, offset):
    return (3 * x + offset) // 2 if x & 1 else x // 2


def visits(seed, k, offset):
    """First visits from clock k, including its state, stopped at first repeat."""
    for _ in range(k):
        seed = step(seed, offset)
    first = {}
    while seed not in first:
        if len(first) >= 100_000:
            raise RuntimeError("orbit remains unverified")
        first[seed] = len(first)
        seed = step(seed, offset)
    return first


def raw(left, k, offset):
    a, b = visits(left, k, offset), visits(left + 1, k, offset)
    both = a.keys() & b.keys()
    if not both:
        return None
    earliest = min(max(a[z], b[z]) for z in both)
    return max(0, earliest - 11 * k)


def expanding_windows(n, k, offset):
    """Independent oracle: enlarge the two clock windows one column at a time."""
    x, y = n, n + 1
    for _ in range(k):
        x, y = step(x, offset), step(y, offset)
    seen_x, seen_y = set(), set()
    for elapsed in range(100_000):
        if x == y or x in seen_y or y in seen_x:
            return max(0, elapsed - 11 * k)
        if x in seen_x and y in seen_y:
            return None
        seen_x.add(x)
        seen_y.add(y)
        x, y = step(x, offset), step(y, offset)
    raise RuntimeError("independent replay exhausted its budget")


class Components:
    """A verified cycle number and exact preperiod for every queried seed."""

    def __init__(self, offset, limit):
        self.offset = offset
        self.cache = array("I", [0]) * (limit + 1)
        self.external_cycle = {}
        self.cycles = []

    def get(self, x):
        return self.cache[x] if x < len(self.cache) else self.external_cycle.get(x, 0)

    def state(self, start):
        known = self.get(start)
        if known:
            return known
        path = []
        index = {}
        x = start
        while not (known := self.get(x)) and x not in index:
            if len(path) >= 100_000:
                raise RuntimeError("orbit remains unverified")
            index[x] = len(path)
            path.append(x)
            x = step(x, self.offset)
        if not known:
            cycle = path[index[x]:]
            del path[index[x]:]
            self.cycles.append((min(cycle), len(cycle)))
            known = len(self.cycles)
            if known >= 256:
                raise RuntimeError("cycle identifier exceeded its field")
            for vertex in cycle:
                if vertex < len(self.cache):
                    self.cache[vertex] = known
                else:
                    self.external_cycle[vertex] = known
        for vertex in reversed(path):
            known += 256
            if vertex < len(self.cache):
                self.cache[vertex] = known
        return known

    def overshoot(self, n, k, left, right):
        left_cycle, right_cycle = left % 256, right % 256
        if left_cycle != right_cycle:
            return None
        period = self.cycles[left_cycle - 1][1]
        latest_entry = max(k, left // 256, right // 256)
        if latest_entry + period - 1 <= 12 * k:
            return 0
        return raw(n, k, self.offset)


def residue_count(lo, stop, d, residue):
    return (stop - 1 - residue) // d - (lo - 1 - residue) // d


def shell(k, graph, crosscheck):
    lo = 2**k
    upper = 2 * lo
    finite = Counter()
    permanent = 0
    checked_deltas = set()
    left = graph.state(lo)
    for n in range(lo, upper):
        right = graph.state(n + 1)
        delta = graph.overshoot(n, k, left, right)
        if crosscheck or delta not in checked_deltas:
            if expanding_windows(n, k, graph.offset) != delta:
                raise RuntimeError(f"raw disagreement at offset {graph.offset}, k={k}, n={n}")
            checked_deltas.add(delta)
        if delta is None:
            permanent += 1
        elif delta:
            finite[delta] += 1
        left = right
    cap = 3 * (k // 7) + 1
    hist = [0] * cap
    for delta, count in finite.items():
        hist[min(delta, cap) - 1] += count
    hist[-1] += permanent
    misses = sum(hist)
    analytic = sum(residue_count(lo, upper, graph.offset, r)
                   for r in (0, graph.offset - 1)) if graph.offset > 1 else 0
    if analytic > permanent or misses != permanent + sum(finite.values()):
        raise RuntimeError("permanent lower bound or census identity failed")
    return {
        "k": k, "shell": lo, "F": misses, "cap": cap,
        "X_histogram_from_1": hist, "permanent": permanent,
        "divisibility_permanent": analytic,
        "finite_delta_histogram": sorted(finite.items()),
        "mean_sqrt_X_given_F": round(math.fsum(math.sqrt(i) * c for i, c in
                                       enumerate(hist, start=1)) / misses, 12) if misses else None,
        "permanent_term_in_mean": round(math.sqrt(cap) * permanent / misses, 12) if misses else None,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--offsets", nargs="+", type=int, default=[5, 7, 13, 61])
    parser.add_argument("--shells", nargs="+", type=int, default=[16, 18, 20, 22])
    parser.add_argument("--output", type=Path, default=Path(__file__).with_suffix(".json"))
    args = parser.parse_args()
    if any(d not in (1, 5, 7, 13, 61) for d in args.offsets) or min(args.shells) < 0:
        parser.error("choose a nonnegative shell and a supported offset from 1, 5, 7, 13, 61")
    result = {}
    for offset in args.offsets:
        graph = Components(offset, 2 ** (max(8, *args.shells) + 1))
        shell(8, graph, crosscheck=True)
        rows = [shell(k, graph, crosscheck=False) for k in args.shells]
        result[offset] = {"cycles_minimum_and_period": sorted(graph.cycles), "shells": rows}
    args.output.write_text(json.dumps(result, separators=(",", ":")) + "\n")


if __name__ == "__main__":
    main()
