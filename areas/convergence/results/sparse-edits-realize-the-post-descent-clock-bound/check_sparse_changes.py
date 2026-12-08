"""Finite positive-path checks for the sparse changes to the ordinary map."""

import json
from bisect import bisect_left
from fractions import Fraction
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def ordinary(n):
    return 3 * n + 1 if n % 2 else n // 2


def next_plant(z):
    top = (3 * z + 1) // 2
    result = top - (top - 3) % 6
    require(result % 6 == 3 and result <= top < result + 6, "plant rounding")
    require(z < result and 0 <= 3 * z + 1 - 2 * result <= 10, "edit bound")
    return result


class SparseMap:
    def __init__(self):
        self.last = 123
        self.following = {}

    def __call__(self, n):
        if n == 85:
            return 246
        if n % 6 != 3:
            return ordinary(n)
        while self.last <= n:
            successor = next_plant(self.last)
            self.following[self.last] = successor
            self.last = successor
        if n in self.following:
            return 2 * self.following[n]
        return ordinary(n)


def shell_checks(edited):
    limit = 2**17
    changed = {n for n in range(1, limit) if edited(n) != ordinary(n)}
    plant = sorted(z for z in edited.following if z < limit)
    require(changed == {85, *plant}, "changed inputs in finite range")
    require(max(abs(edited(n) - ordinary(n)) for n in changed) == 10,
            "observed largest edit")
    require(all(b > 2 * a for a, b in zip(plant, plant[2:])), "two-step growth")
    lifts = {z for z in plant}
    for z in plant:
        n = 2 * z
        while n < limit:
            lifts.add(n)
            n *= 2
    # Independent scan using the odd part rather than the construction of lifts.
    exceptional_odds = changed - {85}
    observed = {n for n in range(1, limit) if n // (n & -n) in exceptional_odds}
    require(observed == lifts, "dyadic exceptional-source count")
    rows = []
    for k in range(8, 18):
        top = 2**k
        in_octave = sum(top // 2 <= z < top for z in plant)
        in_wide_shell = sum(top // 32 <= z < top for z in plant)
        require(in_octave <= 2 and in_wide_shell <= 10, "plant shell count")
        rows.append([k, in_octave, in_wide_shell])
    largest_wide_shell = 0
    for top in range(1, limit + 1):
        left = (top + 31) // 32
        count = bisect_left(plant, top) - bisect_left(plant, left)
        require(count <= 10, "sliding wide shell bound")
        largest_wide_shell = max(largest_wide_shell, count)
    return {"exclusive_limit": limit, "changed_inputs": len(changed),
            "largest_edit": 10, "exceptional_initial_dyadic_lifts": len(lifts),
            "largest_plant_count_any_wide_shell_through_limit": largest_wide_shell,
            "shell_columns": ["log2_N", "plant_in_[N/2,N)", "plant_in_[N/32,N)"],
            "shells": rows}


def safe_parent(edited):
    start = 5461
    path = [start]
    while path[-1] != 1:
        n = path[-1]
        require(ordinary(n) == edited(n), "safe parent touches an edit")
        require(len(path) <= 15, "safe parent did not reach one on schedule")
        path.append(edited(n))
    require(path == [start] + [2**j for j in range(14, -1, -1)], "safe dyadic route")
    previous = 0
    for e in range(6, 6 * start + 1, 6):
        parent, rem = divmod((start << e) - 1, 3)
        require(rem == 0 and parent % 6 == 5 and parent > previous, "distinct safe mother")
        require(edited(parent) == start << e and parent.bit_length() <= 32780,
                "safe mother departure and size")
        # One odd departure and e forced halvings reach start. The smallest
        # ratio parent/t for t a power of two at most 256 occurs at t=256.
        require(parent > 256 * (5 << e), "safe mother target ratio")
        # log(parent/t) > (e+2) log 2 > 2(e+2)/3.
        require(1046 * 2 * (e+2) > 300 * (e+16), "safe ordinary clock")
        require(34881 * 2 * (e+2) > 30000 * 2, "safe odd clock")
        previous = parent
    return {"start": start, "ordinary_states": path, "ordinary_steps_to_one": 15,
            "odd_steps_to_one": 1, "distinct_safe_mothers": start,
            "tested_exponents": [6, 6 * start, 6],
            "largest_mother_bit_length": previous.bit_length()}


def square_log_budget(log2_gate):
    # log(2) = 2 sum_{i>=0} (1/3)^(2i+1)/(2i+1).
    terms = 12
    lower = sum((Fraction(2, (2*i + 1) * 3**(2*i + 1))
                 for i in range(terms)), Fraction(0))
    first_term = Fraction(2, (2*terms + 1) * 3**(2*terms + 1))
    upper = lower + first_term * Fraction(9, 8)
    low_square = (log2_gate * lower) ** 2
    high_square = (log2_gate * upper) ** 2
    result = -(-low_square.numerator // low_square.denominator)
    require(result - 1 < low_square < high_square < result, "square-log rounding")
    return result


def replay(step, core, gate, cutoff, log2_x, budget):
    padding = log2_x - (core.bit_length() - 1)
    source = core << padding
    require(2**log2_x <= source < 2**(log2_x + 1), "source octave")
    # X is a power of two; this proves 2X <= X^(1001/1000) integrally.
    require(log2_x >= 1000 and log2_x // 2 == gate, "original sampling scale")
    value = source
    for _ in range(padding):
        require(value > cutoff and value % 2 == 0, "premature first entry")
        value = step(value)
    require(value == core and cutoff // 2 < core <= cutoff, "first physical landing")
    deadline = 8 * (source - 1).bit_length()
    require(padding + budget < deadline, "insufficient observed clocks")
    seen = set()
    states = []
    stop = "window"
    for _ in range(budget + 1):
        states.append(value)
        # The strictly decreasing padded prefix consists of 2^r * core, r>0.
        quotient, remainder = divmod(value, core)
        prefix_repeat = (value > core and value <= source and remainder == 0
                         and (quotient & (quotient - 1)) == 0)
        if value == 1 or value in seen or prefix_repeat:
            stop = "one" if value == 1 else "repeat"
            break
        seen.add(value)
        value = step(value)
    high = {n for n in states if n >= gate}
    hit = next(([j, n] for j, n in enumerate(states) if n >= gate), None)
    row = {"odd_core": core, "dyadic_padding": padding, "first_entry_clock": padding,
           "deadline": deadline, "post_entry_stop": stop, "last_clock_after_entry": len(states)-1,
           "first_high_after_entry": hit, "distinct_high_sites": len(high)}
    return row, high


def actual_window(edited):
    log2_gate = 14
    gate = 2**log2_gate
    cutoff = 2**(log2_gate // 2)
    log2_x = 2 * gate
    budget = square_log_budget(log2_gate)
    rows = []
    high_sets = []
    for core in (85, 113, 65):
        edited_row, high = replay(edited, core, gate, cutoff, log2_x, budget)
        native_row, native_high = replay(ordinary, core, gate, cutoff, log2_x, budget)
        require(not native_high and native_row["post_entry_stop"] == "one",
                "native comparison outcome")
        if core == 65:
            require(not high and edited_row["post_entry_stop"] == "one",
                    "edited nonsuccess comparison")
        else:
            require(high and edited_row["post_entry_stop"] == "window",
                    "edited witness censored")
            high_sets.append(high)
        rows.append({"edited": edited_row, "native_steps_to_one_after_entry":
                     native_row["last_clock_after_entry"]})
    first, second = (rows[i]["edited"]["first_high_after_entry"] for i in (0, 1))
    require(first[1] == second[1] and second[0] == first[0] + 3, "common first high")
    require(high_sets[1] <= high_sets[0], "common suffix truncation")
    return {"X_is_2_to": log2_x, "Y": gate, "R": cutoff, "square_log_clock": budget,
            "native_85_to_256_changed_to": edited(85), "paths": rows,
            "common_high_sites_of_first_two": len(high_sets[0] & high_sets[1])}


def main():
    edited = SparseMap()
    result = {"scope": "Finite checks on the two specified maps and selected inputs; "
                       "these rows do not estimate any limiting density.",
              "sparsity": shell_checks(edited), "safe_parent": safe_parent(edited),
              "original_sampling_window": actual_window(edited)}
    Path(__file__).with_suffix(".json").write_text(json.dumps(result, indent=2) + "\n")
    print("Verified finite sparse edits, shell counts, dyadic parent and stopped trajectories.")


if __name__ == "__main__":
    main()
