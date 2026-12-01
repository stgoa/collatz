"""Verify the finite early-contact comparison, literal controls and small positive rows."""
from bisect import bisect_left
from collections import Counter, defaultdict
from itertools import accumulate
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
RANKS = (12, 16, 35, 36, 37, 38, 39)


def impossible_slope_comparisons(k):
    """Count unequal slopes whose possible input interval meets the integer shell."""
    scale = 1 << k
    powers = [3**a for a in range(k + 1)]
    # scale times the largest possible additive offset on a word with a odd inputs
    offsets = [(p << (k - a)) - scale for a, p in enumerate(powers)]
    candidates = 0
    for i in range(k + 1):
        for j in range(i + 1):
            for a in range(i + 1):
                for b in range(j + 1):
                    other = powers[b] << (i - j)
                    denominator = (powers[a] - other) * scale
                    if not denominator:
                        continue
                    for sign in (-1, 1):
                        x_shift = int(sign < 0)
                        low = sign * other * scale - (offsets[a] << i)
                        high = sign * other * scale + (offsets[b] << i)
                        divisor = denominator
                        if divisor < 0:
                            low, high, divisor = -high, -low, -divisor
                        first_x = max(scale + x_shift, -((-low) // divisor))
                        last_x = min(2 * scale - 1 + x_shift, high // divisor)
                        candidates += first_x <= last_x
    return candidates


class Trace:
    def __init__(self, seed, d):
        self.states = []
        self.first = {}
        x = seed
        while x not in self.first:
            if len(self.states) == 100_000:
                raise RuntimeError("Unresolved finite control trajectory")
            self.first[x] = len(self.states)
            self.states.append(x)
            x = (3*x + d)//2 if x % 2 else x//2
        self.cycle_start = self.first[x]

    def at(self, t):
        if t < len(self.states):
            return self.states[t]
        period = len(self.states) - self.cycle_start
        return self.states[self.cycle_start + (t - self.cycle_start) % period]

    def window(self, start, end):
        tail = len(self.states)
        period = tail - self.cycle_start
        last = min(end + 1, max(start, self.cycle_start) + period)
        return {self.at(t) for t in range(start, last)}


def literal(k, d):
    counts = Counter(shell=1 << k, A=0, E=0, F=0, permanent=0)
    hist = defaultdict(Counter)
    left = Trace(1 << k, d)
    left_suffix = left.window(k, 12*k)
    for n in range(1 << k, 1 << (k + 1)):
        right = Trace(n + 1, d)
        right_suffix = right.window(k, 12*k)
        common = left.first.keys() & right.first.keys()
        meeting = min((max(left.first[x], right.first[x]) for x in common), default=float("inf"))
        counts["A"] += meeting > k
        counts["E"] += meeting > 12*k
        counts["F"] += left_suffix.isdisjoint(right_suffix)
        if meeting > 12*k:
            m0, m1 = (min(t.states[:6*k + 1]) for t in (left, right))
            lo, hi = sorted((m0, m1))
            hist["number_reaching_1_by_6k"][int(lo == 1) + int(hi == 1)] += 1
            hist["number_reaching_k_squared_by_6k"][int(lo <= k*k) + int(hi <= k*k)] += 1
            hist["two_minimum_bitlengths_sorted"][128*lo.bit_length() + hi.bit_length()] += 1
            orientation = 0 if m0 < m1 else 1 if m1 < m0 else 2
            hist["smaller_minimum_bits_left_right_tie"][orientation] += 1
            hist["fast_at_1_and_slow_above_k_squared"][int(lo == 1 and hi > k*k)] += 1
            hist["both_rescue_flags_18k_24k"][int(meeting <= 18*k) + 2*int(meeting <= 24*k)] += 1
            if d != 1 and lo == 1 and hi > k*k:
                counts["fast_and_high"] += 1
                counts["fast_and_high_permanent"] += not common
            if common:
                hist["excess"][meeting - 12*k] += 1
                if 8 in left.first and 8 in right.first:
                    hist["saving8"][max(left.first[8], right.first[8]) - meeting] += 1
            else:
                counts["permanent"] += 1
        left, left_suffix = right, right_suffix
    return counts, {tag: [[x, freq] for x, freq in sorted(h.items())] for tag, h in hist.items()}


def first_fork_witnesses():
    """Locate an actual majority-class pair at the bottom of each large shell."""
    block_bits = 8
    block = 1 << block_bits
    coefficients = []
    for residue in range(block):
        x, multiplier = residue, 1
        for _ in range(block_bits):
            if x % 2:
                x, multiplier = (3*x + 1)//2, 3*multiplier
            else:
                x //= 2
        coefficients.append((multiplier, x))

    def could_be_late(x, deadline):
        # A value greater than 2*block cannot have visited 2 within these 8 steps.
        clock = 0
        while clock + block_bits <= deadline and x > 2*block:
            mult, add = coefficients[x % block]
            x = mult*(x // block) + add
            clock += block_bits
        while clock < deadline and x != 2:
            x = (3*x + 1)//2 if x % 2 else x//2
            clock += 1
        return x != 2

    witnesses = {}
    for k in RANKS[2:]:
        base = 1 << k
        left_late = could_be_late(base, 12*k)
        for n in range(base, base + 1_000_000):
            right_late = could_be_late(n + 1, 12*k)
            if left_late or right_late:
                arms = (Trace(n, 1), Trace(n + 1, 1))
                common = arms[0].first.keys() & arms[1].first.keys()
                meeting, site = min((max(arms[0].first[z], arms[1].first[z]), z) for z in common)
                minima = [min(t.states[:6*k+1]) for t in arms]
                if site == 20 and meeting > 12*k and min(minima) == 1 and max(minima) > k*k:
                    witnesses[k] = {"n": n, "first_20": [t.first[20] for t in arms],
                                    "minimum_6k": minima, "state_at_6k": [t.at(6*k) for t in arms],
                                    "first_1": [t.first[1] for t in arms]}
                    break
            left_late = right_late
        else:
            raise RuntimeError(f"Missing explicit positive witness at {k}")
    return witnesses


def check_large_rows(evidence):
    large = [r for r in evidence["ranks"] if r["k"] >= 35]
    if [r["k"] for r in large] != list(range(35, 40)):
        raise ValueError("Missing large shell")
    total = Counter()
    for row in large:
        counts = row["counts"]
        denominator = counts["E"]
        hists = {key: dict(pairs) for key, pairs in row["histograms"].items()}
        if counts["shell"] != 2**row["k"] or not 0 <= denominator <= counts["F"] <= counts["A"] <= counts["shell"]:
            raise ValueError("Broken shell coverage or nested windows")
        if any(sum(hist.values()) != denominator for hist in hists.values()):
            raise ValueError("Histogram has the wrong late-pair denominator")
        for tag in ("excess", "saving8"):
            keys = sorted(hists[tag])
            cumulative = list(accumulate(hists[tag][x] for x in keys))
            expected_quantiles = [keys[bisect_left(cumulative, max(1, (q*denominator + 99)//100))]
                                  for q in range(101)]
            if expected_quantiles != row["percentiles_0_through_100"][tag]:
                raise ValueError(f"Incorrect {tag} percentile at rank {row['k']}")
        intersection = hists["saving8"].get(3, 0) + hists["fast_at_1_and_slow_above_k_squared"].get(1, 0) - denominator
        readout = row["late_pair_readout"]
        if intersection != readout["first_20_and_fast_high_lower_bound"] or 2*intersection <= denominator:
            raise ValueError("The stated strict joint majority is absent")
        if readout["denominator_full_misses"] != denominator or max(hists["excess"], default=0) > 12*row["k"]:
            raise ValueError("Incorrect population or extended deadline")
        total.update({"adjacent_pairs": counts["shell"], "survivors_through_k": counts["A"],
                      "denominator_full_misses": denominator, "first_20_and_fast_high_lower_bound": intersection})
    expected = dict(evidence["complete_large_shells"])
    expected.pop("ranks")
    if total != expected:
        raise ValueError("Aggregate denominators disagree")
    return dict(total)


def main():
    comparison = {k: impossible_slope_comparisons(k) for k in RANKS}
    if any(comparison.values()):
        raise ValueError("The equal-clock reduction has residual input intervals")
    evidence = json.loads((HERE / "explore_asymmetric_misses.json").read_text())
    large_totals = check_large_rows(evidence)
    small = {}
    for rank in (12, 16):
        expected = next(r for r in evidence["ranks"] if r["k"] == rank)
        counts, hist = literal(rank, 1)
        if counts.pop("permanent") or counts != expected["counts"] or hist != expected["histograms"]:
            raise ValueError(f"Literal rank-{rank} comparison failed")
        small[rank] = dict(counts)
    controls = {}
    for d in (5, 7, 13, 61):
        counts, hist = literal(12, d)
        controls[d] = {"counts": dict(counts), "joint_18k_24k": hist["both_rescue_flags_18k_24k"]}
    record = {"verified_large_receipt_totals": large_totals, "slope_intervals_intersecting_shell": comparison, "literal_positive": small,
              "literal_rank_12_controls": controls, "first_fork_witnesses": first_fork_witnesses()}
    (HERE / "check_small_shells.json").write_text(json.dumps(record, indent=2, sort_keys=True) + "\n")


if __name__ == "__main__":
    main()
