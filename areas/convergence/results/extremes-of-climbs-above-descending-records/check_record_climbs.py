"""Finite identities for ordinary drawups, strict descending records and excursion peaks."""

import json
from fractions import Fraction
from itertools import product
from pathlib import Path


def require(condition, detail):
    if not condition:
        raise ValueError(detail)


def ordinary(x):
    return 3*x + 1 if x % 2 else x // 2


def paths(start, word, model):
    """Compare sites at matching physical clocks, including the inserted spike."""
    raw, shortcut, clocks = [start], [start], [0]
    for bit in word:
        x = raw[-1]
        if not model:
            require(x % 2 == bit, "native seed has the wrong parity word")
        if bit:
            x = 3*x if model else ordinary(x)
            raw.append(x)
        x = x/2 if model else ordinary(x)
        raw.append(x)
        shortcut.append(x)
        clocks.append(len(raw)-1)
    return raw, shortcut, clocks


def strict_records(values):
    records = [0]
    for j in range(1, len(values)):
        if values[j] < values[records[-1]]:
            records.append(j)
    return records


def direct_drawup(values):
    return max(Fraction(x, min(values[:j+1])) for j, x in enumerate(values))


def decompose(raw, shortcut, clocks, word):
    records = strict_records(shortcut)
    raw_records = [clocks[j] for j in records]
    require(raw_records == strict_records(raw), "inserted site changed the strict records")
    require(clocks == [j + sum(word[:j]) for j in range(len(word)+1)],
            "incorrect ordinary clock")
    right_ends = raw_records[1:]
    if raw_records[-1] < len(raw)-1:
        right_ends = right_ends + [len(raw)-1]  # Include a last unfinished excursion.
    peak_times, ratios = [], []
    for a, b in zip(raw_records, right_ends):
        peak = max(range(a, b+1), key=raw.__getitem__)
        peak_times.append(peak)
        ratios.append(Fraction(raw[peak], raw[a]))
    raw_drawup = direct_drawup(raw)
    require(raw_drawup == max(ratios, default=Fraction(1)), "excursion maximum failed")
    shortcut_drawup = direct_drawup(shortcut)
    require(raw_drawup == (2*shortcut_drawup if any(word) else 1),
            "wrong factor for the largest ordinary drawup")
    return raw_records, peak_times, raw_drawup


def parity_residue(word):
    """Lift one input bit at a time, keeping the current shortcut endpoint."""
    seed = value = ones = 0
    for j, bit in enumerate(word):
        if value % 2 != bit:
            seed += 2**j
            value += 3**ones
        value = (3*value+1)//2 if bit else value//2
        ones += bit
    return seed


def all_words(length):
    records_total = comparisons = 0
    residues = set()
    for word in product((0, 1), repeat=length):
        residue = parity_residue(word)
        residues.add(residue)
        seed = 2**(3*length+4) + residue
        raw, shortcut, clocks = paths(seed, word, False)
        model, mcut, mclocks = paths(Fraction(1), word, True)
        rec, peaks, drawup = decompose(raw, shortcut, clocks, word)
        mrec, mpeaks, mdrawup = decompose(model, mcut, mclocks, word)
        require(rec == mrec and peaks == mpeaks, "record or within-excursion peak clock changed")
        for i, x in enumerate(raw):
            for j in range(i+1, len(raw)):
                require(model[i] != model[j] and raw[j] != x and
                        (model[i] < model[j]) == (x < raw[j]), "strict order changed")
                comparisons += 1
        # Each native odd departure multiplies the model ratio by 1 + 1/(3*x).
        least = min(raw)
        correction = Fraction(3*least+1, 3*least)**sum(word)
        require(mdrawup <= drawup <= mdrawup*correction, "drawup outside correction bound")
        records_total += len(rec)-1
    require(len(residues) == 2**length, "incomplete parity residue test")
    return {"shortcut_steps": length, "words": len(residues),
            "strict_ordinary_site_pairs_compared": comparisons,
            "completed_excursions_across_words": records_total}


def gate_fixture(start, upper, lower):
    """Read both first passages on the ordinary trajectory with its original history."""
    history = []
    seen = set()
    x = start
    while True:
        require(x not in seen and x != 1, "source stopped before the lower gate")
        history.append(x)
        seen.add(x)
        if x <= lower:
            break
        x = ordinary(x)
    entry = next(j for j, x in enumerate(history) if x <= upper)
    segment = history[entry:]
    word = []
    j = 0
    while j < len(segment)-1:
        bit = segment[j] % 2
        word.append(bit)
        j += 1 + bit
    require(j == len(segment)-1, "lower gate fell inside an odd departure")
    raw, shortcut, clocks = paths(segment[0], word, False)
    require(raw == segment, "shortcut replay missed a raw site")
    records, peaks, score = decompose(raw, shortcut, clocks, word)
    return {"start": start, "upper": upper, "lower": lower, "entry_clock": entry,
            "exit_clock": len(history)-1, "entry_site": segment[0], "exit_site": segment[-1],
            "record_clocks_from_entry": records, "peak_clocks_from_entry": peaks,
            "maximum_ordinary_drawup": str(score)}


def main():
    native, cut, clocks = paths(1, (1, 0), False)
    model, _, _ = paths(Fraction(1), (1, 0), True)
    require(native == [1, 4, 2, 1] and strict_records(native) == [0] and
            strict_records(model) == [0, 3], "missing small-height ordering control")
    require(decompose(native, cut, clocks, (1, 0))[2] == 4, "wrong cycle drawup")
    result = {
        "scope": "Exact finite trajectory and model identities. These cases do not estimate a limit law.",
        "high_native_representative_per_parity_word": all_words(8),
        "ordinary_first_passages": [gate_fixture(*row) for row in
                                    [(257, 128, 32), (123, 60, 18), (203, 100, 30),
                                     (90, 45, 12), (256, 128, 16)]],
        "small_height_control": {"raw_unstopped_cycle": native, "model": [str(y) for y in model],
                                 "native_record_clocks": strict_records(native),
                                 "model_record_clocks": strict_records(model)},
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(result, indent=2)+"\n",
                                                 encoding="utf-8")


if __name__ == "__main__":
    main()
