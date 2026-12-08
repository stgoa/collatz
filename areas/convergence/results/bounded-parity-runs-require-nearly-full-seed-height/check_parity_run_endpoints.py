"""Check the shortcut endpoint identities with integer arithmetic."""
from itertools import combinations
from pathlib import Path
import json


def require(condition, message):
    if not condition:
        raise ValueError(message)


def step(n, additive):
    return n // 2 if n % 2 == 0 else (3 * n + additive) // 2


def trace(n, additive, length):
    values = [n]
    for _ in range(length):
        values.append(step(values[-1], additive))
    return values


def run_ends(values):
    endpoints = []
    inside = False
    for i, value in enumerate(values):
        now = value % 2 == 0
        if now != inside:
            endpoints.append(i)
        inside = now
    if inside:
        endpoints.append(len(values))
    return tuple(endpoints)


def endpoint_units(length, endpoints, powers):
    """Yield 3^length times each S-unit at an even-run endpoint."""
    even_time = 0
    for s, t in zip(endpoints[::2], endpoints[1::2]):
        odds = s - even_time
        denominator_clearer = powers[length - odds]
        yield -((1 << s) * denominator_clearer)
        yield (1 << t) * denominator_clearer
        even_time += t - s


def from_endpoints(additive, length, endpoints, powers, inverse_three_power):
    modulus = 1 << length
    terms = list(endpoint_units(length, endpoints, powers))
    residue = (-additive - additive * sum(terms) * inverse_three_power) % modulus
    return residue or modulus, terms


def audit_case(additive, length, max_runs):
    modulus = 1 << length
    powers = [3**i for i in range(length + 1)]
    inverse = pow(powers[length], -1, modulus)
    summaries = []
    listed = {}
    for count in range(max_runs + 1):
        minimum = None
        total = 0
        for endpoints in combinations(range(length + 1), 2 * count):
            seed, terms = from_endpoints(additive, length, endpoints, powers, inverse)
            values = trace(seed, additive, length)
            require(run_ends(values[:-1]) == endpoints, "inverted parity word differs")
            require(seed not in listed, "repeated seed for two parity words")
            listed[seed] = count
            partial = powers[length] * (seed + additive)
            for index, term in enumerate(terms):
                clock = endpoints[index]
                partial += additive * term
                unit = abs(term)
                site = values[clock]
                expected = site if index % 2 == 0 else site + additive
                require(partial == unit * expected and partial > 0, "partial sum mismatch")
                next_clock = endpoints[index + 1] if index + 1 < len(terms) else length
                require(partial % (1 << next_clock) == 0, "next-bit valuation mismatch")
            odds = sum(value % 2 for value in values[:-1])
            final = modulus * powers[length - odds] * (values[-1] + additive)
            require(partial == final, "full endpoint identity differs")
            total += 1
            minimum = min(seed, minimum) if minimum is not None else seed
        summaries.append({"runs": count, "words": total, "least_seed": minimum})
    if length <= 12:
        direct = {}
        for seed in range(1, modulus + 1):
            count = len(run_ends(trace(seed, additive, length)[:-1])) // 2
            if count <= max_runs:
                direct[seed] = count
        require(listed == direct, "full-shell forward check differs")
    return {"additive": additive, "length": length, "direct_shell": length <= 12,
            "counts": summaries}


def main():
    rows = [audit_case(d, j, r) for d in (1, 5, 7, 13, 61)
            for j, r in ((8, 2), (10, 2), (12, 2), (24, 2), (40, 1), (96, 1))]
    for length in range(3, 97):
        for runs in range(1, (length - 1) // 2 + 1):
            seed = (1 << (length - 2 * runs)) - 1
            values = trace(seed, 1, length)[:-1]
            require(all(n % 2 for n in values[:length - 2 * runs]), "initial odd run changed")
            require(len(run_ends(values)) <= 2 * runs, "linear-budget witness exceeds budget")
    output = {"cases": rows, "linear_budget_checked_through_length": 96}
    receipt = Path(__file__).with_suffix(".json")
    receipt.write_text(json.dumps(output, indent=2) + "\n", encoding="utf-8")
    print(f"verified {len(rows)} endpoint enumerations and all stated linear-budget witnesses")


if __name__ == "__main__":
    main()
