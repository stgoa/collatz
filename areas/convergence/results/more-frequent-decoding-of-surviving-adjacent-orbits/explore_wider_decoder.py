"""Compare both ternary decoders on the same ordinary positive shortcut inputs."""
from decimal import Decimal, localcontext
from functools import lru_cache
import json
from pathlib import Path
import runpy


HERE = Path(__file__).resolve().parent
BASE = HERE.parent / 'one-integer-encodes-a-late-adjacent-meeting-test'
REFERENCE = runpy.run_path(str(BASE / 'explore_unary_test.py'))
step = REFERENCE['advance']
first_visits = REFERENCE['first_visits']
meeting = REFERENCE['meeting']
seeds = REFERENCE['seeds']
original_modulus = REFERENCE['modulus']


@lru_cache(maxsize=None)
def linear_modulus(j):
    if j < 16:
        return 1
    with localcontext() as context:
        context.prec = 60
        log_j = Decimal(j).ln()
        lower = (Decimal(j)*log_j).sqrt()*log_j.ln()
        q = 1
        while q < lower:
            q *= 2
        # Guard the comparison with a margin much larger than rounding error.
        if min(Decimal(q)-lower, lower-Decimal(q)/2) < Decimal('1e-40'):
            raise ArithmeticError('ambiguous dyadic rounding')
    return q


def first_low(trace, threshold):
    return next(((v,t) for v,t in trace.items() if v <= threshold), None)


def ordinary_case(j, d, size):
    q = original_modulus(j)
    qp = linear_modulus(j)
    end = 12*j
    joint = [0]*4
    low = [0]*4
    permanent = 0
    first_example = None
    for u in seeds(j,size):
        parents = [(u-1)//3**(u % m)+1 for m in (q,qp)]
        trajectory = first_visits(u,d,end)
        histories = {v:first_visits(v,d,end) for v in set(parents) if v != u}
        misses = [v != u and meeting(trajectory, histories[v]) > end for v in parents]
        joint[int(misses[0]) + 2*int(misses[1])] += 1
        opposite = (u % d == 0) != (parents[1] % d == 0)
        if opposite and not misses[1]:
            raise ValueError('opposite invariant labels met')
        permanent += opposite
        if misses[1]:
            a = first_low(trajectory,j)
            b = first_low(histories[parents[1]],j)
            low[int(a is None) + 2*int(b is None)] += 1
            if first_example is None:
                first_example = dict(start=str(u), companion=str(parents[1]), first_low=[a,b])
    return dict(rank=j,addend=d,starts=size,original_q=q,linear_q=qp,
                design='complete shell' if size == 2**j else 'one per equal stratum',
                paired_deadline_outcomes=joint,linear_miss_low_arrivals=low,
                linear_opposite_divisibility=permanent,first_linear_miss=first_example)


def check_bridge(k,n):
    end = 12*k
    if meeting(first_visits(n,1,end),first_visits(n+1,1,end)) <= end:
        raise ValueError('source is not a true adjacent miss')
    upper = lower = 0
    x, y, a, b = n, n+1, 0, 0
    catch_cap = max(1,k//4)
    proper = exact = 0
    example = None
    for t in range(4*k+1):
        if t >= 2*k and a != b:
            upper, lower = (x,y) if a>b else (y,x)
            h = abs(a-b)
            g = upper % linear_modulus(upper.bit_length()-1)
            if lower > k and upper > lower and g >= h and (upper-1)//3**h+1 == lower:
                v = (upper-1)//3**g+1
                left, right = lower, v
                for s in range(catch_cap+1):
                    if left == right:
                        budget = end-t-s
                        if meeting(first_visits(upper,1,budget),first_visits(v,1,budget)) <= budget:
                            raise ValueError('decoded pair met despite the remaining clocks')
                        if g == h:
                            exact += 1
                        else:
                            proper += 1
                            if example is None:
                                example = dict(start=str(n),clock=t,upper=str(upper),lower=str(lower),
                                               gap=h,code=g,companion=str(v),catch_clock=s,
                                               catch_value=str(left),tested_budget=budget)
                        break
                    left, right = step(left,1),step(right,1)
        a, b = a + x%2, b + y%2
        x, y = step(x,1), step(y,1)
    return dict(rank=k,start=str(n),exact_clocks=exact,proper_surrogate_clocks=proper,
                first_proper_surrogate=example)


def main():
    cases = [(j,1,2**j) for j in (16,17,18)]
    cases += [(j,1,2048) for j in (32,40,64,80,96,128,256,512)]
    cases += [(j,d,2**j if j==16 else 512) for d in (5,7,13,61) for j in (16,64)]
    rows = [ordinary_case(*case) for case in cases]
    witness_node = HERE.parent/'subdiffusive-windows-for-adjacent-meeting-deadlines'
    known = json.loads((witness_node/'check_large_shell_meetings.json').read_text())
    bridges = [check_bridge(row['k'],row['n']) for row in known['witnesses']]
    output = dict(clock='Positive shortcut with independent arrivals and inclusive deadline 12j.',
                  paired_outcomes='Four counts in order: both met, only original missed, only linear missed, both missed.',
                  low_arrivals='Among linear misses: both reached a value <=j within 12j, only upper late, only companion late, both late.',
                  ordinary=rows,
                  bridge_design='Six previously selected adjacent misses. Clocks 2k through 4k, lower site >k, catch by floor(k/4). Each reported surrogate missed the upper site through 12k-t-s.',
                  bridges=bridges)
    HERE.joinpath('explore_wider_decoder.json').write_text(
        json.dumps(output,indent=2)+'\n',encoding='utf-8')


if __name__ == '__main__':
    main()
