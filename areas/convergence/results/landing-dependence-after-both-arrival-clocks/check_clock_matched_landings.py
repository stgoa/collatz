"""Census both exact-clock product laws on complete finite survivor populations."""
from collections import defaultdict
from fractions import Fraction
import json
from pathlib import Path
from random import Random

from explore_clock_matched_landings import IntegerStrip, intersection_count, overlaps, sample_record


def require(test,message):
    if not test:
        raise ValueError(message)


def literal_path(n,k,d):
    sites = {}
    for t in range(12*k+1):
        if n in sites:
            break
        sites[n] = t
        n = n//2 if n%2 == 0 else (3*n+d)//2
    return sites


def literal_record(n,k,R,d):
    paths = [literal_path(v,k,d) for v in (n,n+1)]
    shared = paths[0].keys() & paths[1].keys()
    if any(max(paths[0][v],paths[1][v]) <= k for v in shared):
        return None
    times = []
    for path in paths:
        times.append(next(((t,v) for v,t in path.items() if t<=6*k and v<=R), (6*k+1,0)))
    return (*times,not shared)


def encoded_fraction(x):
    return [x.numerator,x.denominator]


def full_shell(k,R,d):
    X = 1 << k
    guard = 4*(R.bit_length()-1)
    strip = IntegerStrip(k,R,guard)
    clock_pairs = defaultdict(list)
    times0, times1 = defaultdict(list),defaultdict(list)
    observed = missed = count = 0
    for n in range(X,2*X):
        record = literal_record(n,k,R,d)
        if d == 1:
            require(sample_record(n,k,R) == record,"accelerated survival, first entries and 12k")
        if record is None:
            continue
        left,right,miss = record
        a,b = strip.decode(*left,0),strip.decode(*right,1)
        if a and b:
            intersection = max(0,min(a[1],b[1])-max(a[0],b[0])+1)
            require(bool(intersection)==overlaps(a,b),"inclusive strip")
        clock_pairs[left[0],right[0]].append((a,b))
        times0[left[0]].append(a)
        times1[right[0]].append(b)
        observed += overlaps(a,b)
        missed += miss
        count += 1

    pair_product,own_product = Fraction(),Fraction()
    for (t0,t1),entries in clock_pairs.items():
        first,second = zip(*entries)
        size = len(entries)
        # Independent sampling from the exact finite law includes diagonal draws.
        cross = intersection_count(first,second)
        pair_product += Fraction(cross,size)
        cross = intersection_count(times0[t0],times1[t1])
        own_product += Fraction(size*cross,len(times0[t0])*len(times1[t1]))
    return dict(k=k,d=d,cutoff=R,guard=guard,full_shell=X,survivors=count,
                actual_strip=encoded_fraction(Fraction(observed,count)),
                product_given_pair=encoded_fraction(pair_product/count),
                product_given_own_clocks=encoded_fraction(own_product/count),
                true_twelve_k_misses=missed)


def main():
    rng = Random(914606)
    for k in (128,512,1024):
        R = k*k
        for _ in range(32):
            n = (1 << k) + rng.getrandbits(k)
            require(sample_record(n,k,R) == literal_record(n,k,R,1),"large-rank literal clocks")
    for _ in range(32):
        intervals = []
        for arm in range(2):
            endpoints = [sorted([rng.randrange(50),rng.randrange(50)]) for _ in range(15)]
            intervals.append([None]+endpoints)
        require(intersection_count(*intervals)==sum(overlaps(a,b) for a in intervals[0] for b in intervals[1]),"independent interval sweep")
    rows = [full_shell(12,256,d) for d in (1,5,7,13,61)]
    Path(__file__).with_suffix(".json").write_text(json.dumps(dict(shells=rows),indent=2)+"\n")
    print("Checked complete genuine populations, the two clock-conditioned products and high-rank literal replays.")


if __name__ == "__main__":
    main()
