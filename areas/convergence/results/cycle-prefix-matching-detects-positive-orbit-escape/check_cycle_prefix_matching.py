"""Check binary and ternary matches to expanding periodic phases on the odd clock."""

import argparse
import json
from fractions import Fraction
from itertools import accumulate, combinations
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def odd_step(site, additive):
    numerator = 3 * site + additive
    exponent = (numerator & -numerator).bit_length() - 1
    return numerator >> exponent, exponent


def trajectory(seed, additive, depth):
    sites = [seed]
    letters = []
    for _ in range(depth):
        site, exponent = odd_step(sites[-1], additive)
        sites.append(site)
        letters.append(exponent)
    return sites, letters


def record_words(depth):
    # All ordinary positive compositions in forward order. Reject any suffix
    # that fails the strict homogeneous record condition.
    max_sum = (3**depth).bit_length() - 1
    for total in range(depth, max_sum + 1):
        for cuts in combinations(range(1, total), depth - 1):
            boundaries = (0,) + cuts + (total,)
            word = tuple(b - a for a, b in zip(boundaries, boundaries[1:]))
            if all(2**(total - cut) < 3**(depth - j)
                   for j, cut in enumerate(boundaries[:-1])):
                yield word


def periodic_phase(word, additive):
    intercept = 0
    power_two = 1
    for exponent in word:
        intercept = 3 * intercept + additive * power_two
        power_two <<= exponent
    phase = Fraction(intercept, power_two - 3**len(word))
    site = phase
    for exponent in word:
        site = (3 * site + additive) / 2**exponent
        require(site < 0 and site.numerator % 2 and site.denominator % 2,
                "signed phase failed exact valuation replay")
    require(site == phase, "signed phase did not close")
    return phase


def terminal_excess(residue, depth):
    # Compute this cost directly at a positive lift. Track all legal reverse
    # paths and prune excessive prefix sums. This does not use record_words
    # or periodic fixed points.
    modulus = 3**depth
    lift = residue + (2 if residue % 2 else 3) * modulus
    frontier = [(lift, 0)]
    for length in range(1, depth + 1):
        following = []
        limit = (3**length).bit_length() - 1
        for site, old_sum in frontier:
            for exponent in range(1, limit - old_sum + 1):
                numerator = 2**exponent * site - 1
                if numerator % 3 == 0:
                    following.append((numerator // 3, old_sum + exponent))
        frontier = following
    return min((total - depth for _, total in frontier), default=None)


def prefix_data(letters):
    totals = [0, *accumulate(letters)]
    maxima = []
    maximum = Fraction(1)
    for k, total in enumerate(totals):
        maximum = max(maximum, Fraction(3**k, 2**total))
        maxima.append(maximum)
    return totals, maxima


def ceiling_allows(depth, k, excess, totals, maxima):
    if excess is None:
        return False
    # When k=d and b=0 there is no remaining suffix, so the final state
    # itself is omitted from the maximum being beaten.
    best = maxima[k - 1] if k == depth else maxima[k]
    return (2**(totals[k] - k + excess + depth) * best.numerator
            < 3**depth * best.denominator)


def residue_of(phase, modulus):
    return phase.numerator * pow(phase.denominator, -1, modulus) % modulus


def finite_check(max_depth, seeds):
    data = {x: prefix_data(trajectory(x, 1, max_depth)[1]) for x in seeds}
    letters = {x: tuple(trajectory(x, 1, max_depth)[1]) for x in seeds}
    word_counts = []
    comparisons = 0
    binary_scores = {x: [] for x in seeds}
    excesses = {}
    for b in range(max_depth + 1):
        modulus = 3**b
        residues = range(modulus) if b <= 3 else {-1 % modulus, -7 % modulus}
        excesses[b] = {v: terminal_excess(v, b) for v in residues}

    for depth in range(1, max_depth + 1):
        words = list(record_words(depth))
        phases = [periodic_phase(word, 1) for word in words]
        word_counts.append(len(phases))
        for seed in seeds:
            totals, maxima = data[seed]
            # Record every matching prefix length by testing rational
            # 2-adic congruences at the constructed periodic phase.
            matches = {b: {v: set() for v in excesses[b]} for b in range(depth + 1)}
            for word, phase in zip(words, phases):
                difference = phase.denominator * seed - phase.numerator
                dyadic = [k for k in range(depth + 1)
                          if difference % (2**(totals[k] + 1)) == 0]
                # Statement (1) phase by phase: the congruence with the extra bit
                # holds exactly for the common prefixes of the start and the word.
                require(dyadic == [k for k in range(depth + 1) if letters[seed][:k] == word[:k]],
                        f"statement (1) failed at {(depth, seed, word)}")
                for b in range(depth + 1):
                    v = residue_of(phase, 3**b)
                    if v in matches[b]:
                        matches[b][v].update(k for k in dyadic if k + b <= depth)
            for b, by_residue in matches.items():
                for v, actual in by_residue.items():
                    predicted = {k for k in range(depth - b + 1)
                                 if ceiling_allows(depth, k, excesses[b][v], totals, maxima)}
                    require(actual == predicted, f"binary/ternary mismatch at {(depth, seed, b, v)}")
                    comparisons += depth - b + 1
            binary_scores[seed].append(max(matches[0][0]))
    return {"last_depth": max_depth, "seeds": seeds, "record_words_by_depth": word_counts,
            "individual_comparisons": comparisons, "binary_scores_by_seed": binary_scores}


def minimax_audit(max_depth):
    rows = []
    for depth in range(1, max_depth + 1):
        modulus = 3**depth
        best = {}
        for word in record_words(depth):
            residue = residue_of(periodic_phase(word, 1), modulus)
            excess = sum(word) - depth
            if residue not in best or best[residue] > excess:
                best[residue] = excess
        if depth <= 6:
            for residue in range(modulus):
                direct = terminal_excess(residue, depth)
                require(best.get(residue) == direct,
                        f"minimax terminal cost mismatch at {(depth, residue)}")
        worst = max(best.values())
        extremes = sorted(v for v, cost in best.items() if cost == worst)
        # Saturate every strict reverse prefix cap using successive floor
        # differences. The resulting finite block is repeated as a signed cycle.
        saturated = [(3**j).bit_length() - 1 for j in range(depth + 1)]
        reverse_word = [b - a for a, b in zip(saturated, saturated[1:])]
        phase = periodic_phase(tuple(reversed(reverse_word)), 1)
        current = phase
        divisions = 0
        for i, exponent in enumerate(reverse_word, 1):
            divisions += exponent
            current = (2**exponent * current - 1) / 3
            require(divisions == saturated[i] and 2**divisions < 3**i < 2**(divisions + 1),
                    "floor word failed its prefix cap")
            require(current.denominator % 3 and current.numerator % 2,
                    "floor word failed a ternary-integral cycle branch")
        require(current == phase, "floor word did not close")
        saturated_residue = residue_of(phase, modulus)
        require(best[saturated_residue] == worst == divisions - depth,
                "floor word did not attain worst-case minimum excess")
        replay_words = [word for word in record_words(depth)
                        if residue_of(periodic_phase(word, 1), modulus) == saturated_residue]
        require(replay_words == [tuple(reversed(reverse_word))],
                "saturated ternary cylinder did not have a unique admissible word")
        rows.append({"depth": depth, "attained_residues": len(best),
                     "inaccessible_residues": modulus - len(best), "maximum_minimum_excess": worst,
                     "extremal_residue_count": len(extremes), "least_extremal_residue": extremes[0],
                     "saturated_word_total": divisions, "saturated_word_residue": saturated_residue,
                     "saturated_word_phase": str(phase)})
    first_positive = next(row["depth"] for row in rows if row["maximum_minimum_excess"] > 0)
    return {"direct_all_residue_crosscheck_through": 6, "first_positive_minimax_depth": first_positive,
            "rows": rows}


def floor_log_two_ratio(numerator, denominator):
    candidate = numerator.bit_length() - denominator.bit_length()
    if candidate >= 0:
        return candidate - (numerator < denominator << candidate)
    return candidate - (numerator << -candidate < denominator)


def bounded_law(seed, additive, test_depths):
    positions = {}
    sites, letters = [], []
    site = seed
    while site not in positions:
        require(len(sites) < 200, "bounded control did not enter its expected cycle")
        positions[site] = len(sites)
        sites.append(site)
        site, exponent = odd_step(site, additive)
        letters.append(exponent)
    entry = positions[site]
    period = len(sites) - entry
    valuations_per_lap = sum(letters[entry:])
    excess_per_lap = valuations_per_lap - period
    require(excess_per_lap > 0 and 2**valuations_per_lap > 3**period,
            "control lap failed to contract")
    short_totals, short_maxima = prefix_data(letters)
    peak = short_maxima[-1]
    _, full_word = trajectory(seed, additive, max(test_depths))
    totals, maxima = prefix_data(full_word)
    endpoints = []
    for depth in test_depths:
        direct = max(k for k in range(depth + 1)
                     if ceiling_allows(depth, k, 0, totals, maxima))
        # Largest integer a with 2^a < (3/2)^depth / peak.
        numerator = 3**depth * peak.denominator
        denominator = 2**depth * peak.numerator
        budget = floor_log_two_ratio(numerator - 1, denominator)
        candidates = []
        for shift in range(period):
            start = entry + shift
            base_excess = short_totals[start] - start
            laps = (budget - base_excess) // excess_per_lap
            if laps >= 0:
                candidates.append(start + laps * period)
        require(candidates and max(candidates) == direct, f"cycle law failed at {(seed, additive, depth)}")
        if seed == 1 and additive == 1:
            require(direct == floor_log_two_ratio(3**depth, 2**depth), "unit Beatty law")
        if depth in (min(test_depths), max(test_depths)):
            endpoints.append(direct)
    return {"additive": additive, "start": seed, "cycle_minimum": min(sites[entry:]),
            "entry": entry, "period": period, "lap_divisions": valuations_per_lap,
            "first_and_last_binary_scores": endpoints}


def build_receipt():
    finite = finite_check(10, [1, 3, 5, 7, 9, 19, 27, 47, 97])
    # Compare direct congruence scores at short word lengths for the general
    # additive maps as well, including nontrivial positive control cycles.
    controls = [(1, 1), (3, 1), (7, 1), (27, 1),
                (19, 5), (5, 7), (211, 13), (235, 61)]
    checked_controls = []
    for seed, additive in controls:
        tested = range(1, 201) if (seed, additive) == (1, 1) else range(180, 261)
        record = bounded_law(seed, additive, tested)
        if additive != 1:
            require(record["period"] > 1, "control cycle was trivial")
            totals, maxima = prefix_data(trajectory(seed, additive, 8)[1])
            for depth in range(1, 9):
                phases = [periodic_phase(w, additive) for w in record_words(depth)]
                direct = {k for k in range(depth + 1)
                          if any((seed * p.denominator - p.numerator) % (2**(totals[k] + 1)) == 0
                                 for p in phases)}
                formula = {k for k in range(depth + 1)
                           if ceiling_allows(depth, k, 0, totals, maxima)}
                require(direct == formula, "finite control mismatch")
        record["first_test_depth"], record["last_test_depth"] = min(tested), max(tested)
        checked_controls.append(record)
    return {"positive_native_matching": finite, "bounded_law_checks": checked_controls,
            "ternary_minimax": minimax_audit(10)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--check", action="store_true", help="replay and compare receipt (default)")
    group.add_argument("--write", action="store_true", help="regenerate the receipt")
    args = parser.parse_args()
    path = Path(__file__).resolve().with_suffix(".json")
    expected = json.dumps(build_receipt(), indent=2) + "\n"
    if args.write:
        path.write_text(expected)
    else:
        require(path.read_text() == expected, "committed receipt differs")


if __name__ == "__main__":
    main()
