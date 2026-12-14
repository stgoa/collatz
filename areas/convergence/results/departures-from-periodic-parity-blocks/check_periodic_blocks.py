"""Finite exact checks for aligned periodic blocks in the shortcut 3x+b map."""

import argparse
from collections import Counter
from itertools import product
import json
from math import gcd
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def affine(word, b):
    """Coefficients A, C, B of the formal map (Ax+C)/B."""
    a, c, denominator = 1, 0, 1
    for bit in word:
        if bit:
            a, c = 3 * a, 3 * c + b * denominator
        denominator *= 2
    return a, c, denominator


def trace(x, b, width):
    word = []
    for _ in range(width):
        bit = x % 2
        word.append(bit)
        x = (3 * x + b) // 2 if bit else x // 2
    return tuple(word), x


def smallest_seed(word, b):
    a, c, denominator = affine(word, b)
    residue = (-c * pow(a, -1, denominator)) % denominator
    return residue or denominator


def check_trace(seed, b, references, blocks, counts):
    """Compare direct raw steps to the centered, scaled integer recurrence."""
    width = len(references[0])
    a, c, denominator = affine(references[0], b)
    slope_difference = a - denominator
    population = sum(references[0])
    require(all(len(ref) == width and sum(ref) == population for ref in references),
            "references must have the same length and population")
    following = references[1:] + references[-1:]
    defects = sum(word != ref or ref != after
                  for word, ref, after in zip(blocks, references, following))
    exponent = width * defects
    x = seed
    z = 3**exponent * (slope_difference * x + c)
    first_z = z
    clean_start = x
    clean_length = 0
    suffix_length = 0
    for i, (word, ref, after) in enumerate(zip(blocks, references, following), start=1):
        observed, y = trace(x, b, width)
        require(observed == word, "direct trace differs from prescribed word")
        actual_a, actual_c, _ = affine(observed, b)
        exponent += population - sum(observed)
        require(exponent >= 0, "normalization is not integral")
        _, current_c, _ = affine(ref, b)
        _, next_c, _ = affine(after, b)
        next_z = 3**exponent * (slope_difference * y + next_c)
        signed_error = slope_difference * actual_c + denominator * next_c - actual_a * current_c
        require(denominator * next_z - a * z == 3**exponent * signed_error,
                "signed recurrence failed")
        if a > denominator:
            require(z > 0 and next_z > 0, "expanding center lost positivity")
            require(denominator**i * next_z >= 3**(width * defects) * slope_difference * seed * a**i,
                    "lower bound for the growing rescaled states failed")
        if word == ref and ref == after:
            clean_length += 1
            suffix_length += 1
            centered = slope_difference * clean_start + current_c
            require(denominator**clean_length * (slope_difference * y + next_c)
                    == a**clean_length * centered, "clean power identity failed")
            require(centered % denominator**clean_length == 0,
                    "clean power divisibility failed")
            require(centered != 0 or (a < denominator and y == clean_start),
                    "zero center without a fixed cycle")
            counts["clean_block_endpoints"] += 1
        else:
            if ref != after:
                require(current_c != next_c, "distinct equal-count words have equal intercept")
                counts["reference_switches"] += 1
                if word == ref:
                    require(signed_error == denominator * (next_c - current_c),
                            "error at a pure reference switch differs")
                    counts["switches_on_matching_blocks"] += 1
                else:
                    counts["switches_on_mismatched_blocks"] += 1
            if ref == after and sum(observed) == population:
                require(signed_error != 0, "changed equal-population word had zero error")
                counts["equal_population_substitutions"] += 1
            key = "negative_errors" if signed_error < 0 else "positive_errors"
            if signed_error != 0:
                counts[key] += 1
            clean_start, clean_length, suffix_length = y, 0, 0
        x, z = y, next_z
        counts["centered_recurrences"] += 1
    full_error = denominator**len(blocks) * z - a**len(blocks) * first_z
    require(full_error % a**suffix_length == 0, "clean suffix factor missing")
    counts["trace_checks"] += 1


def arithmetic_checks():
    counts = Counter()
    for b in (1, 5, 7, 13, 61):
        for width in range(1, 7):
            words = tuple(product((0, 1), repeat=width))
            for template in words:
                # Invert an itinerary to realize the precise defects as positive integer steps.
                flipped = (1 - template[0],) + template[1:]
                rotated = template[1:] + template[:1]
                blocks = (template, template, flipped, rotated, template, template)
                seed = smallest_seed(sum(blocks, ()), b)
                check_trace(seed, b, (template,) * len(blocks), blocks, counts)
                references = (template, rotated, template, rotated, template, template)
                check_trace(seed, b, references, blocks, counts)
                # Independently test actual finite orbits without using cylinder inversion.
                for seed in (1, 19, 27, 95):
                    raw, _ = trace(seed, b, 7 * width)
                    blocks = tuple(raw[i:i + width] for i in range(0, len(raw), width))
                    check_trace(seed, b, (template,) * len(blocks), blocks, counts)
    for key in ("clean_block_endpoints", "equal_population_substitutions",
                "negative_errors", "positive_errors", "reference_switches",
                "switches_on_matching_blocks", "switches_on_mismatched_blocks"):
        require(counts[key] > 0, f"unused test case: {key}")
    return dict(counts)


def cycle_controls():
    # Seeds from the notebook's 3x+b cycle fixtures, plus the native 1--2 cycle.
    controls = {1: (1,), 5: (1, 19, 23, 187, 347), 7: (5,),
                13: (1, 131, 211), 61: (1, 235)}
    rows = []
    for b, seeds in controls.items():
        for seed in seeds:
            x = seed
            seen = set()
            word = []
            while x not in seen:
                require(len(seen) < 512, "cycle control exceeded its replay cap")
                seen.add(x)
                bit, x = trace(x, b, 1)
                word.extend(bit)
            require(x == seed, "control started in a tail")
            a, c, denominator = affine(word, b)
            require(a < denominator and (denominator - a) * seed == c,
                    "cycle is not a fixed point of its contracting template")
            for i in range(len(word)):
                phase = tuple(word[i:] + word[:i])
                _, phase_c, _ = affine(phase, b)
                require((denominator - a) * x == phase_c, "rotated cycle center differs")
                require(trace(x, b, len(word)) == (phase, x), "rotated control failed")
                _, x = trace(x, b, 1)
            rows.append({"additive": b, "seed": seed, "shortcut_period": len(word)})
    return rows


def symbolic_stress():
    size = 2048
    markers = bytes(bin(i).count("1") % 2 for i in range(size // 4))
    word = b"".join(bytes((1, 1, 1, bit)) for bit in markers)
    require(sum(word) * 8 == size * 7, "symbolic density differs")
    require(3**sum(word) > 2**size, "symbolic multiplicative drift is not positive")
    require(b"\x01\x01\x01" in word, "the interleaved word should have short cubes")
    marker_checks = 0
    for period in range(1, len(markers) // 3 + 1):
        for start in range(len(markers) - 3 * period + 1):
            block = markers[start:start + period]
            require(markers[start:start + 3 * period] != block * 3, "cube in marker word")
            marker_checks += 1
    power_checks = 0
    for period in range(1, size // 3 + 1):
        # Sampling every fourth bit gives Thue--Morse period period/gcd(4,period).
        copies = 12 // gcd(4, period)
        for start in range(size - copies * period + 1):
            block = word[start:start + period]
            require(word[start:start + copies * period] != block * copies,
                    "projected cube in the symbolic stress word")
            power_checks += 1
    aligned_counts = []
    adaptive_counts = []
    for width in range(1, 65):
        blocks = [word[i:i + width] for i in range(0, size - width + 1, width)]
        mismatch = len(blocks) - max(Counter(blocks).values())
        required_copies = 12 // gcd(4, width)
        require(mismatch >= len(blocks) // required_copies, "aligned defect bound failed")
        aligned_counts.append(mismatch)
        best_across_populations = len(blocks)
        for population in {sum(block) for block in blocks}:
            # An unobserved reference can be replaced by any observed one of its population.
            costs = {ref: 0 for ref in set(blocks) if sum(ref) == population}
            for block in blocks:
                switch_cost = min(costs.values()) + 1
                costs = {ref: min(cost + (block != ref), switch_cost)
                         for ref, cost in costs.items()}
            best_across_populations = min(best_across_populations, min(costs.values()))
        require(best_across_populations >= len(blocks) // required_copies,
                "adaptive equal-population references avoided the symbolic bound")
        adaptive_counts.append(best_across_populations)
    return {"length": size, "ones": sum(word), "marker_cube_tests": marker_checks,
            "projected_power_tests": power_checks, "aligned_widths": len(aligned_counts),
            "minimum_aligned_defect_count": min(aligned_counts),
            "minimum_adaptive_defect_count": min(adaptive_counts)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="compare the installed receipt")
    args = parser.parse_args()
    data = {"arithmetic": arithmetic_checks(), "cycle_controls": cycle_controls(),
            "symbolic": symbolic_stress()}
    output = json.dumps(data, indent=2, sort_keys=True) + "\n"
    source = Path(__file__).resolve()
    if source.name == "check_periodic_blocks.py":
        receipt = source.with_suffix(".json")
        if args.check:
            require(receipt.read_text(encoding="utf-8") == output, "receipt differs")
        else:
            receipt.write_text(output, encoding="utf-8")
    print(output, end="")


if __name__ == "__main__":
    main()
