#!/usr/bin/env python3
"""Exploration, not a certificate: leading digits of the actual orbit components of the 3x+d controls.

For the shortcut map T_d(n) = n/2 (n even), (3n+d)/2 (n odd) on positive integers, label every
n < 2^K by the cycle that its orbit enters (the label is the least element of that cycle).  A label
is constant along orbits, so it is the kind of label the node is about.  For each component B and
each octave [2^j, 2^(j+1)) the script computes, with reciprocal weights,

    dens_j(B)    = (1/ln 2) * sum over n in B in the octave of 1/n
    coef_j(B, k) = (1/ln 2) * sum over n in B in the octave of exp(2 pi i k log2 n) / n

for k = 1, 2, 3.  The node predicts that the average of coef_j over a long run of octaves is small
compared with the average of dens_j.  A set cut out by leading digits alone, for instance the lower
half of every octave in the logarithmic scale, has |coef(1)| / dens = 2/pi; that line is printed
as a reference.

Floating point, standard library only, deterministic.  Run from the repository root:

    python3 areas/convergence/results/leading-digits-are-independent-of-orbit-components/explore_control_mantissa.py

It writes explore_control_mantissa.json next to itself.  Never run by CI.
"""
import cmath
import json
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
K = 22            # labels for all n < 2^K
J0 = 10           # first octave of the windows
ADDENDS = (5, 7, 13, 61)
FREQS = (1, 2, 3)
STEP_CAP = 100000


def label_components(d, limit):
    """labels[n] = index of the cycle entered by n; cycles = list of (least element, length)."""
    labels = [-1] * limit
    cycles = []
    index_of = {}
    for n in range(1, limit):
        if labels[n] >= 0:
            continue
        path = []
        seen = {}
        x = n
        lab = -1
        for _ in range(STEP_CAP):
            if x < limit and labels[x] >= 0:
                lab = labels[x]
                break
            if x in seen:
                cyc = path[seen[x]:]
                least = min(cyc)
                if least not in index_of:
                    index_of[least] = len(cycles)
                    cycles.append((least, len(cyc)))
                lab = index_of[least]
                break
            seen[x] = len(path)
            path.append(x)
            x = x // 2 if x % 2 == 0 else (3 * x + d) // 2
        if lab < 0:
            raise SystemExit(f"d={d}: no cycle found from {n} within {STEP_CAP} steps")
        for y in path:
            if y < limit:
                labels[y] = lab
    return labels, cycles


def octave_sums(labels, ncomp):
    """dens[c][j], coef[c][k][j] for j = J0..K-1."""
    ln2 = math.log(2.0)
    dens = [[0.0] * K for _ in range(ncomp)]
    coef = [[[0j] * K for _ in FREQS] for _ in range(ncomp)]
    for j in range(J0, K):
        lo, hi = 1 << j, 1 << (j + 1)
        dj = [0.0] * ncomp
        cj = [[0j] * ncomp for _ in FREQS]
        for n in range(lo, hi):
            c = labels[n]
            w = 1.0 / n
            t = math.log2(n)
            dj[c] += w
            for i, k in enumerate(FREQS):
                cj[i][c] += w * cmath.exp(2j * math.pi * k * t)
        for c in range(ncomp):
            dens[c][j] = dj[c] / ln2
            for i in range(len(FREQS)):
                coef[c][i][j] = cj[i][c] / ln2
    return dens, coef


def main():
    out = {"K": K, "J0": J0, "frequencies": list(FREQS),
           "reference_lower_half_ratio": round(2 / math.pi, 6), "addends": {}}
    print(f"labels for n < 2^{K}; octaves j = {J0}..{K - 1}; reciprocal weights")
    print(f"reference: lower half of every octave has |coef(1)|/dens = {2 / math.pi:.4f}")
    for d in ADDENDS:
        labels, cycles = label_components(d, 1 << K)
        dens, coef = octave_sums(labels, len(cycles))
        rows = []
        print(f"\n3x+{d}: {len(cycles)} components")
        print("  least  length   density   |c1|/dens  |c2|/dens  |c3|/dens   last-octave |c1|/dens   "
              "window ratio for k=1 ending at octave 13,15,...")
        order = sorted(range(len(cycles)), key=lambda c: cycles[c][0])
        for c in order:
            width = K - J0
            mean_d = sum(dens[c][J0:K]) / width
            if mean_d == 0:
                continue
            ratios = [abs(sum(coef[c][i][J0:K]) / width) / mean_d for i in range(len(FREQS))]
            last = abs(coef[c][0][K - 1]) / dens[c][K - 1] if dens[c][K - 1] > 0 else None
            trend = []
            for end in range(J0 + 4, K + 1, 2):
                md = sum(dens[c][J0:end])
                trend.append(round(abs(sum(coef[c][0][J0:end])) / md, 6) if md > 0 else None)
            rows.append({
                "least_element": cycles[c][0],
                "cycle_length": cycles[c][1],
                "mean_density": round(mean_d, 6),
                "window_ratio": [round(r, 6) for r in ratios],
                "last_octave_ratio_k1": None if last is None else round(last, 6),
                "window_ratio_k1_by_end_octave": trend,
            })
            print(f"  {cycles[c][0]:5d}  {cycles[c][1]:6d}   {mean_d:.5f}   "
                  + "  ".join(f"{r:.6f}" for r in ratios)
                  + f"   {last:.6f}   " + " ".join(f"{t:.4f}" for t in trend))
        out["addends"][str(d)] = {
            "components": rows,
            "max_window_ratio": round(max(max(r["window_ratio"]) for r in rows), 6),
            "max_last_octave_ratio_k1": round(max(r["last_octave_ratio_k1"] for r in rows), 6),
        }
        print(f"  largest window ratio over components and k: {out['addends'][str(d)]['max_window_ratio']:.6f}")
        print(f"  largest last-octave ratio for k=1: {out['addends'][str(d)]['max_last_octave_ratio_k1']:.6f}")
    (HERE / "explore_control_mantissa.json").write_text(json.dumps(out, indent=1) + "\n")
    print("\nwrote explore_control_mantissa.json")
    return 0


if __name__ == "__main__":
    sys.exit(main())
