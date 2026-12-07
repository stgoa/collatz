"""Literal counterexamples and an independent exhaustive small-shell Bayes-risk check."""
from collections import defaultdict
from fractions import Fraction
import json
from pathlib import Path

HERE=Path(__file__).resolve().parent
CASES=[(24,3,17731215,17943707),(22,11,7637318,7638865),
       (24,12,32185050,32183184),(24,12,32185051,32183187),
       (28,18,270725663,270725279),(28,3,326829437,323250357)]


def trace(x,d):
    first={}
    while x not in first:
        if len(first)>=65535:
            raise ValueError("unresolved full trace")
        first[x]=len(first)
        x=(3*x+d)//2 if x&1 else x//2
    return first


def landing(path,R):
    for y,t in path.items():
        if y<=R: return t,y
    return None,None


def first_contact(left,right):
    shared=left.keys() & right.keys()
    return min(((max(left[y],right[y]),left[y],right[y],y) for y in shared),default=None)


def case(k,m,hit,miss):
    rows=[]
    for n in (hit,miss):
        a,b=trace(n,1),trace(n+1,1)
        t,y=landing(a,1<<m); u,z=landing(b,1<<m)
        M,i,j,v=first_contact(a,b)
        if not (max(t,u)<=12*k-m//3 and M>k):
            raise ValueError("ineligible witness")
        # First common site after both original entrances, with both initial clocks retained.
        suffix0,suffix1=trace(y,1),trace(z,1)
        post=min(max(t+suffix0[w],u+suffix1[w]) for w in suffix0.keys() & suffix1.keys())
        rows.append(dict(n=n,bin=(n-(1<<k))>>(k-m),clocks=[t,u],sites=[y,z],
                         first_contact=[M,i,j,v],post_entrance_deadline=post))
        if post<M:
            raise ValueError("impossible restricted contact")
    if (rows[0]["bin"],rows[0]["clocks"])!=(rows[1]["bin"],rows[1]["clocks"]):
        raise ValueError("different observations")
    if not rows[0]["first_contact"][0]<=12*k<rows[1]["first_contact"][0]:
        raise ValueError("same decision")
    return dict(k=k,m=m,witnesses=rows)


def key_counts(k,m,d):
    # Exact by complete orbit repetition; no shortcut block iteration or root-depth formula.
    N=1<<k
    cells=[defaultdict(lambda:[0,0]) for _ in range(7)]
    left=trace(N,d)
    for n in range(N,2*N):
        right=trace(n+1,d)
        contact=first_contact(left,right)
        if contact is None or contact[0]>k:
            failed=int(contact is None or contact[0]>12*k)
            t,y=landing(left,1<<m); u,z=landing(right,1<<m)
            b=(n-N)>>(k-m)
            full=(b,t,u)
            def censored(s):
                return s if s is not None and s<=12*k-m//3 else None
            clipped=(b,censored(t),censored(u))
            cells[0][full][failed]+=1
            cells[1][clipped][failed]+=1
            if t is not None and u is not None and max(t,u)<=12*k-m//3:
                cells[2][full][failed]+=1
                cells[4][full+(y,)][failed]+=1
                cells[5][full+(z,)][failed]+=1
                cells[6][full+(y,z)][failed]+=1
                if max(t,u)<=6*k: cells[3][full][failed]+=1
        left=right
    def totals(cell):
        v=list(cell.values())
        return [sum(a+b for a,b in v),sum(b for a,b in v),
                sum(bool(a and b) for a,b in v),sum(b for a,b in v if a and b),
                sum(min(a,b) for a,b in v)]
    return [totals(x) for x in cells]


def check_exploration(k,m,d,actual,reference):
    match=next(row for row in reference["rows"] if (row["k"],row["m"],row["d"])==(k,m,d))
    fields=("members","misses","mixed_cells","misses_in_mixed_cells","optimal_errors")
    for index,scope in enumerate(reference["scopes"]):
        if actual[index]!=[match[scope][f] for f in fields]:
            raise ValueError(f"census differs at {(k,m,d,scope)}")
    extra=match["both_observed"]["errors_with_landing_site"]
    if [extra[x] for x in ("left","right","both")]!=[c[-1] for c in actual[4:]]:
        raise ValueError("enriched observation counts differ")


def main():
    reference=json.loads((HERE/"explore_clock_cells.json").read_text())
    rows=[]
    for d in (1,5,7,13,61):
        for m in (1,3,6):
            counts=key_counts(12,m,d)
            check_exploration(12,m,d,counts,reference)
            all_n,_,_,_,all_error=counts[0]
            rows.append(dict(k=12,m=m,d=d,uncensored_optimal_risk=str(Fraction(all_error,all_n))))
    witnesses=[case(*args) for args in CASES]
    record=dict(complete_checks=rows,literal_witnesses=witnesses)
    (HERE/"check_clock_cell_witnesses.json").write_text(json.dumps(record,indent=2)+"\n")
    print("Verified 15 complete small-shell comparisons and six true mixed observation cells.")


if __name__=="__main__":
    main()
