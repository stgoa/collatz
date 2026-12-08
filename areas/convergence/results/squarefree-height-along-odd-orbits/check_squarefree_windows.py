"""Check affine odd-site products and a sharp two-site Pell family."""
import json
import sys
from fractions import Fraction
from math import isqrt, prod
from pathlib import Path


def check(condition, message):
    if not condition:
        raise ValueError(message)


def squarefree_part(value):
    kernel = 1
    prime = 2
    while prime * prime <= value:
        odd_exponent = False
        while value % prime == 0:
            value //= prime
            odd_exponent = not odd_exponent
        if odd_exponent:
            kernel *= prime
        prime = 3 if prime == 2 else prime + 2
    return kernel * value


def check_cylinders(parameter, width):
    words = set()
    cubic_windows = 0
    nontrivial_twists = 0
    for residue in range(2**width):
        start = 2**width + residue
        state = start
        slope = 1
        intercept = 0
        roots = []
        sites = []
        times = []
        values = []
        word = 0
        for time in range(width):
            value = slope * start + intercept
            check(value == 2**time * state, "affine evaluation")
            if state % 2:
                word += 2**time
                roots.append(Fraction(-intercept, slope))
                sites.append(state)
                times.append(time)
                values.append(value)
                state = (3 * state + parameter) // 2
                slope *= 3
                intercept = 3 * intercept + parameter * 2**time
            else:
                state //= 2
        words.add(word)
        check(all(a > b for a, b in zip(roots, roots[1:])), "root separation")
        value = prod(values)
        check(value == 2**sum(times) * prod(sites), "product on native sites")
        kernels = prod(squarefree_part(site) for site in sites)
        twist = 2**(sum(times) % 2) * squarefree_part(kernels)
        check(twist <= 2 * kernels, "product squarefree cap")
        quotient, remainder = divmod(value, twist)
        check(remainder == 0 and isqrt(quotient)**2 == quotient, "integral point")
        cubic_windows += len(sites) >= 3
        nontrivial_twists += twist > 1
    check(len(words) == 2**width, "parity cylinder bijection")
    return {"cylinders": len(words), "at_least_three_odd_sites": cubic_windows,
            "twist_above_one": nontrivial_twists}


def check_pell(parameter, count):
    p, q = 2, 1
    first_distinct = None
    for index in range(count):
        check(p*p - 3*q*q == 1 and p % 4 == 2 and q % 2 == 1, "Pell identity")
        start = parameter * q*q
        even = (3 * start + parameter) // 2
        later = parameter * (p//2)**2
        check(even % 2 == 0 and even//2 == later and later % 2 == 1, "shortcut clock")
        if index == 1:
            first_distinct = [start, even, later]
        p, q = 7*p + 12*q, 4*p + 7*q
    return {"checked_pairs": count, "first_distinct_pair_in_shortcut_time": first_distinct}


def main():
    width = 8
    rows = {str(b): {"affine": check_cylinders(b, width), "pell": check_pell(b, 12)}
            for b in (1, 5, 7, 13, 61)}
    result = {"window_shortcut_departures": width, "control_maps": rows}
    encoded = json.dumps(result, indent=2, sort_keys=True) + "\n"
    receipt = Path(__file__).with_suffix(".json")
    if sys.argv[1:] == ["--write"]:
        receipt.write_text(encoded)
    else:
        check(receipt.read_text() == encoded, "receipt differs")
    print(encoded, end="")


if __name__ == "__main__":
    main()
