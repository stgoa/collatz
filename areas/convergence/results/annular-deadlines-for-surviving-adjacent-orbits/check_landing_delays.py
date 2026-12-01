"""Certify finite shortcut depths, annular deadlines and literal adjacent witnesses."""

from array import array
from collections import deque
from fractions import Fraction
import json
from pathlib import Path


LIMIT = 1 << 26
RATIOS = [(1, 4), (1, 2), (1, 1), (2, 1), (3, 1), (6, 1)]
EXPECTED_LAST = {1: [351, 147, 67, 33, 0, 0], 2: [1383, 549, 200, 80, 37, 0]}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def step(x, d=1):
    return (3*x+d)//2 if x % 2 else x//2


def first_one_depths():
    """With depths below n known, follow n until it first lands at a known seed."""
    bits = 10
    width, mask = 1 << bits, (1 << bits)-1
    blocks = []
    for residue in range(width):
        value, slope = residue, 1
        for _ in range(bits):
            if value % 2:
                slope *= 3
            value = step(value)
        blocks.append((slope, value))

    depths = array('H', [0]) * (LIMIT+1)
    for n in range(2, LIMIT+1):
        if n % 2 == 0:
            depths[n] = 1+depths[n//2]
            continue
        if n % 4 == 1:
            depths[n] = 2+depths[(3*n+1)//4]
            continue
        x, elapsed = n, 0
        while x >= n:
            if x >= width:
                # For j<bits the lower bound x/2^j excludes an intervening 1.
                slope, offset = blocks[x & mask]
                x = slope*(x >> bits)+offset
                elapsed += bits
            else:
                x = step(x)
                elapsed += 1
            if elapsed > 100_000:
                raise ValueError(f'first descent unverified at {n}')
        depths[n] = elapsed+depths[x]
    return depths


def capped_annuli(depths, largest_delay, power):
    """Find exact failures. For k>=4*largest_delay all six inequalities hold."""
    candidates = deque()
    last_failure = [None]*len(RATIOS)
    inserted = 0
    for k in range(16, 4*largest_delay):
        radius = min(k**power, LIMIT)
        # Store just the undominated sites in the unexpired part of the annulus.
        first = radius//2+1
        while candidates and candidates[0] < first:
            candidates.popleft()
        for y in range(max(inserted+1, first), radius+1):
            while candidates and depths[candidates[-1]] <= depths[y]:
                candidates.pop()
            candidates.append(y)
        inserted = radius
        site = candidates[0]
        delay = depths[site]-3
        for i, (num, den) in enumerate(RATIOS):
            if den*delay > num*k:
                last_failure[i] = {'k': k, 'site': site, 'first_8': delay}
    ranks = [row['k'] if row else 0 for row in last_failure]
    require(ranks == EXPECTED_LAST[power], f'unexpected failures for power {power}: {ranks}')
    return {str(Fraction(*ratio)): row for ratio, row in zip(RATIOS, last_failure)}


def first_landing(start, radius, budget, d=1):
    value = start
    for clock in range(budget+1):
        if value <= radius:
            return {'site': value, 'clock': clock}
        value = step(value, d)
    raise ValueError(f'no verified landing from {start} in {budget} steps')


def first_visits_through(start, horizon):
    visits = {}
    value = start
    for clock in range(horizon+1):
        visits.setdefault(value, clock)
        value = step(value)
    return visits


def rank_48_witness():
    k, n = 48, 440005771408603
    require(2**k <= n < 2**(k+1), 'wrong witness shell')
    horizon = 12*k+1
    landings = [first_landing(v, k, horizon) for v in (n, n+1)]
    left, right = [first_visits_through(v, horizon) for v in (n, n+1)]
    meetings = [(max(left[x], right[x]), x, left[x], right[x]) for x in left.keys() & right.keys()]
    require(meetings and min(meetings) == (577, 20, 149, 577), 'incorrect first meeting')
    require(landings == [{'site': 34, 'clock': 145}, {'site': 47, 'clock': 517}], 'incorrect first crossings')
    return {'k': k, 'n': n, 'radius': k, 'landings': landings, 'deadline': 12*k,
            'first_meeting': {'site': 20, 'clocks': [149, 577]}}


def control_witnesses():
    result = {}
    # Exactly one arm starts divisible by d. Each shortcut step preserves this status
    # in both directions, since all four d are coprime to both 2 and 3.
    for d, n in [(5, 65539), (7, 65540), (13, 65545), (61, 65574)]:
        require(2**16 <= n < 2**17 and (n%d == 0) != ((n+1)%d == 0), 'invalid control pair')
        landings = [first_landing(v, 256, 96, d) for v in (n, n+1)]
        require((landings[0]['site']%d == 0) != (landings[1]['site']%d == 0), 'control landing residues agree')
        result[str(d)] = {'k': 16, 'n': n, 'radius': 256, 'budget': 96, 'landings': landings}
    return result


def main():
    depths = first_one_depths()
    max_depth = max(depths)
    smallest_maximizer = depths.index(max_depth)
    require((max_depth, smallest_maximizer) == (592, 63728127), 'incorrect champion')
    # Every y>=9 in this verified range visits 8 before 1; 8->4->2->1.
    max_delay = max_depth-3
    receipt = {
        'inclusive_seed_limit': LIMIT,
        'maximum_first_1': max_depth,
        'maximum_first_8_over_seeds_at_least_9': max_delay,
        'smallest_maximizing_seed': smallest_maximizer,
        'last_strict_failures_for_k_at_least_16': {
            'R=min(k,limit)': capped_annuli(depths, max_delay, 1),
            'R=min(k^2,limit)': capped_annuli(depths, max_delay, 2),
        },
        'positive_witness': rank_48_witness(),
        'control_witnesses': control_witnesses(),
    }
    output = Path(__file__).with_suffix('.json')
    output.write_text(json.dumps(receipt, indent=2)+'\n', encoding='utf-8')
    print(f'Verified {LIMIT} seeds, two annular cutoff schedules and five adjacent pairs.')


if __name__ == '__main__':
    main()
