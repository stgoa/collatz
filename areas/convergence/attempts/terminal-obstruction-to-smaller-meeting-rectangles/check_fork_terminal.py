"""Check a missing terminal state against every smaller eligible child."""
import json
from pathlib import Path


def step(n):
    return (3*n+1)//2 if n % 2 else n//2


def path(n, steps):
    states = [n]
    for _ in range(steps):
        states.append(step(states[-1]))
    return states


def complete_tail(x, forbidden):
    seen = set()
    while x not in seen:
        if x == forbidden:
            raise ValueError("an eligible child tail visits the parent terminal state")
        seen.add(x)
        x = step(x)
        if len(seen) > 10000:
            raise ValueError("child orbit did not close within the verification cap")
    if x not in (1, 2):
        raise ValueError("unexpected child cycle")
    return seen


def main():
    n, k = 26623, 14
    left, right = path(n, 12*k), path(n+1, 12*k)
    if not set(left[k:]).isdisjoint(right[k:]):
        raise ValueError("parent windows intersect")
    forbidden = 3077
    if forbidden not in (left[-1], right[-1]):
        raise ValueError("expected terminal state is missing")

    counts = {}
    visited = set()
    for d in range(k):
        count = 0
        for w in range(2**d, 2**(d+1)):
            p, q = path(w, 12*d), path(w+1, 12*d)
            if set(p[d:]).isdisjoint(q[d:]):
                count += 1
                visited.update(complete_tail(p[-1], forbidden))
                visited.update(complete_tail(q[-1], forbidden))
        counts[d] = count

    result = dict(parent=n, k=k, window=[k, 12*k],
                  terminal_states=[left[-1], right[-1]], unseen_terminal=forbidden,
                  all_smaller_seeds=2**k-1, eligible_children=sum(counts.values()),
                  eligible_by_shell=counts, distinct_states_in_complete_tails=len(visited))
    Path(__file__).with_suffix(".json").write_text(json.dumps(result, indent=2)+"\n")


if __name__ == "__main__":
    main()
