import bisect
import json
from pathlib import Path


def need(test, message):
    if not test:
        raise ValueError(message)


def shortcut(x):
    return (3*x+1)//2 if x%2 else x//2


def first_merge(x, y, h, t):
    ax,ay=0,h
    for i in range(1,t+1):
        ax+=x%2
        ay+=y%2
        x,y=shortcut(x),shortcut(y)
        if x==y and ax==ay:
            return i
    return None


def signed_state(x,y,ax,ay):
    if ax>ay: x,y,ax,ay=y,x,ay,ax
    h=ay-ax
    d=y-3**h*x
    return h,abs(d) if h==0 else d


def loop(x,t):
    y=3*x+1
    ax,ay=0,1
    for _ in range(t):
        ax+=x%2; ay+=y%2
        x,y=shortcut(x),shortcut(y)
        need(signed_state(x,y,ax,ay)!=(0,0),"absorbed on loop")
    return signed_state(x,y,ax,ay)


def small_cycles(limit,height):
    powers=[3**o for o in range(limit+1)]
    for p in range(1,limit+1):
        bound=2**p
        for o in range(1,p+1):
            if powers[o] < bound:
                need((3*height+1)**o < bound*height**o, "cycle-product gap")
    depths=[0]*height
    for n in range(2,height):
        x=n;j=0
        while x>=n and j<=500:
            x=shortcut(x);j+=1
        need(x<n,"finite core uncertified")
        depths[n]=depths[x]+j
    return max(depths)


def main():
    N=4096
    hits=[x for x in range(N) if first_merge(x,3*x+1,1,12)==12]
    slopes={pow(3,a,N) for a in range(N)}
    biggest_gap=0
    least=len(hits)
    for s in slopes:
        inv=pow(s,-1,N)
        ordered=sorted(x*inv%N for x in hits)
        doubled=ordered+[N+x for x in ordered]
        biggest_gap=max(biggest_gap,max(doubled[j+1]-doubled[j] for j in range(len(hits))))
        # A minimum occurs just after some point; translated intervals include both endpoints conventionally through start+length-1.
        for j,x in enumerate(ordered):
            least=min(least,bisect.bisect_right(doubled,x+N//2)-j-1)
    need((len(slopes),biggest_gap,least)==(1024,1850,1),"failed affine-half certificate")
    need(all(loop(x,t)==(1,1) for x,t in ((28,6),(60,7))),"loop missing")
    core_depth=small_cycles(256,8192)
    receipt={"modulus":N,"affine_slopes":len(slopes),"first_counted_merger_residues":hits,
             "maximum_circular_gap":biggest_gap,"minimum_half_window_count":least,
             "live_return_lengths_and_base_roots":[[6,28],[7,60]],
             "cycle_period_limit":256,"verified_below":8192,"maximum_core_depth":core_depth}
    survivors = rescues = 0
    k = 16
    for n in range(2**k, 2**(k+1)):
        left, right = n, n+1
        seen_left, seen_right = {left}, {right}
        for _ in range(k):
            left, right = shortcut(left), shortcut(right)
            seen_left.add(left)
            seen_right.add(right)
        if seen_left.isdisjoint(seen_right):
            survivors += 1
            rescues += int(first_merge(n, n+1, 0, k+1) == k+1)
    need((survivors,rescues)==(40295,317),"literal small-shell check")
    receipt["literal_rank_16"] = {"survivors":survivors,"next_clock_counted_rescues":rescues}
    Path(__file__).with_suffix(".json").write_text(json.dumps(receipt,indent=2)+"\n")


if __name__=="__main__":
    main()
