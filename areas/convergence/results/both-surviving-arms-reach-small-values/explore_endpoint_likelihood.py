"""Census of each time-k endpoint law conditioned on independent-clock survival."""

import argparse
from collections import Counter, defaultdict
import csv
from fractions import Fraction
import json
import math
import os
from pathlib import Path
import subprocess
import tempfile

HERE = Path(__file__).parent
QUANTILES = (1, 5, 25, 50, 75, 95, 99, 100)


def direct_path(n, k, offset):
    seen = {n}
    odd = 0
    for _ in range(k):
        if n % 2:
            n = (3 * n + offset) // 2
            odd += 1
        else:
            n //= 2
        seen.add(n)
    return n, odd, seen


def literal_shell(k, offset):
    """Tabulate the actual two finite traces, including both interval endpoints."""
    size = 2**k
    ordinary = [Counter(), Counter()]
    survivors = [Counter(), Counter()]
    left = direct_path(size, k, offset)
    changes = 0
    run_lengths = Counter()
    current_run = 1
    for n in range(size, 2 * size):
        right = direct_path(n + 1, k, offset)
        for arm, v in enumerate((left, right)):
            ordinary[arm][v[0]] += 1
        if left[2].isdisjoint(right[2]):
            survivors[0][left[0]] += 1
            survivors[1][right[0]] += 1
        if left[0] != right[0]:
            changes += 1
            run_lengths[current_run] += 1
            current_run = 1
        else:
            current_run += 1
        left = right
    if current_run != 1:
        raise RuntimeError("last edge of shell was expected to change")
    rows = []
    for arm in range(2):
        counts = Counter()
        for endpoint, s in ordinary[arm].items():
            count = 0
            if offset == 1:
                while 3**(count + 1) <= endpoint:
                    count += 1
            counts[count, s, survivors[arm][endpoint]] += 1
        rows.append(counts)
    right_singular = sum(t for y, t in survivors[1].items() if y not in ordinary[0])
    return rows, changes, run_lengths, right_singular


def likelihood(types, size):
    """A type (a,s,t) represents c labels of ordinary mass s/N and selected mass t/A."""
    ordinary_total = sum(s * c for (a, s, t), c in types.items())
    selected = sum(t * c for (a, s, t), c in types.items())
    if ordinary_total != size or not selected:
        raise RuntimeError("invalid census denominator")
    rate_atoms = defaultdict(lambda: [0, 0])
    energy_numerators = Counter()
    odd_counts = defaultdict(lambda: [0, 0])
    for (a, s, t), c in types.items():
        atom = rate_atoms[Fraction(t, s)]
        atom[0] += s * c
        atom[1] += t * c
        energy_numerators[s] += c * t * t
        odd_counts[a][0] += s * c
        odd_counts[a][1] += t * c
    unnormalized = sum((Fraction(n, s) for s, n in energy_numerators.items()), Fraction(0))
    e2 = unnormalized * size / (selected * selected)
    qvals = [[], []]
    cum = [0, 0]
    for rate, counts in sorted(rate_atoms.items()):
        for j, total in enumerate((size, selected)):
            cum[j] += counts[j]
            while len(qvals[j]) < len(QUANTILES) and 100*cum[j] >= QUANTILES[len(qvals[j])]*total:
                qvals[j].append(round(float(rate * size / selected), 9))
    tail = 0
    weak = {q: 0.0 for q in (2, 4, 8)}
    for rate, (s, t) in sorted(rate_atoms.items(), reverse=True):
        tail += s
        for q in weak:
            weak[q] = max(weak[q], float(rate) * size / selected * (tail / size)**(1/q))
    ordinary_tail, selected_tail = [], []
    for cutoff in (Fraction(1), Fraction(5, 4), Fraction(3, 2), Fraction(7, 4), Fraction(2)):
        retained = [v for rate, v in rate_atoms.items() if rate*size >= cutoff*selected]
        ordinary_tail.append(sum(s for s, t in retained))
        selected_tail.append(sum(t for s, t in retained))
    result = {
        "labels": sum(types.values()), "survivors": selected,
        "sum_t_squared_over_s_exact": str(unnormalized),
        "squared_L2_exact": str(e2), "squared_L2": round(float(e2), 12),
        "L4": round((sum(c*s*(t/s*size/selected)**4 for (a,s,t),c in types.items())/size)**0.25, 9),
        "TV": round(sum(c*abs(t/selected-s/size) for (a,s,t),c in types.items())/2, 9),
        "likelihood_quantiles_ordinary": qvals[0], "likelihood_quantiles_survivor": qvals[1],
        "weak_Lq": {q:round(w, 9) for q,w in weak.items()},
        "ordinary_tail_counts": ordinary_tail, "survivor_tail_counts": selected_tail,
        "ordinary_mass_count_on_all_surviving_labels": sum(c*s for (a,s,t),c in types.items() if s==t),
        "survivor_mass_count_on_singleton_labels": sum(c*t for (a,s,t),c in types.items() if s==1),
    }
    if len(odd_counts) > 1:
        k = size.bit_length()-1
        if any(odd_counts[a][0] != math.comb(k,a) for a in range(k+1)):
            raise RuntimeError("odd-count binomial check failed")
        result["odd_count_quotient_squared_L2"] = round(
            float(sum((Fraction(t*t,s) for s,t in odd_counts.values()),Fraction(0))*size/selected**2),12)
    return result


def from_disk(directory, k):
    with (directory/f"types-{k}.tsv").open() as f:
        types = {(int(r["odd"]),int(r["shell_count"]),int(r["boundary_count"])):int(r["labels"])
                 for r in csv.DictReader(f,delimiter="\t")}
    with (directory/f"lengths-{k}.tsv").open() as f:
        lengths = {int(r["run_length"]):int(r["frequency"]) for r in csv.DictReader(f,delimiter="\t")}
    return types, lengths


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--min-k", type=int, default=12)
    parser.add_argument("--max-k", type=int, default=25)
    parser.add_argument("--python-only", action="store_true",
                        help="literal independent-clock paths; use --max-k 14 for a short run")
    parser.add_argument("--output", type=Path, default=Path(__file__).with_suffix(".json"))
    args=parser.parse_args()
    if not 3 <= args.min_k <= args.max_k <= 31:
        parser.error("expected 3 <= min-k <= max-k <= 31")
    rows=[]
    with tempfile.TemporaryDirectory() as tmp:
        directory=Path(tmp)
        if not args.python_only:
            binary=directory/"endpoint_runs"
            subprocess.run([os.environ.get("CXX","c++"),"-std=c++17","-O3",__file__.replace(".py",".cpp"),
                            "-o",str(binary)],check=True)
            subprocess.run([str(binary),str(args.min_k),str(args.max_k)],cwd=directory,check=True,
                           stdout=subprocess.DEVNULL)
        for k in range(args.min_k,args.max_k+1):
            expected=None
            if args.python_only or k<=14:
                actual, changes, run_lengths, singular=literal_shell(k,1)
                if actual[0]!=actual[1] or singular!=1:
                    raise RuntimeError("verified arm identity failed")
                expected=actual[0],run_lengths
            if args.python_only:
                types,lengths=expected
            else:
                types,lengths=from_disk(directory,k)
                if expected is not None and (types,lengths)!=expected:
                    raise RuntimeError("independent-clock and affine census disagree")
            data=likelihood(types,2**k)
            if data["survivors"]!=sum(lengths.values()) or 2**k!=sum(l*c for l,c in lengths.items()):
                raise RuntimeError("run census mismatch")
            rows.append({"k":k,"size":2**k,"both_arms_own_marginal":data,
                         "right_survivors_outside_left_ordinary_support":1,
                         "max_run_length":max(lengths),
                         "short_run_counts":[sum(c for l,c in lengths.items() if l<=h) for h in (1,2,4,8)],
                         "short_run_ordinary_seed_counts":[sum(l*c for l,c in lengths.items() if l<=h)
                                                          for h in (1,2,4,8)]})
    controls={}
    for d in (5,7,13,61):
        controls[d]=[]
        for k in (8,12,16):
            types,changes,lengths,singular=literal_shell(k,d)
            controls[d].append({"k":k,"size":2**k,"unequal_time_k_endpoints":changes,
                                "right_survivors_outside_left_ordinary_support":singular,
                                "left_own_marginal":likelihood(types[0],2**k),
                                "right_own_marginal":likelihood(types[1],2**k)})
    output={"quantile_percentiles":QUANTILES,"likelihood_tail_thresholds":[1,1.25,1.5,1.75,2],
            "positive_short_run_length_thresholds":[1,2,4,8],
            "positive_shortcut":rows,"controls_literal_independent_clocks":controls}
    args.output.write_text(json.dumps(output,sort_keys=True,separators=(",",":"))+"\n")


if __name__=="__main__":
    main()
