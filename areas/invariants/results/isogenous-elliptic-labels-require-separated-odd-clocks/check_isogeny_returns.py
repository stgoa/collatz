"""Exact level-2 return checks for genuine positive odd 3x+d words."""

from fractions import Fraction
from math import comb, lcm
from pathlib import Path
import json


# Coefficients of the classical modular polynomial in Sutherland's table:
# https://math.mit.edu/~drew/ClassicalModPolys.html
PHI2 = {
    (3, 0): 1, (0, 3): 1, (2, 2): -1, (2, 1): 1488, (1, 2): 1488,
    (2, 0): -162000, (0, 2): -162000, (1, 1): 40773375,
    (1, 0): 8748000000, (0, 1): 8748000000, (0, 0): -157464000000000,
}


def check(ok, reason):
    if not ok:
        raise ValueError(reason)


def phi2(x, y):
    return sum(c * x**i * y**j for (i, j), c in PHI2.items())


def curve_j(a, b):
    """For Y^2 = X^3 + aX^2 + bX, return c4^3 / discriminant."""
    return Fraction((16 * (a*a - 3*b))**3, 16 * b*b * (a*a - 4*b))


def quotient_check():
    # Quotient by (0,0): (X,Y) maps to (X+a+b/X, Y(1-b/X^2)).
    # The quotient coefficients are -2a and a^2-4b.
    count = 0
    for a in range(-3, 4):
        for b in range(-4, 5):
            if b and a*a != 4*b:
                check(phi2(curve_j(a, b), curve_j(-2*a, a*a - 4*b)) == 0,
                      "modular polynomial disagrees with rational 2-isogeny")
                count += 1
    return count


def specialize(slope, offset, den, A, C, D):
    """Coefficients of den^3(den D)^3 Phi2(J(X), J((AX+C)/D))."""
    poly = [0] * 5
    a, b = slope * A, slope * C + offset * D
    for (i, j), c in PHI2.items():
        factor = c * den**(3-i) * (den*D)**(3-j)
        for l in range(i+1):
            left = comb(i, l) * slope**l * offset**(i-l)
            for r in range(j+1):
                right = comb(j, r) * a**r * b**(j-r)
                poly[l+r] += factor * left * right
    check(poly[-1] != 0, "specialized polynomial lost its quartic term")
    return poly


def eval_poly(poly, x):
    value = 0
    for c in reversed(poly):
        value = value*x + c
    return value


def run_map(d, slope, offset, den):
    polynomials = {}
    equal_count = 0
    level_two_hits = []
    count = 0
    for x in range(1, 128, 2):
        y = x
        A, C, D = 1, 0, 1
        jx = Fraction(slope*x + offset, den)
        for t in range(1, 9):
            v = 3*y + d
            divisor = v & -v
            y = v // divisor
            A, C, D = 3*A, 3*C + d*D, D*divisor
            check(D*y == A*x+C and D*y <= x*(3+d)**t, "affine word mismatch")
            key = (A, C, D)
            if key not in polynomials:
                polynomials[key] = specialize(slope, offset, den, A, C, D)
            poly = polynomials[key]
            jy = Fraction(slope*y + offset, den)
            raw = phi2(jx, jy)
            check(eval_poly(poly, x) == raw * den**3 * (den*D)**3,
                  "cleared polynomial disagrees with direct rational evaluation")
            if raw == 0:
                check((x-1)*abs(poly[-1]) <= max(abs(c) for c in poly[:-1]),
                      "positive root violates the Cauchy bound")
                level_two_hits.append([x, t, y])
            equal_count += int(jx == jy)
            count += 1
    check(equal_count > 0, "missing a genuine level-one return")
    return {"orbit_segments": count, "distinct_affine_maps": len(polynomials),
            "level_one_equality_count": equal_count,
            "level_two_hits_start_clock_end": level_two_hits}


def main():
    number_curves = quotient_check()
    j3, j5 = curve_j(3, 1), curve_j(-6, 5)
    check(j3 != j5 and phi2(j3, j5) == 0, "designated quotient pair failed")
    # J(3),J(5) are the quotient pair on the genuine U_1(3)=5 edge.
    m = (j5-j3)/2
    b = j3-3*m
    den = lcm(m.denominator, b.denominator)
    slope, offset = int(m*den), int(b*den)
    controls = {str(d): run_map(d, slope, offset, den) for d in (1, 5, 7, 13, 61)}
    check([3, 1, 5] in controls["1"]["level_two_hits_start_clock_end"],
          "missing the designated genuine nonisomorphic return")
    result = {
        "odd_starts": "1 through 127", "odd_clock_lengths": "1 through 8",
        "rational_quotient_models_checked": number_curves,
        "level_two_example": {"curve_coefficients_a_b": [[3, 1], [-6, 5]],
                              "j_values": [str(j3), str(j5)], "odd_edge": [3, 5]},
        "J_linear_numerator_slope_offset_and_denominator": [slope, offset, den],
        "controls": controls,
    }
    Path(__file__).with_suffix(".json").write_text(
        json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print("Verified the quotient example and all 2,560 orbit segments.")


if __name__ == "__main__":
    main()
