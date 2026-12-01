"""Full adjacent-survivor rejection sampling, with exact two-clock matching."""
import argparse
from bisect import bisect_left, bisect_right
from collections import defaultdict
from functools import lru_cache
import json
from math import fsum, log, sqrt
from pathlib import Path
from random import Random

BLOCK = 10
MASK = (1 << BLOCK) - 1
SEED = 12716551


def step(x):
    return (3*x + 1)//2 if x & 1 else x//2


def jump_parameters(x):
    odds = 0
    for _ in range(BLOCK):
        odds += x & 1
        x = step(x)
    return 3**odds, x


JUMPS = [jump_parameters(x) for x in range(1 << BLOCK)]


def jump(x):
    slope, intercept = JUMPS[x & MASK]
    return slope*(x >> BLOCK) + intercept


def advance(x, clocks):
    blocks, remaining = divmod(clocks, BLOCK)
    for _ in range(blocks):
        x = jump(x)
    for _ in range(remaining):
        x = step(x)
    return x


def synchronized_prefix(n, k):
    a, b = n, n+1
    for _ in range(k//BLOCK):
        a, b = jump(a), jump(b)
        if a == b:
            return None
    remaining = k % BLOCK
    a, b = advance(a, remaining), advance(b, remaining)
    return None if a == b else (a, b)


@lru_cache(maxsize=32768)
def passage(x, cutoff, budget):
    t = 0
    while t < budget and x > cutoff:
        if x > cutoff << BLOCK and t+BLOCK <= budget:
            x = jump(x)
            t += BLOCK
        else:
            x = step(x)
            t += 1
    return (t, x) if x <= cutoff else (budget+1, 0)


def literal_sites(x, deadline):
    clocks = {}
    for i in range(deadline+1):
        if x in clocks:
            break
        clocks[x] = i
        x = step(x)
    return clocks


def sample_record(n, k, cutoff):
    endpoints = synchronized_prefix(n, k)
    if endpoints is None:
        return None
    starts = (n,n+1)
    land = [passage(x,cutoff,6*k) for x in starts]
    roots = []
    for x, (time, y) in zip(starts, land):
        if y:
            elapsed, root = passage(y,1,12*k-time)
            roots.append(time+elapsed if root else None)
        else:
            elapsed, root = passage(x,1,12*k)
            roots.append(elapsed if root else None)
    if None in roots:
        # Covers arbitrarily long transients and other possible components.
        a, b = (literal_sites(x,12*k) for x in starts)
        shared = a.keys() & b.keys()
        if any(max(a[v],b[v]) <= k for v in shared):
            return None
        missed = not shared
    else:
        if max(roots) <= k:
            return None
        slow = int(roots[1] > roots[0])
        lag = abs(roots[0]-roots[1])
        if lag <= k and endpoints[slow] == advance(starts[1-slow],k-lag):
            return None
        missed = False
    return (*land, bool(missed))


class IntegerStrip:
    def __init__(self, k, cutoff, guard):
        self.k = k
        self.cutoff = cutoff
        self.guard = guard
        self.powers = [1]
        for _ in range(6*k):
            self.powers.append(3*self.powers[-1])
        if 2*(cutoff+guard) >= 3*cutoff:
            raise ValueError("the interval decoder requires guard < cutoff/2")

    def decode(self, t, y, arm):
        if not y:
            return None
        X, R, G = (1 << self.k), self.cutoff, self.guard
        scaled = y << t
        # The largest admissible grade is the only one that can meet the octave.
        s = bisect_right(self.powers, scaled//(X+arm))-1
        if s < 0:
            return None
        d = self.powers[s]
        lo = max(X, -(-(scaled*R)//(d*(R+G)))-arm)
        hi = min(2*X-1, scaled//d-arm)
        return (lo, hi) if lo <= hi else None


def overlaps(a,b):
    return bool(a and b and max(a[0],b[0]) <= min(a[1],b[1]))


def intersection_count(first, second):
    """Count all intersecting pairs of integer intervals, including index diagonals."""
    lower = sorted(b[0] for b in second if b)
    upper = sorted(b[1] for b in second if b)
    return sum(bisect_right(lower,a[1])-bisect_left(upper,a[0]) for a in first if a)


def row_score(records, k, R, rank_tests):
    guard = 4*(R.bit_length()-1)
    strip = IntegerStrip(k,R,guard)
    groups = defaultdict(list)
    observed, missing = 0, 0
    for left, right, _ in records:
        a, b = strip.decode(*left,0), strip.decode(*right,1)
        observed += overlaps(a,b)
        missing += not left[1] or not right[1]
        groups[left[0],right[0]].append((a,b))
    cross_terms, singletons = [], 0
    for cell in groups.values():
        m = len(cell)
        if m == 1:
            singletons += 1
            continue
        first, second = zip(*cell)
        successes = intersection_count(first,second)-sum(overlaps(a,b) for a,b in cell)
        cross_terms.append(successes/(m-1))
    cross_score = fsum(cross_terms)
    n = len(records)
    # One-sided simultaneous confidence across three sampled ranks, for P and Q.
    u = sqrt(log(2*rank_tests/0.05)/(2*n))
    return dict(n=n, guard=guard, observed=observed, clock_cells=len(groups),
                singleton_observations=singletons, unresolved_cut=missing,
                crossed_weight_sum=cross_score,
                null_lower=cross_score/n, null_upper=(cross_score+singletons)/n,
                joint_tv_lower_95_simultaneous=max(0.,(observed-cross_score-singletons)/n-4*u))


def run(k, count, rank_tests):
    rng = Random(SEED + k)
    R = 1 << (2*(k.bit_length()-1))
    data = []
    raw = 0
    while len(data) < count:
        n = (1 << k)+rng.getrandbits(k)
        raw += 1
        row = sample_record(n,k,R)
        if row is not None:
            data.append(row)
    result = dict(k=k, cutoff=R, raw_candidates=raw, accepted=len(data),
                  twelve_k_misses=sum(r[2] for r in data), strip=row_score(data,k,R,rank_tests))
    print(k,raw,result["twelve_k_misses"],result["strip"],flush=True)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ranks",type=int,nargs="+",default=[128,512,1024])
    parser.add_argument("--accepted",type=int,default=65536)
    parser.add_argument("--output",type=Path,default=Path(__file__).resolve().with_suffix(".json"))
    args=parser.parse_args()
    ranks = [run(k,args.accepted,len(args.ranks)) for k in args.ranks]
    args.output.write_text(json.dumps(dict(seed=SEED,ranks=ranks),indent=2)+"\n")


if __name__ == "__main__":
    main()
