"""Compare actual low-entry clocks and count-based rectangles on integer paths."""
import hashlib
import json
import math
from pathlib import Path


def ceil_drift_multiple(value):
    """Smallest m with (4/3)^m >= 4^value, by exact integer comparison."""
    if value < 0:
        # For nonzero value the logarithmic ratio is irrational.
        return 1 - ceil_drift_multiple(-value)
    low, high = 0, 5 * value
    while low < high:
        mid = (low + high) // 2
        if 1 << (2 * mid) >= (1 << (2 * value)) * 3**mid:
            high = mid
        else:
            low = mid + 1
    return low


def trace(seed, addend, stop, t, cut):
    states = []
    odd_count = 0
    first = None
    x = seed
    for j in range(stop + 1):
        states.append(x)
        if first is None and x <= cut:
            first = j
        is_odd = x % 2
        if j < t:
            odd_count += is_odd
        x = (3*x + addend)//2 if is_odd else x//2
    return states, first, odd_count


def seeds(k, size):
    if size == 2**k:
        return range(2**k, 2**(k + 1))
    width = 2**k // size
    def representative(j):
        data = f'common-restart-v1/{k}/{j}'.encode('ascii')
        bits = hashlib.shake_256(data).digest((k+7)//8)
        return 2**k + width*j + int.from_bytes(bits, 'big') % width
    return (representative(j) for j in range(size))


def budget_states(path, clock, budget, addend):
    if budget < 0:
        return set()
    span = path[clock:clock+budget+1]
    while len(span) <= budget:
        y = span[-1]
        span.append((3*y+addend)//2 if y % 2 else y//2)
    return set(span)


def estimated_clock(k, t, p, count):
    return t-2*count + ceil_drift_multiple(k-t+2*count-p)


def parameters(k):
    p = (k-1).bit_length()
    t = max(k, (24*(k-p))//5 - 4*math.isqrt(k*k.bit_length()))
    return p, t


def compare(k, addend, size):
    p, t = parameters(k)
    cut = 2**p
    survivor = misses = early = absent = compared = disagree = 0
    actual_one_sided = predicted_one_sided = 0
    errors = []
    witness = None
    for n in seeds(k,size):
        arms = [trace(n+i,addend,12*k,t,cut) for i in (0,1)]
        (x,j,_), (z,l,_) = arms
        if not set(x[:k+1]).isdisjoint(z[:k+1]):
            continue
        survivor += 1
        actual_miss = set(x).isdisjoint(z)
        misses += actual_miss
        if j is None or l is None:
            absent += 1
            continue
        early += min(j,l) <= t
        if min(j,l) <= t:
            continue
        values = []
        estimates = []
        for path, clock, count in arms:
            predicted = estimated_clock(k,t,p,count)
            estimates.append(predicted)
            values.append(budget_states(path,clock,12*k-predicted,addend))
        error = max(abs(estimate-clock) for estimate, clock in zip(estimates,(j,l)))
        errors.append(error)
        predicted_miss = values[0].isdisjoint(values[1])
        compared += 1
        disagree += actual_miss != predicted_miss
        if actual_miss != predicted_miss and witness is None:
            witness = dict(n=n, landing_values=[x[j],z[l]], clocks=[j,l],
                           estimated_clocks=estimates, actual_miss=actual_miss)
        actual_one_sided += actual_miss and not predicted_miss
        predicted_one_sided += predicted_miss and not actual_miss
    errors.sort()
    return dict(k=k,addend=addend,design='complete' if size==2**k else 'one per equal stratum',
                starts=size,low_cutoff=cut,restart=t,survivors=survivor,actual_misses=misses,
                either_entrance_after_12k=absent,either_early_given_both_seen=early,
                comparisons=compared,first_disagreement=witness,decisions_differ=disagree,only_actual_misses=actual_one_sided,
                only_predicted_misses=predicted_one_sided,
                ceiling_clock_max_error_quantiles_50_90_100=(
                    [errors[(len(errors)-1)*q//100] for q in (50,90,100)] if errors else []))


def selected_late_pairs():
    source = (Path(__file__).resolve().parent.parent /
              'subdiffusive-windows-for-adjacent-meeting-deadlines' / 'check_large_shell_meetings.json')
    rows = []
    for original in json.loads(source.read_text(encoding='utf-8'))['witnesses']:
        k, n = original['k'], original['n']
        p, t = parameters(k)
        arms = [trace(n+i,1,20*k,t,2**p) for i in (0,1)]
        clocks = [arm[1] for arm in arms]
        if None in clocks:
            raise ValueError('expected both verified paths to enter the cutoff')
        if not set(arms[0][0][:12*k+1]).isdisjoint(arms[1][0][:12*k+1]):
            raise ValueError('selected path already meets by the deadline')
        estimates = [estimated_clock(k,t,p,count) for _,_,count in arms]
        values = [budget_states(path,clock,12*k-estimate,1)
                  for (path,clock,_), estimate in zip(arms,estimates)]
        rows.append(dict(k=k,n=n,restart=t,low_cutoff=2**p,clocks=clocks,
                         estimated_clocks=estimates,applicable=min(clocks)>t,
                         landing_values=[path[clock] for path,clock,_ in arms],
                         predicted_miss=values[0].isdisjoint(values[1]),actual_miss=True))
    return rows


if __name__ == '__main__':
    cases = [(12,1,4096),(35,1,4096),(64,1,2048),(128,1,1024),(256,1,1024),
             (512,1,512),(1024,1,256)] + [(10,d,1024) for d in (5,7,13,61)]
    rows = [compare(*entry) for entry in cases]
    receipt = dict(shell_designs=rows,selected_known_misses=selected_late_pairs())
    Path(__file__).with_suffix('.json').write_text(json.dumps(receipt,indent=2)+'\n',encoding='utf-8')
    for row in rows:
        print(row['k'], row['addend'], row['survivors'], row['comparisons'], row['decisions_differ'])
