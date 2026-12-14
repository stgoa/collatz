"""Check finite arithmetic identities in the equal-budget Thue--Morse source bound."""

import argparse
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
import json
from math import factorial, gcd
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def valuation(number):
    """Binary valuation of a nonzero rational."""
    def order(n):
        n = abs(n)
        return (n & -n).bit_length() - 1
    require(number != 0, "a nonzero rational was expected")
    return order(number.numerator) - order(number.denominator)


def sign(index):
    return (-1)**bin(index).count("1")


def series(length, argument):
    result = Fraction(0)
    for i in reversed(range(length)):
        result = result * argument + sign(i)
    return result


def auxiliary(z, y):
    return (1 + z) * y - 1 + 2 * z**2


def affine(word, b):
    multiplier, offset, denominator = 1, 0, 1
    for bit in word:
        if bit == "1":
            multiplier = 3 * multiplier
            offset = 3 * offset + b * denominator
        denominator *= 2
    return multiplier, offset, denominator


def replay(x, b, word):
    for bit in word:
        require(x.denominator % 2 == 1 and x.numerator % 2 == int(bit), "wrong rational parity")
        x = (3 * x + b) / 2 if bit == "1" else x / 2
    return x


def source_for(word, b, denominator, negative=False):
    a, c, h = affine(word, b)
    residue = (-denominator * c * pow(a, -1, h)) % h
    return Fraction(residue - h if negative else residue + h, denominator)


def height(x):
    return max(abs(x.numerator), x.denominator)


def check_source(first, second, b, count, x, counters):
    width = len(first)
    a, first_c, h = affine(first, b)
    second_a, second_c, second_h = affine(second, b)
    require((a, h) == (second_a, second_h) and first_c != second_c, "invalid block pair")
    word = "".join(first if sign(i) == 1 else second for i in range(count))
    endpoint = replay(x, b, word)
    q = Fraction(h, a)
    delta = first_c - second_c
    intercept_sum = first_c + second_c
    r = -a * (2 * (a - h) * x + intercept_sum) / ((a - h) * delta)
    tail = -a * (2 * (a - h) * endpoint + intercept_sum) / ((a - h) * delta)
    truncated = series(count, q)
    require(r - truncated == q**count * tail, "rational inverse-series tail differs")
    if r != truncated:
        require(valuation(r - truncated) >= width * count - valuation(delta),
                "source precision bound failed")
    scale = 1
    while 12 * scale <= count - 4:
        scale *= 2
    require(6 * scale <= count - 4, "sample too short for this scale")
    dilation = Fraction(1)
    integer_product = 1
    factor = 1
    while factor < scale:
        dilation *= 1 - q**factor
        integer_product *= a**factor - h**factor
        factor *= 2
    require(dilation == Fraction(integer_product, a**(scale - 1)) and valuation(dilation) == 0,
            "dilated Mahler product differs")
    z = q**scale
    value = auxiliary(z, r / dilation)
    expected_order = 1 + 6 * width * scale
    require(valuation(auxiliary(z, series(12, z))) == expected_order, "wrong leading coefficient")
    require(valuation(value) == expected_order, "source evaluation lost the leading term")
    cleared = value * a**(2 * scale) * r.denominator * integer_product
    require(cleared.denominator == 1, "clearing factor is insufficient")
    require(2 * h**(6 * scale) <= abs(cleared)
            <= 4 * height(r) * max(a, h)**(3 * scale), "integer height sandwich failed")
    exponent = width * (count - 35)
    require(Fraction(4, 3)**exponent <= (5 * (b + 1) * height(x))**4,
            "final source-height estimate failed")
    counters["source_evaluations"] += 1
    counters["nonintegral_sources"] += x.denominator != 1
    counters["negative_sources"] += x < 0
    counters["expanding_evaluations"] += a > h
    counters["contracting_evaluations"] += a < h


def check_pullback(first, second, b, count, start, counters):
    width = len(first)
    correct = "".join(first if sign(i) == 1 else second for i in range(count))
    cut = width * start
    # Alter parity bits at nonaligned places and allow their odd population to change.
    damaged = "".join(str(1 - int(bit)) if i % 3 == 0 else bit
                      for i, bit in enumerate(correct[:cut])) + correct[cut:]
    require(damaged != correct, "prefix was not damaged")
    x = source_for(damaged, b, 1)
    at_cut = replay(x, b, damaged[:cut])
    endpoint = replay(at_cut, b, damaged[cut:])
    a, c, h = affine(correct[:cut], b)
    virtual = (h * at_cut - c) / a
    require(virtual != x and replay(virtual, b, correct[:cut]) == at_cut,
            "rational pullback did not restore the reference prefix")
    require(replay(virtual, b, correct) == endpoint, "restored suffix or endpoint differs")
    require(height(virtual) <= 3**cut * (x + b), "pullback charged too much initial height")
    check_source(first, second, b, count, virtual, counters)
    counters["damaged_prefix_pullbacks"] += 1
    counters["nonintegral_pullbacks"] += virtual.denominator != 1


def shifted_auxiliaries():
    """Enumerate every potential 32-sign tail from two adjacent dyadic blocks."""
    base = tuple(sign(i) for i in range(32))
    factors = set()
    for left, right in product((-1, 1), repeat=2):
        pair = tuple(left * t for t in base) + tuple(right * t for t in base)
        for start in range(32):
            factors.add(pair[start:start + 32])
    witnesses = {}
    orders = Counter()
    for factor in sorted(factors):
        candidates = []
        for u, v in combinations(range(4), 2):
            for sigma in (-1, 1):
                # B(z) F(z), with the first four coefficients subtracted off.
                order = next((i for i in range(4, 32) if factor[i - u] + sigma * factor[i - v]), None)
                if order is not None and 7 <= order <= 10:
                    require(abs(factor[order - u] + sigma * factor[order - v]) == 2,
                            "incorrect leading coefficient in shifted auxiliary")
                    candidates.append((order, u, v, sigma))
        require(candidates, "no two-term witness for a 32-sign tail")
        witness = min(candidates)
        witnesses[factor] = witness
        orders[witness[0]] += 1
    require(len(witnesses) == 94 and max(orders) == 10, "unexpected finite tail coverage")
    return witnesses, dict(orders)


def check_shifted_sources(witnesses, counters):
    for first, second in (("10", "01"), ("11101111", "11111110")):
        width = len(first)
        for b in (1, 5, 7, 13, 61):
            a, first_c, denominator = affine(first, b)
            _, second_c, _ = affine(second, b)
            q = Fraction(denominator, a)
            for phase in (1, 13, 32, 97):
                for count in (72, 150):
                    scale = 1
                    while 22 * scale <= count - 4:
                        scale *= 2
                    skip = (-phase) % scale
                    tail = (phase + skip) // scale
                    factor = tuple(sign(tail + i) for i in range(32))
                    order, u, v, sigma = witnesses[factor]
                    word = "".join(first if sign(phase + i) == 1 else second for i in range(count))
                    x = source_for(word, b, 5, negative=phase % 2 == 1)
                    aligned = replay(x, b, word[:width * skip])
                    replay(aligned, b, word[width * skip:])
                    numerator = -a * (2 * (a - denominator) * aligned + first_c + second_c)
                    source = numerator / ((a - denominator) * (first_c - second_c))
                    dilation = series(scale, q)
                    z = q**scale
                    low = sum((factor[i - u] if i >= u else 0) * z**i
                              for i in range(4))
                    low += sigma * sum((factor[i - v] if i >= v else 0) * z**i
                                       for i in range(4))
                    value = (z**u + sigma * z**v) * source / dilation - low
                    require(valuation(value) == 1 + width * scale * order,
                            "arbitrary-phase source evaluation lost its leading term")
                    counters["shifted_source_evaluations"] += 1
                    counters["shifted_sources_requiring_alignment"] += skip > 0


def integer_auxiliary(signs):
    """A primitive integer kernel vector for the first 15 coefficient equations."""
    rows = [[Fraction(int(i == j)) for j in range(8)]
            + [Fraction(signs[i-j] if j <= i else 0) for j in range(8)] for i in range(15)]
    pivots = []
    for column in range(16):
        r = len(pivots)
        row = next((j for j in range(r, 15) if rows[j][column]), None)
        if row is None:
            continue
        rows[r], rows[row] = rows[row], rows[r]
        leading = rows[r][column]
        rows[r] = [v / leading for v in rows[r]]
        for j in range(15):
            if j != r and rows[j][column]:
                scale = rows[j][column]
                rows[j] = [v - scale * w for v, w in zip(rows[j], rows[r])]
        pivots.append(column)
    free = next(j for j in range(16) if j not in pivots)
    vector = [Fraction(int(j == free)) for j in range(16)]
    for r, column in enumerate(pivots):
        vector[column] = -rows[r][free]
    common = 1
    for v in vector:
        common = common * v.denominator // gcd(common, v.denominator)
    ints = [int(v * common) for v in vector]
    divisor = 0
    for value in ints:
        divisor = gcd(divisor, value)
    result = [value // divisor for value in ints]
    require(any(result[8:]) and max(map(abs, result)) <= factorial(15), "kernel size bound failed")
    return result[:8], result[8:]


def polynomial(coefficients, argument):
    result = Fraction(0)
    for coefficient in reversed(coefficients):
        result = result * argument + coefficient
    return result


def check_umbrella(counters):
    require(8 * factorial(15) < 2**44 and 32 * factorial(15) < 2**48, "minor constants differ")
    require(2**16 > 3**10 and 2**487 > 3**254, "multiplicative gains differ")
    states = [1]
    for _ in range(511):
        states.append((1664525 * states[-1] + 1013904223) % 2**32)
    samples = (
        ("thue_morse", tuple(sign(i) for i in range(512))),
        ("scrambled", tuple(1 if z < 2**31 else -1 for z in states)),
        ("late_change", (1,) * 508 + (-1,) * 4),
        ("alternating", (1, -1) * 256),
        ("constant_cycle", (1,) * 512),
    )
    outcomes = {}
    for n, (name, signs) in enumerate(samples):
        width = (48, 50, 52, 54, 56)[n]
        b = (1, 5, 7, 13, 61)[n]
        first = "10" * (width // 2)
        if n in (0, 2):
            first = "1" * (width - 1) + "0"
        second = first[1:] + first[:1]
        leading_bits = ("00101" * width)[:width - 1 - n]
        a, plus, denominator = affine(first, b)
        _, minus, _ = affine(second, b)
        offsets = [0]
        for i, s in enumerate(signs):
            c = plus if s == 1 else minus
            offsets.append(a * offsets[-1] + (c << (width * i)))
        endpoint = (Fraction(-plus, a - denominator) if name == "constant_cycle"
                    else Fraction((-1)**n * 7, 5))
        y = (denominator**512 * endpoint - offsets[-1]) / a**512
        before, leading_c, leading_den = affine(leading_bits, b)
        x = (leading_den * y - leading_c) / before
        require(x.denominator % 2 == 1 and replay(x, b, leading_bits) == y, "leading alignment failed")
        require(height(y) * 2**len(leading_bits)
                <= (b + 1) * 3**len(leading_bits) * height(x), "leading height cost failed")
        p0, p1 = integer_auxiliary(signs)
        coefficients = [(p0[i] if i < 8 else 0)
                        + sum(p1[j] * signs[i-j] for j in range(min(7, i) + 1))
                        for i in range(509)]
        require(not any(coefficients[:15]), "kernel missed an initial coefficient")
        order = next((i for i in range(15, 509) if coefficients[i]), None)
        if order is not None:
            lead = coefficients[order]
            require(abs(lead) < 2**44, "leading coefficient exceeds its height bound")
            source = -a * (2 * (a - denominator) * y + plus + minus) / ((a - denominator) * (plus - minus))
            q = Fraction(denominator, a)
            value = polynomial(p0, q) + polynomial(p1, q) * source
            require(valuation(value) == width * order + valuation(lead), "512-block leading term differs")
            require(abs(value.numerator) <= 16 * factorial(15) * height(source) * max(a, denominator)**7,
                    "512-block numerator is too large")
            outcomes[name] = {"order": order, "leading_coefficient": lead}
        else:
            seen = {}
            repeated = None
            for j in range(8, 137):
                state = signs[j-7:j]
                if state in seen:
                    repeated = (seen[state], j)
                    break
                seen[state] = j
            require(repeated is not None, "no duplicate seven-sign state")
            i, j = repeated
            period = j - i
            length = period * ((502 - i) // period)
            require(length >= 503 - j >= 367 and signs[i:i+length] == signs[i:j] * (length // period),
                    "periodic fallback length differs")
            period_word = "".join(first if s == 1 else second for s in signs[i:j])
            multiplier, constant, den = affine(period_word, b)
            start = (a**i * y + offsets[i]) / denominator**i
            center = (multiplier - den) * start + constant
            if center:
                require(center.numerator % (1 << (width * length)) == 0,
                        "periodic fallback lost its divisor")
            else:
                require(replay(start, b, period_word) == start, "fixed-center exception is false")
            outcomes[name] = {"period": period, "repeated_blocks": length, "fixed_point": center == 0}
        if name != "constant_cycle":
            require(2**(16 * width) <= 3**(10 * width) * 2**48 * (b + 1)**2 * height(x),
                    "final umbrella bound failed")
        counters["umbrella_cases"] += 1
    require(outcomes["constant_cycle"]["fixed_point"] and not outcomes["alternating"]["fixed_point"],
            "both periodic alternatives must be tested")
    return outcomes


def audit():
    coeffs = [sign(i) + (sign(i - 1) if i else -1) + (2 if i == 2 else 0)
              for i in range(32)]
    require(coeffs[:7] == [0, 0, 0, 0, 0, 0, 2] and all(c % 2 == 0 for c in coeffs),
            "incorrect auxiliary coefficients")
    require(2**62 > 3**39, "explicit rational bound failed")
    counters = Counter()
    umbrella = check_umbrella(counters)
    witnesses, orders = shifted_auxiliaries()
    check_shifted_sources(witnesses, counters)
    templates = (("10", "01"), ("110", "101"), ("0100", "0001"),
                 ("11101111", "11111110"))
    for first, second in templates:
        for b in (1, 5, 7, 13, 61):
            for count in (32, 72, 120):
                word = "".join(first if sign(i) == 1 else second for i in range(count))
                for denominator, negative in ((1, False), (5, True), (7, False)):
                    check_source(first, second, b, count, source_for(word, b, denominator, negative), counters)
                for start in (2, count // 3):
                    check_pullback(first, second, b, count, start, counters)
    require(all(value > 0 for value in counters.values()), "unused audit category")
    return {"additives": [1, 5, 7, 13, 61], "block_pairs": templates, "counts": dict(counters),
            "all_phase_factors": len(witnesses), "shifted_auxiliary_orders": orders,
            "maximum_shifted_order": max(orders),
            "two_template_umbrella": umbrella,
            "prefix_lengths_in_blocks": [32, 72, 120], "auxiliary_coefficients": coeffs,
            "two_to_62_minus_three_to_39": 2**62 - 3**39}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    output = json.dumps(audit(), indent=2, sort_keys=True) + "\n"
    source = Path(__file__).resolve()
    if source.name == "check_automatic_prefix.py":
        receipt = source.with_suffix(".json")
        if args.check:
            require(receipt.read_text(encoding="utf-8") == output, "receipt differs")
        else:
            receipt.write_text(output, encoding="utf-8")
    print(output, end="")


if __name__ == "__main__":
    main()
