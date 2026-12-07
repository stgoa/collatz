"""Exact independent-clock tests for an explicitly decoded integer pair."""
import hashlib
import json
import math
from pathlib import Path


def modulus(j):
    bits = max(1, j.bit_length())
    size = max(1, 4*j // (bits * bits.bit_length()))
    return 1 << (size.bit_length()-1)


def companion(u):
    j = max(1, u.bit_length()-1)
    gap = u % modulus(j)
    return (u-1) // 3**gap + 1, gap


def advance(x, d):
    return (3*x+d)//2 if x % 2 else x//2


def first_visits(x, d, stop):
    times = {}
    for t in range(stop+1):
        if x in times:
            break
        times[x] = t
        x = advance(x,d)
    return times


def meeting(a, b):
    return min((max(a[x],b[x]) for x in a.keys() & b.keys()), default=math.inf)


def seeds(j, size):
    width = 2**j // size
    for i in range(size):
        if width == 1:
            yield 2**j + i
        else:
            key = f'unary-positive-v1/{j}/{i}'.encode('ascii')
            token = hashlib.shake_256(key).digest((j+7)//8)
            yield 2**j + i*width + int.from_bytes(token, 'big') % width


def ordinary(j, d, size):
    clocks = sorted({j, 12*j, math.isqrt(j**3), max(12*j,j*j//j.bit_length()**4)})
    misses = dict.fromkeys(clocks,0)
    identical = residue_cut = 0
    missed_example = None
    for u in seeds(j,size):
        p,h = companion(u)
        identical += p == u
        residue_cut += (u % d == 0) != (p % d == 0)
        m = 0 if p == u else meeting(first_visits(u,d,clocks[-1]), first_visits(p,d,clocks[-1]))
        for c in clocks:
            misses[c] += m>c
        if m>12*j and missed_example is None:
            missed_example = dict(upper=u,ternary_digits=h,companion=p)
    return dict(rank=j,addend=d,modulus=modulus(j),starts=size,
                design='complete shell' if size==2**j else 'one per equal stratum',
                identical=identical,opposite_divisibility=residue_cut,misses=misses,
                first_observed_12j_miss=missed_example)


def decoded_clocks(n,k):
    x,y=n,n+1
    a=b=0
    found=[]
    for t in range(4*k+1):
        if t>=2*k and min(x,y)>k and a!=b:
            u,l=max(x,y),min(x,y)
            p,h=companion(u)
            if h==abs(a-b) and p==l:
                found.append(dict(t=t,upper=u,companion=l,ternary_digits=h))
        a+=x%2
        b+=y%2
        x=advance(x,1)
        y=advance(y,1)
    return found


def genuine_misses(k, selected=None):
    tested=misses=represented=0
    example=None
    for n in (range(2**k,2**(k+1)) if selected is None else selected):
        tested+=1
        if meeting(first_visits(n,1,12*k),first_visits(n+1,1,12*k))<=12*k:
            if selected is not None:
                raise ValueError('selected genuine miss already meets')
            continue
        misses+=1
        found=decoded_clocks(n,k)
        represented+=bool(found)
        if found and example is None:
            example=dict(n=n,**found[0])
        for row in found:
            left=first_visits(row['upper'],1,12*k-row['t'])
            right=first_visits(row['companion'],1,12*k-row['t'])
            if meeting(left,right)!=math.inf:
                raise ValueError('exact restart lost original disjointness')
    return dict(rank=k,design='complete shell' if selected is None else 'selected known misses',
                tested=tested,genuine_misses=misses,with_exact_representation=represented,
                first_witness=example)


if __name__=='__main__':
    folder=Path(__file__).resolve().parent
    cases=[(j,1,2**j) for j in (12,16,18)]+[(j,1,2048) for j in (35,64,128,256,512,1024)]
    cases.extend((10,d,1024) for d in (5,7,13,61))
    ordinary_rows=[ordinary(*case) for case in cases]
    examples=json.loads((folder.parent/'subdiffusive-windows-for-adjacent-meeting-deadlines' /
                         'check_large_shell_meetings.json').read_text(encoding='utf-8'))['witnesses']
    genuine=[genuine_misses(k) for k in (12,16)]
    for k in sorted({row['k'] for row in examples}):
        genuine.append(genuine_misses(k,[r['n'] for r in examples if r['k']==k]))
    output=dict(ordinary_unconditioned=ordinary_rows,genuine_adjacent_misses=genuine,
                selected_clock_test='2k <= t <= 4k; both states > k; positive gap exactly decoded')
    (folder/'explore_unary_test.json').write_text(json.dumps(output,indent=2)+'\n',encoding='utf-8')
    for r in ordinary_rows:
        print('ordinary',r['rank'],r['addend'],r['starts'],r['misses'][12*r['rank']])
    for r in genuine:
        print('adjacent',r['rank'],r['genuine_misses'],r['with_exact_representation'])
