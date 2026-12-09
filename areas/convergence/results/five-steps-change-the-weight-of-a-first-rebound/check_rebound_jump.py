"""Replay the finite ordinary-clock examples in the first-rebound argument."""

import json
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def stopped_trace(start, budget):
    """Include the site at the deadline, at 1, or at the first repeat."""
    sites = [start]
    seen = {start}
    while len(sites) <= budget and sites[-1] != 1:
        n = sites[-1]
        n = 3 * n + 1 if n % 2 else n // 2
        sites.append(n)
        if n in seen:
            break
        seen.add(n)
    return sites


def no_collision_with_incoming_halvings(start, sites):
    """A source padded by doublings visited only 2^a * start before entry."""
    for n in sites[1:]:
        quotient, rem = divmod(n, start)
        if rem == 0 and quotient >= 2 and quotient & (quotient - 1) == 0:
            return False
    return True


def exhaust_small(k):
    cutoff = 2**k - 1
    deadline = 2 * k - 1
    gate = 2 * 3**k - 2
    other_max = shell_max = 0
    gate_sources = []
    exact_hits = []
    shell_witness = None
    for m in range(1, cutoff + 1):
        sites = stopped_trace(m, deadline + 14)
        if m != cutoff:
            peak = max(sites[:deadline + 1])
            other_max = max(other_max, peak)
            if 2 * m > cutoff and peak > shell_max:
                shell_max = peak
                shell_witness = m
        early_max = max(sites[:deadline + 5])
        if early_max >= gate:
            require(early_max == gate, f"k={k}, m={m} exceeded the gate by K+4")
            gate_sources.append((m, sites.index(gate)))
        if gate in sites:
            exact_hits.append((m, sites.index(gate)))
    require(other_max == shell_max == 2 * 3**(k - 1) - 2, f"k={k} competing peak")
    require(gate_sources == [(cutoff, deadline)], f"k={k} gate sources or clocks")
    require(exact_hits == [(cutoff, deadline)], f"k={k} exact hits through K+14")
    for m, threshold in ((shell_witness, other_max), (cutoff, gate)):
        sites = stopped_trace(m, deadline)
        require(no_collision_with_incoming_halvings(m, sites[:sites.index(threshold) + 1]),
                f"k={k}, m={m} peak preempted by incoming dyadic prefix")
    return {"k": k, "starts_checked_1_through_R": cutoff, "ordinary_budget_K": deadline,
            "maximum_except_R_by_K": other_max, "witness_in_upper_half": shell_witness,
            "maximum_through_K_plus_4": gate, "sole_start_reaching_it": cutoff,
            "first_clock": deadline, "exact_hit_deadline": deadline + 14,
            "starts_hitting_H_exactly": [m for m, _ in exact_hits]}


def check_progression():
    modulus = 128
    residues = [k for k in range(32)
                if (15 * pow(3, (k - 4) % 32, modulus) + 1) % modulus == 0]
    require(pow(3, 32, modulus) == 1 and residues == [24], "progression modulo 128")
    return {"modulus": modulus, "three_to_32_mod_128": pow(3, 32, modulus),
            "k_mod_32_with_128_dividing_15_times_3_to_k_minus_4_plus_1": residues}


def check_large(k):
    s = k - 4
    cutoff = 2**k - 1
    x = 15 * 2**s - 1
    gate = 2 * 3**k - 2
    b = 15 * 3**s
    v, remainder = divmod(3**6 * (b + 1), 2**6)
    v -= 2
    clock = 2 * k + 4
    require(x <= cutoff < 2 * x and x % 6 == 5, f"k={k} landing")
    require(remainder == 0 and (b + 1) % 128 == 0, f"k={k} six-step lift")
    sites = stopped_trace(x, clock)
    require(len(sites) == clock + 1 and len(set(sites)) == len(sites), f"k={k} stop")
    require(sites[2*s - 1:2*s + 2] == [2 * (b - 1), b - 1, (b - 1) // 2],
            f"k={k} transition between the two climbs")
    require(sites[-1] == v and max(sites[:-1]) < gate < v, f"k={k} first crossing")
    require(no_collision_with_incoming_halvings(x, sites), f"k={k} dyadic collision")
    return {"k": k, "odd_unit_start": x, "R": cutoff, "H": gate,
            "maximum_before_last_clock": max(sites[:-1]), "V": v, "first_clock_at_or_above_H": clock}


def check_exact_progression():
    modulus = 3**7
    period = 2 * 3**6
    residues = [k for k in range(period) if pow(2, k + 3, modulus) == 5]
    require(pow(2, period, modulus) == 1 and residues == [992], "exact-hit congruence")
    joint_period = 23328
    require(joint_period % period == joint_period % 32 == 0, "joint period")
    joint = [k for k in range(992, joint_period, period) if k % 32 == 24]
    require(joint == [18488] and pow(2, joint[0] + 3, modulus) == 5 and
            (15 * pow(3, joint[0] - 4, 128) + 1) % 128 == 0, "joint residue")
    return {"modulus": modulus, "period": period, "k_residues": residues,
            "joint_period": joint_period, "joint_k_residues": joint}


def check_delayed_exact_hit(k):
    cutoff = 2**k - 1
    gate = 2 * 3**k - 2
    p = 4 * cutoff + 1
    w, rem_p = divmod(4 * p - 1, 3)
    m_plus_one, rem_w = divmod(2**5 * (w + 1), 3**5)
    m = m_plus_one - 1
    require(pow(2, k + 3, 3**7) == 5 and rem_p == rem_w == 0, f"k={k} bridge")
    require(cutoff < 2 * m and m < cutoff and m % 2 == 1 and m % 3 != 0,
            f"k={k} unit landing")
    deadline = 2 * k - 1
    direct = stopped_trace(cutoff, deadline)
    sites = stopped_trace(m, deadline + 15)
    require(len(sites) == deadline + 16 and len(set(sites)) == len(sites) and 1 not in sites,
            f"k={k} local stop")
    require(sites[10] == w and sites[13] == p, f"k={k} inverse bridge sites")
    # The common even state precedes the common odd state by one ordinary step.
    require(set(sites[:16]).isdisjoint(direct) and sites[16:] == direct[1:],
            f"k={k} merger or tail")
    require(sites[16] == 3 * cutoff + 1 and sites[17] == (3 * cutoff + 1) // 2
            and sites[17] % 2 == 1, f"k={k} first common even and odd sites")
    require(sites[-1] == gate and gate not in sites[:-1], f"k={k} first exact hit")
    require(no_collision_with_incoming_halvings(m, sites), f"k={k} dyadic collision")
    return {"k": k, "landing_bits": m.bit_length(), "H_bits": gate.bit_length(),
            "first_common_ordinary_clock": 16, "first_common_odd_site_ordinary_clock": 17,
            "R_first_exact_H_clock": deadline, "unit_first_exact_H_clock": deadline + 15}


def main():
    receipt = {
        "scope": "Native ordinary 3x+1. Small rows enumerate every positive start up to R. "
                 "Large rows replay one prescribed source each. Peaks are measured from landing.",
        "exhaustive": [exhaust_small(k) for k in range(4, 17, 2)],
        "congruence": check_progression(),
        "individual_witnesses": [check_large(k) for k in (24, 56, 88)],
        "exact_hit_congruence": check_exact_progression(),
        "delayed_exact_hits": [check_delayed_exact_hit(k) for k in (992, 2450)],
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(receipt, indent=2) + "\n",
                                                   encoding="utf-8")


if __name__ == "__main__":
    main()
