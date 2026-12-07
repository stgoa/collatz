"""Verify the modified rule and trace two actual windows at each sampled anchor."""
import json
from functools import lru_cache
from pathlib import Path
from random import Random

K = 24
R = 1 << K
S = 1 << (K // 8)
Q = 665
SEED = 702177


def require(value, message):
    if not value:
        raise ValueError(message)


def shortcut(x, d=1):
    return (3*x+d)//2 if x & 1 else x//2


@lru_cache(maxsize=8192)
def phase(x):
    # floor(2q log2 x) modulo two; this also resolves exact boundary values.
    return (pow(x, 2*Q).bit_length()-1) & 1


PIVOT = next(n for n in range(S+1, R+1, 2) if phase(n))


def step(x):
    if x % 2 == 0 or x <= S or x > R:
        return shortcut(x)
    return PIVOT if phase(x) else 1


def path(x, limit):
    seen = {}
    while len(seen) <= limit and x not in seen:
        seen[x] = len(seen)
        x = step(x)
    return seen


def census(rank):
    rng = Random(SEED + rank)
    nstrata = 256
    counts = dict(sink_one=0, sink_other=0, unresolved=0, adjacent_survivors=0,
                  adjacent_misses=0, broad_misses=0, broad_same_sink_in_time=0)
    for stratum in range(nstrata):
        n = (1 << rank) + (stratum << (rank-8)) + rng.getrandbits(rank-8)
        xs = [n, n+1, n+rng.getrandbits(rank//2), n+rng.getrandbits(rank//2)]
        paths = [path(x, 7*rank) for x in xs]
        for p in paths:
            in_one, in_other = 1 in p, PIVOT in p
            require(not (in_one and in_other), "disjoint sinks")
            counts["sink_one"] += in_one
            counts["sink_other"] += in_other
            counts["unresolved"] += not (in_one or in_other)
        counts["adjacent_survivors"] += not any(
            paths[0][v] <= rank and paths[1][v] <= rank for v in paths[0].keys() & paths[1].keys()
        )
        counts["adjacent_misses"] += paths[0].keys().isdisjoint(paths[1])
        counts["broad_misses"] += paths[2].keys().isdisjoint(paths[3])
        counts["broad_same_sink_in_time"] += any(s in paths[2] and s in paths[3] for s in (1, PIVOT))
    return dict(rank=rank, anchor_strata=nstrata, **counts)


def main():
    p = (3**(2*Q)).bit_length() // 2  # Nearest integer to q log2(3).
    scale = 1 << (K // 2)
    rounded = (3**Q)**scale
    require((1 << (p*scale-2)) <= rounded <= (1 << (p*scale+2)), "rotation precision")
    require(Q <= scale and step(PIVOT) == PIVOT and step(1) == 2 and step(2) == 1, "two components")
    for n in list(range(1, 2*S+1)) + list(range(R-16, R+512)):
        require(step(2*n) == n, "all checked doubling edges")
        if n <= S or n > R:
            require(step(n) == shortcut(n), "unchanged positive shortcut")
    controls = {}
    for d in (5, 7, 13, 61):
        require(shortcut(d, d) == 2*d and shortcut(2*d, d) == d, "original control cycle")
        controls[d] = [d, 2*d]
    receipt = dict(cutoff=R, retained_through=S, frequency=Q, second_fixed_site=PIVOT,
                   seed=SEED, ranks=[census(k) for k in (128,512)], original_controls=controls)
    Path(__file__).with_suffix(".json").write_text(json.dumps(receipt, indent=2)+"\n")
    print("Verified the integer phase, two sink trajectories and four original control cycles.")


if __name__ == "__main__":
    main()
