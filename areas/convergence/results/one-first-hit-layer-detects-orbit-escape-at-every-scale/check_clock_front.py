"""Exact small-depth checks of diagonal transport, periodic masks and record clocks."""

from fractions import Fraction
from functools import lru_cache
from pathlib import Path
import json


MAX_DEPTH = 4
EXPONENT_CAP = 12


def require(condition, message):
    if not condition:
        raise ValueError(message)


def step(x, b):
    numerator = 3 * x + b
    power = numerator & -numerator
    return numerator // power, power.bit_length() - 1


def residue_layers(b):
    """The geometric sum on each class of exponents, including all legal signed parents."""
    rows = [[Fraction(1)]]
    for _ in range(MAX_DEPTH):
        previous = rows[-1]
        m = len(previous)
        period = 2 * m
        row = [Fraction(0)] * (3 * m)
        for e in range(1, period + 1):
            weight = Fraction(3 * 2 ** (period - e), 2**period - 1)
            inverse = pow(2, -e, 3 * m)
            for x, value in enumerate(previous):
                row[(3 * x + b) * inverse % (3 * m)] += weight * value
        require(sum(row) == len(row), "residue law lost unit mean")
        rows.append(row)
    return rows


def physical_layers(b, rows):
    @lru_cache(None)
    def missing(t, y):
        if t == 0 or y >= b * 2**t:
            return Fraction(0)
        # A rejected path starts at a nonpositive signed source. In t positive
        # valuations it can reach at most b*((3/2)^t-1), less than b*2^t.
        limit = b * 2 ** (t - 1)
        previous = rows[t - 1]
        absent = Fraction(0)
        e = 1
        while 2**e * y - b < 3 * limit:
            numerator = 2**e * y - b
            if numerator % 3 == 0:
                x = numerator // 3
                value = previous[x % len(previous)] if x <= 0 else missing(t - 1, x)
                absent += Fraction(3, 2**e) * value
            e += 1
        return absent

    def raw(t, y):
        if t < 0:
            return Fraction(0)
        return rows[t][y % len(rows[t])] - missing(t, y)

    return raw


def return_data(y, b, horizon):
    x = y
    divisions = 0
    for t in range(1, horizon + 1):
        x, e = step(x, b)
        divisions += e
        if x == y:
            return t, Fraction(3**t, 2**divisions)
    return None, Fraction(0)


def first_weight(raw, t, y, b):
    period, lap = return_data(y, b, t)
    if period is None:
        return raw(t, y)
    return raw(t, y) - lap * raw(t - period, y)


def closed_forward_ray(y, b):
    ray = set()
    while y not in ray:
        require(len(ray) < 10000, "example did not close")
        ray.add(y)
        y, _ = step(y, b)
    return ray


def check_extensions(y, b, raw, rows):
    orbit = closed_forward_ray(y, b)
    prefixes = finite_words(y, b)
    counts = dict(first_prefixes=0, cyclic_parents_avoided=0,
                  small_control_prefixes_without_short_parent=0,
                  disjoint_weight_sums=0, literal_first_hits=0)
    for t in range(1, MAX_DEPTH + 1):
        chosen = {}
        for z, path_weight, first in prefixes[t - 1]:
            if not first or z % 3 == 0:
                continue
            counts["first_prefixes"] += 1
            candidates = []
            for e in range(1, 7):
                numerator = 2**e * z - b
                if numerator > 0 and numerator % 9 in (3, 6):
                    x = numerator // 3
                    require(step(x, b) == (z, e), "short unit parent")
                    candidates.append((e, x))
            if b == 1:
                require(len(candidates) == 2, "two native positive unit parents")
            forbidden = sum(x in orbit for _, x in candidates)
            require(forbidden <= 1, "more than one forward parent of a first-hit prefix")
            counts["cyclic_parents_avoided"] += forbidden
            available = [(e, x) for e, x in candidates if x not in orbit]
            if not available:
                require(b != 1, "no short off-forward unit parent")
                counts["small_control_prefixes_without_short_parent"] += 1
                continue
            e, x = min(available)
            unit_weight = Fraction(3, 2**e)
            # The complete physical mass of parents is at most 2. A child equal
            # to y would visit the target before its prescribed final clock.
            old_group = raw(1, z)
            z0, e0 = step(y, b)
            if z0 == z:
                old_group -= Fraction(3, 2**e0)
            require(0 < old_group <= 2 and unit_weight >= Fraction(3, 128) * old_group,
                    "short-parent weight versus the entire eligible group")
            require(x not in chosen, "two retained paths chose the same parent")
            chosen[x] = path_weight * unit_weight
            if t <= 2:
                # One extra reverse letter gives a (t+1)-step first visit,
                # even when the target lies on an actual cycle.
                for f in range(1, 5):
                    v = 2**f * x - b
                    if v <= 0 or v % 3:
                        continue
                    start = v // 3
                    elapsed_weight = Fraction(1)
                    for _ in range(t + 1):
                        require(start != y, "premature visit to target")
                        start, a = step(start, b)
                        elapsed_weight *= Fraction(3, 2**a)
                    require(start == y and elapsed_weight == chosen[x] * Fraction(3, 2**f),
                            "first-hit concatenation clock or multiplier")
                    counts["literal_first_hits"] += 1
        for r in range(t, MAX_DEPTH + 1):
            retained = sum(weight * raw(r - t, x) for x, weight in chosen.items())
            require(retained <= first_weight(raw, r, y, b), "off-forward mass exceeds first hits")
            counts["disjoint_weight_sums"] += 1
    if b == 1:
        # For this finite check only, compute a valid floor on ALL ternary
        # units and depths through MAX_DEPTH, independently of the asymptotic inputs.
        floor = min([Fraction(1)] + [value for row in rows[1:]
                                     for i, value in enumerate(row) if i % 3])
        require(floor > 0 and y % 3 != 0, "finite-depth unit floor")
        for r in range(MAX_DEPTH + 1):
            old_peak = max(first_weight(raw, t, y, b) for t in range(r + 1))
            require(first_weight(raw, r, y, b) >= Fraction(3, 128) * floor * old_peak,
                    "terminal first-hit mass versus earlier peak")
        counts["native_finite_unit_floor"] = str(floor)
    return counts


def finite_words(y, b):
    """Independently enumerate literal positive integer sources up to the exponent cap."""
    levels = [[(y, Fraction(1), True)]]
    for t in range(1, MAX_DEPTH + 1):
        current = []
        for z, mass, first in levels[-1]:
            for e in range(1, EXPONENT_CAP + 1):
                v = 2**e * z - b
                if v <= 0 or v % 3:
                    continue
                x = v // 3
                require(x % 2 == 1 and step(x, b) == (z, e), "word is not physical")
                current.append((x, mass * Fraction(3, 2**e), first and x != y))
        levels.append(current)
    return levels


def check_target(y, b, raw):
    q, lap = return_data(y, b, MAX_DEPTH)
    levels = finite_words(y, b)
    active_masks = 0
    for t, entries in enumerate(levels):
        unmasked = raw(t, y)
        active = q is not None and t >= q
        first = unmasked - (lap * raw(t - q, y) if active else 0)
        partial_raw = sum(weight for _, weight, _ in entries)
        partial_first = sum(weight for _, weight, first_hit in entries if first_hit)
        # An omitted word has at least one gap > E among t fair-geometric
        # letters. Its total scaled mass, before any congruence test, is at most:
        omitted = Fraction(t * 3**t, 2**EXPONENT_CAP)
        require(0 <= unmasked - partial_raw <= omitted, "physical raw truncation mismatch")
        require(0 <= first - partial_first <= omitted, "first-hit truncation mismatch")
        if active:
            # For these short explicit cycles the full lap is admitted by the
            # finite alphabet, hence subtraction also holds as an exact finite identity.
            x = y
            all_admitted = True
            for _ in range(q):
                x, exponent = step(x, b)
                all_admitted = all_admitted and exponent <= EXPONENT_CAP
            if all_admitted:
                old = sum(weight for _, weight, _ in levels[t - q])
                require(partial_raw - partial_first == lap * old, "finite lap removal")
            active_masks += 1
    return active_masks


def check_front(seed, b, raw):
    x = seed
    correction = Fraction(1)
    seen = set()
    records = []
    comparisons = 0
    for n in range(MAX_DEPTH):
        if x in seen:
            break
        if n and x > max(seen):
            # All states after clock zero are odd ternary units.
            units_below = sum(1 for v in range(1, x, 2) if v % 3)
            require(n <= units_below + int(seed % 3 == 0), "record packing bound")
            records.append([n, x, (x - 1) // 2])
        seen.add(x)
        z, e = step(x, b)
        qx = Fraction(3 * x, 3 * x + b)
        edge = Fraction(3, 2**e)
        require(edge / z == qx / x, "transport coefficient")
        for h in range(-MAX_DEPTH - 1, MAX_DEPTH - n):
            t = n + h
            before = raw(t, x) / (x * correction)
            after = raw(t + 1, z) / (z * correction * qx)
            other = (raw(t + 1, z) - edge * raw(t, x)) / (z * correction * qx)
            require(after - before == other and other >= 0, "diagonal increment")
            if t == -1:
                require(after == 1 / (z * correction * qx) and before == 0,
                        "depth-zero front activation")
            if t < -1:
                require(after == before == 0, "negative-depth support")
            comparisons += 1
        correction *= qx
        x = z
    return comparisons, records


def check_crossings(b):
    scales = [*range(16, 129), 257, 511, 1024]
    examples = []
    for scale in scales:
        deadline = (scale + 1) // 2
        # Search for the least seed to cross at any time. Stopping at the
        # first repeated site strictly below the threshold settles a miss.
        for seed in range(1, scale + 2, 2):
            seen = set()
            y = seed
            while y < scale and y not in seen:
                seen.add(y)
                y, _ = step(y, b)
            if y >= scale:
                break
        require(seed < scale and 0 < len(seen) <= scale // 2, "first crossing deadline")
        def is_target(x):
            # The manuscript uses the first bound only on the native map.
            upper = 2 * x < 3 * scale if b == 1 else 2 * x <= 3 * (scale - 1) + b
            return x >= scale and x % 3 != 0 and upper
        require(is_target(y), "first crossing target interval")
        # Independently minimize over bounded-clock visits, allowing an
        # earlier excursion above the target interval or a repeat before it.
        for trial in range(1, seed + 1, 2):
            x = trial
            for clock in range(deadline + 1):
                if is_target(x):
                    break
                x, _ = step(x, b)
            else:
                continue
            break
        require(trial == seed and is_target(x) and clock == len(seen),
                "minimum common-deadline seed")
        if scale in (16, 128, 511, 1024):
            examples.append([scale, deadline, seed, len(seen), y])
    return {"scales_checked": len(scales), "samples_X_J_seed_first_clock_y": examples}


def check_merger(b):
    # These two scaled physical paths meet at different odd clocks and at
    # the same shortcut clock. All integer states, valuations and rational
    # products are recomputed from each start.
    paths = []
    for base in (165, 55):
        states = [b * base]
        gaps = []
        while states[-1] != b * 47:
            require(len(gaps) < 4, "expected merger not reached")
            x, e = step(states[-1], b)
            states.append(x)
            gaps.append(e)
        paths.append((states, gaps))
    (left, ls), (right, rs) = paths
    require(set(left) & set(right) == {47 * b} and ls == [4, 1] and rs == [1, 1, 3],
            "first merger or division budgets")
    return {"sources": [left[0], right[0]], "first_common": left[-1],
            "odd_clocks": [len(ls), len(rs)], "shortcut_clocks": [sum(ls), sum(rs)],
            "weights": [str(Fraction(3**len(es), 2**sum(es))) for es in (ls, rs)]}


def main():
    controls = {}
    for b, cycle_root in ((1, 1), (5, 19), (7, 5), (13, 211), (61, 235)):
        rows = residue_layers(b)
        raw = physical_layers(b, rows)
        targets = sorted({1, 3, 5, 7, 17, b, cycle_root})
        masks = sum(check_target(y, b, raw) for y in targets)
        q, lap = return_data(cycle_root, b, 200)
        require(q is not None and 0 < lap < 1, "control cycle")
        tests = 0
        records = []
        for seed in sorted({3, 7, 19, 27, b, cycle_root}):
            amount, sample = check_front(seed, b, raw)
            tests += amount
            records.extend([seed, *triple] for triple in sample)
        min_root = (1, 1) if b == 1 else min(
            ((y, t) for y in targets for t in range(1, MAX_DEPTH + 1)
             if rows[t][y % len(rows[t])] != raw(t, y)), default=None)
        controls[str(b)] = {
            "actual_cycle": [cycle_root, q, str(lap)],
            "exact_diagonal_comparisons": tests,
            "physical_target_depths_checked": len(targets) * (MAX_DEPTH + 1),
            "depths_with_positive_return_subtraction": masks,
            "record_samples_seed_clock_height_half_height": records[:3],
            "example_removed_nonpositive_weight": (
                str(rows[min_root[1]][min_root[0] % len(rows[min_root[1]])]
                    - raw(min_root[1], min_root[0])) if min_root else None),
            "example_root_depth_for_removed_weight": min_root,
            "short_parent_replay_at_cycle_root": check_extensions(cycle_root, b, raw, rows),
            "common_deadline": check_crossings(b),
            "actual_merger": check_merger(b),
        }
        if b == 1:
            controls["1"]["short_parent_replay_at_transient_17"] = check_extensions(17, b, raw, rows)
    if controls["1"]["example_removed_nonpositive_weight"] != "0":
        raise ValueError("positive 3x+1 parents need no signed-lattice correction")
    report = {"maximum_exact_depth": MAX_DEPTH, "literal_valuation_cap": EXPONENT_CAP,
              "floor_half_height": "(y-1)//2", "controls": controls}
    text = json.dumps(report, indent=2, sort_keys=True) + "\n"
    Path(__file__).with_suffix(".json").write_text(text)
    print(text, end="")


if __name__ == "__main__":
    main()
