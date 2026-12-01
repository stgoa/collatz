---
id: three-arm-clock-census-of-simultaneous-adjacent-misses
kind: result
title: Three-arm clock census of simultaneous adjacent misses
status: written
claim: >
  For positive shortcut 3x+1, exhaust all triples (2v,2v+1,2v+2) with
  2^(k−1)≤v<2^k on each rank 30 through 39. At rank 39 exactly 9,330,614
  triples miss both genuine adjacent meetings through 468 on independent
  clocks. Among these, 130 have no arm at 2 by 468, and just one still has
  every arm above 1,521 through 468. On all ten ranks both edges of every
  double miss have met by 24k.
authors:
  - Codex research team (GPT-6, directed by Santiago Armstrong)
created: 2026-12-01
certificates: [check_sibling_clocks.py]
evidence: [check_sibling_clocks.json, explore_sibling_census.py, explore_sibling_census.cpp, explore_sibling_census.json]
tags: [convergence, shortcut, adjacent-orbits, finite-computation, first-passage]
---

# Three-arm clock census of simultaneous adjacent misses

## Statement

Use the positive shortcut map T(2v)=v and T(2v+1)=3v+2, continuing through
the cycle at 1 and 2. For seeds x,y let M(x,y) be the least max(i,j) for
which T^i(x)=T^j(y), or infinity if they never meet. For every integer
v in [2^(k−1),2^k), write X=2v, Y=2v+1, Z=2v+2. Define L and R by
M(X,Y)>12k and M(Y,Z)>12k, respectively. The third bit C means
M(v,v+1)>12k−1. Each bound includes its endpoint and uses independent
clocks. A double miss satisfies L and R. Its larger sibling deadline is
max(M(X,Y),M(Y,Z)); its outer deadline is M(X,Z).

The scan exhausted every such v at each rank from 30 through 39. On
all ten ranks both siblings in every double miss met by 24k. The table
shows selected ranks. The receipt includes every rank, all eight
4L+2R+C counts and the distributions of the two deadlines summarized
by their empirical quantiles. A low landing means the first value ≤k²,
including when it occurs after 12k. [Complete census](explore_sibling_census.json)

| k | All triples | Double misses | Equal sibling deadlines | Center lands later than both outers | Both siblings meet by 18k among double misses |
|---:|---:|---:|---:|---:|---:|
| 30 | 536,870,912 | 68,460 | 56,690 | 58,800 | 68,376 |
| 35 | 17,179,869,184 | 1,041,589 | 869,061 | 888,339 | 1,041,027 |
| 38 | 137,438,953,472 | 5,416,052 | 4,525,226 | 4,591,929 | 5,414,308 |
| 39 | 274,877,906,944 | 9,330,614 | 7,807,527 | 7,892,541 | 9,328,134 |

At rank 39 the median outer deadline among the 9,330,614 double misses
is 12. The median larger sibling deadline is 468+21. By step 468, just
130 of these triples still have all three arms short of their first 2.
Exactly one of the 130 still has all three arms short of their first
value ≤1,521. Its parent is v=461,398,821,539. Its three first low
landings, in left-to-right order as (clock,site), are (554,1324),
(478,1256),(554,1324). The outers meet at 16 and both siblings meet at
568. The common sibling deadline occurs with very different first
entrance times into the low interval.

On the residue v≡4 mod 8 the outers already coincide at clock four.
Indeed with v=8q+4 both outer states there equal 3q+2. At rank 39
there are 3,031,948 double misses on this residue. The median signed
center-minus-outer low entrance lag is +285, while the median signed
difference in remaining steps from first low landing to first 2 is
+19. On the subresidue v≡44 mod 64, the two remaining states at clock
seven are consecutive: for v=64q+44, the triple is then
(27q+20,27q+19,27q+20). Of the 172,744 double misses on that
subresidue, the center has the later landing in 86,340; both sibling
deadlines agree on all 172,744. Exactly one has no arm at 2 by 468,
v=471,118,534,572. Its low landings are (440,1246),(458,842),(440,1246)
and its sibling deadlines are both 519. [Literal witness paths and short-shell checks](check_sibling_clocks.json)

The denominators change when conditioning first on a double miss through
the shorter clock k. The conditional 12k miss fractions on v≡44 mod 64
are exactly **99,370 / 1,216,765,340** at rank 38 and
**172,744 / 2,423,829,673** at rank 39. The numerator and denominator in
each fraction refer to the same residue. [Exact early-cohort counts](check_sibling_clocks.json)

## Computation

Every enumerated positive path has verified finite depth d(x) to its
first 2. The program fills a table of such depths in increasing seed
order once a path reaches a smaller value. Far above the cycle it
takes 12 shortcut steps at a time by an exact affine formula on the
lowest 12 bits. Since the value can drop by at most a factor of two per
step, the cache construction uses such a jump only when its interior
cannot contain 2. The outer loop switches to guarded 128-bit integer
arithmetic for high values. A step-count guard aborts the computation
if the descent fails to finish.

Here is the actual independent-clock test. Suppose d(x)≥d(y), and put
g=d(x)−d(y). If d(x)≤h, the seeds have met at 2 by h. Otherwise a
meeting by h occurs precisely when g≤h and
T^h(x)=T^(h−g)(y). Up to their first 2 the paths have no repetitions.
Any common point has the same remaining depth on each arm, so its
clocks differ by g, and it can be advanced to those two clocks.
When d(x)>h the deeper path has yet to reach the cycle, which also
excludes contacts created only by continuing around that cycle. The
test is monotone in h, permitting binary search for the first deadline.

After one step the three states are v,3v+2,v+1. Write v=2^s q+r with
s=min(20,k−3). For each of these three states the next s steps give
one exact affine formula in q, with slope a power of three. Grouping
identical formulas permits one depth lookup per distinct formula and
quotient. Each original v remains a distinct owner of its three
formulas. No represented path can reach 2 during these s steps,
because it begins at least at 2^(k−1). If all three post-first-step
depths are <12k, then neither raw sibling can miss and C is false.
The program tests the owners of every site with depth ≥12k, deduplicates
owners in each block, and puts the remaining starts in the all-zero
bucket. This covers the translated upper shell endpoint. For each
double miss the first low landing is tracked on each physical
trajectory, skipping a group of steps only when halving throughout
the group still leaves the state above k².

The rank-39 receipt also records the full joint progression of the
three arms at time 468. Each arm receives digit 0 if it has reached 2,
1 if it has reached ≤1,521 but has yet to reach 2, and 2 if it has
never reached ≤1,521. The code is left+3·center+9·right. Its 26
bucket gives the exceptional triple above; all codes with three
positive digits give the no-arm-at-2 count.

**Early denominators on the seven-step residue.** At clock seven the
three affine states displayed above have equal odd-step counts. The
common outer and the center are consecutive. As q traverses its
complete binary octave, 27q+19 traverses all residues modulo 2^(k−7)
exactly once. It suffices to count the continuations avoiding an
equal-time merger with equal odd counts through the remaining k−7
steps, provided genuine earlier contacts with unequal slopes are
excluded.

The certificate excludes these directly at ranks 38 and 39. For i
steps with a odd inputs the endpoint is 3^a x/2^i plus an error in
[0,(3/2)^a−1]. This upper bound comes from applying the odd steps
consecutively; halving can only decrease their additive contributions.
For the other input x+e, e=±1, use j≤i steps with b odd inputs and put
V=3^b 2^(i−j). A contact with unequal slopes implies

    eV−2^i((3/2)^a−1) ≤ (3^a−V)x ≤ eV+2^i((3/2)^b−1).

Using integer floor and ceiling division for every i,j≤k and possible
a,b gives zero admissible integers x in the corresponding shell for
each of the two tested ranks. Equal slopes force i=j and a=b.
Thus the counted and genuine early tests agree on each edge. A merger
before step seven persists, and the distinct formulas at step seven
exclude one on this progression.

For the remaining counted test, write the two current formulas in
slope order as x and 3^h x+d. Equal slopes are ordered by offset. The
lower input has a fresh fair parity e, and the upper parity is
f=(e+d) mod 2. Before reordering, the count gap becomes g=h+f−e.
For g≥0 the next offset is (3^f d+f−3^g e)/2, taking its absolute
value when g=0. The alternative g=−1 swaps the arms and gives gap 1
and offset (1−3d)/2. Counting the two choices recursively for k−7
bits from (h,d)=(0,1), discarding (0,0), yields the two denominators.
The certificate also compares this recursion with literal complete
progression histories at rank 20.

## Reproduction and controls

The [Python driver](explore_sibling_census.py) builds the [native
enumerator](explore_sibling_census.cpp) with a C++17 compiler supporting
128-bit integers (Clang or GCC). The finite scan uses resumable disjoint
shards. The driver checks their endpoints, flag populations and
ancillary denominators. Run it from the repository root. Keep the chosen shard directory to resume an interrupted scan.

```sh
node=areas/convergence/results/three-arm-clock-census-of-simultaneous-adjacent-misses
shards_dir=$(mktemp -d)
python3 "$node/explore_sibling_census.py" --jobs 2 --shard-directory "$shards_dir"
python3 "$node/explore_sibling_census.py" --ranks 12 16 --output "$shards_dir/small.json"
python3 -O "$node/check_sibling_clocks.py"
```

The long scan is explicitly rerunnable exploration. The [CI
certificate](check_sibling_clocks.py) independently checks every
retained field on complete positive shells 12 and 16 by comparing
literal paths. It also checks both individual rank-39 witnesses and
enumerates the complete rank-10 three-arm flags for 3x+d with
d=5,7,13,61. The control clock halves even states and sends odd x to
(3x+d)/2. It detects repeated sites and allows disjoint cycles. The
positive census makes a finite assertion on the listed shells.
Novelty undetermined.
