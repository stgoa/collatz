"""Finite independent-clock tests for the single ternary digit and longer ladders."""
from collections import Counter
from array import array
import json
from pathlib import Path


def step(x, d):
    return (3*x+d)//2 if x % 2 else x//2


class Trace:
    def __init__(self, start, d, j):
        self.arrival = {}
        self.early = {}
        x, odds = start, 0
        for t in range(12*j+1):
            if t in (j//4, j):
                self.early[t] = (x, odds)
            if x in self.arrival:
                if t >= j:
                    break
            else:
                self.arrival[x] = t
            odds += x % 2
            x = step(x,d)


def meet(left, right, budget):
    a, b = left.arrival, right.arrival
    if a.get(2,budget+1) <= budget and b.get(2,budget+1) <= budget:
        return True
    if len(a) > len(b):
        a, b = b, a
    return any(t <= budget and b.get(x,budget+1) <= budget for x,t in a.items())


def witness_clock(left, right, budget):
    shared = [(max(i,right.arrival[v]), i, right.arrival[v], v)
              for v,i in left.arrival.items() if v in right.arrival and
              max(i,right.arrival[v]) <= budget]
    if not shared:
        return None
    _, i, l, v = min(shared)
    return dict(left_clock=i, right_clock=l, value=v)


def require(test, message):
    if not test:
        raise ValueError(message)


class PositiveDepths:
    """Certify the full requested range to 2. Depth plus one encodes a visited entry."""

    def __init__(self, upper):
        self.depth = array('H', [0]) * (upper+1)
        self.depth[2] = 1
        for n in range(1, upper+1):
            if self.depth[n]:
                continue
            chain = []
            x = n
            while x > upper or not self.depth[x]:
                chain.append(x)
                require(len(chain) <= 4096, 'finite positive trajectory verification failed')
                x = step(x, 1)
            t = self.depth[x]
            for x in reversed(chain):
                t += 1
                if x <= upper:
                    self.depth[x] = t

    def miss(self, x, y, budget):
        # Outside the 1-2 cycle the verified orbits form a tree rooted at 2.
        require(x >= 2 and y >= 2, 'rooted-tree test requires starts at least 2')
        a, b = self.depth[x]-1, self.depth[y]-1
        cutoff = max(a, b)-budget
        if cutoff <= 0:
            return False
        if min(a, b) < cutoff:
            return True
        for _ in range(a-cutoff):
            x = step(x, 1)
        for _ in range(b-cutoff):
            y = step(y, 1)
        return x != y


def literal_triple(v, k, d):
    x, y, z = (Trace(a, d, k) for a in (2*v, 2*v+1, 2*v+2))
    u, w = Trace(v, d, k), Trace(v+1, d, k)
    pairs = ((x, y, 12*k), (y, z, 12*k), (u, w, 12*k-1))
    return tuple(not meet(a, b, t) for a, b, t in pairs)


def joint_edges(k, d, positive=None):
    first, size = 1 << (k-1), 1 << (k-1)
    counts = [0]*8
    first_exception = None
    first_double = None
    for v in range(first, first+size):
        if positive is None:
            bits = literal_triple(v, k, d)
        else:
            bits = (positive.miss(2*v, 2*v+1, 12*k),
                    positive.miss(2*v+1, 2*v+2, 12*k),
                    positive.miss(v, v+1, 12*k-1))
            if k <= 10:
                require(bits == literal_triple(v, k, 1), 'rooted and literal bit triples differ')
        lft, rgt, child = bits
        index = 4*lft+2*rgt+child
        counts[index] += 1
        if first_exception is None and (lft ^ rgt) != child:
            require(bits == literal_triple(v, k, d), 'exception fails literal replay')
            first_exception = dict(v=v, bits=format(index, '03b'))
        if first_double is None and lft and rgt:
            require(bits == literal_triple(v, k, d), 'double miss fails literal replay')
            first_double = dict(v=v, bits=format(index, '03b'))
    left = sum(counts[4:])
    right = sum(counts[i] for i in (2, 3, 6, 7))
    double = counts[6]+counts[7]
    exceptions = sum(counts[i] for i in (1, 2, 4, 7))
    require(sum(counts) == size and (exceptions == 0) == (first_exception is None),
            'inconsistent complete histogram')
    return dict(rank=k, addend=d, starts=size,
                histogram={format(i, '03b'): n for i, n in enumerate(counts)},
                left_and_right_marginal_counts=[left, right],
                first_xor_exception=first_exception, xor_exceptions=exceptions,
                first_double_miss=first_double,
                observed_double_miss_probability=[double, size],
                product_of_marginal_probabilities=[left*right, size*size],
                observed_minus_product=[double*size-left*right, size*size],
                share_of_raw_missed_edges_from_double_misses=[2*double, left+right] if left+right else None)


def label(trace, i, clock):
    x, odds = trace.early[clock]
    return (x, i+odds)


def ordinary(j,d):
    cols=('starts','graded_distinct_at_quarter','graded_distinct_at_rank',
          'genuinely_disjoint_at_rank','genuinely_disjoint_at_10rank','opposite_control_label')
    rows=[[0]*len(cols) for _ in range(3)]
    example=None
    adjacent_missed = [0,0]
    for u in range(2**j,2**(j+1)):
        y=(u+2)//3
        digit=3*y-u
        a,b=Trace(y,d,j),Trace(u,d,j)
        m=not meet(a,b,10*j)
        mask=d!=1 and ((u%d==0)!=(y%d==0))
        if mask:
            require(m,'opposite invariant labels met')
        if d==1 and digit==1:
            odd=2*((u-2)//3)+1
            pre_a,pre_b=Trace(odd,1,j),Trace(odd+1,1,j)
            require(step(odd,1)==u and step(odd+1,1)==y,'incorrect odd digit projection')
            same=not meet(pre_a,pre_b,10*j)
            extra=not meet(pre_a,pre_b,10*j+1)
            require(extra<=m<=same,'first-step clock inequality')
            adjacent_missed[0]+=same
            adjacent_missed[1]+=extra
        values=(1,label(a,0,j//4)!=label(b,1,j//4),label(a,0,j)!=label(b,1,j),
                not meet(a,b,j),m,mask)
        for i,v in enumerate(values):
            rows[digit][i]+=v
        if m and example is None:
            example=dict(upper=u,lower=y,digit=digit,first_contact_through_12rank=witness_clock(a,b,12*j))
    require(sum(r[0] for r in rows)==2**j,'incomplete upper shell')
    return dict(rank=j,addend=d,columns=cols,rows_by_deleted_digit=rows,
                totals=[sum(row[i] for row in rows) for i in range(len(cols))],first_10rank_miss=example,
                positive_digit_one_odd_left_parent_misses_at_10rank_and_one_later=adjacent_missed if d==1 else None)


def check_controls():
    out={}
    for d in (5,7,13,61):
        counts=[0,0,0]
        for u in range(1,3*d+1):
            y=(u+2)//3
            e=3*y-u
            counts[e]+=((u%d==0)!=(y%d==0))
        require(counts==[0,2,2],'single digit divisibility period')
        out[d]=counts
    return out



def state(x,t,grade=0):
    for _ in range(t):
        grade+=x%2
        x=step(x,1)
    return x,grade


def valuation(x):
    return (x & -x).bit_length()-1


def binary_ladder(n,k):
    nu=valuation(n)
    m=n>>nu
    w=[(m<<i)+1 for i in range(nu+1)]
    values=[m]
    labels=[state(m,k//8)]
    for i,wi in enumerate(w):
        v,grade=state(wi,i)
        require((v,grade)==(3**((i+1)//2)*m+(1 if i%2==0 else 2),(i+1)//2),
                'deterministic prefix formula')
        values.append(v)
        labels.append(state(v,k//8,grade))
    require(state(n,nu)[0]==m and state(n+1,nu)[0]==values[-1],'bad aligned outer sites')
    return nu,m,w,values,labels


def edge_details(n,k,nu,m,w,labels):
    rows=[]
    for i in range(nu+1):
        l=nu-i
        u=3*(n>>(l+1))+2
        y=(u+2)//3
        expected=(step(m,1),step(w[0],1)) if i==0 else (step(w[i],1),w[i-1])
        require((u,y)==expected and 3*y-u==1,'incorrect deterministic digit edge')
        j=u.bit_length()-1
        a,b=Trace(u,1,max(j,k)),Trace(y,1,max(j,k))
        odd=2*(n>>(l+1))+1
        oa,ob=Trace(odd,1,k),Trace(odd+1,1,k)
        require((step(odd,1),step(odd+1,1))==(u,y),'local odd digit images')
        local_budget=12*(k-l)
        odd_missed=not meet(oa,ob,local_budget)
        digit_missed=not meet(a,b,local_budget-1)
        require(odd_missed<=digit_missed,'first-step odd projection lost a miss')
        crossed=labels[i]!=labels[i+1]
        missed=not meet(a,b,11*j)
        margin=12*k-(nu+k//8+11*j)
        if len(set(labels))==2 and crossed and margin>=0:
            require(missed,'a two-class crossing met inside its transferable rectangle')
        rows.append(dict(i=i,l=l,upper=str(u),lower=str(y),rank=j,crosses_early_classes=crossed,
                         misses_11j=missed,conservative_budget_margin=margin,odd_start=str(odd),
                         local_rank=k-l,odd_misses_12_local_rank=odd_missed,
                         digit_misses_12_local_rank_minus_one=digit_missed))
    return rows


def describe(n,k,parts,edges):
    nu,m,w,values,labels=parts
    return dict(n=str(n),rank=k,valuation=nu,odd_part=str(m),early_clock=k//8,
                prealigned_vertices=[str(m)]+[str(x) for x in w],
                aligned_values=[str(v) for v in values],
                early_graded_labels=[[str(x),b] for x,b in labels],rungs=edges)


def parent_shell(k):
    nums=Counter()
    cohorts={}
    examples={}
    previous=Trace(1<<k,1,k)
    for n in range(1<<k,2<<k):
        current=Trace(n+1,1,k)
        nu=valuation(n)
        kind='odd_direct' if nu==0 else 'even'
        c=cohorts.setdefault(kind,Counter())
        c['starts']+=1
        c['graded_nonmerger_through_k']+=label(previous,0,k)!=label(current,0,k)
        survivor=not meet(previous,current,k)
        c['genuine_survivors_through_k']+=survivor
        if survivor:
            parts=binary_ladder(n,k)
            labels=parts[-1]
            number=len(set(labels))
            c['survivors_with_two_early_classes']+=number==2
            if not meet(previous,current,12*k):
                c['misses_12k']+=1
                nums[number]+=1
                c['misses_with_two_early_classes']+=number==2
                edges=edge_details(n,k,*parts[:3],labels)
                crossed=sum(r['crosses_early_classes'] for r in edges)
                missed=sum(r['misses_11j'] for r in edges)
                odd_missed=sum(r['odd_misses_12_local_rank'] for r in edges)
                eligible=sum(r['crosses_early_classes'] and r['conservative_budget_margin']>=0 for r in edges)
                if number==2:
                    require(labels[0]!=labels[-1],'late outer pair shares an early class')
                    c['two_class_late_rungs']+=missed
                    c['two_class_crossing_rungs']+=crossed
                    c['two_class_covered_crossings']+=eligible
                    c['two_class_crossings_with_own_rank_odd_miss']+=sum(
                        r['crosses_early_classes'] and r['odd_misses_12_local_rank'] for r in edges)
                c['misses_with_no_late_rung']+=not missed
                c['misses_with_no_own_rank_odd_miss']+=not odd_missed
                category=('odd_direct' if not nu else
                          'alternating_two_classes' if number==2 and crossed>1 else
                          'even_two_classes' if number==2 else 'even_more_classes')
                if category not in examples:
                    examples[category]=describe(n,k,parts,edges)
        previous=current
    cols=('starts','graded_nonmerger_through_k','genuine_survivors_through_k','survivors_with_two_early_classes',
          'misses_12k','misses_with_two_early_classes','misses_with_no_late_rung','two_class_crossing_rungs',
          'two_class_covered_crossings','two_class_late_rungs','misses_with_no_own_rank_odd_miss',
          'two_class_crossings_with_own_rank_odd_miss')
    return dict(rank=k,early_clock=k//8,cohorts={name:{key:row[key] for key in cols}
                for name,row in cohorts.items()},graded_class_counts_among_misses=dict(sorted(nums.items())),
                first_examples_by_type=examples)


# Exact examples. The final start deliberately selects an alternating parity prefix.
TARGETED=((56,95160455524848698),(80,1324724683433224858355483),(80,1664738096058304168984575),
          (88,396820894391699599730262014),(88,359613839679449136992486247),
          (96,140813163090892884329757019703),(96,90919001926183897632407027710),
          (96,149543686086032813736802637160))


def selected_parents():
    rows=[]
    for k,n in TARGETED:
        require(not meet(Trace(n,1,k),Trace(n+1,1,k),12*k),'targeted pair met early')
        p=binary_ladder(n,k)
        rows.append(describe(n,k,p,edge_details(n,k,*p[:3],p[-1])))
    return rows


def main():
    positive=PositiveDepths(1<<21)
    joint=[joint_edges(k,1,positive) for k in (10,12,14,16,18,20)]
    joint += [joint_edges(10,d) for d in (5,7,13,61)]
    ordinary_rows=[ordinary(j,1) for j in (8,10,12,14,16)]
    ordinary_rows += [ordinary(j,d) for d in (5,7,13,61) for j in (8,10,12)]
    shells=[parent_shell(k) for k in (10,12,14,16,18)]
    for shell, triple in zip(shells, joint):
        require(shell['rank']==triple['rank'] and
                sum(c['misses_12k'] for c in shell['cohorts'].values())==
                sum(triple['left_and_right_marginal_counts']),'independent full-shell totals differ')
    controls=check_controls()
    for d in controls:
        m=17
        require(step(2*m+1,d)-(3*m+2)==(d-1)//2,'positive-map edge offset')
    result=dict(clock='Positive shortcut T(x)=x/2 or (3x+d)/2. The two clocks range independently from zero through their inclusive budget. Raw cycles continue.',
                ordinary_definition='Each U in the whole indicated upper shell is counted once; lower=ceil(U/3), digit=3*lower-U. Graded counts add one to the upper arm.',
                ordinary_single_digit=ordinary_rows,
                joint_edge_definition='For every v in I_(k-1) the bits (L,R,C) mark disjoint inclusive shortcut traces for (2v,2v+1) by 12k, (2v+1,2v+2) by 12k, and (v,v+1) by 12k-1. The two clocks vary independently. Each double miss supplies two raw missed edges in I_k. Probability entries are exact [numerator,denominator].',
                joint_edge_complete_shells=joint,
                ladder_definition='Positive 3x+1 only. n=2^nu m, w_i=2^i m+1. The graded starts are m (grade 0) and T^i(w_i) (grade ceil(i/2)), all advanced s=floor(k/8) further steps. Rung i has upper 3*floor(n/2^(nu-i+1))+2, lower ceil(upper/3), rank j=floor(log2 upper), and deadline 11j. The original adjacent deadline is 12k.',
                binary_complete_shells=shells,
                targeted_parent_design='Individually selected literal misses, excluded from each complete-shell count. The final rank-96 example was sought using a prescribed repeating early class. These examples do not estimate frequencies.',
                targeted_parent_misses=selected_parents(),
                control_scope='The deterministic digit identity T(2m+1)=3m+2 becomes 3m+2+(d-1)/2 for the control addends. The ordinary decoder is still tested literally on each control.',
                control_opposite_label_counts_per_full_3d_period_by_digit=controls)
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print('Ordinary',[(r['rank'],r['totals'][4]) for r in ordinary_rows if r['addend']==1])
    print('Adjacent',[(r['rank'],{n:v['misses_12k'] for n,v in r['cohorts'].items()}) for r in shells])


if __name__=='__main__':
    main()
