"""Check finite rotation spacings, interval decoders and actual shortcut trajectories."""
from bisect import bisect_left, bisect_right
from collections import Counter
from fractions import Fraction as F
from hashlib import shake_256
from math import isqrt
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
SCALE = 1 << 60


def require(ok, message):
    if not ok:
        raise ValueError(message)


def log_bounds(z):
    x = F(z - 1, z + 1)
    lower = 2 * sum(x ** (2 * i + 1) / (2 * i + 1) for i in range(36))
    return lower, lower + 2 * x**73 / (73 * (1 - x*x))


def closest(limit):
    """Last convergent within the denominator budget, with rational log enclosures."""
    lo2, hi2 = log_bounds(2)
    lo3, hi3 = log_bounds(3)
    low, high = lo2 / hi3, hi2 / lo3
    prev_p, p, prev_q, q = 0, 1, 1, 0
    while True:
        a, b = int(low), int(high)
        require(a == b, 'increase certified logarithm precision')
        next_p, next_q = a*p + prev_p, a*q + prev_q
        if next_q > limit:
            break
        prev_p, p, prev_q, q = p, next_p, q, next_q
        low, high = 1 / (high-a), 1 / (low-a)
    lo, hi = sorted((1 << q, 3**p))
    bits = 0
    while (hi-lo) << bits <= lo:
        bits += 1
    return dict(power_of_two=q, power_of_three=p, next_denominator=next_q,
                bits_for_relative_gap=bits), F(hi, lo)


class Phases:
    def __init__(self, deadline):
        self.grades = [0]
        positive = [(SCALE, 0)]
        negative = []
        two, three, grade = 1, 1, 0
        for h in range(1, deadline+1):
            two *= 2
            if 3*three < two:
                three *= 3
                grade += 1
            self.grades.append(grade)
            positive.append(((3*three*SCALE) >> h, h))
            negative.append(((two*SCALE) // three, -h))
        self.tables = [sorted(positive), sorted(positive+negative)]
        self.deadline = deadline

    def phase(self, h):
        if h == 0:
            return F(1)
        if h > 0:
            return F(3**(self.grades[h]+1), 1 << h)
        return F(1 << -h, 3**self.grades[-h])

    def count(self, low, high, truth, signed):
        """Exact number of phases of 3^a/2^t in a closed multiplicative interval."""
        table = self.tables[int(signed)]
        if high >= 3*low:
            return len(table)
        # The bit sizes give a close exponent even for ratios near 2^-4096.
        if low < 1:
            approx = (low.denominator.bit_length()-low.numerator.bit_length()) * 53 // 84
            factor = 3**max(approx, 0)
            low, high = low*factor, high*factor
        while low < 1:
            low, high = 3*low, 3*high
        while low >= 3:
            low, high = low/3, high/3
        ranges = [(low, min(F(3), high))]
        if high >= 3:
            ranges.append((F(1), high/3))
        number = 0
        for left, right in ranges:
            a, b = int(SCALE*left), int(SCALE*right)
            start = bisect_left(table, (a, -self.deadline-1))
            stop = bisect_right(table, (b, self.deadline+1))
            number += stop-start
            # Only the two boundary bins need a full rational comparison.
            for tag in {a, b}:
                l = bisect_left(table, (tag, -self.deadline-1))
                r = bisect_right(table, (tag, self.deadline+1))
                number -= sum(not left <= self.phase(h) <= right for _, h in table[l:r])
        actual = self.phase(truth)
        require(any(l <= actual <= r for l,r in ranges), 'true clock excluded')
        return number


def lead_interval(x, bits):
    shift = max(0, x.bit_length()-1-bits)
    lower = (x >> shift) << shift
    return lower, lower + (1 << shift) - 1


def physical_trace(x, d, deadline):
    seen = set()
    rows = []
    for _ in range(deadline+1):
        if x in seen:
            break
        rows.append(x)
        seen.add(x)
        x = (3*x + d)//2 if x%2 else x//2
    return rows


def correction(k, r, d):
    v = F(12*k*d, 3*(r+1))
    if v < F(1, 2):
        return 1/(1-v)
    # exp(v) <= 2^(ceil(2v)), a conservative interval at small cutoffs.
    return F(1 << -(-2*v.numerator//v.denominator))


def record(paths, k, n, m, d, phases, bits):
    r = 1 << m
    entr = [next(((t,y) for t,y in enumerate(path) if y<=r), None) for path in paths]
    if None in entr:
        return None
    (t0,y0),(t1,y1) = entr
    (l0,u0),(l1,u1) = [lead_interval(y,bits) for y in (y0,y1)]
    c = correction(k,r,d)
    shift = F((1 << k)+1, 1 << k)
    number = phases.count(F(l1,u0)/(shift*c), F(u1,l0)*c, t1-t0, True)
    native = []
    for i,(t,y),(l,u) in zip(range(2), entr, ((l0,u0),(l1,u1))):
        nl,nu = lead_interval(n+i,bits)
        native.append(phases.count(F(l,nu)/c, F(u,nl), t, False))
    return dict(lag=t1-t0, clocks=[t0,t1], sites=[y0,y1], candidates=number, native=native)


def seeds(k, count):
    for i in range(count):
        raw = shake_256(f'first-entry-phase/{k}/{i}'.encode()).digest((k+7)//8)
        yield (1 << k) + int.from_bytes(raw,'big')%(1 << k)


def check_short_intervals():
    # Direct enumeration of rational powers, independent of the sorted phase index.
    limit = 22
    phases = Phases(limit)
    for low, high in [(F(1, 2), F(3, 4)), (F(31, 32), F(33, 32)),
                      (F(3), F(3)), (F(1, 1600), F(3, 1600)), (F(1, 3), F(2))]:
        for signed in (False, True):
            hits = []
            for h in range(-limit if signed else 0, limit+1):
                factor = F(2) ** -h
                if any(low <= factor * F(3)**a <= high for a in range(-40, 41)):
                    hits.append(h)
            if hits:
                require(phases.count(low, high, hits[0], signed) == len(hits),
                        'short exhaustive clock scan disagreed')
    for n in (5, 18, 41, 100, 300):
        _, gap = closest(n)
        direct = min(max(F(1 << q, 3**p), F(3**p, 1 << q))
                     for q in range(1, n+1) for p in range(q+1))
        require(gap == direct, 'continued fraction disagreed with exhaustive powers')


def main():
    check_short_intervals()
    witnesses = json.loads((HERE.parent/'subdiffusive-windows-for-adjacent-meeting-deadlines'/
                           'check_large_shell_meetings.json').read_text())['witnesses']
    ranks = sorted({64,128,256,512,1024,2048,4096} | {v['k'] for v in witnesses})
    result = dict(sampling='SHAKE fixed integer starts, whole 12k traces, retain genuine A',
                  spacings=[], samples=[], selected_positive_misses=[])
    for k in ranks:
        deadlines = [closest(d) for d in (12*k,24*k)]
        result['spacings'].append(dict(k=k, absolute=deadlines[0][0], signed=deadlines[1][0]))
        bits = deadlines[1][0]['bits_for_relative_gap']+3
        phases = Phases(12*k)
        for row in (w for w in witnesses if w['k']==k):
            n = row['n']; paths = [physical_trace(n+i,1,12*k) for i in (0,1)]
            require(set(paths[0]).isdisjoint(paths[1]), 'selected case was not a full miss')
            m = isqrt(isqrt(k**3)); data = record(paths,k,n,m,1,phases,bits)
            result['selected_positive_misses'].append(dict(k=k,n=n,m=m,bits=bits,record=data))
        if k not in (64,128,256,512,1024,2048,4096):
            continue
        for d in (1,5,7,13,61):
            stats = {m:Counter() for m in (isqrt(k),isqrt(isqrt(k**3)))}
            count = 128 if k<=512 else 32
            for n in seeds(k,count):
                early = [physical_trace(n+i,d,k) for i in (0,1)]
                if not set(early[0]).isdisjoint(early[1]):
                    continue
                paths = [physical_trace(n+i,d,12*k) for i in (0,1)]
                miss = set(paths[0]).isdisjoint(paths[1])
                for m, counts in stats.items():
                    counts['A'] += 1
                    counts['full_miss'] += miss
                    rec = record(paths,k,n,m,d,phases,bits)
                    if rec is None:
                        continue
                    counts['both_present'] += 1
                    counts['signed_unique'] += rec['candidates']==1
                    counts['both_absolute_unique'] += rec['native']==[1,1]
                    counts['max_signed_candidates'] = max(counts['max_signed_candidates'], rec['candidates'])
                    counts['nonzero_lag'] += rec['lag']!=0
                    counts['small_nonzero_lag'] += 0<abs(rec['lag'])<=isqrt(m)
                    counts['miss_small_lag'] += miss and abs(rec['lag'])<=isqrt(m)
            for m, counts in stats.items():
                result['samples'].append(dict(k=k,m=m,d=d,bits=bits,starts=count,**counts))
    (HERE/'check_landing_phase.json').write_text(json.dumps(result,indent=2)+'\n')
    print(f"Checked {len(result['samples'])} sampled cells and {len(witnesses)} selected full misses.")


if __name__ == '__main__':
    main()
