"""Exact finite residue sums and positive odd paths. No stationary law is sampled."""
from collections import Counter
from fractions import Fraction
from itertools import product
import json
from pathlib import Path


def check(condition, message):
    if not condition:
        raise ValueError(message)


def odd_step(x, d):
    value = 3 * x + d
    exponent = (value & -value).bit_length() - 1
    return value >> exponent, exponent


def affine_word(word, d):
    offset = 0
    for index, exponent in enumerate(word):
        offset = (2 ** exponent) * offset + d * 3 ** index
    return 2 ** sum(word), offset, 3 ** len(word)


def inverse(y, word, d):
    for e in word:
        numerator = (2 ** e) * y - d
        if numerator % 3 or numerator <= 0:
            return None
        y = numerator // 3
    return y


def rho(h):
    row = [Fraction(1)]
    for depth in range(1, h + 1):
        modulus = 3 ** depth
        order = 2 * modulus // 3
        previous = row
        row = []
        for y in range(modulus):
            total = Fraction()
            for e in range(1, order + 1):
                v = ((2 ** e) * y - 1) % modulus
                if v % 3 == 0:
                    total += Fraction(3, 2 ** e) * previous[v // 3]
            row.append(total / (1 - Fraction(1, 2 ** order)))
        check(sum(row) == modulus, "ternary density has incorrect total")
    return row


def check_pushforward():
    h, r = 2, 3
    row = rho(h)
    modulus = 3 ** (h + r)
    words = list(product(range(1, 5), repeat=r))
    # An actual odd octave of this length visits every input class once.
    roots = range(2 * modulus + 1, 4 * modulus, 2)
    for w in words:
        power, offset, divisor = affine_word(w, 1)
        endpoints = []
        for y in roots:
            v = inverse(y, w, 1)
            if (power * y - offset) % divisor:
                check(v is None, "residue allowed a spurious physical word")
                continue
            check(v is not None and v * divisor == power * y - offset,
                  "physical endpoint and affine lift differ")
            endpoints.append(v % len(row))
        check(Counter(endpoints) == Counter(range(len(row))), "pushforward multiplicity")
        for p in (1, 2):
            actual = sum((row[z] ** p for z in endpoints), Fraction()) / modulus
            haar = sum((v ** p for v in row), Fraction()) / len(row)
            check(actual == haar / divisor, "word pushforward moment")
            omega = Fraction(divisor, power)
            check(omega ** p * actual == Fraction(divisor ** (p - 1), power ** p) * haar,
                  "weighted word moment")
    # theta(3/2) = sqrt(3)/(2 sqrt(2)-1): two squarings of positive sides.
    check(6 ** 2 > 16 * 2, "strict contraction at exponent three halves")
    return {"input_modulus": modulus, "word_length": r, "words": len(words),
            "terminal_modulus": len(row), "nonunit_classes_per_word": len(row) // 3,
            "terminal_first_moment": str(sum(row) / len(row)),
            "terminal_second_moment": str(sum(x * x for x in row) / len(row))}


def path(n, d, time):
    values, exponents = [n], []
    for _ in range(time):
        y, e = odd_step(values[-1], d)
        values.append(y)
        exponents.append(e)
    return values, exponents


def marked_roots(values, exponents, chosen, r):
    return {values[i] for i in range(r, len(values)) if values[i] in chosen
            and tuple(reversed(exponents[i-r:i])) == chosen[values[i]]}


def check_charges(d, cycle_seed, cycle_period):
    low, high, cutoff, r, time = 16, 32, 63, 3, 72
    histories = [(n, *path(n, d, time)) for n in range(cutoff + 2, 8 * cutoff, 2)]
    counts = {}
    for _, values, exponents in histories:
        for i in range(r, len(values)):
            y = values[i]
            if low < y <= high and y % 3:
                w = tuple(reversed(exponents[i-r:i]))
                counts.setdefault(y, Counter())[w] += 1
    # Choose just one observed word per root. These finite choices make no
    # statement about which word maximizes the stationary probability.
    chosen = {y: min(freq, key=lambda w: (-freq[w], w)) for y, freq in counts.items()}
    charged = nonunits = 0
    for y, w in chosen.items():
        x = inverse(y, w, d)
        values, exponents = path(x, d, r)
        check(values[-1] == y and tuple(reversed(exponents)) == w, "false selected path")
        correction = Fraction(1)
        for v in values[:-1]:
            correction *= Fraction(3 * v + d, 3 * v)
        omega = Fraction(3 ** r, 2 ** sum(w))
        check(Fraction(1, x) == correction * omega / y, "incorrect physical charge")
        if correction <= 2:
            check(Fraction(1, x) <= 4 * omega / high, "octave charge upper bound")
            charged += 1
        nonunits += int(x % 3 == 0)

    distinct_pairs = straddles = remote = 0
    example = None
    labels = set()
    for n, values, exponents in histories:
        marked = marked_roots(values, exponents, chosen, r)
        first = next((i for i, v in enumerate(values) if v <= cutoff), None)
        if first is None:
            check(not marked, "a marked target preceded a failed passage")
            continue
        labels.add(values[first])
        # At a near landing, grant all targets reached in fewer than r steps.
        suffix = values[first:]
        granted = set(suffix[:r]) & chosen.keys()
        counted = marked_roots(suffix, exponents[first:], chosen, r)
        check(marked <= granted | counted, "first landing lost a marked suffix")
        distinct_pairs += len(marked)
        for y in sorted(marked - counted):
            j = next(i for i in range(r, len(values)) if values[i] == y and
                     tuple(reversed(exponents[i-r:i])) == chosen[y])
            check(j-r < first <= j and y in granted, "incorrect cut adjustment")
            straddles += 1
            if values[j-r] > cutoff:
                remote += 1
                if example is None:
                    example = {"source": n, "landing": values[first], "root": y,
                               "word_start": values[j-r], "landing_to_root": j-first}

    cycle, _ = path(cycle_seed, d, 3 * cycle_period)
    check(cycle[cycle_period] == cycle_seed and len(set(cycle[:cycle_period])) == cycle_period,
          "wrong native control cycle")
    check(max(Counter(cycle).values()) == 4, "repeated visits were not recorded")
    return {"additive_parameter": d, "selected_roots": len(chosen), "charged_roots": charged,
            "nonunit_selected_endpoints": nonunits, "distinct_first_landing_labels": len(labels),
            "matched_source_root_pairs": distinct_pairs, "cut_crossings": straddles,
            "remote_cut_crossings": remote, "example": example, "control_period": cycle_period}


def main():
    controls = [(1, 1, 1), (5, 19, 3), (7, 5, 2), (13, 211, 5), (61, 235, 41)]
    rows = [check_charges(*control) for control in controls]
    check(rows[0]["remote_cut_crossings"] > 0 and rows[0]["charged_roots"] > 0,
          "native fixtures failed to exercise the charge and the crossing")
    check(rows[0]["distinct_first_landing_labels"] >= 2 and
          any(row["nonunit_selected_endpoints"] for row in rows),
          "missing distinct labels or a nonunit endpoint")
    receipt = {"residue_pushforward": check_pushforward(), "physical_paths": rows,
               "physical_octave": [16, 32], "first_landing_cutoff": 63,
               "physical_odd_clock": 72, "physical_word_length": 3}
    Path(__file__).with_suffix(".json").write_text(
        json.dumps(receipt, indent=2, sort_keys=True) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
