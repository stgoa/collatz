"""Exact finite comparisons for profinite Syracuse branches and invariant fates."""

import json
from collections import Counter
from fractions import Fraction
from itertools import product
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def odd_step(x, d=1):
    z = 3 * x + d
    twos = z & -z
    return twos.bit_length() - 1, z // twos


def branch_counts():
    moduli = [6, 30, 72, 210]
    cases = 0
    for modulus in moduli:
        for e in range(1, 8):
            period = modulus * 2**e
            images = Counter()
            for x in range(1, period, 2):
                actual, y = odd_step(x)
                if actual == e:
                    images[y % modulus] += 1
            for residue in range(modulus):
                legal = residue % 2 == 1 and (2**e * residue) % 3 == 1
                # Relative to odd Haar on the target, the branch Jacobian is 3/2^e.
                require(images[residue] == 3 * int(legal), "branch multiplicity")
                cases += 1
            require(sum(images.values()) == modulus // 2, "source branch mass")
    return {"moduli": moduli, "valuation_range": [1, 7], "cells_checked": cases}


def order_of_two(modulus):
    order, power = 1, 2 % modulus
    while power != 1:
        power = (2 * power) % modulus
        order += 1
    return order


def offset_law(depth, initial):
    modulus = 3**depth
    period = order_of_two(modulus)
    # Summing all e, e+period,... with probabilities 2^-e gives these integer
    # weights, divided by 2^period-1. No geometric tail is truncated.
    letters = [(pow(2, -e, modulus), 2**(period-e)) for e in range(1, period+1)]
    histogram = {initial % modulus: 1}
    for _ in range(depth):
        advanced = Counter()
        for x, count in histogram.items():
            for inv, weight in letters:
                advanced[(3 * x + 1) * inv % modulus] += count * weight
        histogram = advanced
    denominator = (2**period - 1)**depth
    require(sum(histogram.values()) == denominator, "total probability")
    return {r: Fraction(v, denominator) for r, v in histogram.items()}


def ternary_projections():
    laws = []
    for depth in range(1, 6):
        law = offset_law(depth, 0)
        require(law == offset_law(depth, 7), "initial ternary residue survived")
        for coarse, previous in enumerate(laws, 1):
            projection = Counter()
            for residue, mass in law.items():
                projection[residue % 3**coarse] += mass
            require(projection == previous, "inconsistent coarse projection")
        require(len(law) == 2 * 3**(depth-1), "missing or extra support")
        laws.append(law)
    return {"depths": [1, 2, 3, 4, 5], "coarse_projections_checked": 10,
            "depth_2_positive_masses": {r: str(v) for r, v in sorted(laws[1].items())}}


def coprime_chains():
    moduli = [5, 7, 11, 25, 35, 55, 77]
    for modulus in moduli:
        transitions = []
        for e in range(1, order_of_two(modulus) + 1):
            inv = pow(2, -e, modulus)
            row = [((3 * x + 1) * inv) % modulus for x in range(modulus)]
            require(len(set(row)) == modulus, "nonpermutation letter")
            transitions.append(row)
        for start in range(modulus):
            seen, pending = {start}, [start]
            while pending:
                x = pending.pop()
                for row in transitions:
                    y = row[x]
                    if y not in seen:
                        seen.add(y)
                        pending.append(y)
            require(len(seen) == modulus, "reducible coprime chain")
        require(transitions[0][-1] == modulus - 1, "missing aperiodicity witness")
    return {"irreducible_aperiodic_moduli": moduli}


def unused_suffix():
    words = roots = 0
    modulus = 35
    for length in range(1, 4):
        for word in product(range(1, 4), repeat=length):
            stride = 2**(1 + sum(word))
            residue = 1
            for e in reversed(word):
                residue = ((2**e * residue - 1) * pow(3, -1, stride)) % stride
            pairs, ternary = Counter(), set()
            for j in range(8 * modulus):
                x = residue + j * stride
                for e in word:
                    actual, x = odd_step(x)
                    require(e == actual, "wrong physical valuation word")
                pairs[x % 16, x % modulus] += 1
                ternary.add(x % 3**length)
            require(len(pairs) == 8 * modulus and max(pairs.values()) == 1,
                    "binary suffix and coprime coordinate are not jointly uniform")
            require(len(ternary) == 1, "ternary offset depends on initial point")
            words += 1
            roots += sum(pairs.values())
    return {"words": words, "integer_roots_replayed": roots, "binary_modulus": 16,
            "coprime_modulus": modulus}


def actual_control():
    hits = [0] * 5
    for start in range(1, 250, 2):
        seen, x = set(), start
        while x != 5 and x not in seen:
            require(len(seen) < 1000, "uncertified +5 orbit")
            seen.add(x)
            _, y = odd_step(x, 5)
            require((x % 5 == 0) == (y % 5 == 0), "inert divisibility failed")
            x = y
        hits[start % 5] += int(x == 5)
    require(hits == [25, 0, 0, 0, 0], "unexpected finite target frequencies")
    return {"offset": 5, "odd_source_range": [1, 249], "starts_per_residue_mod_5": 25,
            "target": 5, "hits_by_source_residue_mod_5": hits}



def first_landing_below_cap(start, cutoff, cap, offset):
    site = start
    seen = set()
    while cutoff < site <= cap and site not in seen:
        seen.add(site)
        site = (3 * site + offset) // 2 if site % 2 else site // 2
    return site if site <= cutoff else None


def safe_continuations():
    rows = []
    for offset in (1, 5, 7, 13, 61):
        for cutoff in (32, 128):
            safe = {site for site in range(1, cutoff + 1)
                    if first_landing_below_cap(site, 1, 2 * cutoff, offset) == 1}
            certified = passing = 0
            for start in range(cutoff, 8 * cutoff + 1):
                cap = 2 * start
                landing = first_landing_below_cap(start, cutoff, cap, offset)
                actual = first_landing_below_cap(start, 1, cap, offset) == 1
                continuation = (landing is not None and
                                first_landing_below_cap(landing, 1, cap, offset) == 1)
                require(actual == continuation, "splitting at first landing changed success")
                require(landing not in safe or actual, "incorrect safe continuation")
                certified += landing in safe
                passing += actual
            rows.append({"offset": offset, "low_cutoff": cutoff,
                         "inclusive_source_interval": [cutoff, 8 * cutoff],
                         "safe_low_sites": len(safe), "certified_by_low_set": certified,
                         "actual_passing_starts": passing})
    return rows


def main():
    receipt = {"branch_jacobian": branch_counts(), "ternary_offsets": ternary_projections(),
               "coprime_chains": coprime_chains(), "unused_binary_suffix": unused_suffix(),
               "actual_control": actual_control(), "safe_continuations": safe_continuations()}
    path = Path(__file__).with_suffix(".json")
    path.write_text(json.dumps(receipt, indent=2, sort_keys=True) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
