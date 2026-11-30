"""Count on-time first meetings at 8 and missed pairs separated by visits to 5."""
import json
from pathlib import Path


def step(n):
    return (3*n+1)//2 if n % 2 else n//2


def first_eight(n, cache):
    path = []
    seen = set()
    while n not in cache:
        if n in seen or len(path) == 10000:
            raise ValueError("first arrival at 8 unverified")
        seen.add(n)
        path.append(n)
        n = step(n)
    clock, visits_five = cache[n]
    for x in reversed(path):
        clock += 1
        visits_five = visits_five or x == 5
        cache[x] = clock, visits_five
    return clock, visits_five


def observed(n, horizon):
    states = set()
    for _ in range(horizon+1):
        if n in states:
            break
        states.add(n)
        n = step(n)
    return states


def census(k):
    size = 2**k
    horizon = 12*k
    cache = {8: (0, False)}
    previous = first_eight(size, cache)
    variation = on_time = different_and_missed = all_missed = 0
    for n in range(size, 2*size):
        current = first_eight(n+1, cache)
        left_clock, left_five = previous
        right_clock, right_five = current
        differs = left_five != right_five
        both_at_eight = max(left_clock, right_clock) <= horizon
        # A pair which visited 8 on both arms has already met.
        missed = (not both_at_eight and
                  observed(n, horizon).isdisjoint(observed(n+1, horizon)))
        variation += differs
        on_time += differs and both_at_eight
        different_and_missed += differs and missed
        all_missed += missed
        previous = current
    if variation != on_time + different_and_missed:
        raise ValueError("finite-clock fork decomposition failed")
    return dict(k=k, pairs=size, horizon=horizon, different_visit_five=variation,
                on_time_first_meeting_at_eight=on_time,
                different_visit_five_and_missed=different_and_missed,
                all_missed=all_missed)


if __name__ == "__main__":
    result = [census(k) for k in (12, 16, 18)]
    Path(__file__).with_suffix(".json").write_text(json.dumps(result, indent=2)+"\n")
