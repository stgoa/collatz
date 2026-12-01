"""Compare true and independently re-paired terminal words on complete positive shells."""

from collections import Counter
import json
import math
from pathlib import Path


def step(x):
    return (3*x+1)//2 if x % 2 else x//2


def physical_trace(n, k):
    states = [n]
    for _ in range(12*k):
        states.append(step(states[-1]))
        if states[-1] == 1:
            break
    # Starts above 2 which reach 1 have already visited 2. Stopping at 1
    # preserves every state in both full rectangles and visits to 5 or 85.
    return states


def reverse_word(path, t, length):
    # A label records the actual predecessor's parity at each backward step.
    out = 0
    for x in reversed(path[t-length:t]):
        out = 2*out+x%2
    return out


def summarize(pairs):
    n = sum(pairs.values())
    if n == 0:
        return dict(pairs=0)
    left, right = Counter(), Counter()
    for (x,y), count in pairs.items():
        left[x] += count
        right[y] += count
    cells = sorted(pairs)
    denominator = n*n
    support = sum(left[x]*right[y] for x,y in cells)
    tv = sum(max(0, n*pairs[x,y]-left[x]*right[y]) for x,y in cells)
    info = math.fsum(pairs[x,y]*math.log2(n*pairs[x,y]/(left[x]*right[y]))
                     for x,y in cells)/n
    return dict(pairs=n, distinct_word_pairs=len(cells), distinct_words=[len(left),len(right)],
                product_mass_on_observed_word_pairs=[support,denominator],
                total_variation=[tv,denominator], mutual_information_bits=round(info,6))


def shell(k):
    cut = 512
    lengths = sorted({4,8,k//2,k,2*k})
    targets = (5,85)
    designs = ('all_three_visits','separated_equal_phase')
    tables = {(a,design,length): Counter() for a in targets for design in designs for length in lengths}
    decoded = Counter()
    cohort = Counter()
    double_survivors = 0
    left = physical_trace(1<<k,k)
    for n in range((1<<k)+1, 2<<k, 2):
        middle, right = physical_trace(n,k), physical_trace(n+1,k)
        common = set(middle[:k+1])
        if common.isdisjoint(left[:k+1]) and common.isdisjoint(right[:k+1]):
            double_survivors += 1
            for a in targets:
                if not all(a in arm for arm in (left,middle,right)):
                    continue
                clocks = [arm.index(a) for arm in (left,middle,right)]
                eligible = [designs[0]]
                if (clocks[0] == clocks[2] and (clocks[1]-clocks[2]) % 2 == 0 and
                        (clocks[1]-clocks[2])**2 >= k):
                    eligible.append(designs[1])
                for design in eligible:
                    cohort[a,design] += 1
                # These are the genuine linked starts T(n),T(n+1).
                arms = (middle[1:],right[1:])
                times = (clocks[1]-1,clocks[2]-1)
                landings = [next(x for x in arm[:t+1] if x <= cut)
                            for arm,t in zip(arms,times)]
                for length in lengths:
                    if min(times) < length:
                        continue
                    words = tuple(reverse_word(arm,t,length) for arm,t in zip(arms,times))
                    # The earliest low site on the terminal forward segment
                    # is its last low site when reading backwards.
                    reads = [next(x for x in arm[t-length:t+1] if x <= cut)
                             for arm,t in zip(arms,times)]
                    for design in eligible:
                        tables[a,design,length][words] += 1
                        decoded[a,design,length] += reads == landings
        left = right
    results = []
    for a in targets:
        for design in designs:
            rows = []
            for length in lengths:
                row = summarize(tables[a,design,length])
                row.update(length=length, both_first_cutoffs_decoded=decoded[a,design,length])
                rows.append(row)
            results.append(dict(target=a, selection=design, cohort=cohort[a,design], terminal_words=rows))
    return dict(rank=k, odd_starts=1<<(k-1), both_edges_disjoint_through_k=double_survivors,
                cutoff=cut, by_target=results)


def selected(n, k, a):
    paths = [physical_trace(n+i,k) for i in (-1,0,1)]
    clocks = [path.index(a) for path in paths]
    if (not set(paths[1][:k+1]).isdisjoint(paths[0][:k+1]) or
            not set(paths[1][:k+1]).isdisjoint(paths[2][:k+1]) or
            clocks[0] != clocks[2] or (clocks[1]-clocks[2]) % 2 or
            (clocks[1]-clocks[2])**2 < k):
        raise ValueError('selected example failed literal verification')
    length = k
    if min(clocks) <= length:
        raise ValueError('target too early for selected word')
    words = [reverse_word(path[1:],clock-1,length) for path,clock in zip(paths[1:],clocks[1:])]
    return dict(odd_start=n, rank=k, target=a, three_first_target_clocks=clocks,
                linked_word_length=length, linked_reverse_words=[format(w, f'0{length}b') for w in words])


def main():
    result = dict(
        population='Every odd n in I_k. Both (n-1,n) and (n,n+1) miss through k on independent inclusive clocks. All three first reach a by 12k. The additional separated_equal_phase selection also requires the outer first clocks to agree, and the two distinct first clocks to have the same parity and differ by at least sqrt(k).',
        records='Last L inverse shortcut edges ending at the FIRST target visit from each linked start T(n),T(n+1). Rows use all members of the indicated cohort having both L-edge words. Probability fractions use exact unreduced numerator and denominator; mutual information is in bits rounded to six decimals.',
        shells=[shell(k) for k in (12,16,18)],
        individually_selected=[selected(1049177,20,5), selected(1051225,20,5),
                               selected(552856281,29,85)])
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    for s in result['shells']:
        print(s['rank'],[(r['target'],r['selection'],r['cohort']) for r in s['by_target']])


if __name__ == '__main__':
    main()
