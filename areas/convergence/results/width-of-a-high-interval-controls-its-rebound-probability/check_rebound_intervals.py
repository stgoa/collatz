"""Finite first-passage identities for the multiplier walk and two native clock replays."""

import json
from collections import defaultdict
from fractions import Fraction
from itertools import product
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def first_crossing(word, level, strict):
    """First prefix above (or at least) level, including the empty prefix."""
    numerator = denominator = 1
    for t in range(len(word) + 1):
        difference = numerator * level.denominator - denominator * level.numerator
        if difference > 0 or (not strict and difference == 0):
            return word[:t]
        if t < len(word):
            numerator *= 3 if word[t] else 1
            denominator *= 2
    return None


def passage_case(level, horizon, strict):
    # Aggregate complete words under the two product laws before inspecting prefixes.
    groups = defaultdict(lambda: [0, 0])
    for word in product((0, 1), repeat=horizon):
        counts = groups[first_crossing(word, level, strict)]
        counts[0] += 1
        counts[1] += 3**sum(word)
    require(sum(v[0] for v in groups.values()) == 2**horizon and
            sum(v[1] for v in groups.values()) == 4**horizon, "incomplete path space")

    misses, tilted_misses = groups.pop(None, (0, 0))
    fair_hit = 1 - Fraction(misses, 2**horizon)
    tilted_hit = 1 - Fraction(tilted_misses, 4**horizon)
    recovered = Fraction(0)
    largest = None
    for prefix, (count, weighted) in groups.items():
        t = len(prefix)
        multiplier = Fraction(3**sum(prefix), 2**t)
        fair = Fraction(count, 2**horizon)
        tilted = Fraction(weighted, 4**horizon)
        require(fair == Fraction(1, 2**t) and tilted == fair * multiplier,
                f"wrong stopped-prefix weights at {prefix}")
        ratio = multiplier / level
        if strict:
            require(1 < ratio <= Fraction(3, 2), "strict overshoot outside its range")
        else:
            require(1 <= ratio < Fraction(3, 2), "weak overshoot outside its range")
        recovered += tilted / multiplier
        largest = ratio if largest is None else max(largest, ratio)
    require(recovered == fair_hit, "tilted inversion did not recover the fair hit mass")
    return {"level": str(level), "horizon": horizon, "passage": ">" if strict else ">=",
            "hit_prefixes": len(groups), "fair_hit": str(fair_hit), "tilted_hit": str(tilted_hit),
            "recovered_fair": str(recovered), "max_hit_over_level": str(largest) if largest else None}


def downward_ladders(horizon):
    first_hits = immediate = tilted_immediate = record_count = 0
    for word in product((0, 1), repeat=horizon):
        value = minimum = Fraction(1)
        first = True
        for bit in word:
            value *= Fraction(3 if bit else 1, 2)
            if value >= minimum:
                continue
            ratio = value / minimum
            require(Fraction(1, 2) <= ratio < 1, "strict downward ladder ratio")
            record_count += 1
            if first:
                first_hits += 1
                require((ratio == Fraction(1, 2)) == (word[0] == 0), "wrong lower atom")
                if word[0] == 0:
                    immediate += 1
                    tilted_immediate += 3**sum(word)
                first = False
            minimum = value
    fair_atom = Fraction(immediate, 2**horizon)
    tilted_atom = Fraction(tilted_immediate, 4**horizon)
    require(fair_atom == Fraction(1, 2) and tilted_atom == Fraction(1, 4),
            "incorrect first halving weight")
    return {"horizon": horizon, "strict_records_counted_with_full_word_multiplicity": record_count,
            "fair_first_drop_by_horizon": str(Fraction(first_hits, 2**horizon)),
            "fair_first_drop_at_multiplier_one_half": str(fair_atom),
            "tilted_first_drop_at_multiplier_one_half": str(tilted_atom)}


def native_clocks(start, steps):
    shortcut = [start]
    expanded = [start]
    for _ in range(steps):
        x = shortcut[-1]
        y = (3*x + 1) // 2 if x % 2 else x // 2
        if x % 2:
            expanded.append(2*y)
        expanded.append(y)
        shortcut.append(y)
    raw = [start]
    while len(raw) < len(expanded):
        x = raw[-1]
        raw.append(3*x + 1 if x % 2 else x // 2)
    require(expanded == raw, "ordinary site ordering or multiplicity changed")
    return {"start": start, "shortcut": shortcut, "ordinary_raw": raw}


def strict_hit_bounds(level, horizon):
    """Bound the fair probability that the multiplier ever exceeds an integer level."""
    powers = [3**j for j in range(horizon + 1)]
    survivors = [1]  # indexed by the number of upward steps
    hits = 0
    for t in range(1, horizon + 1):
        threshold = level * 2**t
        following = survivors.copy() + [0]  # every halving child survives
        hits *= 2  # both continuations of an already successful word
        for j, count in enumerate(survivors):
            if powers[j + 1] > threshold:
                hits += count
            else:
                following[j + 1] += count
        if following[-1] == 0:
            following.pop()
        survivors = following
        require(hits + sum(survivors) == 2**t, "DP lost a prefix")
    lower = Fraction(hits, 2**horizon)
    # On each survivor the nonnegative martingale maximal inequality prices
    # the remaining success probability at most (3^j/2^horizon)/level.
    tail = Fraction(sum(n * powers[j] for j, n in enumerate(survivors)),
                    level * 4**horizon)
    return lower, lower + tail


def lambda_bounds(terms):
    """atanh(1/7): the omitted positive terms have successive ratio below 1/49."""
    partial = sum(Fraction(1, (2*i + 1) * 7**(2*i + 1)) for i in range(terms))
    next_term = Fraction(1, (2*terms + 1) * 7**(2*terms + 1))
    return partial, partial + next_term * Fraction(49, 48)


def decimal_interval(lower, upper, digits):
    require(0 <= lower <= upper, "invalid rational bounds")
    scale = 10**digits
    lo = (lower.numerator * scale) // lower.denominator
    hi = -((-upper.numerator * scale) // upper.denominator)
    return [f"{n // scale}.{n % scale:0{digits}d}" for n in (lo, hi)]


def endpoint_constants():
    horizon, terms, digits = 768, 14, 12
    lam_lo, lam_hi = lambda_bounds(terms)
    rows = {}
    for level in (1, 2):
        short = passage_case(Fraction(level), 8, True)
        require(strict_hit_bounds(level, 8)[0] == Fraction(short["fair_hit"]),
                "DP disagrees with direct enumeration")
        lo, hi = strict_hit_bounds(level, horizon)
        if level == 1:
            # An up step wins immediately; after a halving the target is 2.
            require(lo == (1 + strict_hit_bounds(2, horizon - 1)[0]) / 2,
                    "strict first-step recursion")
        # At z=1 the inserted-site term is 1/2 because level/3 < 1
        # and the time-zero multiplier is 1.
        g_lo = (lo + Fraction(1, 2)) / lam_hi
        g_hi = (hi + Fraction(1, 2)) / lam_lo
        require(g_hi - g_lo < Fraction(1, 10**digits), "constant enclosure too wide")
        rows[str(level)] = {"strict_fair_hit_probability": decimal_interval(lo, hi, digits),
                            "unresolved_tail_upper": decimal_interval(0, hi - lo, 18)[1],
                            "g_F_at_1": decimal_interval(g_lo, g_hi, digits)}
    return {"prefix_horizon": horizon, "atanh_terms": terms, "decimal_places": digits,
            "lambda": decimal_interval(lam_lo, lam_hi, digits), "by_F": rows}


def main():
    cases = [(Fraction(1), 0), (Fraction(1), 8), (Fraction(9, 8), 7),
             (Fraction(3, 2), 6), (Fraction(7, 3), 10), (Fraction(27, 8), 11),
             (Fraction(7), 3)]
    passage = [passage_case(level, horizon, strict) for level, horizon in cases
               for strict in (False, True)]
    require(any(row["max_hit_over_level"] == "3/2" for row in passage), "missing endpoint")
    ordinary = [native_clocks(27, 1), native_clocks(5, 8)]
    require(ordinary[0]["ordinary_raw"] == [27, 82, 41], "missing inserted high")
    require(ordinary[1]["ordinary_raw"] == [5, 16, 8, 4, 2, 1, 4, 2, 1, 4, 2, 1],
            "wrong raw repetition at 1")
    result = {"scope": "Multiplier-word identities and rigorous bounds on two walk constants. "
                       "The independent native clock "
                       "replays continue through 1 to check ordering and repeated sites.",
              "upward_passage": passage, "strict_downward_ladders": downward_ladders(10),
              "ordinary_vs_shortcut": ordinary, "endpoint_constants": endpoint_constants()}
    Path(__file__).with_suffix(".json").write_text(json.dumps(result, indent=2) + "\n",
                                                   encoding="utf-8")


if __name__ == "__main__":
    main()
