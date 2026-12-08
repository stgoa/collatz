"""Exact finite ternary laws and reflected inverse trees at signed rational cycles."""

import json
from fractions import Fraction
from math import comb, gcd
from pathlib import Path


def require(test, message):
    if not test:
        raise ValueError(message)


def forward_exponent(value, denominator):
    numerator = 3 * value - denominator
    require(numerator > 0, "nonpositive reflected numerator")
    exponent = (numerator & -numerator).bit_length() - 1
    return exponent, numerator >> exponent


def close_word(prefix):
    word = list(prefix)
    while 3 ** len(word) <= 2 ** sum(word):
        word.append(1)
    intercept = 0
    for index, exponent in enumerate(word):
        intercept = 2 ** exponent * intercept + 3 ** index
    anchor = Fraction(-intercept, 3 ** len(word) - 2 ** sum(word))
    value = anchor
    phases = []
    for exponent in word:
        phases.append(value)
        parent = (2 ** exponent * value - 1) / 3
        require(parent < 0 and parent.denominator == anchor.denominator, "cycle denominator")
        require(gcd(parent.numerator, 6) == gcd(parent.denominator, 6) == 1, "nonunit phase")
        require(forward_exponent(-parent.numerator, parent.denominator)
                == (exponent, -value.numerator), "incorrect physical valuation")
        value = parent
    require(value == anchor, "cycle did not close")
    return word, phases


def ternary_laws(max_depth):
    # Push each input residue forward, summing the full infinite geometric
    # exponent law over residue classes of the order of two. Keep one integer
    # denominator per layer. At depth zero the density is identically one.
    layers = [([1], 1)]
    for depth in range(1, max_depth + 1):
        old, old_denominator = layers[-1]
        modulus = 3 ** depth
        period = 2 * modulus // 3
        denominator = old_denominator * (2 ** period - 1)
        weights = [0] * modulus
        inverse_two = pow(2, -1, modulus)
        for seed, old_weight in enumerate(old):
            if old_weight == 0:
                continue
            output = 3 * seed + 1
            for exponent in range(1, period + 1):
                output = output * inverse_two % modulus
                weights[output] += 3 * old_weight * 2 ** (period - exponent)
        require(sum(weights) == modulus * denominator, "total probability")
        # Independent reverse-branch recurrence for every residue, including nonunits.
        for residue, weight in enumerate(weights):
            difference = 2 * weight - weights[2 * residue % modulus]
            incoming = 0
            if residue % 3 == 2:
                incoming = 3 * old[((2 * residue - 1) // 3) % len(old)]
            require(difference * old_denominator == incoming * denominator,
                    "reverse doubling identity")
        layers.append((weights, denominator))
    return layers


def density(layers, depth, anchor):
    weights, denominator = layers[depth]
    modulus = 3 ** depth
    residue = anchor.numerator * pow(anchor.denominator, -1, modulus) % modulus
    return Fraction(weights[residue], denominator)


def transient_tree(phases, steps=4, budget=18):
    denominator = phases[0].denominator
    root = -phases[0].numerator
    cycle = {-phase.numerator for phase in phases}
    front = [(root, (), ())]
    for step in range(steps):
        new_front = []
        for value, word, sites in front:
            for exponent in range(1, budget - sum(word) + 1):
                numerator = 2 ** exponent * value + denominator
                if numerator % 3:
                    continue
                parent = numerator // 3
                if step == 0 and parent in cycle:
                    continue
                require(parent not in cycle and parent not in sites, "noncycle path repeated")
                require(forward_exponent(parent, denominator) == (exponent, value),
                        "incorrect reflected edge")
                new_front.append((parent, word + (exponent,), sites + (parent,)))
        front = new_front
    endpoints = set()
    total = Fraction()
    for source, word, sites in front:
        require(source not in endpoints, "two words have the same source")
        endpoints.add(source)
        correction = Fraction(1)
        for value in sites:
            correction *= Fraction(3 * value, 3 * value - denominator)
        weight = Fraction(3 ** steps, 2 ** sum(word))
        require(weight == Fraction(root, source) * correction, "path norm")
        require(correction <= comb(steps + denominator, steps), "distinct denominator bound")
        require(source <= (root + steps * denominator) * 2 ** sum(word),
                "endpoint bound")
        total += weight
    require(front, "no transient test paths")
    return {"depth": steps, "division_budget": budget, "distinct_endpoints": len(endpoints),
            "maximum_endpoint": max(endpoints), "total_weight": str(total)}


def example(prefix, layers):
    word, phases = close_word(prefix)
    root = phases[0]
    length = len(word)
    lap = Fraction(3 ** length, 2 ** sum(word))
    rows = []
    for depth in range(length, len(layers)):
        mass = density(layers, depth, root)
        intact = lap * density(layers, depth - length, root)
        # Partition by the first different exponent, at its actual cycle phase.
        remainder = Fraction()
        prefix_weight = Fraction(1)
        for i, exponent in enumerate(word):
            current = density(layers, depth - i, phases[i])
            local = Fraction(3, 2 ** exponent)
            child = density(layers, depth - i - 1, phases[(i + 1) % length])
            require(current >= local * child, "negative off-cycle contribution")
            remainder += prefix_weight * (current - local * child)
            prefix_weight *= local
        require(mass == intact + remainder and remainder > 0, "full-lap partition")
        rows.append({"depth": depth, "density": str(mass),
                     "one_lap_weight": str(intact), "conditional_one_lap": str(intact / mass)})
    return {"prescribed": list(prefix), "completed": word, "signed_cycle": list(map(str, phases)),
            "lap_multiplier": str(lap), "exact_ternary_laws": rows,
            "first_exit": transient_tree(phases)}


def positive_cycle(addend, start, period):
    value = start
    seen = set()
    total = 0
    for _ in range(period):
        require(value not in seen, "early control return")
        seen.add(value)
        numerator = 3 * value + addend
        exponent = (numerator & -numerator).bit_length() - 1
        total += exponent
        value = numerator >> exponent
    lap = Fraction(3 ** period, 2 ** total)
    require(value == start and lap < 1, "positive control cycle")
    return {"addend": addend, "start": start, "odd_steps": period,
            "division_total": total, "lap_multiplier": str(lap)}


def main():
    layers = ternary_laws(5)
    rows = [example(prefix, layers) for prefix in ((1,), (2,), (2, 1, 1), (3,), (8, 2, 1))]
    controls = [(1, 1, 1), (5, 19, 3), (7, 5, 2), (13, 211, 5), (61, 235, 41)]
    receipt = {"ternary_depth": 5, "checked_residues": sum(len(w) for w, _ in layers[1:]),
               "examples": rows, "positive_cycle_controls": [positive_cycle(*row) for row in controls]}
    path = Path(__file__).resolve().with_suffix(".json")
    path.write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
    print(f"Verified {len(rows)} signed cycles and {receipt['checked_residues']} finite residues.")


if __name__ == "__main__":
    main()
