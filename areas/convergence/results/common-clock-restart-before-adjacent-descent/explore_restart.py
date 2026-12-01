"""Compare equal, independently timed, and unrestricted-opposite contacts."""
import json
from pathlib import Path


class Trace:
    def __init__(self, start, addend):
        self.at = {}
        self.states = []
        value, odd = start, 0
        while value not in self.at:
            if len(self.states) == 100_000:
                raise RuntimeError(f'unresolved trace at {start} with addend {addend}')
            self.at[value] = (len(self.states), odd)
            self.states.append(value)
            odd += value % 2
            value = (3*value+addend)//2 if value % 2 else value//2
        self.cycle_start = self.at[value][0]
        self.period = len(self.states)-self.cycle_start

    def interval(self, low, high):
        result = set(self.states[low:high+1])
        if high >= len(self.states):
            start = max(low, len(self.states))
            for t in range(start, min(high+1, start+self.period)):
                result.add(self.states[self.cycle_start+(t-self.cycle_start)%self.period])
        return result


def census(k, addend):
    columns = ('uncounted_one_early', 'uncounted_both_early', 'full_contact_12k_lost_by_restart')
    cutoffs = (k, 3*k, 4*k)
    counts = {u:dict.fromkeys(columns, 0) for u in cutoffs}
    survivors = misses = 0
    example = None
    left = Trace(2**k, addend)
    for n in range(2**k, 2**(k+1)):
        right = Trace(n+1, addend)
        common = left.at.keys() & right.at.keys()
        earliest = min((max(left.at[z][0],right.at[z][0]) for z in common), default=float('inf'))
        if earliest > k:
            survivors += 1
            misses += earliest > 12*k
            strip = square = float('inf')
            for z in common:
                i, a = left.at[z]
                j, b = right.at[z]
                if (i,a) != (j,b):
                    strip = min(strip, i, j)
                    square = min(square, max(i,j))
                elif i >= left.cycle_start:
                    # A later return of just one arm gives an uncounted witness.
                    strip = min(strip, i)
                    square = min(square, i+left.period)
            for u in cutoffs:
                cell = counts[u]
                cell[columns[0]] += strip <= u
                cell[columns[1]] += square <= u
                if earliest <= 12*k and left.interval(u,12*k).isdisjoint(right.interval(u,12*k)):
                    cell[columns[2]] += 1
                if example is None and strip <= u < square:
                    example = dict(n=n, lower=u, first_strip=strip, first_square=square)
        left = right
    return dict(k=k, addend=addend, survivors=survivors, misses_through_12k=misses,
                counts_by_lower_clock=counts, first_strip_only_example=example)


if __name__ == '__main__':
    rows = [census(k,1) for k in (12,16)]
    rows.extend(census(10,d) for d in (5,7,13,61))
    Path(__file__).with_suffix('.json').write_text(json.dumps(rows, indent=2)+'\n',
                                                  encoding='utf-8')
    for row in rows:
        print(row['k'],row['addend'],row['survivors'],row['first_strip_only_example'])
