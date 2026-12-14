"""Replay finite cases of the half-height record and octave bounds."""

import argparse
import json
from fractions import Fraction
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def odd_step(site):
    numerator = 3 * site + 1
    return numerator // (numerator & -numerator)


def phase_gain(index):
    power = 3**index
    return Fraction(power, 1 << (power.bit_length() - 1))


def extremal_block(cap):
    gains = [Fraction(1)]
    for j in range(1, 251):
        phase = phase_gain(j)
        if phase * cap < 2:
            gains.append(phase)
            break
        gains.append(phase / 2)
    else:
        raise ValueError("return beyond the finite test range")
    word = []
    for left, right in zip(gains, gains[1:]):
        divisor = 3 * left / right
        require(divisor in (2, 4), "invalid block exponent")
        word.append(divisor.numerator.bit_length() - 1)
    return word, gains[-1]


def enumerate_first_gains(cap, horizon):
    active = [Fraction(1)]
    gains = []
    for gap in range(1, horizon + 1):
        survivors = []
        for current in active:
            for divisor in (2, 4):
                candidate = 3 * current / divisor
                if candidate > 1:
                    gains.append((gap, candidate))
                elif candidate * cap >= 1:
                    survivors.append(candidate)
        active = survivors
    require(not active, "path stayed inside the drawdown band too long")
    return gains


def terminal_residue(word):
    intercept = 0
    weight = 0
    for exponent in word:
        intercept = 3 * intercept + (1 << weight)
        weight += exponent
    modulus = 3 ** len(word)
    return intercept * pow(1 << weight, -1, modulus) % modulus, modulus


def realize(word, end_at_one):
    residue, modulus = terminal_residue(word)
    if end_at_one:
        target = (1 + 3 * residue) % (3 * modulus)
        exponent = next(
            j for j in range(1, modulus + 1) if pow(4, j, 3 * modulus) == target
        )
        endpoint = (4 ** (exponent + modulus) - 1) // 3
    else:
        endpoint = residue + modulus * (2**32 + (1 - residue % 2))
    path = [endpoint]
    for exponent in reversed(word):
        numerator = (path[-1] << exponent) - 1
        site, remainder = divmod(numerator, 3)
        require(remainder == 0 and site > 1 and site % 2 == 1, "invalid inverse")
        require(odd_step(site) == path[-1], "forward replay failed")
        path.append(site)
    if end_at_one:
        require(odd_step(endpoint) == 1, "final step missed one")
    return path[::-1]


def check_returns():
    caps = [Fraction(a, b) for a, b in
            ((1, 1), (4, 3), (3, 2), (16, 9), (19, 10), (4096, 2187))]
    rows = []
    for cap in caps:
        word, gain = extremal_block(cap)
        q = len(word)
        candidates = enumerate_first_gains(cap, q)
        require((q, gain) in candidates, "extremal record missing")
        require(all(value >= gain for _, value in candidates), "smaller first gain")
        copies = 3
        paths = [realize(word * copies, False)]
        if q <= 7:
            paths.append(realize(word, True))
        for path in paths:
            record = path[0]
            dates = []
            for time, site in enumerate(path[1:], 1):
                if site > record:
                    require(Fraction(site, record) > gain, "affine gain too small")
                    dates.append(time)
                    record = site
                require(Fraction(record, site) <= cap, "drawdown beyond cap")
            require(dates == list(range(q, len(path), q)), "unexpected record dates")
        rows.append({"drawdown_cap": str(cap), "q": q,
                     "homogeneous_gain": str(gain), "word": word})
    return rows


def check_octaves():
    count = 0
    longest = 0
    for start in range(3, 6000, 2):
        seen = {start}
        low = high = current = start
        while True:
            current = odd_step(current)
            low = min(low, current)
            high = max(high, current)
            if current in seen or high >= 2 * low:
                break
            seen.add(current)
            k = 0
            while 3**k < low:
                k += 1
            steps = len(seen) - 1
            require(steps <= 2*k, "octave duration violated")
            count += 1
            longest = max(longest, steps)
    return {"odd_starts_below": 6000, "distinct_prefixes_tested": count,
            "longest_internal_steps": longest}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="verify the saved receipt")
    args = parser.parse_args()
    report = {"record_returns": check_returns(), "physical_octaves": check_octaves()}
    data = json.dumps(report, indent=2) + "\n"
    receipt = Path(__file__).with_suffix(".json")
    if args.check:
        require(receipt.read_text() == data, "receipt differs from replay")
    else:
        receipt.write_text(data)
    print(data, end="")


if __name__ == "__main__":
    main()
