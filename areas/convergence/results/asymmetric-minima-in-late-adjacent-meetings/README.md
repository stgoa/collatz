---
id: asymmetric-minima-in-late-adjacent-meetings
kind: result
title: Most observed late adjacent pairs first meet at 20 with one arm already at 1
status: written
claim: >
  For the positive 3x+1 shortcut on each complete shell 2^k <= n < 2^(k+1),
  k=35,...,39, consider adjacent pairs whose paths are still disjoint after
  12k steps on each arm. More than half first meet at 20 via 13 and 40, with
  one arm at 1 by 6k and the other above k^2 throughout those 6k steps.
  All these missed pairs meet by 24k. These assertions concern the five
  enumerated shells.
authors:
  - Codex arithmetic lane (GPT-6, directed by Santiago Armstrong)
created: 2026-12-01
certificates: [check_small_shells.py]
evidence: [check_small_shells.json, explore_asymmetric_misses.cpp, explore_asymmetric_misses.py, explore_asymmetric_misses.json]
tags: [convergence, adjacent-orbits, first-passage, finite-computation]
---

# Most observed late adjacent pairs first meet at 20 with one arm already at 1

Use the positive shortcut map T, with T(x)=x/2 on even inputs and
T(x)=(3x+1)/2 on odd inputs. For x=n and y=n+1 let M be the minimum
of max(i,j) over T^i(x)=T^j(y), allowing different clocks and setting
M=∞ for disjoint forward orbits. Write τ_z(v) for the first visit of v
to z. A clock cutoff includes both its initial and terminal states.

## The finite result

In each of the five complete shells below, more than half the pairs
with M>12k had **both** of these properties.

- Their first common state was 20, entered from 13 on one arm and 40 on the other.
- By 6k one arm had reached 1 while the other had stayed strictly above k².

For every pair in this intersection the first visits to 20 differ by
at least M−6k+6 clocks. Indeed T carries 20 along 10, 5, 8, 4, 2, 1
in six steps, so the earlier 20 visit was by 6k−6 and the later was
at M. At the common clock 6k the fast arm is at 1 or 2 and the slower
arm is above k². The arrival gap exceeds 6k on a majority of the late pairs. Across the five shells every late pair eventually met
within the larger deadline 24k.

| k | All pairs | Disjoint through k (A) | Disjoint through 12k (E) | Disjoint on [k,12k] (F) | First meet at 20 in E | One at 1, other above k² in E | At least this many in both |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 35 | 34,359,738,368 | 19,170,941,933 | 3,703,882 | 3,703,883 | 2,407,315 | 3,215,195 | 1,918,628 |
| 36 | 68,719,476,736 | 38,203,302,552 | 6,417,614 | 6,417,617 | 4,129,636 | 5,577,043 | 3,289,065 |
| 37 | 137,438,953,472 | 76,136,573,529 | 11,121,214 | 11,121,218 | 7,126,664 | 9,693,929 | 5,699,379 |
| 38 | 274,877,906,944 | 151,746,568,543 | 19,248,206 | 19,248,206 | 12,363,202 | 16,769,141 | 9,884,137 |
| 39 | 549,755,813,888 | 302,465,523,242 | 33,211,574 | 33,211,574 | 21,274,220 | 29,002,078 | 17,064,724 |

Across 1,065,151,889,408 adjacent pairs, the exact denominator is
73,702,490 genuine 12k misses. At least
37,855,933 of those misses belong to the joint class.
The intersection column subtracts E from the sum of the preceding two
counts. The complete receipt retains their individual histograms. The
second table measures both actual orbit minima separately, and uses E
as the population throughout.

| k | Both above k² through 6k | Met by 18k | Median extra clocks M−12k | 90th percentile | 99th percentile | Largest excess |
|---:|---:|---:|---:|---:|---:|---:|
| 35 | 114,442 | 3,702,296 | 19 | 61 | 122 | 336 |
| 36 | 198,285 | 6,415,426 | 19 | 62 | 125 | 333 |
| 37 | 345,551 | 11,117,867 | 19 | 62 | 127 | 355 |
| 38 | 600,959 | 19,243,208 | 19 | 62 | 127 | 363 |
| 39 | 1,049,199 | 33,204,373 | 19 | 63 | 129 | 368 |

The [full receipt](explore_asymmetric_misses.json) records every observed
excess, every saving relative to first 8, every percentile from 0 to
100 by nearest rank, and the joint bit lengths of the two minima.
The key 128a+b means the smaller minimum has a bits and the larger b
bits. The four control maps below have permanently disjoint pairs in
their complete small shell. The five positive-map rows give no
estimate for the permanent component boundary at untested ranks.

## Why the enumeration counts genuine contacts

Every represented positive starting value was followed to 2. For a
start above 8 the first visit to 2 is preceded by 8,4: the only
positive predecessor of 4 is 8, and the other predecessor 1 of 2
already requires a visit to 2. Up to the first 2 these paths form a
rooted tree. The earliest common state z has unique first-arrival
coordinates on both paths. If d(v)=τ₂(v), order the pair as x,y with
d(x)≥d(y) and put g=d(x)−d(y). For either [s,t]=[0,t] or [k,12k],
the independent-clock windows meet if both contain 2. This always
holds when d(x)≤t in the windows used here, since any nontrivial
window inside the subsequent 1,2 cycle contains 2. Otherwise the
test is exactly

    g ≤ t−s  and  T^t(x) = T^(t−g)(y).

A meeting before the deeper arm reaches 2 has fixed clock difference
g. Advancing the two clocks to t,t−g proves necessity, and those
states themselves witness sufficiency. Binary search in the full
deadline gives the exact M for each member of E.

Write S=max(τ₈(x),τ₈(y))−M. Along the path from the first common state
z to 8 this is exactly the number of intervening steps. The only
positive third predecessors of 8 are 6,20,21,64. Among these, only
20 has two distinct positive predecessors. Since these four sites are
below the initial shell, entering z uses two distinct predecessor
edges. Thus S=3 is equivalent to z=20. S=0 identifies z=8.

## Enumerating without an infinite-orbit assumption

The [C++17 kernel](explore_asymmetric_misses.cpp) groups inputs by
their low s=min(20,k−2) bits. For a given residue p the parity word
gives T^s(2^s q+p)=3^a q+T^s(p). Identical coefficient pairs share
a calculation at each high q. The endpoint p=2^s represents the
neighbor across a block boundary. A 12-step table uses the same
identity. Depths are memoized for small states and evaluated with
checked 128-bit excursions and a step guard. The positive shell
bound T^j(v)+1≤(3/2)^j(v+1) shows that affine jumps in the first k
steps fit in 64 bits for k≤39. To see 2 before k requires starting at
2^k and using only even steps; this lower endpoint is handled separately.

For A, disjointness through k is equivalent to inequality of the two
time-k values at the ranks considered. The [finite comparison](check_small_shells.py)
verifies this without assuming it at other ranks. A prefix of length i
with a odd inputs has form 3^a x/2^i+u with 0≤u≤(3/2)^a−1, by the
affine step recursion. Orient the longer word first, let j≤i, and write
the other start as x+e, e=±1, with odd count b and offset v. Equal
endpoints require

    (3^a−Q)x = Qe + 2^i(v−u),     Q=2^(i−j)3^b.

For each unequal slope pair the certificate uses the offset ranges
to bound the right side and intersects the resulting rational interval
with the exact integer shell for x. No intersection survives. Equal
slopes force i=j and a=b by unique factorization, so a contact before
k persists at equal time k. An independent-clock row can therefore
be counted from the weighted multiplicities of its time-k edges.

For E and F, at least one arm of every miss must have depth greater
than 12k. The kernel visits the two adjacent edges of every such
endpoint, assigning an edge to the deeper arm, with ties assigned
to the left one. It then applies the genuine window test. Each arm's
minimum on [0,6k] is measured by its own literal steps.

## Reproduction and controls

Run `python3 areas/convergence/results/asymmetric-minima-in-late-adjacent-meetings/explore_asymmetric_misses.py`
from the repository root with a C++17 compiler supporting 128-bit
unsigned integers. The default traverses the seven listed ranks
using at most two workers. The optional `--shards DIRECTORY` retains
checkpoints. `--aggregate --shards DIRECTORY` rebuilds the receipt
from completed shards. The driver checks each shard's index and
half-open endpoints, nested counts and every per-shard histogram
total. The full large-shell sweep is an opt-in reproduction.

The CI certificate also enumerates the complete positive shells k=12
and 16 by tracing both arms literally until first repetition. It
compares all histogram bins to the optimized calculation. For each
3x+d control below it repeats that independent procedure at k=12.
Here permanent separation means that the complete finite forward
traces have no common state. The same certificate finds one majority-class
witness in each large shell and prints both first-20 clocks, both minima,
both actual states at 6k, and both first-1 clocks. [Literal checks and controls](check_small_shells.json)

| d | A | E | F | Permanently disjoint | In E and met by 18k |
|---:|---:|---:|---:|---:|---:|
| 5 | 4,096 | 3,122 | 3,122 | 3,122 | 0 |
| 7 | 4,096 | 1,177 | 1,178 | 1,170 | 7 |
| 13 | 4,094 | 2,995 | 2,995 | 2,995 | 0 |
| 61 | 4,078 | 534 | 534 | 521 | 13 |

Among control misses that pass the same one-fast, one-high test,
112 of 112 were permanently disjoint for d=5, 130 of 136 for d=7,
795 of 795 for d=13, and 198 of 207 for d=61. A large imbalance
between the two minima can accompany either fate.

Novelty undetermined.
