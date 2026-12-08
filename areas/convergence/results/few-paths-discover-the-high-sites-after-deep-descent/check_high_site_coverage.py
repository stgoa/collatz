"""Finite checks for first hits and coverage of whole post-entry high traces."""

from collections import Counter
from dataclasses import dataclass
from fractions import Fraction
from itertools import product
import json
from math import lcm, prod
from pathlib import Path


def require(ok, message):
    if not ok:
        raise ValueError(message)


def step(x, d):
    return x // 2 if x % 2 == 0 else 3 * x + d


def observation(n, r, k, d=1):
    """Stop on 1, a first repeat, the original deadline, or the post-entry clock."""
    deadline = 8 * (n - 1).bit_length()
    path, seen, entry = [], set(), None
    x = n
    for t in range(deadline + 1):
        path.append(x)
        if entry is None and x <= r:
            entry = t
        if x == 1:
            stop = "one"
        elif x in seen:
            stop = "repeat"
        elif t == deadline:
            stop = "original_deadline"
        elif entry is not None and k is not None and t == entry + k:
            stop = "post_entry_deadline"
        else:
            seen.add(x)
            x = step(x, d)
            continue
        return path[entry:] if entry is not None else [], stop, t
    raise ValueError("unreachable clock")


@dataclass
class Trace:
    high: tuple
    before_low: frozenset
    exits: dict
    lengths: dict
    stop: str


def inspect(n, r, w, y, k, d=1):
    tail, stop, _ = observation(n, r, k, d)
    high = tuple(x for x in tail if x >= y)
    before_low, exits, lengths = set(), {}, {}
    departure = None
    for t, x in enumerate(tail):
        if x <= w:
            departure = t
        elif departure is not None:
            u = tail[departure]
            lengths[u] = max(lengths.get(u, 0), t - departure)
        if x >= y:
            if departure is None:
                before_low.add(x)
            else:
                u = tail[departure]
                require(u % 2 == 1 and 3 * u + d > w, "last-exit label")
                exits.setdefault(x, u)
    require(set(high) == before_low | exits.keys(), "lost a high state")
    return Trace(high, frozenset(before_low), exits, lengths, stop)


def gateway_words(w, y, horizon):
    """Reference paths are computed independently of all sampled paths."""
    words = {}
    for u in range(1, w + 1, 2):
        x = u
        word = []
        for _ in range(horizon):
            x = step(x, 1)
            if x <= w:
                break
            if x >= y:
                word.append(x)
        if word:
            words[u] = word
    return words


def subsets(values):
    for mask in range(1 << len(values)):
        yield {v for j, v in enumerate(values) if mask & (1 << j)}


def target_tests(traces, words, sites):
    defended = residual = 0
    for target in subsets(sites):
        hits = {u: next((v for v in word if v in target), None)
                for u, word in words.items()}
        for trace in traces:
            first = next((v for v in trace.high if v in target), None)
            if first is None:
                continue
            if first in trace.before_low:
                residual += 1
            else:
                u = trace.exits[first]
                require(hits.get(u) == first, "first target differs after last exit")
                defended += 1
    return {"target_subsets": 1 << len(sites), "hits_after_a_low": defended,
            "hits_before_any_low": residual}


def leave_one_out(seeds, traces, eligible):
    sample_size = 3
    common = lcm(*seeds)
    weights = [common // n for n in seeds]
    denominator = sum(weights) ** sample_size
    sums = Counter()
    for indices in product(range(len(seeds)), repeat=sample_size):
        rows = [traces[i] for i in indices]
        weight = prod(weights[i] for i in indices)
        claimed, private_count = set(), 0
        for i, row in enumerate(rows):
            others = rows[:i] + rows[i + 1:]
            covered = {v for other in others for v in other.high}
            private = set(row.high) - covered
            if not private:
                continue
            private_count += 1
            if i == 0:
                sums["test_private"] += weight
            if private & row.before_low:
                continue
            # Every private high outside the initial segment supplies a strict
            # longest observed excursion from its gateway across this tuple.
            private_exits = {row.exits[v] for v in private}
            for u in private_exits:
                require(u in eligible and all(row.lengths[u] > other.lengths.get(u, 0)
                                              for other in others), "excursion not longest")
            u = min(private_exits)
            require(u not in claimed, "two distinct strict maxima at one gateway")
            claimed.add(u)
        early = sum(bool(row.before_low) for row in rows)
        require(private_count <= early + len(claimed), "leave-one-out count")
        sums["all_private"] += weight * private_count
        sums["test_early"] += weight * bool(rows[0].before_low)
        sums["total"] += weight
    require(sums["total"] == denominator, "source weights changed")
    p = Fraction(sums["test_private"], denominator)
    early = Fraction(sums["test_early"], denominator)
    require(sums["all_private"] == sample_size * sums["test_private"], "exchangeability")
    require(p <= early + Fraction(len(eligible), sample_size), "coverage bound")
    return {"independent_draws": sample_size, "ordered_tuples": len(seeds) ** sample_size,
            "fresh_trace_has_unseen_high": str(p), "pre_low_high": str(early),
            "gateway_count_over_draws": str(Fraction(len(eligible), sample_size))}


def fixture(lo, hi, r, w, y, k):
    seeds = list(range(lo, hi + 1))
    traces = [inspect(n, r, w, y, k) for n in seeds]
    sites = sorted({v for trace in traces for v in trace.high})
    require(0 < len(sites) <= 10, "fixture target alphabet size")
    words = gateway_words(w, y, k)
    observed_exits = {u for trace in traces for u in trace.exits.values()}
    return {"source_interval_inclusive": [lo, hi], "R": r, "W": w, "Y": y, "K": k,
            "high_sites": sites, "observed_high_gateways": sorted(observed_exits),
            "stop_counts": dict(sorted(Counter(tr.stop for tr in traces).items())),
            "fixed_target": target_tests(traces, words, sites),
            "coverage": leave_one_out(seeds, traces, observed_exits)}


def stopping_controls():
    controls = []
    for d, odd_cycle_site in ((1, 1), (5, 19), (7, 5), (13, 211), (61, 235)):
        n = odd_cycle_site * 2 ** 70
        tail, reason, t = observation(n, odd_cycle_site, None, d)
        require(tail and tail[0] == odd_cycle_site, "lost control entry")
        require(reason == ("one" if d == 1 else "repeat"), "native cycle stop")
        controls.append({"d": d, "odd_site": odd_cycle_site, "padding_halvings": 70,
                         "original_stop_clock": t, "stop": reason, "terminal": tail[-1]})
    tail, reason, _ = observation(11, 5, None, 7)
    require(tail == [5, 22, 11] and reason == "repeat", "straddling repeat")
    trace = inspect(11, 5, 5, 11, None, 7)
    require(trace.high == (22, 11) and trace.exits[11] == 5, "terminal high lost")
    tail, reason, t = observation(27, 20, None)
    require(not tail and reason == "original_deadline" and t == 40, "no landing by deadline")
    require(observation(32, 8, 0)[0] == [8], "zero post-entry budget")
    return {"cycle_controls": controls, "plus_seven_straddling_repeat": [5, 22, 11],
            "no_observed_entry": {"n": 27, "R": 20, "deadline": 40},
            "zero_budget": {"n": 32, "R": 8, "observed": [8]}}


def main():
    fixtures = [fixture(37, 44, 17, 11, 26, 6), fixture(17, 26, 14, 10, 20, 28)]
    short = inspect(37, 17, 11, 26, 6)
    long = inspect(38, 17, 11, 26, 6)
    require(short.high == (34, 52) and long.high == (34, 52, 26, 40), "nested trace")
    require(short.lengths[11] < long.lengths[11], "strict gateway witness")
    receipt = {"scope": "Finite toy intervals; exact reciprocal source weights, "
                        "ordinary steps and original stops. No asymptotic estimate is tested.",
               "fixtures": fixtures, "nested_high_traces": {"37": short.high, "38": long.high},
               "stopping": stopping_controls()}
    output = json.dumps(receipt, indent=2) + "\n"
    Path(__file__).with_suffix(".json").write_text(output, encoding="utf-8")
    print(output, end="")


if __name__ == "__main__":
    main()
