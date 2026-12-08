"""Finite ordinary 3x+1 checks of a high followed by a power-scale drawdown."""

import json
from pathlib import Path


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def ordinary(n):
    return 3 * n + 1 if n % 2 else n // 2


def valuation_two(n):
    return (n & -n).bit_length() - 1


def parameters(gate):
    h, power_three = 0, 1
    while 9 * power_three**2 <= gate:
        h += 1
        power_three *= 3
    # Smallest b for which 2^(8b) >= gate^3.
    b = ((gate**3 - 1).bit_length() + 7) // 8
    modulus = 1 << b
    lower_u = (gate + 2 + 2 * power_three - 1) // (2 * power_three)
    u = lower_u + (pow(power_three, -1, modulus) - lower_u) % modulus
    seed = (1 << h) * u - 1
    high = 2 * (power_three * u - 1)
    require(power_three**2 <= gate < 9 * power_three**2, "wrong h")
    require(1 << (8 * (b - 1)) < gate**3 <= 1 << (8 * b), "wrong b")
    require(power_three * u % modulus == 1, "wrong congruence")
    require(high - 2 * power_three * modulus < gate <= high, "u is not least")
    return h, b, u, seed, high


def check_gate(name, gate):
    h, b, u, seed, high = parameters(gate)
    require(seed > 1 and seed % 2 == 1, "seed must be odd")
    require((high - gate)**10 < gate**9, "high exceeds strict upper gate")
    require(high < seed * u and high != 2 * seed, "dyadic collision test")

    # The original source is n = seed * 2^exponent and X = 4^gate.
    # Its binary length certifies X <= n < 2X without allocating n or X.
    seed_log = seed.bit_length() - 1
    exponent = 2 * gate - seed_log
    require((1 << seed_log) < seed < (2 << seed_log), "source endpoint")
    require(2 * gate >= 1000, "2X must fit inside X^(1001/1000)")
    deadline = 8 * (2 * gate + 1)

    # R=floor(gate^(5/6)). The first dyadic multiple of seed at or below
    # R is its largest such multiple. Its predecessor is twice as large.
    room = gate**5 // seed**6
    require(room >= 1, "seed exceeds R")
    landing_exponent = (room.bit_length() - 1) // 6
    landing = seed << landing_exponent
    require(landing**6 <= gate**5 < (2 * landing)**6, "wrong first R landing")
    require(landing_exponent < exponent and landing < gate, "invalid descent")

    # Formula for the rising segment, including the ordinary inserted highs.
    sites = [(1 << (h - i)) * 3**i * u - 1 for i in range(h + 1)]
    predicted = [seed]
    for i in range(1, h + 1):
        predicted.append(2 * sites[i])
        if i < h:
            predicted.append(sites[i])
    require(all(s % 2 for s in sites[:-1]), "shortcut ascent parity")
    require(predicted[-1] == high and max(predicted[:-1]) < gate, "first high")

    seen = {seed}
    value = seed

    def visit(remaining):
        nonlocal value
        value = ordinary(value)
        require(value > 1 and value not in seen, "local stop before low")
        v = valuation_two(value)
        # All earlier dyadic ancestors, including those above R, have this form.
        require(not (v <= exponent and value >> v == seed), "prior dyadic ancestor")
        seen.add(value)
        if remaining is not None:
            require(value == remaining, "ordinary replay and formula differ")

    for expected in predicted[1:]:
        visit(expected)
    halves = 0
    while value**3 > gate**2:
        require(value % 2 == 0 and halves <= b, "expected halving to first low")
        visit(None)
        halves += 1
    require(0 < halves <= b + 1 and value == high >> halves, "wrong first low")
    require(valuation_two(value) >= 2, "descent meets ascent valuation layers")
    require((2 * value)**3 > gate**2, "low is not first")
    from_landing = landing_exponent + 2 * h - 1 + halves
    total = exponent + 2 * h - 1 + halves
    # ln(2)>2/3, so this integer lower bound suffices for ceil((ln gate)^2).
    require(from_landing <= 4 * (gate.bit_length() - 1)**2 // 9, "square-log clock")
    require(total <= deadline, "ordinary source deadline")
    return {
        "gate": name,
        "h": h,
        "b": b,
        "u": u,
        "odd_seed": seed,
        "first_landing_dyadic_exponent": landing_exponent,
        "first_high_excess_over_gate": high - gate,
        "first_high_clock_from_landing": from_landing - halves,
        "halves_to_first_low": halves,
        "valuation_at_first_low": valuation_two(value),
        "first_low_clock_from_landing": from_landing,
    }


def main():
    samples = [(f"2^{k}", 1 << k) for k in (24, 96, 256, 512, 1024, 2048)]
    samples.extend([("2^97+59", (1 << 97) + 59), ("3^100-1", 3**100 - 1)])
    rows = [check_gate(name, gate) for name, gate in samples]
    small = 1 << 32
    high = parameters(small)[-1]
    require((high - small)**10 >= small**9, "negative example unexpectedly passed")
    receipt = {
        "map": "positive ordinary 3x+1, even entries halved",
        "sampling": "one n = odd_seed * 2^(2Y-floor(log2(odd_seed))) in [4^Y,2*4^Y) per gate",
        "claim_checked": "first observed high after R=floor(Y^(5/6)), then first low at or below Y^(2/3) before reaching Y+Y^(9/10), with no early stop",
        "scope": "exact witnesses only at the listed gates; no sampling weight or asymptotic frequency is computed",
        "cases": rows,
        "strict_upper_gate_failure": {"gate": "2^32", "first_high_excess_over_gate": high - small},
    }
    output = json.dumps(receipt, indent=2) + "\n"
    Path(__file__).with_suffix(".json").write_text(output, encoding="utf-8")
    print(f"Verified {len(rows)} witnesses and one finite upper-gate failure.")


if __name__ == "__main__":
    main()
