"""Independent literal finite checks of clock conventions, two witnesses and controls."""
from collections import Counter, defaultdict
from functools import lru_cache
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ADDENDS = (5, 7, 13, 61)
EXAMPLES = (461398821539, 471118534572)


def orbit(start, d, max_steps):
    values = []
    seen = set()
    x = start
    for _ in range(max_steps+1):
        if x in seen:
            break
        seen.add(x)
        values.append(x)
        x = (3*x+d)//2 if x%2 else x//2
    return values


def first_meeting(path, other):
    first = {state:t for t,state in enumerate(path)}
    return min((max(t,first[state]) for t,state in enumerate(other) if state in first),
               default=float('inf'))


def flags_on_window(k, d):
    populations = Counter()
    for v in range(1<<(k-1), 1<<k):
        horizon = 12*k
        outer, center, right = (set(orbit(2*v+i,d,horizon)) for i in range(3))
        parent, neighbor = (set(orbit(v+i,d,horizon-1)) for i in range(2))
        mask = 4*outer.isdisjoint(center)+2*center.isdisjoint(right)+parent.isdisjoint(neighbor)
        populations[mask] += 1
    return [populations[m] for m in range(8)]


def rank_replay(k, expected):
    masks = flags_on_window(k,1)
    if masks!=expected['flags_LRC']:
        raise ValueError(f'Flag mismatch at rank {k}')
    observables = defaultdict(Counter)
    horizon = 12*k
    for v in range(1<<(k-1), 1<<k):
        starts = (2*v,2*v+1,2*v+2)
        paths = [orbit(seed,1,2000) for seed in starts]
        if any(2 not in path for path in paths):
            raise ValueError('Finite replay did not reach 2')
        ml, mr = first_meeting(paths[0],paths[1]), first_meeting(paths[1],paths[2])
        if min(ml,mr)<=horizon:
            continue
        mo = first_meeting(paths[0],paths[2])
        low = [next(t for t,x in enumerate(path) if x<=k*k) for path in paths]
        hit_1_mask = sum((1<<i) for i,path in enumerate(paths) if 1 in path[:6*k+1])
        for tag,val in [('outer',mo),('later',max(ml,mr)),('equal',int(ml==mr)),
                        ('center_late',int(low[1]>max(low[0],low[2]))),('one_mask',hit_1_mask)]:
            observables[tag][val] += 1
        for i,t in enumerate(low):
            observables[f'low{i}'][int(t>horizon)] += 1
    def cumulative(counter,window):
        return sum(n for t,n in counter.items() if t<=window)
    def ordered_quantiles(counter):
        ordered = sorted(counter.elements())
        return [ordered[max(0,(len(ordered)*p+99)//100-1)] for p in (0,25,50,75,90,99,100)]
    data = {
        'flags_LRC':masks,'double_misses':masks[6]+masks[7],
        'equal_sibling_deadlines':observables['equal'][1],
        'both_met_by_18k_24k':[cumulative(observables['later'],s*k) for s in (18,24)],
        'larger_sibling_excess_q0_25_50_75_90_99_100':[t-horizon for t in ordered_quantiles(observables['later'])],
        'outer_first_meeting_q0_25_50_75_90_99_100':ordered_quantiles(observables['outer']),
        'outer_met_by_4_8_16_k':[cumulative(observables['outer'],s) for s in (4,8,16,k)],
        'center_lands_after_both_outers':observables['center_late'][1],
        'first_low_after_12k_left_center_right':[observables[f'low{i}'][1] for i in range(3)],
        'first_1_by_6k_arm_bitmask':[observables['one_mask'][i] for i in range(8)],
    }
    if any(value!=expected[tag] for tag,value in data.items()):
        raise ValueError(f'Ancillary mismatch at rank {k}')
    return {'rank':k,'parents':1<<(k-1),**data}


def unequal_slope_candidates(k):
    """All independent clocks <=k, both orders of the two adjacent inputs."""
    scale = 1 << k
    powers = [3**a for a in range(k+1)]
    # Upper additive endpoint error after a odd inputs, in units of 1/scale.
    errors = [(p << (k-a))-scale for a,p in enumerate(powers)]
    candidates = 0
    for i in range(k+1):
        for j in range(i+1):
            for a in range(i+1):
                for b in range(j+1):
                    second = powers[b] << (i-j)
                    difference = (powers[a]-second)*scale
                    if not difference:
                        continue
                    for step in (-1,1):
                        shift = int(step<0)
                        lower = step*second*scale-(errors[a] << i)
                        upper = step*second*scale+(errors[b] << i)
                        divisor = difference
                        if divisor<0:
                            lower,upper,divisor = -upper,-lower,-divisor
                        first = max(scale+shift, -((-lower)//divisor))
                        last = min(2*scale-1+shift, upper//divisor)
                        candidates += first<=last
    return candidates


@lru_cache(maxsize=None)
def surviving_prefixes(h, offset, remaining):
    """Count binary roots for which a pair of affine formulas stay distinct."""
    if h==0 and offset==0:
        return 0
    if remaining==0 or h>remaining:
        return 1 << remaining
    total = 0
    for left in (0,1):
        right = (left+offset)%2
        gap = h+right-left
        if gap<0:
            gap, delta = 1,(1-3*offset)//2
        else:
            delta = ((3 if right else 1)*offset + right - 3**gap*left)//2
            if gap==0:
                delta = abs(delta)
        total += surviving_prefixes(gap,delta,remaining-1)
    return total


def seven_step_rate(k,late):
    candidates=unequal_slope_candidates(k)
    if candidates:
        raise ValueError('Unequal-slope contact was not excluded')
    early=surviving_prefixes(0,1,k-7)
    return {'rank':k,'parents_on_progression':1<<(k-7),'unequal_slope_candidates':candidates,
            'early_double_misses':early, 'late_double_misses':late}


def witness(v):
    paths = [orbit(2*v+i,1,2000) for i in range(3)]
    if any(2 not in path for path in paths):
        raise ValueError('Finite witness did not reach 2')
    landings = [next((t,x) for t,x in enumerate(path) if x<=39**2) for path in paths]
    hit_two = [path.index(2) for path in paths]
    stage = [0 if t<=468 else 1 if land[0]<=468 else 2 for t,land in zip(hit_two,landings)]
    return {
        'v':v,'raw_starts':[2*v+i for i in range(3)],'first_k_squared_clock_site':landings,
        'first_two_clocks':hit_two,'coded_stage':sum(3**i*s for i,s in enumerate(stage)),
        'sibling_meetings':[first_meeting(paths[i],paths[i+1]) for i in (0,1)],
        'outer_meeting':first_meeting(paths[0],paths[2]),
    }


def main():
    data=json.loads((HERE/'explore_sibling_census.json').read_text())
    rows={r['rank']:r for r in data['complete_shells']}
    if set(rows)!={12,16,*range(30,40)}:
        raise ValueError('Unexpected complete ranks')
    for k,r in rows.items():
        f=r['flags_LRC']
        if sum(f)!=r['parents'] or r['parents']!=1<<(k-1) or f[6]+f[7]!=r['double_misses']:
            raise ValueError(f'Inconsistent cohort at {k}')
    full=[rank_replay(k,rows[k]) for k in (12,16)]
    examples=[witness(v) for v in EXAMPLES]
    top=rows[39]
    if not (examples[0]['coded_stage']==26 and top['all_stages_at_12k']['codes']['26']==1):
        raise ValueError('All-arms-high witness')
    if not (EXAMPLES[1]%64==44 and examples[1]['coded_stage']==13
            and top['sevenstep_stages_at_12k']['no_arm_at_2']==1):
        raise ValueError('Seven-step witness')
    if any(min(e['sibling_meetings'])<=468 for e in examples):
        raise ValueError('The witnesses must miss both edges')
    controls=[{'addend':d,'rank':10,'parents':512,'flags_LRC':flags_on_window(10,d)} for d in ADDENDS]
    rates=[seven_step_rate(k,rows[k]['sevenstep']['count']) for k in (38,39)]
    # Independent moderate shell check of the binary survivor recursion.
    small_k=20
    early=0
    for w in range((1<<small_k)+88,1<<(small_k+1),128):
        paths=[set(orbit(w+i,1,small_k)) for i in range(3)]
        early+=paths[1].isdisjoint(paths[0]) and paths[1].isdisjoint(paths[2])
    if early!=surviving_prefixes(0,1,small_k-7):
        raise ValueError('Early progression population')
    result={'seven_step_conditional_rates':rates,'rank20_literal_progression_early':early,
            'literal_positive_complete_shells':full,'literal_control_complete_shells':controls,
            'rank_39_literal_witnesses':examples}
    (HERE/'check_sibling_clocks.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print('Literal positive shells, controls, and two rank-39 witnesses passed.')


if __name__=='__main__':
    main()
