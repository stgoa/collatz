"""Replay the reported record frontier and the ordinary square-log gate clock.

Numerical input: David Bařina, https://pcbarina.fit.vut.cz/path-records.htm
(table rows 0..97, indexed snapshot retrieved 2026-12-08).
Independently cross-checked against OEIS A006884, index one higher.
Absence for unlisted starts uses the reported completeness below 2**71.
"""
from bisect import bisect_left
from fractions import Fraction
from functools import lru_cache
from math import isqrt
from pathlib import Path
import hashlib
import json
import sys

SEEDS = (
    1, 2, 3, 7, 15,
    27, 255, 447, 639, 703,
    1819, 4255, 4591, 9663, 20895,
    26623, 31911, 60975, 77671, 113383,
    138367, 159487, 270271, 665215, 704511,
    1042431, 1212415, 1441407, 1875711, 1988859,
    2643183, 2684647, 3041127, 3873535, 4637979,
    5656191, 6416623, 6631675, 19638399, 38595583,
    80049391, 120080895, 210964383, 319804831, 1410123943,
    8528817511, 12327829503, 23035537407, 45871962271, 51739336447,
    59152641055, 59436135663, 70141259775, 77566362559, 110243094271,
    204430613247, 231913730799, 272025660543, 446559217279, 567839862631,
    871673828443, 2674309547647, 3716509988199, 9016346070511, 64848224337147,
    116050121715711, 201321227677935, 265078413377535, 291732129855135, 394491988532895,
    406738920960667, 613450176662511, 737482236053119, 1254251874774375, 5323048232813247,
    8562235014026655, 10709980568908647, 49163256101584231, 82450591202377887, 93264792503458119,
    172545331199510631, 212581558780141311, 255875336134000063, 484549993128097215, 562380758422254271,
    628226286374752923, 891563131061253151, 1038743969413717663, 1980976057694848447, 35136221158664800255,
    48503373501652785087, 55247846101001863167, 71149323674102624415, 274133054632352106267, 1378299700343633691495,
    1735519168865914451271, 1765856170146672440559, 2358909599867980429759,
)

LOW, HIGH = 500, 2**142 - 1
SMALL_LOW, SMALL_HIGH = 27**2, 9232


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def ordinary(seed):
    sites, seen = [], set()
    x = seed
    while x != 1:
        require(x not in seen, f"repeat before 1 from {seed}")
        sites.append(x)
        seen.add(x)
        x = 3*x+1 if x % 2 else x//2
    return sites+[1]


def shortcut_peak_and_clocks(seed):
    x, clock, peak, peak_clock, shortcut_peak = seed, 0, seed, 0, seed
    while x != 1:
        odd = x % 2
        x = (3*x+1)//2 if odd else x//2
        if odd and 2*x > peak:
            peak, peak_clock = 2*x, clock+1
        clock += 1+odd
        shortcut_peak = max(shortcut_peak, x)
        if x > peak:
            peak, peak_clock = x, clock
    return peak, peak_clock, clock, shortcut_peak


def replay(seed):
    path = ordinary(seed)
    top = max(path)
    clocks = (top, path.index(top), len(path)-1)
    independent = shortcut_peak_and_clocks(seed)
    require(clocks == independent[:3], f"ordinary and shortcut clocks from {seed}")
    highs, times = [], []
    for t, x in enumerate(path):
        if not highs or x > highs[-1]:
            highs.append(x)
            times.append(t)
    if seed % 2 and seed > 1:
        for x in path[1:clocks[1]+1]:
            quotient, rem = divmod(x, seed)
            require(rem != 0 or quotient & (quotient-1), f"initial dyadic chain revisited from {seed}")
    return clocks, independent[3], highs, times


def padding(seed, gate):
    ratio = isqrt(gate)//seed
    require(ratio >= 1, "seed exceeds cutoff")
    shift = ratio.bit_length()-1
    require(2*(seed << shift) > isqrt(gate) >= seed << shift, "first physical landing")
    return shift


def merge(intervals):
    result = []
    for a, b in sorted(intervals):
        require(a <= b, "empty gate interval")
        if result and a <= result[-1][1]+1:
            result[-1][1] = max(result[-1][1], b)
        else:
            result.append([a,b])
    return result


def complement(intervals):
    result, lo = [], LOW
    for a, b in intervals:
        if lo < a:
            result.append([lo,a-1])
        lo = b+1
    if lo <= HIGH:
        result.append([lo,HIGH])
    return result


@lru_cache(None)
def atanh_log_bounds(p, q, terms):
    """Enclose 2 atanh(p/q), with positive geometric tail bound."""
    z = Fraction(p,q)
    square = z*z
    total, power = Fraction(0), z
    for j in range(terms):
        total += 2*power/(2*j+1)
        power *= square
    return total, total+2*power/((2*terms+1)*(1-square))


@lru_cache(None)
def small_deadline(y):
    k = y.bit_length()-1
    base = 2**k
    # ln y = k ln 2 + 2 atanh((y-base)/(y+base)).
    # The remainder bound comes from summing a geometric series.
    for terms in (4,8,16,32):
        a, b = atanh_log_bounds(1,3,terms)
        c, d = atanh_log_bounds(y-base,y+base,terms)
        lower, upper = (k*a+c)**2, (k*b+d)**2
        lo = -((-lower.numerator)//lower.denominator)
        hi = -((-upper.numerator)//upper.denominator)
        if lo == hi:
            return lo
    raise ValueError(f"unresolved square-log rounding at {y}")


@lru_cache(None)
def first_timely_small_gate(time):
    """The first gate in the small band whose allowed time is at least time."""
    lo, hi = SMALL_LOW, SMALL_HIGH+1
    while lo < hi:
        middle = (lo+hi)//2
        if small_deadline(middle) >= time:
            hi = middle
        else:
            lo = middle+1
    return lo


def small_witnesses():
    paths = {b: replay(b)[2:] for b in (27,31)}
    record_fails, boundary, max_clock = 0, [], 0
    for y in range(SMALL_LOW,SMALL_HIGH+1):
        candidates = []
        for b,(highs,times) in paths.items():
            if b > isqrt(y):
                continue
            index = bisect_left(highs,y)
            require(index < len(highs), "small seed never crossed")
            shift = padding(b,y)
            t = shift+times[index]
            if b == 27 and y < first_timely_small_gate(t):
                record_fails += 1
            candidates.append((t,b,b << shift,highs[index]))
        clock, b, landing, actual = min(candidates)
        require(y >= first_timely_small_gate(clock), f"small gate {y} missed")
        max_clock = max(max_clock,clock)
        if y in (SMALL_LOW,1781,SMALL_HIGH):
            boundary.append(dict(gate=y, cutoff=isqrt(y), deadline=small_deadline(y),
                                 seed=b, physical_landing=landing, first_high_site=actual,
                                 post_landing_first_high_clock=clock))
    return dict(gates=SMALL_HIGH-SMALL_LOW+1, witness_seeds=[27,31],
                missed_by_27_alone=record_fails, max_clock_using_these_seeds=max_clock,
                boundary_events=boundary)


def _first_source_endpoint(s):
    """Least positive integer X with X^1001 >= s^1000."""
    target = s**1000
    lo, hi = 0, s
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if mid**1001 < target:
            lo = mid
        else:
            hi = mid
    require(lo**1001 < target <= hi**1001, "endpoint bracket")
    return hi


def small_gate_checks():
    paths = {n: ordinary(n) for n in range(1, 23)}
    peak_ranges = [(1, 1, 1), (2, 2, 2), (3, 6, 16),
                   (7, 14, 52), (15, 22, 160)]
    for first, last, p in peak_ranges:
        for r in range(first, last + 1):
            require(max(max(paths[n]) for n in range(1, r + 1)) == p,
                         f"prefix maximum at cutoff {r}")
    for y in range(1, 500):
        r = isqrt(y)
        capable = [n for n in range(r // 2 + 1, r + 1) if max(paths[n]) >= y]
        expected = ([1] if y == 1 else [3] if 9 <= y <= 16 else
                    [7] if 49 <= y <= 52 else [])
        require(capable == expected, f"support at gate {y}")
        if capable:
            h = next(i for i, z in enumerate(paths[capable[0]]) if z >= y)
            # ln 2 > 2/3, so ln(y)^2 > 4 floor(log2 y)^2 / 9 for y>1.
            require(h == 0 or 9 * (h - 1) < 4 * (y.bit_length() - 1)**2,
                         f"square-log deadline at {y}")
    for x in range(4, 16):
        require(len(paths[x]) - 1 <= 8 * (x - 1).bit_length(),
                     f"sample start at gate one, X={x}")

    alignments = []
    for y in range(9, 17):
        left, right = 1 << (2 * y), (1 << (2 * y + 2)) - 1
        low, high = 3 << (2 * y - 1), 3 << (2 * y)
        require(low // 2 < left and right**1001 < (2 * high)**1000,
                     f"no other dyadic lift for gate {y}")
        pairs = [[_first_source_endpoint(s), s] for s in (low, high)]
        require(left <= pairs[0][0] <= low < pairs[1][0] <= high <= right,
                     f"disjoint complete source ranges at {y}")
        alignments.append([y, pairs])

    donors = [65, 551, 9, 307, 641, 681, 727, 767, 819, 855, 57, 969, 1023]
    clocks = []
    for n in donors:
        path = ordinary(n)
        clock = next(i for i, z in enumerate(path) if z <= 7)
        require(path[clock] == 7 and path[clock + 5] == 52,
                     f"wrong donor or rebound from {n}")
        clocks.append(clock)
    require(clocks == [11, 27, 3, 21, 35, 48, 30, 43, 25, 38, 16, 33, 46],
                 "donor clocks")
    mantissas = [Fraction(n, 1 << (n.bit_length() - 1)) for n in donors]
    require(mantissas == sorted(mantissas), "mantissa order")
    ratios = [b / a for a, b in zip(mantissas, mantissas[1:] + [2 * mantissas[0]])]
    gap = max(ratios)
    require(gap == Fraction(63, 59) and gap**1000 < 2**98, "sample width")
    # At Y>=49, X>=2^98 exceeds the donors. Every scaled donor uses at most
    # log2(n) initial halvings, with at least 7 log2(n) more clocks available.
    require(max(donors) < 2**98 and max(clocks) + 5 < 7 * 98, "lift deadline")
    return {"gate_ranges_with_possible_support": [[1, 1], [9, 16], [49, 52]],
            "initial_segment_peaks": peak_ranges, "gate_one_tested_X": [4, 15],
            "three_lift_source_ranges": alignments,
            "seven_donors": donors, "seven_first_entry_clocks": clocks,
            "max_normalized_gap": [gap.numerator, gap.denominator]}


def isolated_plateau_checks(table):
    """Table rows begin with zero-based rank, record seed, shortcut peak."""
    cases = []
    for previous, row in zip(table, table[1:]):
        rank, b, peak = row[:3]
        if b % 3 or 2 * previous[2] >= b*b or 2 * peak < (b + 1)**2 - 1:
            continue
        low, high = b*b, (b + 1)**2 - 1
        path = ordinary(b)
        i = next(j for j, n in enumerate(path) if n >= high)
        require(max(path) == 2 * peak, f"ordinary record at rank {rank}")
        require(9 * (i - 1) < 4 * (low.bit_length() - 1)**2,
                     f"full plateau reached within square-log clock at rank {rank}")
        cases.append([rank, b, low, high, i, path[i]])
    require([row[0] for row in cases] == [2, 5, 62, 73, 76, 92, 93],
                 "isolated ternary record ranks")
    require(cases[1] == [5, 27, 729, 783, 34, 790], "27 plateau")
    return cases



def final_gate_witness():
    seed = SEEDS[93]
    path = ordinary(seed)
    gate = max(path)
    cutoff = isqrt(gate)
    unit = path[5]
    require(unit == 308399686461396119551 and unit % 6 == 1, "final gate unit")
    require(cutoff < 2 * unit <= 2 * cutoff and 4 * unit - 1 > 3 * cutoff,
            "strict first-landing margin")
    require(ordinary(unit).index(gate) == 565, "final gate first peak")
    # Every odd unit class has two increasing odd unit parents in these six exponents.
    for residue in (1, 2, 4, 5, 7, 8):
        exponents = [e for e in range(2, 8) if (2**e * residue) % 9 in (4, 7)]
        require(len(exponents) == 2, "two eligible ternary-unit parents")
    return {"gate": gate, "cutoff": cutoff, "first_landing": unit,
            "post_landing_peak_clock": 565}


def main():
    require(len(SEEDS) == 98 and list(SEEDS) == sorted(set(SEEDS)), "published seed list")
    require(isqrt(HIGH) == 2**71-1, "source search range")
    covered, disjoint_cells, active = [], [], []
    all_records, previous_shortcut_top = [], 0
    for rank, seed in enumerate(SEEDS):
        (peak,t,one_clock), shortcut_peak, _, _ = replay(seed)
        require(shortcut_peak > previous_shortcut_top, "published shortcut record order")
        previous_shortcut_top = shortcut_peak
        require(seed < 3 or peak == 2*shortcut_peak, "ordinary peak of a rising record")
        all_records.append([rank,seed,shortcut_peak])
        end_seed = SEEDS[rank+1] if rank+1 < len(SEEDS) else 2**71
        lo, hi = max(LOW,seed**2), min(HIGH,peak)
        end_cell = min(HIGH,end_seed**2-1,2*shortcut_peak)
        if lo <= end_cell:
            disjoint_cells.append([lo,end_cell])
        if lo > hi:
            continue
        covered.append([lo,hi])
        shift = padding(seed,hi)
        clock = shift+t
        if lo > SMALL_HIGH:
            # ln2 > 2/3 by strict convexity of 1/x on [1,2].
            require(9*clock < (2*(lo.bit_length()-1))**2, "coarse exact deadline check")
        active.append(dict(rank=rank, seed=seed, ordinary_peak=peak, peak_clock=t, first_one_clock=one_clock,
                           start_gate=lo,end_gate=hi,max_post_landing_halvings=shift,
                           max_clock_to_peak=clock))
    raw = "".join("\t".join(map(str,row))+"\n" for row in all_records).encode("ascii")
    digest = hashlib.sha256(raw).hexdigest()
    require(digest == "f892a2fd93c23dad9feb9520ce4a27e9da8c970693f9352af05e93e8ae7b21b5",
            "published rank, seed, shortcut peak columns differ")
    positive = merge(covered)
    require(positive == merge(disjoint_cells), "record squares vs interval union")
    require(positive[0] == [SMALL_LOW,SMALL_HIGH], "small component of gate range")
    negative = complement(positive)
    npos = sum(b-a+1 for a,b in positive)
    nneg = sum(b-a+1 for a,b in negative)
    require(npos+nneg == HIGH-LOW+1, "gate counts")
    result = dict(source="https://pcbarina.fit.vut.cz/path-records.htm", source_ranks=[0,97],
                  reported_complete_seed_range=[1,2**71-1], gate_range=[LOW,HIGH],
                  positive_intervals=positive,negative_intervals=negative,
                  positive_gate_count=npos,negative_gate_count=nneg,last_positive_y=positive[-1][1],
                  gates_below_500=small_gate_checks(),
                  isolated_dyadic_plateaus=isolated_plateau_checks(all_records),
                  final_gate_witness=final_gate_witness(),
                  contributing_ranks=[r['rank'] for r in active],
                  ranks_with_ternary_nonunit_seed=[r['rank'] for r in active if r['seed']%3 == 0],
                  active_records=active, max_active_clock_to_peak=max(r['max_clock_to_peak'] for r in active),
                  small_band=small_witnesses(),
                  published_rank_seed_shortcut_peak_tsv_sha256=digest)
    output = Path(__file__).with_suffix('.json')
    data = json.dumps(result,indent=2)+'\n'
    if '--check' in sys.argv:
        require(output.read_text() == data, "receipt mismatch")
    else:
        output.write_text(data)
    print(f"{len(SEEDS)} records, {len(positive)} positive bands, {npos} covered gates and {nneg} complementary gates")


if __name__ == '__main__':
    main()
