"""Verify the finite binary-shell identity with literal positive and zero-root paths."""
import json
from pathlib import Path


def step(x):
    return (3*x+1)//2 if x % 2 else x//2


def first_counted(n, horizon):
    left, right = n, n+1
    difference = 0
    for clock in range(1, horizon+1):
        difference += left % 2 - right % 2
        left, right = step(left), step(right)
        if left == right:
            return clock if difference == 0 else None
    return None


def verify(horizon):
    clocks = [first_counted(n,horizon) for n in range(1 << horizon)]
    if clocks[0] is not None:
        raise ValueError('zero-root pair synchronized')
    results = []
    for lower in (4,8,12):
        direct = sum(clock is not None and clock > lower for clock in clocks)
        interior = boundary = 0
        for j in range(horizon):
            for n in range(1 << j,1 << (j+1)):
                clock = clocks[n]
                if clock is None or clock <= max(j,lower):
                    continue
                copies = 1 << (horizon-clock)
                if j >= lower:
                    interior += copies
                else:
                    boundary += copies
        if interior+boundary != direct:
            raise ValueError(f'failed finite shell identity at threshold {lower}')
        results.append({'lower':lower,'direct_terminal_mass_numerator':direct,
                        'interior_shells_numerator':interior,'earlier_shells_numerator':boundary})
    return {'horizon':horizon,'common_denominator':1 << horizon,'rows':results}


if __name__ == '__main__':
    receipt = verify(16)
    Path(__file__).with_suffix('.json').write_text(json.dumps(receipt,indent=2)+'\n')
