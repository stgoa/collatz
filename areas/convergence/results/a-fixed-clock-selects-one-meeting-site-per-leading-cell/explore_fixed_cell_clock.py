"""Replay one prescribed cell clock and both actual independent-clock visits."""

import hashlib
import json
import math
from decimal import Decimal, ROUND_CEILING, ROUND_FLOOR, localcontext
from pathlib import Path


def bounds(k, m):
    with localcontext() as ctx:
        ctx.prec = 80
        two = Decimal(2)
        gamma = 1 / (1 - Decimal(3).ln()/(2*two.ln()))
        h = int((gamma*(k-m)).to_integral_value(rounding=ROUND_FLOOR))
        length = int((Decimal(k)*two.ln()/Decimal(k+2).ln()).to_integral_value(rounding=ROUND_CEILING))
        deadline = int((gamma*k+2*length).to_integral_value(rounding=ROUND_FLOOR))
    return h, length, deadline


def center(n_lower, rank, clock):
    denominator = 1 << clock
    target = (1 << rank) * denominator
    numerator = n_lower
    while 5*numerator < 2*target:
        numerator *= 3
    if not 2*target <= 5*numerator < 6*target:
        raise ValueError("prescribed central grade outside the ratio-three interval")
    return numerator, denominator


def target(n, k, m, h, corrected):
    left = (n >> (k-m)) << (k-m)
    num, den = center(left, m, h)
    chosen = h
    if corrected:
        if num > (1 << m)*den:
            chosen -= 1
        elif num//den <= 1 << (m-1):
            chosen += 1
        num, den = center(left, m, chosen)
    site = num//den
    if corrected and not 1 << (m-1) < site <= 1 << m:
        raise ValueError("adjusted site did not land in the asserted integer octave")
    return site, chosen-h


def step(n, d):
    return (3*n+d)//2 if n % 2 else n//2


def path(n, d, cap):
    result = [n]
    for _ in range(cap):
        result.append(step(result[-1], d))
    return result


def draw(k, i, count):
    width = (1 << k)//count
    raw = hashlib.shake_256(f"canonical-cell/1/{k}/{i}".encode()).digest((k+7)//8)
    return (1 << k) + width*i + int.from_bytes(raw, "big") % width


def run(k, d, count):
    ranks = sorted({math.isqrt(k), math.isqrt(math.isqrt(k**3))})
    grids = {m: bounds(k, m) for m in ranks}
    deadline = max(b[2] for b in grids.values())
    rows = {(m, corrected): {"rank": m, "adjusted": corrected, "clock": grids[m][0],
                             "iterate": grids[m][1], "deadline": grids[m][2],
                             "clock_shifts": [0, 0, 0], "site_on_1_2": 0,
                             "ordinary_left_misses": 0, "surviving_pairs_both_visit": 0}
            for m in ranks for corrected in (False, True)}
    survivors = opposite = 0
    for i in range(count):
        n = draw(k, i, count)
        left, right = (path(n+a, d, deadline) for a in (0, 1))
        early = set(left[:k+1]).isdisjoint(right[:k+1])
        split = d > 1 and (n % d == 0 or (n+1) % d == 0)
        survivors += int(early)
        opposite += int(split)
        for (m, corrected), row in rows.items():
            h, length, cap = grids[m]
            p, shift = target(n, k, m, h, corrected)
            site = path(p, d, length)[-1]
            lhit = site in left[k:cap+1]
            rhit = site in right[k:cap+1]
            if split and lhit and rhit:
                raise ValueError("opposite divisibility classes visited the same site")
            row["clock_shifts"][1+shift] += 1
            row["ordinary_left_misses"] += int(not lhit)
            row["surviving_pairs_both_visit"] += int(early and lhit and rhit)
            row["site_on_1_2"] += int(site in (1, 2))
    return {"k": k, "addition": d, "draws": count, "early_survivors": survivors,
            "opposite_divisibility": opposite, "rules": list(rows.values())}


def tower(k0, count):
    ranks = [k0, k0**2, k0**4]
    scales = []
    for k in ranks:
        drift_floor, length, cap = bounds(k, 0)
        even = drift_floor - drift_floor % 2
        scales.append((1 << even, 3**(even//2), drift_floor+math.isqrt(k), length, cap))
    rows = {(i, j): {"native_rank": ranks[i], "high_rank": ranks[j], "joint_timely_first_one": 0,
                     "joint_timely_and_captured": 0, "captured": 0}
            for j in range(1, len(ranks)) for i in range(j)}
    anchor_den = 3*count
    for index in range(count):
        anchor_num = 4*count+2*index+1
        seeds = [(num*anchor_num)//(den*anchor_den) for num, den, *_ in scales]
        paths = [path(n, 1, s[-1]) for n, s in zip(seeds, scales)]
        fast = [1 in orbit[:s[2]+1] for orbit, s in zip(paths, scales)]
        for (i, j), row in rows.items():
            h, length, cap = bounds(ranks[j], ranks[i])
            p, _ = target(seeds[j], ranks[j], ranks[i], h, False)
            site = path(p, 1, length)[-1]
            captured = site in paths[j][ranks[j]:cap+1]
            row["joint_timely_first_one"] += int(fast[i] and fast[j])
            row["joint_timely_and_captured"] += int(fast[i] and fast[j] and captured)
            row["captured"] += int(captured)
    return {"ranks": ranks, "common_mantissa_midpoints": count, "pairs": list(rows.values())}


def main():
    report = [run(k, 1, 256) for k in (32, 128, 512, 1024)]
    report.extend(run(128, d, 128) for d in (5, 7, 13, 61))
    data = {"runs": report, "shared_mantissa_towers": [tower(k, 64) for k in (6, 8)]}
    Path(__file__).with_suffix(".json").write_text(json.dumps(data, indent=2)+"\n", encoding="utf-8")


if __name__ == "__main__":
    main()
