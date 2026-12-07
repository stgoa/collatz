"""Check first upper-octave cuts with exact integer arithmetic on complete shells."""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import comb
from pathlib import Path
import json


def require(condition, message):
    if not condition:
        raise ValueError(message)


def step(x, d):
    return (3*x+d)//2 if x % 2 else x//2


def history(x, k, d):
    path = [x]
    for _ in range(k):
        path.append(step(path[-1], d))
    return path


def ballot_check():
    tested = 0
    for length in range(1, 13):
        good = Counter()
        for word in product(range(2), repeat=length):
            count = sum(word)
            prefix = 0
            for j, bit in enumerate(word, start=1):
                prefix += bit
                if length*prefix < j*count:
                    break
            else:
                good[count] += 1
        for count in range(length+1):
            require(length*good[count] >= comb(length, count), "Cyclic lower count failed")
            tested += 1
    return tested


def first_cut(odd, threshold, cap, d):
    y, odds, constant = odd, 0, 0
    for i in range(cap):
        if y % 2:
            constant = 3*constant + d*(1 << i)
            odds += 1
        y = step(y, d)
        if y <= threshold:
            require((1 << (i+1))*y == 3**odds*odd+constant, "Affine identity failed")
            require(y > threshold//2 and i >= 1, "Not a physical first cut")
            return i+1, odds, y
    return None


def shell(k, d):
    threshold = 1 << k
    records = Counter()
    closest = None
    eligible = 0
    censored = 0
    for n in range(threshold, 2*threshold):
        if d == 1:
            if not set(history(n, k, d)).isdisjoint(history(n+1, k, d)):
                continue
        elif n % d:
            continue
        else:
            require(all(x % d == 0 for x in history(n, k, d)), "Control lost divisibility")
            require(all(x % d for x in history(n+1, k, d)), "Control gained divisibility")
        eligible += 1
        odd = n if n % 2 else n+1
        even = n+n+1-odd
        x = even//2
        hit = first_cut(odd, threshold, 32*k, d)
        if hit is None:
            censored += 1
            continue
        t, a, y = hit
        require(3**a != 1 << (t-1), "Unexpected zero gain")
        records[t, a] += 1
        gap = Fraction(abs(y-x), x)
        if closest is None or gap < closest[0]:
            closest = (gap, n, x, y, t, a)
    def gain(key):
        t, a = key
        return Fraction(3**a, 1 << (t-1))
    ordered = sorted(records, key=lambda key: (abs(gain(key)-1), key))[:5]
    return {"k": k, "d": d, "cohort": "genuine k-survivors" if d == 1 else "d divides n",
            "eligible": eligible, "no_cut_by_32k": censored,
            "five_nearest_observed_gains": [{"clock": t, "odds": a, "gain": str(gain((t,a))),
                                             "rows": records[t,a]} for t,a in ordered],
            "closest_actual_cut": {"relative_gap": str(closest[0]), "n": closest[1],
                                   "even_landing": closest[2], "odd_landing": closest[3],
                                   "clock": closest[4], "odds": closest[5]}}


def main():
    result = {"ballot_totals_checked": ballot_check(), "positive": [shell(k, 1) for k in (9,12,15)],
              "permanently_distinct_controls": [shell(12,d) for d in (5,7,13,61)]}
    Path(__file__).with_suffix(".json").write_text(json.dumps(result, indent=2) + "\n")
    for row in result["positive"]+result["permanently_distinct_controls"]:
        print(row["k"], row["d"], row["eligible"], row["no_cut_by_32k"], row["closest_actual_cut"])


if __name__ == "__main__":
    main()
