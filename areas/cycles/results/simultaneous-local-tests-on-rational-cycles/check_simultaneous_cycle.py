"""Build a positive rational cycle and check every phase with integer arithmetic."""
import itertools
import json
import math
import sys
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def balanced(length, weight):
    require(0 <= weight <= length, "incompatible block weight")
    return [weight * (i + 1) // length - weight * i // length for i in range(length)]


def numerator(word):
    intercept = 0
    for time, bit in enumerate(word):
        if bit:
            intercept = 3 * intercept + (1 << time)
    return intercept


def local_part(value, primes):
    part = 1
    for prime in primes:
        while value % prime == 0:
            value //= prime
            part *= prime
    return part


def make_word(length, weight, depth, modulus, plus):
    blocks = []
    slots = []
    factors = list(itertools.product((0, 1), repeat=depth))
    for index, left in enumerate(range(0, length, 4 * depth)):
        right = min(left + 4 * depth, length)
        required = (weight * right) // length - (weight * left) // length
        if index == 0:
            prefix = [0, 1]
        elif index <= len(factors):
            prefix = list(factors[index - 1])
        elif index <= len(factors) + modulus - 1:
            prefix = [0, 1]
            slots.append(left)
        else:
            prefix = []
        blocks.extend(prefix + balanced(right - left - len(prefix), required - sum(prefix)))
    require(len(slots) == modulus - 1, "insufficient switch slots")
    start = numerator(blocks) % modulus
    delta = pow(3, weight - 1, modulus)
    target = pow(2, length, modulus) * delta * pow(plus, -1, modulus) % modulus
    reachable = {start: ()}
    for slot in slots:
        # Replacing 01 by 10 subtracts one fixed, invertible contribution.
        change = -(1 << slot) * pow(3, sum(blocks[slot + 2:]), modulus) % modulus
        require(math.gcd(change, modulus) == 1, "switch is a nonunit")
        for residue, chosen in list(reachable.items()):
            reachable.setdefault((residue + change) % modulus, chosen + (slot,))
    require(len(reachable) == modulus, "not all local residues reachable")
    for slot in reachable[target]:
        blocks[slot:slot + 2] = [1, 0]
    require(numerator(blocks) % modulus == target, "requested residue was lost")
    return blocks + [1, 0] + blocks[2:]


def main():
    half, grade, depth, bound = 13450, 8486, 3, 7
    low, high = 1 << half, 3**grade
    require(high**2 < low**2 < 3 * high**2, "doubled critical grade")
    period = 2 * half
    determinant = low**2 - high**2
    target_modulus = local_part(determinant, (5, 7))
    require(target_modulus == 35, "unreduced local prime powers")
    word = make_word(half, grade, depth, target_modulus, low + high)
    require(sum(word) == 2 * grade, "incorrect grade")
    require(sum(a != b for a, b in zip(word, word[half:] + word[:half])) == 4,
            "half-turn disagreement count")
    extended_word = word + word[:depth]
    factors = {tuple(extended_word[i:i + depth]) for i in range(period)}
    require(len(factors) == 2**depth, "incomplete factor language")
    first = numerator(word)
    divisor = math.gcd(first, determinant)
    den = determinant // divisor
    require(den % (low + high) == 0, "global divisor missing")
    require(divisor % target_modulus == 0 and math.gcd(den, math.lcm(*range(1, bound + 1))) == 1,
            "incomplete local cancellation")
    # Work with the reduced odd denominator at every phase.
    first //= divisor
    current = first
    local_test = math.lcm(*range(1, bound + 1))
    precision = local_test << depth
    den_inverse = pow(den, -1, precision)
    low_num = current
    high_num = current
    error_ppm = 0
    for time, bit in enumerate(word):
        require(current % 2 == bit, "parity word differs at phase")
        low_num = min(low_num, current)
        high_num = max(high_num, current)
        residue = current * den_inverse % precision
        multiple = (2 * (current - residue * den) + precision * den) // (2 * precision * den)
        shadow = residue + precision * multiple
        if shadow <= 0:
            shadow += precision
        require(shadow > 0 and abs(shadow * den - current) <= precision * den,
                "integer patch nearest positive class")
        rational_num = current
        multiplier = 1
        for local in range(depth + 1):
            difference = abs(den * shadow - rational_num)
            require(difference % local_test == 0, "local congruence")
            if local == 0:
                first_difference = difference
                error_ppm = max(error_ppm, (difference * 10**6 + rational_num - 1) // rational_num)
            require((difference << local) == first_difference * multiplier, "affine shadow difference")
            require((rational_num << local) >= current * multiplier, "affine intercept negative")
            if local < depth:
                require(shadow % 2 == rational_num % 2, "unmatched parity")
                if shadow % 2:
                    multiplier *= 3
                    shadow = (3 * shadow + 1) // 2
                    rational_num = (3 * rational_num + den) // 2
                else:
                    shadow //= 2
                    rational_num //= 2
        current = ((3 * current + den) if bit else current) // 2
        require(current != first or time == period - 1, "early period")
    require(current == first, "cycle did not close")
    require(period * error_ppm**3 < 10**18, "shadow error exceeds inverse cube root of period")
    controls = {}
    for parameter in (1, 5, 7, 13, 61):
        scaled = first * parameter
        fixed = scaled
        for bit in word:
            require(scaled % 2 == bit, "scaled control parity")
            scaled = ((3 * scaled + parameter * den) if bit else scaled) // 2
        require(scaled == fixed and den // math.gcd(den, parameter) > 1, "scaled control")
        controls[str(parameter)] = (den // math.gcd(den, parameter)).bit_length()
    result = {"shortcut_period": period, "odd_departures": sum(word), "factor_length": depth,
              "distinct_factors": len(factors), "local_test_modulus": local_test,
              "full_tested_odd_primary_part": target_modulus, "plus_factor_bits": (low + high).bit_length(),
              "reduced_denominator_bits": den.bit_length(), "floor_minimum": low_num // den,
              "ceiling_maximum": (high_num + den - 1) // den, "integer_patches": period,
              "ceiling_maximum_relative_error_ppm": error_ppm,
              "scaled_control_denominator_bits": controls}
    receipt = Path(__file__).with_suffix(".json")
    encoded = json.dumps(result, indent=2, sort_keys=True) + "\n"
    if sys.argv[1:] == ["--write"]:
        receipt.write_text(encoded)
    else:
        require(receipt.read_text() == encoded, "receipt differs")
    print(encoded, end="")


if __name__ == "__main__":
    main()
