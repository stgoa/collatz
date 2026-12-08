"""Replay positive orbit arithmetic and exact ternary layers for the attached node."""
import json
from fractions import Fraction
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def step(x, d):
    n = 3 * x + d
    e = (n & -n).bit_length() - 1
    return n >> e, e


def parents(y, d, cap):
    e = 1
    while (1 << e) * y <= 3 * cap + d:
        n = (1 << e) * y - d
        if n > 0 and n % 3 == 0:
            x = n // 3
            require(step(x, d) == (y, e), "inverse did not give exact exponent")
            yield x, e
        e += 1


def ternary_layers(depth):
    layers = [[Fraction(1)]]
    for t in range(1, depth + 1):
        modulus = 3 ** t
        period = 2 * (modulus // 3)
        geom = Fraction(1, 1) / (1 - Fraction(1, 2 ** period))
        row = []
        for y in range(modulus):
            prob = Fraction()
            for e in range(1, period + 1):
                numerator = (2 ** e * y - 1) % modulus
                if numerator % 3 == 0:
                    prob += Fraction(3, 2 ** e) * layers[-1][numerator // 3] * geom
            row.append(prob)
        require(sum(row) == modulus, "ternary density does not integrate to one")
        layers.append(row)
    return layers


def literal_layers(y, depth, emax):
    """Enumerate physical exponents up to emax, retaining the whole path."""
    raw = [Fraction()] * (depth + 1)
    first = raw.copy()
    stack = [(y, 0, 0, True)]
    while stack:
        v, t, cost, new = stack.pop()
        weight = Fraction(3 ** t, 2 ** cost)
        raw[t] += weight
        if new:
            first[t] += weight
        if t < depth:
            for e in range(1, emax + 1):
                num = v * 2 ** e - 1
                if num % 3 == 0:
                    x = num // 3
                    require(x > 0 and step(x, 1) == (v, e), "nonphysical word")
                    stack.append((x, t + 1, cost + e, new and x != y))
    return raw, first


def layer_checks():
    depth, emax = 4, 12
    rows = ternary_layers(depth)
    for y in range(1, 2 * 3 ** depth, 2):
        raw, first = literal_layers(y, depth, emax)
        v, cost, lap = y, 0, None
        for t in range(1, depth + 1):
            v, e = step(v, 1)
            cost += e
            if v == y:
                lap = t, Fraction(3 ** t, 2 ** cost)
                break
        for t in range(depth + 1):
            full = rows[t][y % (3 ** t)]
            complete_first = full
            if lap is not None and t >= lap[0]:
                q, multiplier = lap
                complete_first -= multiplier * rows[t - q][y % (3 ** (t - q))]
            # The discarded geometric words have at least one exponent above emax.
            err = Fraction(3 ** t * t, 2 ** emax)
            require(0 <= full - raw[t] <= err, "literal versus exact layer")
            require(0 <= complete_first - first[t] <= err, "literal first-hit layer")
            if lap is not None and t >= lap[0]:
                require(first[t] == raw[t] - lap[1] * raw[t - lap[0]],
                        "truncated paths did not split at the last lap")
    return {"depth": depth, "literal_max_exponent": emax, "odd_roots": 3 ** depth,
            "raw_at_one": [str(row[1 % len(row)]) for row in rows],
            "first_at_one": [str(row[1 % len(row)] -
              (Fraction(3, 4) * rows[t-1][1 % len(rows[t-1])] if t else 0))
              for t, row in enumerate(rows)]}


def min_checks(y, d, horizon):
    by_depth = {}
    for x in range(1, y + 1, 2):
        v, cost, correction = x, 0, Fraction(1)
        for t in range(horizon + 1):
            if v == y:
                weight = Fraction(3 ** t, 2 ** cost)
                require(weight / y == correction / x, "first-hit product")
                by_depth[x] = t
                break
            next_v, e = step(v, d)
            correction *= Fraction(3 * v, 3 * v + d)
            v, cost = next_v, cost + e
    cap = (3 ** horizon * (y + d)) // (2 ** horizon)
    inverse_depth = {y: 0}
    frontier = [y]
    for t in range(1, horizon + 1):
        frontier = [x for v in frontier for x, _ in parents(v, d, cap) if x != y]
        for x in frontier:
            if x <= y:
                require(x not in inverse_depth, "two different first arrivals")
                inverse_depth[x] = t
    require(by_depth == inverse_depth, "least-source search and inverse search disagree")
    return [min(x for x, t in by_depth.items() if t <= j) for j in range(horizon + 1)]


def cycle_checks(d, y):
    cycle, v, cost = [], y, 0
    while v not in cycle:
        require(len(cycle) < 100, "missing recorded control cycle")
        cycle.append(v)
        v, e = step(v, d)
        cost += e
    require(v == y, "chosen target is not periodic")
    q = len(cycle)
    lam = Fraction(3 ** q, 2 ** cost)
    require(lam < 1, "positive cycle multiplier")
    sources = set(cycle)
    for v in cycle:
        sources.update(x for x, _ in parents(v, d, 64 * v + 21 * d))
    require(len(sources) > q, "no off-cycle controls")
    horizon = 2 * q + 1
    raw = [Fraction()] * (horizon + 1)
    first = raw.copy()
    for x in sources:
        v, cost, seen = x, 0, False
        for t in range(horizon + 1):
            if v == y:
                wt = Fraction(3 ** t, 2 ** cost)
                raw[t] += wt
                if not seen:
                    first[t] += wt
                    seen = True
            v, e = step(v, d)
            cost += e
    for t in range(horizon + 1):
        require(first[t] == raw[t] - (lam * raw[t-q] if t >= q else 0),
                "positive control first-hit subtraction")
    for x in range(3, 400, 6):
        v, e = step(x, d)
        sibling = 4 * x + d
        require(sibling % 3 != 0 and step(sibling, d) == (v, e + 2),
                "nonunit source and true sibling")
    return {"d": d, "target": y, "odd_period": q, "lap_weight": str(lam),
            "positive_sources_tested": len(sources), "finite_depth": horizon,
            "least_sources_through_six": min_checks(y, d, 6)}


def main():
    rows = [cycle_checks(d, y) for d, y in [(1, 1), (5, 19), (7, 5),
                                           (13, 211), (61, 235)]]
    minima = {str(y): min_checks(y, 1, 9) for y in (5, 7, 11, 17, 23, 41, 97)}
    receipt = {"positive_3x_plus_1_layers": layer_checks(), "positive_cycles": rows,
               "native_least_sources_through_nine": minima,
               "control_scope": "Control-map return sums use the displayed finite positive source sets."}
    Path(__file__).with_suffix(".json").write_text(
        json.dumps(receipt, indent=2, sort_keys=True) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
