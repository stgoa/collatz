"""Sample exact shortcut paths with independent offsets. Python >= 3.10, stdlib only."""
import argparse
import json
import math
from collections import Counter
from itertools import combinations
from pathlib import Path
from random import Random

HERE = Path(__file__).resolve().parent
GAMMA = 1 / (1 - math.log2(3) / 2)
RANKS = (64, 128, 256, 512, 1024)
WIDTHS = (1, 2, 3)  # beta in quarters
SHOULDERS = (-12, -6, 0, 6, 12, 20)
SEED = 197302722
DEADLINE_NAMES = [str(u) for u in SHOULDERS] + ["12k"]


def trace(x, k):
    states = [x]
    for _ in range(48 * k):
        if x == 1:
            return states
        x = (3*x+1)//2 if x & 1 else x//2
        states.append(x)
    raise ValueError(f"unverified path at rank {k} from {states[0]}")


def common(a, b):
    # Vertices indexed by their exact remaining clock to 1 form a shared suffix.
    lo, hi = 0, min(len(a), len(b))
    while hi - lo > 1:
        mid = (hi + lo) // 2
        if a[-1-mid] == b[-1-mid]:
            lo = mid
        else:
            hi = mid
    return lo, a[-1-lo]


def triangle_count(count):
    return count * (count - 1) // 2


def first_at(path, v, depth):
    t = len(path) - 1 - depth
    return t if t >= 0 and path[t] == v else math.inf


def quantiles(hist):
    if not hist:
        return None
    out = []
    n = sum(hist.values())
    for percent in (50, 90, 100):
        threshold = (n * percent + 99) // 100
        seen = 0
        for x, count in sorted(hist.items()):
            seen += count
            if seen >= threshold:
                out.append(x)
                break
    return out


def empty():
    return dict(train_opt=0, heldout_chosen=0, heldout_1=0, heldout_8=0,
                heldout_misses=0, missed_one_slow=0, missed_two_slow=0,
                misses=dict(excess=Counter(), fast_to_one=Counter(), slow_to_one=Counter()),
                chosen_1=0, chosen_8=0)


def analyze(rank, width, anchors, arms):
    deadlines = [math.floor(GAMMA*rank+u*math.sqrt(rank)) for u in SHOULDERS]+[12*rank]
    out = [empty() for _ in deadlines]
    gen = Random(SEED + 13 * rank + 41323 * width)
    rank_start = 1 << rank
    stratum_width = rank_start // anchors
    if stratum_width * anchors != rank_start:
        raise ValueError("equal-sized binary anchor strata required")
    for i in range(anchors):
        anchor = rank_start + i*stratum_width + gen.randrange(stratum_width)
        samples = [trace(anchor+gen.getrandbits(rank*width//4),rank) for _ in range(2*arms)]
        train, valid = samples[:arms],samples[arms:]
        sites = {1: 0, 8: 3}
        for a in train:
            sites[a[0]] = len(a)-1
        for a,b in combinations(train,2):
            d,v = common(a,b)
            sites[v] = d
        site_info=[]
        for v, d in sites.items():
            times=[first_at(a,v,d) for a in train]
            site_info.append((v,d,times))
        combos = []
        for a,b in combinations(valid,2):
            common_depth,_ = common(a,b)
            f,s = sorted([len(a)-1,len(b)-1])
            combos.append((s-common_depth,f,s))
        times1=[len(a)-1 for a in valid]
        times8=[first_at(a,8,3) for a in valid]
        for deadline, row in zip(deadlines,out):
            # Tie order favors lower depth and then smaller integer, fixed in advance.
            opt, depth, v = min((-sum(t<=deadline for t in ts),d,v) for v,d,ts in site_info)
            row["train_opt"]+=arms+opt
            row["heldout_chosen"]+=sum(first_at(a,v,depth)>deadline for a in valid)
            row["heldout_1"]+=sum(t>deadline for t in times1)
            row["heldout_8"]+=sum(t>deadline for t in times8)
            row["chosen_1"]+=v==1
            row["chosen_8"]+=v==8
            for clock, fast, slow in combos:
                if clock<=deadline:
                    continue
                row["heldout_misses"]+=1
                row["missed_one_slow"]+=fast<=deadline
                row["missed_two_slow"]+=fast>deadline
                row["misses"]["excess"][clock-deadline]+=1
                row["misses"]["fast_to_one"][max(0,fast-deadline)]+=1
                row["misses"]["slow_to_one"][slow-deadline]+=1
    rows=[]
    for name,deadline,row in zip(DEADLINE_NAMES,deadlines,out):
        h=row.pop("misses")
        row["miss_quantiles"]={key:quantiles(z) for key,z in h.items()}
        rows.append(dict(horizon=name,deadline=deadline,**row))
    return dict(k=rank,beta_quarters=width,anchors=anchors,arms_per_split=arms,
                heldout_index_pairs=anchors*triangle_count(arms),rows=rows)


def check():
    g=Random(12345)
    for k in (5,8):
        for _ in range(12):
            starts=[2**k+g.randrange(2**k) for _ in range(16)]
            ps=[trace(x,k) for x in starts]
            for a,b in combinations(ps,2):
                d,_=common(a,b)
                first={v:i for i,v in enumerate(a)}
                literal=min(max(t,first[v]) for t,v in enumerate(b) if v in first)
                if literal != max(len(a),len(b))-1-d:
                    raise ValueError("M")
            for L in (2,k,5*k):
                subsets=[set(p[:L+1]) for p in ps]
                exact=max(Counter(z for s in subsets for z in s).values())
                points={p[0] for p in ps}|{common(a,b)[1] for a,b in combinations(ps,2)}
                reduced=max(sum(v in s for s in subsets) for v in points)
                if exact != reduced:
                    raise ValueError("max-site")


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--anchors",type=int,default=64)
    p.add_argument("--arms",type=int,default=16)
    p.add_argument("--output",type=Path,default=HERE/"explore_window_site_profiles.json")
    args=p.parse_args()
    if args.anchors <= 0 or args.arms < 2:
        p.error("positive strata and at least two arms per split are required")
    check()
    records=[]
    for k in RANKS:
        for width in WIDTHS:
            records.append(analyze(k,width,args.anchors,args.arms))
            print("done",k,width,flush=True)
    receipt=dict(seed=SEED,sampling="equal anchor strata; independent offsets with replacement; disjoint training/validation clouds",quantiles=[50,90,100],rows=records)
    args.output.write_text(json.dumps(receipt,separators=(",",":"))+"\n")


if __name__=="__main__":
    main()
