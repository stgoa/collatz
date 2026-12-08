"""Finite, exact checks of the shortcut transfer and a logarithmic width bound."""

import json
from collections import Counter
from fractions import Fraction
from math import ceil, lcm
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def twice_transfer(row):
    """Numerators of 2 P(row) on a complete period three times as long."""
    period = len(row)
    out = [row[(2 * y) % period] for y in range(3 * period)]
    for y in range(2, 3 * period, 3):
        out[y] += 3 * row[((2 * y - 1) // 3) % period]
    return out


def positive_layers(q):
    # At time j every row has denominator 2^j. The last row is for all starts.
    layer = [[int(x == r) for x in range(q)] for r in range(q)] + [[1] * q]
    layers = []
    for j in range(10):
        period = q * 3**j
        for row in layer[:q]:
            require(len(row) == period and min(row) >= 0, "invalid positive measure")
            require(q * sum(row) == period * 2**j, "incorrect residue mass")
        require(sum(layer[-1]) == period * 2**j, "incorrect total mass")
        for cell in zip(*layer):
            require(sum(cell[:-1]) == cell[-1], "residues do not partition the law")
        layers.append(layer)
        if j < 9:
            layer = [twice_transfer(row) for row in layer]
    return layers


def coboundary(q, r, n, layers):
    period = q * 3**(n - 1)
    denominator = q * n * 2**(n - 1)
    mean = [0] * period
    corrector = [0] * (period // 3)
    for j, layer in enumerate(layers[:n]):
        scale = 2**(n - 1 - j)
        word = [scale * (q * v - total) for v, total in zip(layer[r], layer[-1])]
        for i in range(period):
            mean[i] += word[i % len(word)]
        if j < n - 1:
            for i in range(len(corrector)):
                corrector[i] += (n - 1 - j) * word[i % len(word)]
    advanced = twice_transfer(corrector)
    for y in range(period):
        b = (q * int(y % q == r) - 1) * (denominator // q)
        require(2 * (b - mean[y]) == 2 * corrector[y % len(corrector)] - advanced[y],
                "coboundary identity")
    require(sum(mean) == 0, "centered residual has a nonzero mean")
    return mean, corrector, denominator


def dyadic_endpoint(residual, denominator, norm):
    """Bound the reciprocal error before and after one complete period."""
    period = len(residual)
    early = Fraction(0)
    lower = 1
    while lower <= period:
        top = min(2 * lower, period + 1)
        shell_mass = sum(abs(residual[n % period]) for n in range(lower, top))
        early += Fraction(shell_mass, denominator * lower)
        lower *= 2
    return early + 2 * norm


def first_landing(start, cutoff):
    x, seen = start, set()
    while x > cutoff and x not in seen:
        require(len(seen) < 10000, "unresolved finite trajectory")
        seen.add(x)
        x = (3 * x + 1) // 2 if x % 2 else x // 2
    return x if x <= cutoff else None


def scalar_variation(charges):
    """Supremum of the absolute sum over all subsets of landing labels."""
    return max(sum(x for x in charges.values() if x > 0),
               -sum(x for x in charges.values() if x < 0))


def physical_check(q, r, cutoff, top, residual, corrector, denominator):
    common = lcm(*range(cutoff, top + 1))
    mass = 0
    centered, error, seen = Counter(), Counter(), set()
    for x in range(cutoff, top + 1):
        label = first_landing(x, cutoff)
        weight = common // x
        b = (q * int(x % q == r) - 1) * (denominator // q)
        centered[label] += weight * b
        error[label] += weight * (b - residual[x % len(residual)])
        seen.add(label)
        mass += weight
    sup_g = max(map(abs, corrector))
    require(scalar_variation(error) <= 16 * common * sup_g, "marked boundary error")
    p = len(residual)
    l1 = Fraction(sum(map(abs, residual)), denominator * p)
    actual = Fraction(scalar_variation(centered), denominator * mass)
    endpoint = min(dyadic_endpoint(residual, denominator, l1),
                   Fraction(2 * p * max(map(abs, residual)), denominator * cutoff))
    correction = Fraction(16 * sup_g, denominator) + endpoint
    bound = l1 + common * correction / mass
    require(actual <= bound, "physical discrepancy exceeds transfer estimate")
    return {"interval": [cutoff, top], "q": q, "r": r, "landing_labels": len(seen),
            "max_scalar_discrepancy": str(actual)}


def run():
    rows, examples = [], []
    require(twice_transfer([1, 0]) == [1] * 6, "parity coboundary")
    scalar_width = joint_width = None
    for q in (2, 3, 5):
        layers = positive_layers(q)
        for n in (4, 7, 10):
            norms, corrections = [], []
            for r in range(q):
                mean, corrector, den = coboundary(q, r, n, layers)
                norm = Fraction(sum(map(abs, mean)), den * len(mean))
                norms.append(norm)
                endpoint = dyadic_endpoint(mean, den, norm)
                correction = Fraction(16 * max(map(abs, corrector)), den) + endpoint
                corrections.append(correction)
                if n == 4 and r == 0:
                    lower, upper = {2: (3, 36), 3: (8, 65), 5: (21, 130)}[q]
                    examples.append(physical_check(q, r, lower, upper, mean, corrector, den))
                if (q, n, r) == (5, 10, 0):
                    require(norm == Fraction(5457923, 46656000), "anchor residual changed")
                    # For Y >= 1 and log(Z/Y) >= width the denominator
                    # log(Z/Y)-log(2) is larger than width-1.
                    eps = Fraction(1, 8)
                    ell = 2 + ceil(correction / (eps - norm))
                    require(norm + correction / (ell - 1) <= eps, "invalid scalar width")
                    require(ell == 18746, "scalar anchor width changed")
                    scalar_width = {"q": q, "r": r, "N": n, "scalar_epsilon": str(eps),
                                    "minimum_Y": 1, "sufficient_log_width": ell,
                                    "dyadic_residual_numerator": str(endpoint),
                                    "boundary_numerator_upper_bound": str(correction)}
            if (q, n) == (2, 10):
                eps = Fraction(1, 3)
                require(max(norms) < eps / (2 * q), "joint search threshold")
                ell = 2 + ceil(sum(corrections) / (eps - sum(norms)))
                require(ell == 994, "joint anchor width changed")
                require(sum(norms) + sum(corrections) / (ell - 1) <= eps, "joint width")
                joint_width = {"q": q, "N": n, "joint_TV_epsilon": str(eps),
                               "minimum_Y": 1, "sufficient_log_width": ell}
            rows.append({"q": q, "N": n, "period": len(mean),
                         "residual_L1_by_residue": [str(norm) for norm in norms]})
    return {"twice_P_even_mod_6": twice_transfer([1, 0]),
            "coboundary_checks": rows, "certified_scalar_width": scalar_width,
            "certified_joint_width": joint_width,
            "physical_first_landing_checks": examples}


if __name__ == "__main__":
    Path(__file__).with_suffix(".json").write_text(
        json.dumps(run(), indent=2, sort_keys=True) + "\n", encoding="utf-8")
