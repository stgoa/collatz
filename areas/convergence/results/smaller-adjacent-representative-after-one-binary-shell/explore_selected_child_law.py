"""Exact finite selected-child census on the positive raw 3x+1 shortcut.

Default: reproduce the neighboring JSON. Larger example:
python3 explore_selected_child_law.py --shells 20 22 24 --output larger.json
"""
import argparse
from collections import Counter, defaultdict
from fractions import Fraction
import json
from pathlib import Path

STARTS = (4, 6, 8, 10)
BITS = max(STARTS)


def step(x, d=1):
    return (3*x+d)//2 if x % 2 else x//2


def require(ok, message):
    if not ok:
        raise ValueError(message)


def make_word(r, t):
    x, odds = r, 0
    for _ in range(t):
        odds += x % 2
        x = step(x)
    return 3**odds, x, odds


WORDS = [[make_word(r, t) for r in range(1 << t)] for t in range(BITS+1)]


def word(x, t):
    m, r, odds = WORDS[t][x % (1 << t)]
    return m*(x >> t)+r, odds


def advance(x, t):
    while t > BITS:
        x, _ = word(x, BITS)
        t -= BITS
    return word(x, t)[0]


class RootDepths:
    def __init__(self, k):
        limit = 1 << min(17, max(k, BITS+2))
        self.small = [-1]*limit
        self.small[2] = 0
        for x in range(1, limit):
            path = []
            while x >= limit or self.small[x] < 0:
                path.append(x)
                require(len(path) <= 10000, "unverified path to 2")
                x = step(x)
            dist = self.small[x]
            for x in reversed(path):
                dist += 1
                if x < limit:
                    self.small[x] = dist

    def depth(self, x):
        cost = 0
        while x >= len(self.small):
            # T(x) >= x/2 excludes reaching 2 during this block.
            x = advance(x, BITS)
            cost += BITS
            require(cost <= 10000, "unverified path to the finite cache")
        return self.small[x]+cost


def flags(n, k, left, right):
    """(1,A,E,F), with inclusive windows [0,k], [0,12k], [k,12k]."""
    high, gap = max(left, right), abs(left-right)
    deep, shallow = (n, n+1) if left >= right else (n+1, n)

    def misses(t):
        return high > t and (gap > t or advance(deep, t) != advance(shallow, t-gap))

    # Before the first hit on 2, equal states have equal remaining depth.
    # A shared state can be prolonged to clock t on the deeper arm.
    # If both paths hit 2 by t, each includes 2 in the late window of length >=1.
    a, e = misses(k), misses(12*k)
    # When one arm was late to 2, every witness has clock lag equal to gap.
    f = e or (high > 12*k and gap > 11*k)
    require(not f or a, "a meeting by k must persist into [k,12k]")
    return 1, int(a), int(e), int(f)


def select(n, k, ends):
    """First eligible t and first j; ends are the unequal parent states at k."""
    for t in STARTS:
        if t >= k:
            break
        (x, p), (y, q) = word(n, t), word(n+1, t)
        if p == q:
            continue
        anchor, target = ends
        if p > q:
            x, anchor, target = y, target, anchor
        h = abs(p-q)
        v = (x & -x).bit_length()-1
        a = t+v
        local = k-a
        if local < 1:
            continue
        u = x >> v
        # Require the last ladder endpoint to match the higher-count parent arm.
        if advance(3**h*u, local) != target:
            continue
        w, previous = u, anchor
        for j in range(1, h+1):
            w *= 3
            current = advance(w, local)
            b = w.bit_length()-1
            if (b < k and a+b >= k and a+12*b <= 12*k and
                    ((previous, current) == ends or (current, previous) == ends)):
                require(advance(w+1, local) == previous, "adjacent bridge mismatch")
                return w, t, j, h, a
            previous = current
    return None


def valuation(n):
    j = 0
    while n % 3 == 0:
        n //= 3
        j += 1
    return j


def zero():
    return [0, 0, 0, 0]


def add(row, z, weight=1):
    for i, value in enumerate(z):
        row[i] += weight*value


def census(k, depths):
    N = 1 << k
    source, accepted, selected, image = zero(), zero(), zero(), zero()
    weights, missed_parents, methods = Counter(), Counter(), Counter()
    by_source = defaultdict(zero)
    left_depth, left_end = depths.depth(N), advance(N, k)
    for n in range(N, 2*N):
        right_depth, right_end = depths.depth(n+1), advance(n+1, k)
        z = flags(n, k, left_depth, right_depth)
        add(source, z)
        if z[1]:
            choice = select(n, k, (left_end, right_end))
            if choice is not None:
                w, t, j, h, _ = choice
                weights[w] += 1
                if z[3]:
                    missed_parents[w] += 1
                methods[t, j, h] += 1
                add(accepted, z)
                add(by_source[w.bit_length()-1, valuation(w)], z)
        left_depth, left_end = right_depth, right_end

    classes = {g: [zero(), zero(), zero()] for g in by_source}
    hist = defaultdict(zero)
    for w in range(3, N, 6):
        b = w.bit_length()-1
        g = b, valuation(w)
        if g not in classes:
            continue
        ref, weighted, unique = classes[g]
        z = flags(w, b, depths.depth(w), depths.depth(w+1))
        add(ref, z)
        count = weights[w]
        if count:
            require(not missed_parents[w] or z[3], "missed parent selected meeting child")
            add(weighted, z, count)
            add(unique, z)
            add(selected, z, count)
            add(image, z)
            add(hist[count], z)

    # Do not assign any mass to strata absent from the selected population.
    # If our sample gives survivors positive mass, its finite reference contains them.
    expected = [Fraction(), Fraction(), Fraction()]
    for ref, weighted, unique in classes.values():
        expected[0] += Fraction(weighted[0]*ref[3], ref[0])
        if weighted[1]:
            require(ref[1] > 0, "survivor outside its reference population")
            expected[1] += Fraction(weighted[1]*ref[3], ref[1])
        expected[2] += Fraction(unique[0]*ref[3], ref[0])
    return dict(k=k, sources=source, accepted_sources=accepted,
                weighted_children=selected, distinct_children=image,
                matched_expected_F_counts=[[x.numerator,x.denominator] for x in expected],
                incoming=[[m,*z] for m,z in sorted(hist.items())],
                by_child_stratum=[[*g,*groups,by_source[g]]
                                  for g,groups in sorted(classes.items())],
                choices_by_t_j_h=[[*key,val] for key,val in sorted(methods.items())])


def trace(n, t, d=1):
    values = [n]
    for _ in range(t):
        values.append(step(values[-1], d))
    return values


def literal_flags(n, k, d=1):
    x, y = trace(n, 12*k, d), trace(n+1, 12*k, d)
    return (1, int(set(x[:k+1]).isdisjoint(y[:k+1])),
            int(set(x).isdisjoint(y)), int(set(x[k:]).isdisjoint(y[k:])))


def literal_choice(n, k):
    left, right = trace(n, k), trace(n+1, k)
    for t in STARTS:
        if t >= k:
            break
        p, q = sum(x % 2 for x in left[:t]), sum(x % 2 for x in right[:t])
        if p == q:
            continue
        lo, hi = (left, right) if p < q else (right, left)
        u, a = lo[t], t
        while u % 2 == 0:
            u //= 2
            a += 1
        if a >= k:
            continue
        h = abs(q-p)
        if trace(3**h*u, k-a)[-1] != hi[-1]:
            continue
        for j in range(1, h+1):
            w = 3**j*u
            b = w.bit_length()-1
            if b < k and k <= a+b <= a+12*b <= 12*k:
                if {trace(w, k-a)[-1], trace(w+1, k-a)[-1]} == {left[-1], right[-1]}:
                    return w, t, j, h, a
    return None


def examples(depths):
    rows = []
    for k,n in ((16,65539),(16,65546),(16,70371),(16,74790),(16,84142),(16,112189),(16,68479),
                (18,270694),(20,1576495)):
        z = literal_flags(n,k)
        require(z == flags(n,k,depths.depth(n),depths.depth(n+1)), "parent trace mismatch")
        ends = tuple(trace(x,k)[-1] for x in (n,n+1))
        c = select(n,k,ends) if z[1] else None
        require(c == literal_choice(n,k), "first-choice raw replay mismatch")
        child_z = None
        if c:
            w, _, _, _, a = c
            b = w.bit_length()-1
            child_ends = {trace(x,k-a)[-1] for x in (w,w+1)}
            require(set(ends)==child_ends and b < k and k <= a+b <= a+12*b <= 12*k,
                    "literal shifted window check failed")
            child_z = literal_flags(w,b)
            require(child_z==flags(w,b,depths.depth(w),depths.depth(w+1)), "child trace mismatch")
        rows.append([k,n,z,c,child_z])
    controls = []
    # Divisibility by d persists, and the splice T_d(w/3)=T_d(w+1) fails.
    for d in (5,7,13,61):
        w = 3*d
        s, r = step(w//3,d), step(w+1,d)
        z = literal_flags(w,w.bit_length()-1,d)
        require(s != r and z == (1,1,1,1), "control mismatch")
        controls.append([d,w,s,r,z])
    return rows, controls


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--shells",nargs="+",type=int,default=[16,18])
    cli.add_argument("--output",type=Path,default=Path(__file__).with_suffix(".json"))
    args = cli.parse_args()
    require(all(6 <= k <= 26 for k in args.shells), "supported shell range is 6 through 26")
    depths = RootDepths(max(args.shells))
    pairs, controls = examples(depths)
    result = dict(starts=STARTS,counts_order=["N","A","E","F"],
                  by_child_stratum_order=["child_shell","exact_v3","uniform_odd_reference",
                                          "weighted_child","distinct_child","accepted_parent"],
                  incoming_order=["multiplicity","distinct_N","distinct_A","distinct_E","distinct_F"],
                  matched_expected_F_counts_order=["weighted","weighted_child_A","distinct"],
                  single_pair_order=["k","n","parent_flags","selected_w_t_j_h_shift_or_null","child_flags"],
                  single_pairs=pairs,control_order=["d","w","T_d(w/3)","T_d(w+1)","literal_flags"],
                  controls=controls,shells=[census(k,depths) for k in sorted(set(args.shells))])
    args.output.write_text(json.dumps(result,separators=(",",":"))+"\n")


if __name__ == "__main__":
    main()
