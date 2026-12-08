"""Replay the native bridge and congruence identities of finite mesh samples."""

import json
from math import gcd, lcm
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def order(base, modulus):
    if modulus == 1:
        return 1
    require(gcd(base, modulus) == 1, "multiplicative order of a nonunit")
    value = base % modulus
    length = 1
    while value != 1:
        value = (value * base) % modulus
        length += 1
    return length


def ternary_parts(n):
    exponent = 0
    while n % 3 == 0:
        n //= 3
        exponent += 1
    return exponent, n


def exact_div(n, d):
    quotient, remainder = divmod(n, d)
    require(remainder == 0, "expected integral quotient")
    return quotient


def stable_color(s):
    # Solve 3^m = 0 mod 3^e, 1 mod q using CRT, without choosing m.
    length = order(2, s)
    e, q = ternary_parts(length)
    exponent = 0 if q == 1 else 3**e * pow(3**e, -1, q)
    return (2 * (pow(2, exponent, s) + 1) * pow(3, -1, s)) % s


def planted_residue(A, P, m, r, j, modulus):
    # Substitute v0, vr and z in w+1 and lift modulo every denominator
    # at once. This calculation divides by 3-adic factors as integers.
    denominator = 3 ** (A + r + 2)
    lifted = modulus * denominator
    power = pow(2, P*j, lifted)
    term = pow(2, r + 1, lifted) * (pow(2, 3**m, lifted) + 1)
    numerator = pow(2, A + 1, lifted) * (
        power * term + (1 - power) * 3 ** (r + 1)
    )
    return (exact_div(numerator % lifted, denominator) - 1) % modulus


def finite_stages():
    # j samples finite instantiations of the identities. Choosing close
    # consecutive heights from a dense logarithmic mesh is a separate step.
    stages = [(3, 2, 35), (4, 3, 665), (5, 4, 43225), (6, 5, 2636725)]
    probes = (5, 7, 13, 19, 25, 35, 61, 175, 665, 43225, 2636725)
    rows = []
    previous = None
    last_m = 0
    within = across = phase_tests = 0
    for stage, (A, d, s) in enumerate(stages):
        g = order(3 * pow(2, -1, s), s)
        e, q = ternary_parts(order(2, s))
        period = order(3, q)
        phases = [(-i-A-1) % g for i in range(4*stage, 4*stage+4)]
        minimum = max(last_m + 1, e, max(phases) + A + d + 3)
        m = ((minimum + period - 1) // period) * period
        last_m = m
        P = lcm(order(2, s), 2 * 3 ** (A + d + 1))
        modulus = 2 ** (A+1) * 3**d * s
        residues = []
        for offset, r in enumerate(phases):
            i = 4*stage + offset
            j = 3 + 2*offset
            w = planted_residue(A, P, m, r, j, modulus)
            require((w+1) % (2 ** (A+1) * 3**d) == 0, "dyadic/ternary residue")
            for small in probes:
                if s % small:
                    continue
                color = stable_color(small)
                v0plus = (2 * (pow(2, 3**m, small) + 1) * pow(3, -1, small)) % small
                require(v0plus == color, "unstable v0")
                phase = pow(2 * pow(3, -1, small), A+1+r, small)
                expected = pow(3 * pow(2, -1, small), i, small)
                require((w+1) % small == phase * v0plus % small, "wrong phase")
                require((w+1) % small == expected * color % small, "wrong index")
                phase_tests += 1
            if previous:
                old_w, old_modulus, old_stage = previous
                require(modulus % old_modulus == 0, "nonnested precision")
                require((2*w-3*old_w-1) % old_modulus == 0, "output incongruence")
                if old_stage == stage:
                    within += 1
                else:
                    across += 1
            previous = (w, modulus, stage)
            residues.append(w)
        rows.append({"A": A, "d": d, "s": s, "P": P, "m": m, "r": phases,
                     "j": [3, 5, 7, 9], "w_mod_2pow3pow_s": residues})
    require(stable_color(19) == 0, "missing noninvertible color control")
    return {"stages": rows, "phase_tests": phase_tests, "within_stage_edges": within,
            "stage_joins": across, "stable_v0_plus_1_mod_19": stable_color(19)}


def exact_bridges():
    # Materialize the integers in a small separate sample. Follow the true
    # ordinary steps implicitly by counting the exact post-odd halvings.
    rows = []
    for A, r, j in [(1, 0, 1), (2, 1, 2), (3, 2, 1)]:
        d = 1
        m = r+A+d+3
        P = 2 * 3 ** (A+d+1)
        h = 1 + 3**m
        v0 = exact_div(2**h-1, 3)
        vr = exact_div(2**r * (v0+1), 3**r) - 1
        z = exact_div(2**(1+P*j)*vr-1, 3)
        w = exact_div(2**A*(z+1), 3**A)-1
        require(w > v0 > 1, "candidate too small")
        for modulus in (16, 27, 35, 16*27*35):
            require(w % modulus == planted_residue(A, P, m, r, j, modulus),
                    "lifted formula disagrees with uncompressed integer")
        site = w
        exponents = []
        for _ in range(A + r + 2):
            require(site % 6 == 5, "wrong native preterminal odd residue")
            image = 3*site+1
            e = (image & -image).bit_length()-1
            site = image >> e
            exponents.append(e)
        require(site == 1, "missed native terminal")
        require(exponents == [1]*A + [1+P*j] + [1]*r + [h], "wrong valuation word")
        rows.append({"A": A, "r": r, "j": j, "m": m, "P": P,
                     "w_bits": w.bit_length(), "native_valuation_word_to_1": exponents})
    return rows


def main():
    receipt = {"scope": "Finite residue transitions and separate exact native bridges",
               "modular_candidates": finite_stages(), "integer_bridges": exact_bridges()}
    output = json.dumps(receipt, indent=2) + "\n"
    Path(__file__).with_suffix(".json").write_text(output, encoding="utf-8")
    print(output, end="")


if __name__ == "__main__":
    main()
