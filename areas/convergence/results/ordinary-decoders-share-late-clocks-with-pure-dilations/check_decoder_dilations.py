"""Reconstruct small decoder fibers and check the common-tail clock identities."""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
import json
from pathlib import Path


def require(test, message):
    if not test:
        raise ValueError(message)


def step(x):
    return (3*x+1)//2 if x % 2 else x//2


@lru_cache(maxsize=4096)
def visits(x):
    result = {}
    while x not in result:
        if len(result) > 2000:
            raise ValueError('finite orbit guard exceeded')
        result[x] = len(result)
        x = step(x)
    require(2 in result and 1 in result, 'outside the verified positive cycle')
    return result


def meeting(x, y):
    a, b = visits(x), visits(y)
    return min(max(a[v], b[v]) for v in a.keys() & b.keys())


def at(x, t):
    for _ in range(t):
        x = step(x)
    return x


def ceil_ratio(n, d):
    return -(-n//d)


def row(j, q):
    n = 1 << j
    s = j//2
    counts = Counter()
    controls = Counter()
    by_a = [Counter() for _ in range(q)]
    for u in range(n, 2*n):
        a = u % q
        p = 3**a
        y = ceil_ratio(u, p)
        v, e = p*y, p*y-u
        by_a[a][y] += 1
        require(0 <= e < p and (p*y-e) % q == a, 'bad fiber')
        c = (a+e)*pow(p, -1, q) % q
        require(y % q == c, 'incorrect free-integer residue')
        counts['equal_upper_at_half_rank'] += at(u,s) == at(v,s)
        mu = meeting(u,y)
        mv = meeting(v,y)
        counts['unequal_full_clocks'] += mu != mv
        counts['unequal_clocks_after_7j_cap'] += max(7*j,mu) != max(7*j,mv)
        counts['decoded_12j_misses'] += mu > 12*j
        counts['pure_12j_misses_on_actual_fibers'] += mv > 12*j
        counts['opposite_12j_outcomes'] += (mu > 12*j) != (mv > 12*j)
        for d in (5, 7, 13, 61):
            require((v % d == 0) == (y % d == 0), 'unexpected control label')
            controls[d] += (u % d == 0) != (v % d == 0)

        # If an upper prefix meets Y, advancing the witness to the common
        # tail at s must work regardless of how late Y reaches that point.
        if at(u,s) == at(v,s):
            tail = at(u,s)
            low = visits(y)
            for start in (u,v):
                x = start
                for clock in range(s):
                    if x in low:
                        require(at(y,low[x]+s-clock) == tail, 'failed forward extension')
                    x = step(x)

    total_tv = Fraction()
    pure_miss = Fraction()
    for a, cells in enumerate(by_a):
        p = 3**a
        lo, hi = ceil_ratio(n,p), ceil_ratio(2*n,p)
        require(lo < hi, 'empty comparison octave')
        require(sum(cells.values()) == n//q, 'wrong number of tagged roots')
        for y,count in cells.items():
            l = max(n,p*(y-1)+1)
            h = min(2*n,p*y+1)
            expected = max(0,ceil_ratio(h-a,q)-ceil_ratio(l-a,q))
            require(count == expected, 'arithmetic lift multiplicity differs')
        all_y = cells.keys() | set(range(lo,hi))
        total_tv += sum(abs(Fraction(cells[y]*q,n) - Fraction(lo <= y < hi,hi-lo))
                        for y in all_y)/(2*q)
        pure_miss += Fraction(sum(meeting(y,p*y)>12*j for y in range(lo,hi)),q*(hi-lo))
    return dict(rank=j, modulus=q, starts=n, counts=dict(sorted(counts.items())),
                lower_mixture_total_variation=str(total_tv),
                pure_untagged_12j_probability=str(pure_miss),
                upper_control_divisibility_mismatches=dict(controls))


def main():
    result=dict(definition='Positive shortcut, full independent-clock minimax. The low-marginal TV is averaged conditionally over the uniform exponent.',
                cases=[row(j,q) for j,q in ((8,2),(10,4),(12,4),(12,8),(14,4))])
    output = Path(__file__).with_suffix('.json')
    output.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print('Verified',sum(x['starts'] for x in result['cases']),'finite decoder inputs.')


if __name__ == '__main__':
    main()
