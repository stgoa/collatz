#!/usr/bin/env python3
"""Exact certificate for near-circuit-five-mismatch-finiteness.

Standard library only. Runs from the repository root, locates files relative to
Path(__file__), deterministic, no wall-clock data, and checks do not rely on
`assert` (so they hold under `python3 -O`).

Verifies:
  V1. Exact constants:
      - Every odd integer 3 <= n < 2^17 descends below n under odd-only 3x+1.
      - Rational bracket 158496/100000 < log2(3) < 158497/100000.
      - Error budget eta = 1/400 covers (172 + 342*log2(m))/m + 2^-18 for m >= 2^22.
      - 6*m < 2^(m/80) for all m >= 2^22.
  V2. Exact rational Farkas certificates (fractions.Fraction) for all 10 order
      types covering 2 <= s <= 5 at eps = 1/50, eta = 1/400, delta = 1/40:
      y >= 0, y^T A == 0, y^T b < 0.
  V3. General-rotation quotient identities (U_k), (V_k) and addend-free size
      bounds 2^(s_k) |g_k| < max(x_k, y_k) on actual 3x+d control cycles
      (d in {5, 7, 13, 61} and additional odd controls) across all nonidentity
      rotations 1 <= H <= m // 2.

Usage:
    python3 areas/cycles/results/near-circuit-five-mismatch-finiteness/check_near_circuit_finiteness.py [--write-receipt]
"""

from __future__ import annotations

import json
import sys
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
RECEIPT_PATH = HERE / "check_near_circuit_finiteness.json"

AL_LO = Fraction(158496, 100000)
AL_HI = Fraction(158497, 100000)
EPS = Fraction(1, 50)
ETA = Fraction(1, 400)
DELTA = Fraction(1, 40)


def fail(msg: str) -> None:
    print(f"FAIL: {msg}", file=sys.stderr)
    sys.exit(1)


def check_v1_constants() -> dict:
    # 1. Odd-only 3x+1 descent for all odd 3 <= n < 2^17
    limit = 1 << 17
    max_steps = 0
    for n in range(3, limit, 2):
        x = n
        steps = 0
        while x >= n:
            y = 3 * x + 1
            while (y & 1) == 0:
                y >>= 1
            x = y
            steps += 1
            if steps > 10000:
                fail(f"Odd seed {n} did not descend within 10000 steps")
        if steps > max_steps:
            max_steps = steps

    # 2. Rational bracket for log2(3)
    if not ((1 << 158496) < pow(3, 100000) < (1 << 158497)):
        fail("Rational bracket for log2(3) failed")

    # 3. Error budget at m = 2^22 (and monotonicity: (172 + 342 log2 m)/m decreases for m >= 4)
    m0 = 1 << 22
    ext1_bound = Fraction(172 + 342 * 22, m0)
    tau_bound = Fraction(1, 1 << 18)
    total_err = ext1_bound + tau_bound
    if not (total_err < ETA):
        fail(f"Error budget {total_err} not < {ETA}")

    # 4. 6*m < 2^(m/80) for m >= 2^22
    # Since m/80 >= 52428 and 6 * 2^22 < 2^25, and d/dm (m/80 - log2(6m)) > 0 for m >= 2^22
    if not (6 * m0 < (1 << 25) and 25 < (m0 // 80)):
        fail("6*m < 2^(m/80) check failed")

    return {
        "odd_descent_limit": limit,
        "odd_descent_max_steps": max_steps,
        "alpha_lo": str(AL_LO),
        "alpha_hi": str(AL_HI),
        "m0": m0,
        "ext1_plus_tau_at_m0": str(total_err),
        "eta": str(ETA),
        "eps": str(EPS),
        "delta": str(DELTA),
    }


def build_exact_system(
    s: int,
    below: int,
    eps: Fraction,
    eta: Fraction,
    delta: Fraction | None,
) -> tuple[list[list[Fraction]], list[Fraction], list[str], int]:
    """Construct exact A x <= b for order type (s, below)."""
    a1_hi = AL_HI - 1
    a1_lo = AL_LO - 1
    k = s - 2
    nv = k + 1
    ih = 0
    one = {"const": Fraction(1)}
    h = {ih: Fraction(1)}
    p_time = {"const": Fraction(1), ih: Fraction(-1)}

    def lin(*pairs: tuple[int | Fraction, dict]) -> dict:
        out: dict = {}
        for coef, v in pairs:
            c_f = Fraction(coef)
            for key, a in v.items():
                out[key] = out.get(key, Fraction(0)) + c_f * a
        return out

    rows: list[tuple[dict, Fraction, str]] = []

    def le(c: dict, rhs: int | Fraction = 0, label: str = "") -> None:
        rows.append((dict(c), Fraction(rhs), label))

    cuts = [("s", {1 + i: Fraction(1)}, True) for i in range(below)] + [("P", p_time, None)]
    cuts += [("s", {1 + i: Fraction(1)}, False) for i in range(below, k)] + [("K", one, None)]

    le(lin((-1, h)), 0, "h>=0")
    le(h, Fraction(1, 2), "h<=1/2")
    le(lin((-1, cuts[0][1])), 0, "c0>=0")
    for i in range(len(cuts) - 1):
        le(lin((1, cuts[i][1]), (-1, cuts[i + 1][1])), 0, f"c{i}<=c{i+1}")

    def z_hi_pair(cut: tuple) -> tuple[dict, dict]:
        kind, pos, is_below = cut
        err = {"const": eps + eta}
        if kind == "K":
            return err, lin((a1_hi, h), (1, err))
        if kind == "P":
            return lin((a1_hi, pos), (1, err)), err
        if is_below:
            return lin((a1_hi, pos), (1, err)), lin((a1_hi, pos), (a1_hi, h), (1, err))
        return (
            lin((a1_hi, pos), (1, err)),
            lin((a1_hi, pos), (a1_hi, h), (-a1_hi, one), (1, err)),
        )

    def higher_hi(cut: tuple) -> dict:
        zx, zy = z_hi_pair(cut)
        if cut[0] == "K":
            return zy
        if cut[0] == "P":
            return zx
        return zy if cut[2] else zx

    n = len(cuts)
    runs: list[tuple[dict, dict]] = []
    for i in range(n):
        b = lin((1, cuts[i][1]), (-1, cuts[i - 1][1])) if i > 0 else lin((1, cuts[i][1]))
        gbar = lin((1, higher_hi(cuts[i - 1])), (-1, b))
        le(lin((-1, gbar)), 0, f"gbar_{i}>=0")
        runs.append((b, gbar))

    if delta is not None:
        for i in range(n):
            b_i, gbar_i = runs[i]
            b_n, gbar_n = runs[(i + 1) % n]
            kind = cuts[i][0]
            if kind == "K":
                p_lo = {"const": a1_lo - 2 * eps}
                p_hi = {"const": a1_hi + eta}
                nu_lo, nup_lo = p_lo, {}
            elif kind == "P":
                p_lo = {"const": a1_lo - 2 * eps}
                p_hi = {"const": a1_hi + eta}
                nu_lo, nup_lo = {}, p_lo
            else:
                p_lo = {}
                p_hi = {"const": eps}
                nu_lo, nup_lo = {}, {}

            for side_idx, (zhi, cexp_lo) in enumerate(zip(z_hi_pair(cuts[i]), (nup_lo, nu_lo))):
                side = "U" if side_idx == 0 else "V"
                le(lin((AL_LO, b_i), (-1, gbar_n), (-1, p_hi), (-1, zhi)), delta, f"cut{i}_{side}_3t_t1")
                le(lin((1, cexp_lo), (1, b_n), (-1, gbar_i), (-1, p_hi), (-1, zhi)), delta, f"cut{i}_{side}_3t_t2")
                le(lin((AL_LO, b_i), (-1, gbar_n), (-2, zhi)), delta, f"cut{i}_{side}_4t_t1")
                le(lin((1, cexp_lo), (1, b_n), (-1, gbar_i), (-2, zhi)), delta, f"cut{i}_{side}_4t_t2")
                le(lin((1, p_lo), (-1, gbar_i), (-1, gbar_n), (-1, zhi)), delta, f"cut{i}_{side}_4t_t3")

    A = [[Fraction(0)] * nv for _ in range(len(rows))]
    b_vec = [Fraction(0)] * len(rows)
    labels: list[str] = []
    for r, (c, rhs, lab) in enumerate(rows):
        b_vec[r] = rhs - c.get("const", Fraction(0))
        for j in range(nv):
            A[r][j] = c.get(j, Fraction(0))
        labels.append(lab)
    return A, b_vec, labels, nv


# Exact rational Farkas certificates (label -> rational multiplier) for all 10 order types (2 <= s <= 5).
FARKAS_CERTIFICATES: dict[tuple[int, int], tuple[str, dict[str, str]]] = {
    (2, 0): (
        "size_infeasible",
        {
            "h<=1/2": "158497/258497",
            "gbar_0>=0": "100000/258497",
        },
    ),
    (3, 0): (
        "size_infeasible",
        {
            "h<=1/2": "158497/258497",
            "gbar_0>=0": "100000/258497",
        },
    ),
    (3, 1): (
        "forced_relation",
        {
            "cut0_U_3t_t2": "7924770752/25485399505",
            "cut1_V_4t_t1": "10000058497/50970799010",
            "cut2_U_4t_t1": "25121199009/50970799010",
        },
    ),
    (4, 0): (
        "size_infeasible",
        {
            "h<=1/2": "158497/258497",
            "gbar_0>=0": "100000/258497",
        },
    ),
    (4, 1): (
        "forced_relation",
        {
            "gbar_0>=0": "914/4953",
            "gbar_2>=0": "914/4953",
            "cut1_V_4t_t1": "3125/9906",
            "cut3_U_4t_t1": "3125/9906",
        },
    ),
    (4, 2): (
        "forced_relation",
        {
            "gbar_1>=0": "19271599009/3512114051200000",
            "cut0_U_3t_t2": "584944878700991/3512114051200000",
            "cut1_U_3t_t2": "312496875/1097535641",
            "cut3_U_4t_t1": "19271599009/35121140512",
        },
    ),
    (5, 0): (
        "size_infeasible",
        {
            "h<=1/2": "158497/258497",
            "gbar_0>=0": "100000/258497",
        },
    ),
    (5, 1): (
        "forced_relation",
        {
            "gbar_0>=0": "668768305791/3108125186582",
            "gbar_3>=0": "3575379252887/47064282050000",
            "cut1_V_4t_t1": "495303125/1882571282",
            "cut2_V_3t_t2": "11480433647113/47064282050000",
            "cut4_U_4t_t1": "313662768750/1554062593291",
        },
    ),
    (5, 2): (
        "forced_relation",
        {
            "h<=1/2": "3575379252887/23201348402887",
            "gbar_3>=0": "11462453246825000/114916278639499311",
            "cut0_U_3t_t2": "7812500000000/23201348402887",
            "cut2_V_4t_t1": "24414062500000000/114916278639499311",
            "cut4_U_4t_t1": "4570078125000/23201348402887",
        },
    ),
    (5, 3): (
        "forced_relation",
        {
            "cut0_U_3t_t2": "199080243153769784768/769473841333925590545",
            "cut1_U_3t_t2": "41868909933559421744/256491280444641863515",
            "cut2_U_3t_t2": "79246972764321734768/769473841333925590545",
            "cut3_V_4t_t1": "100002054490628129473/1538947682667851181090",
            "cut4_U_4t_t1": "210359245579894494027/512982560889283727030",
        },
    ),
}


def check_v2_farkas() -> list[dict]:
    results = []
    for s in (2, 3, 4, 5):
        for below in range(0, s - 1):
            key = (s, below)
            if key not in FARKAS_CERTIFICATES:
                fail(f"Missing Farkas certificate for s={s}, below={below}")
            mode, mult_map = FARKAS_CERTIFICATES[key]
            use_delta = None if mode == "size_infeasible" else DELTA
            A, b_vec, labels, nv = build_exact_system(s, below, EPS, ETA, use_delta)
            label_to_idx = {lab: idx for idx, lab in enumerate(labels)}
            y = [Fraction(0)] * len(labels)
            for lab, frac_str in mult_map.items():
                if lab not in label_to_idx:
                    fail(f"Unknown row label {lab} for s={s}, below={below}")
                val = Fraction(frac_str)
                if val <= 0:
                    fail(f"Non-positive multiplier {val} for {lab} at s={s}, below={below}")
                y[label_to_idx[lab]] = val

            for j in range(nv):
                col_dot = sum(y[i] * A[i][j] for i in range(len(labels)))
                if col_dot != 0:
                    fail(f"y^T A[{j}] = {col_dot} != 0 for s={s}, below={below}")

            yb = sum(y[i] * b_vec[i] for i in range(len(labels)))
            if yb >= 0:
                fail(f"y^T b = {yb} >= 0 for s={s}, below={below}")

            results.append(
                {
                    "s": s,
                    "below": below,
                    "mode": mode,
                    "active_rows": len(mult_map),
                    "y_dot_b": str(yb),
                    "y_dot_b_approx": round(float(yb), 6),
                }
            )
    return results


def find_3x_plus_d_cycles(d: int, seed_limit: int = 500) -> list[tuple[list[int], list[int]]]:
    """Find distinct primitive odd-only cycles of 3x+d reachable from odd seeds <= seed_limit."""
    seen_min: set[int] = set()
    cycles: list[tuple[list[int], list[int]]] = []
    for start in range(1, seed_limit, 2):
        if start % d == 0 and d > 1:
            continue
        x = start
        pos: dict[int, int] = {}
        seq: list[int] = []
        vals: list[int] = []
        for step in range(400):
            if x in pos:
                i0 = pos[x]
                cyc_x = seq[i0:]
                cyc_w = vals[i0:]
                m_min = min(cyc_x)
                if len(cyc_x) >= 2 and m_min not in seen_min:
                    # Rotate so min is at index 0
                    rot = cyc_x.index(m_min)
                    cyc_x = cyc_x[rot:] + cyc_x[:rot]
                    cyc_w = cyc_w[rot:] + cyc_w[:rot]
                    seen_min.add(m_min)
                    cycles.append((cyc_x, cyc_w))
                break
            pos[x] = step
            seq.append(x)
            y = 3 * x + d
            v = 0
            while (y & 1) == 0:
                y >>= 1
                v += 1
            vals.append(v)
            x = y
            if x > 10**12:
                break
    return cycles


def check_v3_controls() -> dict:
    # Include the required control addends 5, 7, 13, 61 plus additional odd d
    control_ds = [5, 7, 13, 19, 23, 25, 35, 37, 47, 61]
    cycles_checked = 0
    rotations_checked = 0
    relations_checked = 0
    per_d: dict[str, int] = {}

    for d in control_ds:
        cycs = find_3x_plus_d_cycles(d, seed_limit=600)
        if not cycs and d in (5, 7, 13, 61):
            fail(f"Expected at least one nontrivial cycle for control 3x+{d}")
        per_d[str(d)] = len(cycs)
        for cyc_x, cyc_w in cycs:
            m = len(cyc_x)
            cycles_checked += 1
            for H in range(1, m // 2 + 1):
                w_prime = [cyc_w[(i + H) % m] for i in range(m)]
                mismatches = [i for i in range(m) if cyc_w[i] != w_prime[i]]
                if not mismatches:
                    continue
                rotations_checked += 1
                s = len(mismatches)
                # Partition into s blocks ending at each mismatch position
                blocks = []
                for idx in range(s):
                    j_prev = mismatches[idx - 1]
                    j_curr = mismatches[idx]
                    # positions (j_prev + 1) mod m ... j_curr
                    length = (j_curr - j_prev) % m
                    if length == 0:
                        length = m
                    start_pos = (j_prev + 1) % m
                    s_k = 0
                    for step in range(length - 1):
                        p = (start_pos + step) % m
                        if cyc_w[p] != w_prime[p]:
                            fail("Non-matching letter inside common prefix")
                        s_k += cyc_w[p]
                    kappa_k = min(cyc_w[j_curr], w_prime[j_curr])
                    s_k += kappa_k
                    nu_k = cyc_w[j_curr] - kappa_k
                    nup_k = w_prime[j_curr] - kappa_k
                    x_k = cyc_x[start_pos]
                    y_k = cyc_x[(start_pos + H) % m]
                    diff = y_k - x_k
                    if diff == 0 or (diff % (1 << s_k)) != 0:
                        fail(f"Quotient integrality failed for d={d}, m={m}, H={H}")
                    g_k = diff // (1 << s_k)
                    if (1 << s_k) * abs(g_k) >= max(x_k, y_k):
                        fail(f"Addend-free size bound failed for d={d}, m={m}, H={H}")
                    blocks.append((length, s_k, nu_k, nup_k, x_k, y_k, g_k))

                for k in range(s):
                    B_k, s_k, nu_k, nup_k, x_k, y_k, g_k = blocks[k]
                    _, s_n, _, _, x_n, y_n, g_n = blocks[(k + 1) % s]
                    lhs = pow(3, B_k) * g_k
                    rhs_u = ((1 << nup_k) - (1 << nu_k)) * x_n + (1 << (nup_k + s_n)) * g_n
                    rhs_v = ((1 << nup_k) - (1 << nu_k)) * y_n + (1 << (nu_k + s_n)) * g_n
                    if lhs != rhs_u or lhs != rhs_v:
                        fail(f"Relation (U_k)/(V_k) failed for d={d}, m={m}, H={H}, k={k}")
                    relations_checked += 2

    return {
        "control_ds": control_ds,
        "cycles_per_d": per_d,
        "cycles_checked": cycles_checked,
        "rotations_checked": rotations_checked,
        "relations_checked": relations_checked,
    }


def main() -> None:
    v1 = check_v1_constants()
    v2 = check_v2_farkas()
    v3 = check_v3_controls()
    receipt = {
        "v1_constants": v1,
        "v2_farkas_certificates": v2,
        "v3_controls": v3,
    }
    if "--write-receipt" in sys.argv:
        RECEIPT_PATH.write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
        print(f"Wrote receipt to {RECEIPT_PATH.name}")
    print(
        f"OK: V1 constants verified; V2 {len(v2)}/10 exact Farkas certificates verified; "
        f"V3 {v3['relations_checked']} relations across {v3['rotations_checked']} rotations "
        f"of {v3['cycles_checked']} actual 3x+d control cycles verified."
    )


if __name__ == "__main__":
    main()
