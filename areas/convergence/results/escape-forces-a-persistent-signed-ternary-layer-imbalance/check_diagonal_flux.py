"""Finite exact replay of the signed Syracuse layer and orbit boundary formulas."""

from fractions import Fraction
from pathlib import Path
import json


def require(condition, message):
    if not condition:
        raise ValueError(message)


def next_odd(x, d=1):
    n = 3 * x + d
    power = n & -n
    return n // power, power.bit_length() - 1


def period_weights(modulus):
    # In residues mod 3*modulus, powers of 2 repeat after 2*modulus.
    period = 2 * modulus
    for e in range(1, period + 1):
        yield e, Fraction(3 * 2 ** (period - e), 2**period - 1)


def push_density(row):
    modulus = len(row)
    target = 3 * modulus
    output = [Fraction(0)] * target
    for e, weight in period_weights(modulus):
        inverse = pow(2, -e, target)
        for x, density in enumerate(row):
            output[((3 * x + 1) * inverse) % target] += weight * density
    return output


def pull_observable(row):
    modulus = len(row)
    weights = list(period_weights(modulus))
    output = []
    for y in range(3 * modulus):
        value = Fraction(0)
        for e, weight in weights:
            numerator = (pow(2, e, 3 * modulus) * y - 1) % (3 * modulus)
            if numerator % 3 == 0:
                value += weight * row[numerator // 3]
        output.append(value)
    return output


def check_layers():
    rows = [[Fraction(1)]]
    for _ in range(4):
        old = rows[-1]
        new = push_density(old)
        m = len(old)
        require(sum(new) == 3 * m, "raw row lost its mean")
        for y in range(m):
            require(sum(new[y::m]) == 3 * old[y], "inconsistent projections")
        rows.append(new)
    signed = [Fraction(-1), Fraction(0), Fraction(1)]
    checks = 0
    for r, (row, child) in enumerate(zip(rows, rows[1:])):
        if r:
            signed = pull_observable(signed)
        for y, val in enumerate(signed):
            require(val == child[y] - row[y % len(row)], "signed jump mismatch")
            checks += 1
    require(rows[2][1] - rows[1][1] == Fraction(1, 7), "periodic raw jump")
    require(rows[1][0] - 1 == -1, "nonunit initial jump")
    return rows, checks


def check_edges(rows):
    tests = boundaries = 0
    for x in range(1, 256, 2):
        z, e = next_odd(x)
        weight = Fraction(3, 2**e)
        require(weight / z == Fraction(3, 3 * x + 1), "edge normalization")
        for t in range(-2, len(rows) - 1):
            before = rows[t][x % len(rows[t])] if t >= 0 else 0
            after = rows[t + 1][z % len(rows[t + 1])] if t >= -1 else 0
            require(after >= weight * before, "negative other-parent mass")
            if t == -1:
                require(after - weight * before == 1, "new depth-zero row")
                boundaries += 1
            tests += 1
        # Independently price the nonunit parents that contribute at t=0.
        unit_exponents = []
        nonunit_weight = Fraction(0)
        for j in range(1, 7):
            residue = pow(2, j, 9) * z % 9
            if residue in (4, 7):
                unit_exponents.append(j)
            if residue == 1:
                nonunit_weight += Fraction(3 * 2 ** (6 - j), 63)
        require(len(unit_exponents) == 2, "short unit siblings")
        require(nonunit_weight > 0, "missing positive boundary cost")
        require(nonunit_weight == pull_nonunit(z), "nonunit parent disagrees")
    return {"edge_depth_tests": tests, "depth_zero_activations": boundaries}


def pull_nonunit(z):
    # A 3-divisible integral parent appears precisely when 2^e*z == 1 mod 9.
    geometric = Fraction(0)
    for e in range(1, 13):
        if ((2**e * z - 1) % 9) == 0:
            geometric += Fraction(3, 2**e)
    return geometric / (1 - Fraction(1, 2**12))


def first_return(y, d, horizon):
    current = y
    for t in range(1, horizon + 1):
        current, _ = next_odd(current, d)
        if current == y:
            return t
    return None


def check_returns():
    controls = {}
    for d in (1, 5, 7, 13, 61):
        roots = {}
        for y in range(1, 128, 2):
            q = first_return(y, d, 64)
            if q is not None:
                require(first_return(y, d, q - 1) is None, "pre-return mask")
                require(first_return(y, d, q) == q, "return mask")
                roots[y] = q
        require(roots.get(d) == 1, "missing scaled fixed point")
        controls[str(d)] = {"sampled_periodic_roots": len(roots),
                            "observed_periods": sorted(set(roots.values()))}
    require(first_return(19, 5, 3) == 3, "missing 3x+5 cycle")
    require(first_return(5, 7, 2) == 2, "missing 3x+7 cycle")
    return controls


def main():
    rows, tests = check_layers()
    receipt = {
        "max_raw_depth": len(rows) - 1,
        "signed_residues_checked": tests,
        "raw_signed_jump_at_fixed_point_1_depth_1": "1/7",
        "signed_value_at_nonunit_3_depth_0": -1,
        "physical_shortcut_normalization": check_edges(rows),
        "odd_map_return_masks_through_64": check_returns(),
    }
    text = json.dumps(receipt, indent=2, sort_keys=True) + "\n"
    Path(__file__).with_suffix(".json").write_text(text, encoding="utf-8")
    print(text, end="")


if __name__ == "__main__":
    main()
