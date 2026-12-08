"""Exact finite shared-landing trials for positive shortcut Collatz maps."""

import json
from collections import defaultdict
from fractions import Fraction
from math import lcm
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def step(x, offset):
    return x // 2 if x % 2 == 0 else (3 * x + offset) // 2


def target_or_cycle(start, target, offset):
    """A repeated physical state proves a miss. Exceeding the guard aborts."""
    visited = {}
    path = []
    x = start
    while x not in visited:
        require(len(path) < 20000, "fixture has an unresolved trajectory")
        visited[x] = len(path)
        path.append(x)
        if x == target:
            return path, True
        x = step(x, offset)
    require(step(path[-1], offset) == path[visited[x]], "cycle closure")
    return path, False


def cutoff_label(start, cutoff, offset, horizon):
    x = start
    for clock in range(horizon + 1):
        if x <= cutoff:
            return x, clock
        if clock < horizon:
            x = step(x, offset)
    return None, None


def capped_test(start, target, offset):
    """Trace only up to the first target, strict personal-cap crossing, or repeat."""
    x = start
    seen = set()
    while x not in seen and x <= 2 * start:
        if x == target:
            return True
        seen.add(x)
        x = step(x, offset)
    return False


def probability_interval(value):
    """Integer endpoints enclosing the exact probability, divided by 2^32."""
    require(0 <= value <= 1, "value is not a probability")
    weight = value * (1 << 32)
    lo, rem = divmod(weight.numerator, weight.denominator)
    return [lo, lo + int(rem != 0)]


def check_fixture(offset, target, cutoff, top, horizon, native_window=False, octave_start=None,
                  cutoff_adapted=False):
    require(1 <= target <= cutoff < top, "invalid target or finite window")
    if native_window:
        require(top**1000 <= cutoff**1001 < (top + 1)**1000, "incorrect power-window endpoint")
        require(horizon == (cutoff.bit_length() - 1) // 4, "incorrect native landing clock")
    if octave_start is None:
        starts = range(cutoff, top + 1)
        common = lcm(*starts)
        weights = {n: common // n for n in starts}
    else:
        require(cutoff < octave_start and top + 1 == 2 * octave_start, "invalid source octave")
        log_ceiling = (top // cutoff).bit_length() if cutoff_adapted else top.bit_length()
        require(horizon == 5 * log_ceiling, "incorrect octave horizon")
        if cutoff_adapted:
            require(cutoff * 2**(log_ceiling - 1) < top + 1 <= cutoff * 2**log_ceiling,
                    "incorrect exact cutoff-adapted ceiling")
        starts = range(octave_start, top + 1)
        weights = {n: 1 for n in starts}
    total = sum(weights.values())
    groups = defaultdict(list)
    paths, labels, capped, hits = {}, {}, {}, {}
    failed_landing_but_true_target = 0

    for n in starts:
        path, hit = target_or_cycle(n, target, offset)
        a, clock = cutoff_label(n, cutoff, offset, horizon)
        actual_clock = next((i for i, x in enumerate(path) if x <= cutoff), None)
        expected_clock = actual_clock if actual_clock is not None and actual_clock <= horizon else None
        require(clock == expected_clock, "finite first landing disagrees with full trace")
        if a is not None:
            require(cutoff < 2 * a <= 2 * cutoff, "first shortcut landing band")
            require(path[clock] == a and target not in path[:clock],
                    "target reached before the declared first landing")
        elif hit:
            require(len(path) - 1 > horizon, "discarded landing conceals an early target")
            failed_landing_but_true_target += 1
        passes = capped_test(n, target, offset)
        require(passes == (hit and max(path) <= 2 * n), "capped and full traces disagree")
        groups[a].append(n)
        paths[n], labels[n], capped[n], hits[n] = path, a, passes, hit

    one = Fraction(0)
    two = Fraction(0)
    pair_check = Fraction(0)
    covered = 0
    dyadic_covered = 0
    dyadic_candidates = dyadic_winners = lower_half_donor_groups = 0
    dyadic_rescues = []
    verified_rescues = []
    eligible_groups = mixed_groups = 0
    if octave_start is not None:
        require(set(groups) - {None} == set(range(cutoff // 2 + 1, cutoff + 1)),
                "octave has not supplied every dyadic first-landing label")
    for a, members in groups.items():
        group_weight = sum(weights[n] for n in members)
        winners = [n for n in members if a is not None and capped[n]]
        good_weight = sum(weights[n] for n in winners)
        share = Fraction(group_weight, total)
        p = Fraction(good_weight, group_weight)
        one += share * p
        two += share * (1 - (1 - p) ** 2)
        # Independent direct enumeration of ordered draws within this landing.
        ordered_good_weight = sum(
            weights[n] * weights[m] for n in members for m in members
            if a is not None and (capped[n] or capped[m])
        )
        pair_check += Fraction(ordered_good_weight, total * group_weight)
        if a is not None:
            volunteer = a
            halvings = 0
            while (2 * volunteer <= top if octave_start is None else volunteer < octave_start):
                volunteer *= 2
                halvings += 1
            require(2 * volunteer > top and volunteer <= top, "incorrect dyadic volunteer")
            valid = volunteer in starts and halvings <= horizon
            if octave_start is not None:
                require(valid and volunteer // 2 < octave_start,
                        "first lift into the equal-weight source octave")
            if top >= 2 * cutoff and (top // a).bit_length() - 1 <= horizon:
                require(valid, "lost an admissible dyadic volunteer")
            if valid:
                dyadic_candidates += 1
                require(volunteer in members and cutoff_label(volunteer, cutoff, offset, horizon)
                        == (a, halvings), "volunteer has the wrong first landing")
                lower_donors = [n for n in winners if 2 * n <= top]
                lower_half_donor_groups += int(bool(lower_donors))
                successful_volunteer = capped_test(volunteer, target, offset)
                require(not lower_donors or successful_volunteer, "dyadic witness lost a donor")
                if successful_volunteer:
                    dyadic_winners += 1
                    dyadic_covered += group_weight
                    volunteer_path = paths[volunteer]
                    suffix = volunteer_path[halvings:]
                    require(suffix[0] == a and suffix[-1] == target, "incorrect volunteer suffix")
                    for n in members:
                        prefix = paths[n][:paths[n].index(a)]
                        require(hits[n] and prefix + suffix == paths[n], "failed volunteer rescue")
                        if not capped[n]:
                            dyadic_rescues.append((n, volunteer, a))
        # Select with prefix data alone, before inspecting any target suffix.
        admissible = [n for n in members if a is not None
                      and max(paths[n][:paths[n].index(a) + 1]) <= 2 * n]
        candidate = max(admissible, default=None)
        chosen_succeeds = candidate is not None and capped_test(candidate, target, offset)
        require(chosen_succeeds == bool(winners), "largest prefix-admissible candidate test")
        if not chosen_succeeds:
            continue
        eligible_groups += 1
        covered += group_weight
        winner = candidate
        winner_path = paths[winner]
        suffix = winner_path[winner_path.index(a):]
        require(suffix[-1] == target, "winner has no certified target suffix")
        for n in members:
            prefix = paths[n][:paths[n].index(a)]
            require(hits[n] and prefix + suffix == paths[n], "incorrect rescued trajectory")
            if not capped[n]:
                require(max(paths[n]) > 2 * n, "miss not certified by strict cap crossing")
                verified_rescues.append((n, winner, a))
        mixed_groups += int(len(winners) < len(members))

    one_check = Fraction(sum(weights[n] for n in starts if labels[n] is not None and capped[n]),
                         total)
    coverage = Fraction(covered, total)
    require(dyadic_covered <= covered, "preselected volunteer exceeds the exhaustive pool")
    if octave_start is None and top >= 2 * cutoff:
        require(lower_half_donor_groups > 0, "missing lower-half donor fixture")
        require(dyadic_rescues, "no failed personal cap rescued by the preselected volunteer")
    require(two == pair_check and one == one_check, "trial payout formula")
    require(0 <= one <= two <= coverage <= Fraction(
        sum(weights[n] for n in starts if hits[n]), total), "coverage exceeds truth")
    if not native_window:
        require(len(verified_rescues) > 0 and one < two < coverage, "no genuine amplification")
    nonhits = sum(not value for value in hits.values())
    if target != 1 or offset != 1:
        require(nonhits > 0, "expected a proved negative control")
    witness = None
    if verified_rescues:
        n, winner, a = min(verified_rescues)
        p = paths[n]
        landing_clock = p.index(a)
        witness = {"landing": a, "largest_prefix_admissible_winner": winner,
                   "capped_miss_rescued": n, "rescued_personal_cap": 2 * n,
                   "rescued_actual_peak": max(p), "rescued_clock_to_landing": landing_clock,
                   "shared_suffix_clock_to_target": len(p) - 1 - landing_clock}
    record = {
        "offset": offset, "target": target, "cutoff": cutoff,
        "closed_source_interval": [starts.start, top], "landing_horizon": horizon,
        "window_type": "theorem clock and power interval" if native_window else "finite demonstration",
        "counts": {
            "reached_target": sum(hits.values()), "repeated_before_target": nonhits,
            "no_finite_clock_landing": len(groups.get(None, [])),
            "no_finite_clock_landing_but_later_hit_target": failed_landing_but_true_target,
            "capped_hits_with_landing": sum(capped[n] and labels[n] is not None for n in starts),
            "landing_groups_with_winner": eligible_groups, "mixed_landing_groups": mixed_groups,
            "rescued_sources_with_direct_target_replay": len(verified_rescues)
        },
        "harmonic_probability_enclosures": {
            "one_trial": probability_interval(one), "two_trials": probability_interval(two),
            "infinite_trials": probability_interval(coverage),
            "preselected_dyadic_volunteer": probability_interval(Fraction(dyadic_covered, total))
        },
        "dyadic_witness": {"valid_groups": dyadic_candidates, "winning_groups": dyadic_winners,
                           "groups_with_capped_lower_half_donor": lower_half_donor_groups,
                           "personal_cap_misses_replayed": len(dyadic_rescues),
                           "example_miss_volunteer_landing": min(dyadic_rescues, default=None)},
        "mixed_group_witness": witness
    }
    if octave_start is not None:
        del record["harmonic_probability_enclosures"]
        record["window_type"] = ("uniform natural octave, cutoff-adapted theorem clock"
                                 if cutoff_adapted else "uniform natural octave, longer finite illustration")
        negative = min(n for n in starts if not hits[n] and labels[n] is not None)
        n, volunteer, a = min(dyadic_rescues)
        require(0 < dyadic_winners < dyadic_candidates and n != volunteer,
                "octave misses a winning or losing volunteer")
        record["uniform_probabilities_exact"] = {
            "one_trial": str(one), "two_trials": str(two), "infinite_trials": str(coverage),
            "preselected_dyadic_volunteer": str(Fraction(dyadic_covered, total))
        }
        record["dyadic_octave_example"] = {
            "rescued_source": n, "personal_cap": 2*n, "actual_peak_to_target": max(paths[n]),
            "first_landing": a, "prefix_to_landing": paths[n][:paths[n].index(a) + 1],
            "first_dyadic_lift_into_octave": volunteer,
            "volunteer_suffix_to_target": paths[volunteer][paths[volunteer].index(a):],
            "genuine_miss_source": negative, "genuine_miss_first_landing": labels[negative],
            "genuine_miss_repeated_state": step(paths[negative][-1], offset)
        }
    return record


def check_clock_brackets():
    """Compare the two exact running-slope tests to actual first entries."""
    rows = []
    for start_scale, cutoff, horizon in [(4096, 2048, 9), (4096, 1024, 10),
                                         (4096, 512, 12)]:
        require(start_scale % (1 << horizon) == 0, "fixture needs full parity periods")
        require(3 ** horizon < cutoff * 2 ** (horizon - 1), "intercept exceeds R/2")
        sufficient_count = actual_count = necessary_count = 0
        parities = set()
        for start in range(start_scale, 2 * start_scale):
            value = start
            numerator = denominator = 1
            word = 0
            sufficient = actual = necessary = False
            for _ in range(horizon):
                bit = value % 2
                word = 2 * word + bit
                if bit:
                    numerator *= 3
                denominator *= 2
                value = step(value, 1)
                sufficient |= denominator * cutoff >= 4 * start_scale * numerator
                necessary |= denominator * cutoff >= start_scale * numerator
                actual |= value <= cutoff
            require(not sufficient or actual, "sufficient slope test missed a true entry")
            require(not actual or necessary, "entry failed the necessary slope test")
            parities.add(word)
            sufficient_count += int(sufficient)
            actual_count += int(actual)
            necessary_count += int(necessary)
        require(len(parities) == 1 << horizon, "parity classes missing")
        rows.append({"octave_start": start_scale, "cutoff": cutoff, "horizon": horizon,
                     "sufficient": sufficient_count, "physical": actual_count,
                     "necessary": necessary_count, "parity_words": len(parities)})
    return rows


def run():
    cases = [(1, 1, 4096, 4130, 3, True), (1, 1, 12, 100, 32), (1, 5, 12, 100, 32), (5, 19, 24, 72, 64),
             (7, 5, 16, 72, 64), (13, 211, 220, 320, 96), (61, 235, 235, 500, 160)]
    rows = [check_fixture(*case) for case in cases]
    require(any(row["counts"]["no_finite_clock_landing_but_later_hit_target"]
                for row in rows), "missing control for an inconclusive finite clock")
    return {"clock": "positive shortcut", "cap": "strict crossing above twice the individual start",
            "weights": "reciprocal in fixtures; equal in the separate uniform octave",
            "payout": "one or more capped winners among independent draws sharing a finite landing",
            "nonlanding_by_horizon": "zero payout; actual later target hits are counted separately",
            "probability_interval_denominator": 1 << 32, "fixtures": rows,
            "finite_clock_brackets": check_clock_brackets(),
            "uniform_octave": check_fixture(1, 5, 12, 127, 35, octave_start=64),
            "uniform_octave_cutoff_adapted": check_fixture(1, 5, 12, 127, 20,
                                                          octave_start=64, cutoff_adapted=True)}


if __name__ == "__main__":
    output = Path(__file__).with_suffix(".json")
    output.write_text(json.dumps(run(), indent=2, sort_keys=True) + "\n", encoding="utf-8")
