"""Exact finite checks for two rising runs and the overlapping residue tests."""

import json
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def ordinary(x):
    return 3 * x + 1 if x % 2 else x // 2


def replay(u, first, second):
    """Check the ordinary orbit, including the halving that separates the runs."""
    m = 2**first * u - 1
    intermediate = 3**first * u - 1
    require(m % 2 and m % 3 and (intermediate + 2) % 2**(second + 1) == 0,
            "source or forced valuation is wrong")
    steps = 2 * (first + second)
    spike = 3**second * ((intermediate + 2) // 2**second) - 2
    local = [m]
    for _ in range(steps):
        local.append(ordinary(local[-1]))
    for j in range(first + 1):
        require(local[2*j] == 2**(first-j) * 3**j * u - 1, "first rise")
    require(local[2*first+1] == intermediate // 2, "extra halving")
    for j in range(second):
        require(local[2*first+1+2*j] ==
                3**j * ((intermediate + 2) // 2**(j+1)) - 1, "second rise")
    require(local[-1] == spike and max(local[:-1]) < spike, "terminal record")
    require(m * 3**(first+second) < spike * 2**(first+second) <
            (m+2) * 3**(first+second), "clock-to-gain comparison")

    # Once the dyadic source exceeds the record, all additional ancestors exceed it.
    cutoff = 3*m // 2
    padding = (spike // m).bit_length() + 1
    source = m << padding
    visited = set()
    x = source
    post_entry = []
    for t in range(padding + steps + 1):
        require(x != 1 and x not in visited, "stopped original path lost the record")
        visited.add(x)
        if t < padding:
            require(x > cutoff, "premature first entry")
        else:
            post_entry.append(x)
        x = ordinary(x)
    require(cutoff < 2*m and cutoff >= m and post_entry == local,
            "wrong first entry or original clock")
    for gate in {(spike + 1) // 2, spike - 1, spike}:
        first_hit = next(t for t, value in enumerate(post_entry) if value >= gate)
        require(first_hit <= steps and (gate != spike or first_hit == steps),
                "failed first high")
    return {"u": u, "first_odd_shortcuts": first, "second_odd_shortcuts": second,
            "ordinary_clocks_to_record": steps, "start_bits": m.bit_length(),
            "record_bits": spike.bit_length()}


def representative(k, i, c):
    mod = 2**(i+c+1)
    return -pow(3, i-k, mod) % mod


def eligible(u, i):
    return 3 * 2**(i-2) <= u <= 2**i and u % 3 == 0


def native_trials():
    rows = []
    for c in range(1, 5):
        events = []
        for k in range(12, 257):
            for i in range(2, 9):
                u = representative(k, i, c)
                if eligible(u, i):
                    events.append((k, i, replay(u, k-i, i+c)))
        require(events, "no orbit for this gain")
        k, i, first_case = events[0]
        rows.append({"c": c, "replayed": len(events), "first_k": k, "first_i": i,
                     "first_case": first_case})
    return rows


def overlapping_trials():
    # Fix the old class of k, then explicitly enumerate every extension for j.
    # The arithmetic progression is checked separately from the orbit trials.
    fibers = joint_hits = classes_with_earlier_hit = 0
    for c in range(1, 5):
        for i in range(3, 8):
            stride = 2**(i+c+1)
            period = stride // 4
            for gap in range(1, 6):
                j = i + gap
                copies = 2**gap
                for old in range(period):
                    new = [representative(old + period*t, j, c) for t in range(copies)]
                    residue = new[0] % stride
                    require(sorted(new) == list(range(residue, stride*copies, stride)),
                            "extensions missed a member of their residue class")
                    hits = sum(eligible(u, j) for u in new)
                    # In the interval, every third member of the progression qualifies.
                    # Equivalently |hits/copies - 1/(24*2^c)| <= 1/copies.
                    denominator = 24 * 2**c
                    require(abs(denominator*hits - copies) <= denominator,
                            "conditional probability outside its exact error bound")
                    if eligible(representative(old, i, c), i):
                        classes_with_earlier_hit += 1
                        joint_hits += hits
                    fibers += 1
    require(classes_with_earlier_hit and joint_hits, "missing overlapping successes")
    return {"c_range": [1, 4], "i_range": [3, 7], "j_minus_i_range": [1, 5],
            "complete_old_residue_classes_tested": fibers,
            "classes_with_earlier_success": classes_with_earlier_hit,
            "simultaneous_successes_counted_across_parameter_triples": joint_hits}


def fixed_cofactor():
    rows = []
    for d in range(2, 10):
        mod = 2**(d+1)
        lifts = [k for k in range(2**d, 3*2**(d-1))
                 if (13 * pow(3, k, mod) + 1) % mod == 0]
        require(len(lifts) == 1 and lifts[0] % 2 == 1, "wrong exponent class")
        k = lifts[0]
        result = replay(13, k, d)
        rows.append({"d": d, "k": k, "clocks": result["ordinary_clocks_to_record"],
                     "start_bits": result["start_bits"], "record_bits": result["record_bits"]})
    return rows


def shell_pair(n, i, e, r, v):
    """Compare literal pairs with the count by their common low e bits."""
    modulus = 2**n
    stride = 2**e
    high_mod = modulus // stride
    low_copies = stride // high_mod
    slope = 1 + stride * v
    left, right = 3 * 2**(i-2), 2**i
    shell = range(left+r, right, 8)
    pairs = [(u, slope*u % modulus) for u in shell
             if left <= slope*u % modulus < right]
    marked = sum(u % 3 == y % 3 == 0 for u, y in pairs)
    for u, y in pairs:
        require(u % stride == y % stride and y % 8 == r, "low bits changed")
        if u % 3 == y % 3 == 0:
            require(u // stride % 3 == y // stride % 3, "high blocks differ modulo 3")

    high_blocks = range(left // stride, right // stride)
    predicted = predicted_marked = 0
    inverse = pow(v, -1, high_mod)
    for h in high_blocks:
        for other in high_blocks:
            low = (other - h) * inverse % high_mod
            if low % 8 != r:
                continue
            predicted += low_copies
            if h % 3 == other % 3:
                # The common low bits are low + high_mod*j, 0 <= j < low_copies.
                first_j = (-stride*h - low) * pow(high_mod, -1, 3) % 3
                predicted_marked += (low_copies + 2 - first_j) // 3
    require((predicted, predicted_marked) == (len(pairs), marked),
            "count by high blocks disagrees with literal intersection")
    independent = len(pairs) * (modulus // 8) == len(shell)**2
    if len(high_blocks) % 8 == 0:
        require(independent, "failure of exact unmarked independence on aligned blocks")
    return len(pairs), marked, independent


def shell_counts():
    total = unmarked = marked = 0
    for n, i, e in [(13, 12, 7), (15, 14, 8), (15, 14, 9),
                    (17, 15, 9), (17, 15, 10)]:
        for r in [1, 3, 5, 7]:
            for v in [-1, 1, 3, 11]:
                pair_count, marked_count, independent = shell_pair(n, i, e, r, v)
                require(independent, "chosen full blocks should give independence")
                total += 1
                unmarked += pair_count
                marked += marked_count
    # This boundary has two high blocks. Its independent prediction would be two.
    boundary = shell_pair(12, 10, 7, 3, 1)
    require(boundary == (0, 0, False), "unaligned small-block counterexample changed")
    return {"aligned_parameter_tuples": total, "unmarked_pairs": unmarked,
            "both_entries_divisible_by_three": marked,
            "unaligned_control": {"n": 12, "i": 10, "e": 7, "r": 3, "v": 1,
                                  "independence_predicts": 2, "observed": boundary[0]}}


def word_residue(word):
    """Return x+1 modulo 2^n for the unique shortcut input with this word."""
    x = current = ones = 0
    for index, bit in enumerate(word):
        if current % 2 != bit:
            x += 2**index
            current += 3**ones
        current = (3*current+1) // 2 if bit else current // 2
        ones += bit
    return x+1


def word_controls():
    i, n = 15, 17
    d = n-i-1
    words = {}
    rows = []
    for zeros in [(0, 9), (0, 10), (0, 9, 11), (0, 10, 11)]:
        word = [int(l not in zeros) for l in range(n)]
        b = word_residue(word)
        words[zeros] = b
        for k in range(i+2, 257):
            u = b * pow(3, i-k, 2**n) % 2**n
            if 3 * 2**(i-2) <= u < 2**i and u % 3 == 0:
                break
        else:
            raise ValueError("no literal orbit for chosen word")
        m = 2**(k-i)*u-1
        x0 = 3**(k-i)*u-1
        x = m
        for _ in range(2*(k-i)):
            x = ordinary(x)
        require(x == x0 and (x+1-b) % 2**n == 0, "bad entrance to variable word")
        elapsed = 2*(k-i)
        for bit in word:
            require(x % 2 == bit, "observed different parity word")
            x = ordinary(x)
            elapsed += 1
            if bit:
                spike = x
                x = ordinary(x)
                elapsed += 1
        extra_zeros = len(zeros)-1
        require(spike == 2*x and elapsed-1 == 2*k + 2*d - extra_zeros,
                "incorrect ordinary spike or clock")
        require(spike * 2**n >= 2 * 3**sum(word) * x0,
                "peak below the affine lower bound")
        rows.append({"zero_positions": list(zeros), "k": k, "u": u, "b_word": b,
                     "ordinary_spike_clock": elapsed-1, "spike_bits": spike.bit_length()})
    slopes = []
    for za, zb in [((0, 9), (0, 10)), ((0, 9, 11), (0, 10, 11))]:
        a, b = words[za], words[zb]
        difference_at = min(set(za).symmetric_difference(zb))
        diff = abs(a-b)
        require(diff % 2**(difference_at+1) == 2**difference_at,
                "word difference has incorrect valuation")
        slope = b * pow(a, -1, 2**n) % 2**n
        v = (slope-1) // 2**difference_at
        require(v % 2 == 1 and slope == 1 + 2**difference_at*v, "incorrect word ratio")
        count, both_marked, _ = shell_pair(n, i, difference_at, a % 8, v)
        slopes.append({"first_difference_at": difference_at, "slope": slope,
                       "residue_mod_8": a % 8, "unmarked_pairs": count,
                       "both_entries_divisible_by_three": both_marked})
    return {"n": n, "i": i, "d": d, "native_words": rows, "word_pairs": slopes}


def main():
    result = {
        "scope": "Finite native ordinary trajectories, dyadic entry guards and exact "
                 "conditional counts. Density and growth asymptotics use the proof.",
        "search_ranges": {"k": [12, 256], "i": [2, 8], "c": [1, 4]},
        "two_run_trajectories": native_trials(),
        "overlap_counts": overlapping_trials(),
        "fixed_cofactor_13": fixed_cofactor(),
        "shell_pair_counts": shell_counts(),
        "variable_word_controls": word_controls(),
    }
    Path(__file__).with_suffix(".json").write_text(
        json.dumps(result, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
