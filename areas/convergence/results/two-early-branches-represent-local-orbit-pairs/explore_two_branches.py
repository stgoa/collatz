"""Count ordered offset pairs and landing collisions in complete positive shells."""
from collections import Counter
import json
from pathlib import Path


def step(x, increment):
    return (3*x + increment)//2 if x % 2 else x//2


def record(v, t, k, increment, cutoffs):
    x = v
    odd = 0
    for j in range(1, k + 1):
        odd += x % 2
        x = step(x, increment)
        if j == t:
            early = x, odd
    tip = x
    landings = []
    for bound in cutoffs:
        steps = 0
        while x > bound:
            x = step(x, increment)
            steps += 1
            if steps > 10000:
                raise ValueError(f'unresolved positive trajectory from {v}')
        landings.append(x)
    return early, tip, tuple(landings)


def unequal(hist, n):
    return n*n - sum(a*a for a in hist.values())


def census(k, u, t, increment):
    length = 1 << k
    width = 1 << u
    cutoffs = [256,64,16,8,4,2,1] if increment == 1 else []
    data = [record(v, t, k, increment, cutoffs) for v in range(length, 2*length + width - 1)]
    pairs = kept = outside = triples = squares = 0
    land_miss = [0]*len(cutoffs)
    land_kept = [0]*len(cutoffs)
    for anchor in range(length):
        block = data[anchor:anchor + width]
        early = Counter(row[0] for row in block)
        # Counter preserves first occurrence, the least offset, on tied multiplicities.
        common = early.most_common(2)
        tail = width - sum(count for _, count in common)
        outside += tail
        squares += tail*tail
        triples += width**3 - 3*width*sum(c*c for c in early.values()) + 2*sum(c**3 for c in early.values())
        pairs += unequal(Counter(row[1] for row in block), width)
        selected = 0
        a = b = None
        if len(common) == 2:
            a, b = (next(row for row in block if row[0] == key) for key, _ in common)
            selected = 2*common[0][1]*common[1][1]
            if a[1] != b[1]:
                kept += selected
        for j in range(len(cutoffs)):
            land_miss[j] += unequal(Counter(row[2][j] for row in block), width)
            if selected and a[2][j] != b[2][j]:
                land_kept[j] += selected
        if anchor < 10:
            direct = [(left,right) for left in block for right in block if left[1] != right[1]]
            if len(direct) != unequal(Counter(row[1] for row in block), width):
                raise ValueError('endpoint census mismatch')
            chosen = {key for key,_ in common}
            direct_kept = sum(l[0] in chosen and r[0] in chosen for l,r in direct)
            if direct_kept != (selected if selected and a[1] != b[1] else 0):
                raise ValueError('representative census mismatch')
    if squares*width > triples or not (0 <= pairs-kept <= 2*width*outside):
        raise ValueError('finite probability inequality failed')
    if any(a < b for a,b in zip(land_miss,land_miss[1:])) or any(m-y > pairs-kept for m,y in zip(land_miss,land_kept)):
        raise ValueError('landing coarsening failed')
    return {'k':k,'u':u,'t':t,'increment':increment,'anchors':length,'ordered_pairs':length*width**2,
            'different_endpoints':pairs,'different_endpoints_from_top_two':kept,
            'outside_top_two_single_draws':outside,'outside_top_two_squared_numerators':squares,
            'three_different_early_labels':triples,'ordered_triples':length*width**3,
            'first_landings_from_time_k':[{'cutoff':cutoff,'different_landings':m,'different_landings_from_top_two':y}
                                         for cutoff,m,y in zip(cutoffs,land_miss,land_kept)]}


def main():
    cases = [(12,3,7,1), (15,3,9,1),(15,3,12,1),(15,4,12,1)]
    cases.extend((11,3,8,increment) for increment in (5,7,13,61))
    receipt = {'sampling':'All anchors in [2^k,2^(k+1)), all ordered pairs of offsets from 0 through 2^u−1 with replacement; independent integer clocks. Top two classes sorted by multiplicity, then least offset. Controls count endpoint and class events only.',
               'rows':[census(*case) for case in cases]}
    Path(__file__).with_suffix('.json').write_text(json.dumps(receipt,indent=2)+'\n')


if __name__=='__main__':
    main()
