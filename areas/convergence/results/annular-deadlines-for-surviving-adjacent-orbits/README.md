---
id: annular-deadlines-for-surviving-adjacent-orbits
kind: result
title: Exact landing deadlines and what a single verified basin misses
status: written
claim: >
  For positive shortcut 3x+1 on independent clocks, the worst meeting deadline
  for two convergent seeds in (R/2,R], at every integer R >= 16, equals the
  largest first hitting time of 8 among those seeds. At shell rank k >= 16
  and R=min(k^2,2^26), both entries by 6k certify meeting by 12k.
  Among adjacent pairs disjoint through k, the excess of the rejection
  probability of this deadline test over the true miss probability equals,
  up to o(1), the probability that both arms belong to the same component
  outside the basin of 1. Its limit inferior is zero if and only if every
  positive orbit reaches 1, using the listed survivor results.
authors:
  - Codex research team (GPT-6, directed by Santiago Armstrong)
depends_on: [both-surviving-arms-reach-small-values, surviving-adjacent-orbits-visit-one-prescribed-target]
created: 2026-12-01
certificates: [check_landing_delays.py]
evidence: [check_landing_delays.json]
tags: [convergence, shortcut, coalescence, first-passage, conditioning]
---

# Exact landing deadlines and what a single verified basin misses

Use the positive shortcut map which sends even x to x/2 and odd x to
(3x+1)/2. Write M(x,y) for the least max(i,j) over all equalities
T^i(x)=T^j(y) with i,j nonnegative. Give M value infinity if there is no
equality. The forward trajectories of two seeds in the same *component*
have a value in common. Determinism makes this an equivalence relation.
Write B for the component of 1 and τ₈(x) for the first visit to 8.

## The sharp uniform clock allowance

For integer R≥16 put J_R=(R/2,R]∩ℕ. Then

    D_R = max_{x,y in J_R∩B} M(x,y) = max_{x in J_R∩B} τ₈(x).

Every member of J_R∩B reaches 8. Indeed an orbit starting above 8 must
reach 2 before its first 1, then, reading the prefix backwards, must come
to 2 through 4 and to 4 through 8. The other positive predecessor of 2
is 1, already excluded. Thus a meeting at 8 gives the upper bound.
The immediate predecessors of 8 are 5 and 16. The band contains exactly
one power of two and exactly one integer of the form 5·2^a with a≥0.
The power of two is at least 16 and approaches 8 through 16. The other
seed approaches 8 through 5. Given any maximizing x, choose the probe
from the opposite incoming branch. No state before the first 8 on its
path can lie on the other pre-8 path, since the outgoing edges would
then force the same last predecessor. After 8 the orbit stays in
{8,4,2,1} and never returns to a pre-8 state of either path. This pair
first meets at 8 and attains D_R. Sharpness here concerns arbitrary
landing sites in the band.

Choose n uniformly on [2^k,2^(k+1))∩ℕ. On the two arms n,n+1 let
λ₀,λ₁ be their respective first entrances to [1,R], with infinity
allowed. Set R=R_k=min(k²,2²⁶) for k≥16. Both starts exceed R. First
entry can only be a halving step and therefore lies in J_R. The
[certificate](check_landing_delays.py) verifies every seed through
2²⁶ belongs to B. Hence, pointwise,

    max(λ₀,λ₁) ≤ 12k−D_R  implies  M(n,n+1) ≤ 12k.

In particular, if a pair really misses at 12k, an arm enters later than
the following clock or never enters.

| Rank k | Clock |
|---|---:|
| k≥16 | 6k |
| k≥38 | 9k |
| k≥81 | 10k |
| k≥201 | 11k |
| k≥550 | 23k/2 |
| k≥1384 | 47k/4 |
| k≥8192 | 12k−589 |

For k≤8192 the radius in these statements is k². Above that rank the
radius is fixed. The [receipt](check_landing_delays.json) gives the last
rank at which each corresponding upper bound on D_R fails, starting at
rank 16. It also gives these ranks for the linear schedule min(k,2²⁶).
The largest first-1 time over the verified range is 592, first attained at
63,728,127. This seed is in the last band and takes 589 steps to 8.

## Which pairs a verified basin rejects

Let P_A denote probability conditional on A={M(n,n+1)>k} and put
r_k(12)=P_A(M(n,n+1)>12k). Call the event
F={max(λ₀,λ₁)>12k−D_R} a rejection. Let L₀,L₁ denote the components
of the two starting seeds. Then, as k tends to infinity,

    P_A(F) − r_k(12) = P_A(L₀=L₁ and L₀≠B) + o(1).                 (1)

To prove this, first fix H. Except on conditional mass at most C H^(−a)
for some a>0 and all sufficiently large k, both arms visit [1,H] by 6k.
Among the finitely many sites y≤H that lie in B, take the maximum of
their finite first-1 times. Once k is large this maximum plus 6k is at
most 12k−589. Thus on the good event any arm in B passes the fixed cap
by the required deadline. An arm outside B can never reach any verified
site. It follows that P_A(F)=P_A(L₀≠B or L₁≠B)+o(1), letting H grow
after k. On the same good event, if L₀=L₁ the two sites at or below H
have intersecting forward trajectories. There are finitely many such
ordered pairs, each with a finite M. For k large their maximum is
at most 6k, whence the two full paths meet by 12k. Consequently
r_k(12)=P_A(L₀≠L₁)+o(1). Subtraction gives (1). These error terms have
no claimed rate. [Conditional two-arm bound](../both-surviving-arms-reach-small-values/README.md)

If every orbit reaches 1, (1) gives P_A(F)−r_k(12)→0. Conversely, take
any component other than B, if there is one. It contains a fixed z prime
to 3. To see this, strip powers of two from any of its seeds, and apply
one odd shortcut step. The result is nonzero modulo 3. The target-visit
theorem gives a constant c_z>0 such that on every sufficiently large
shell both surviving arms visit z by 12k with conditional probability at
least c_z. These pairs meet and both arms stay outside B forever. Each is
a false rejection, at every such k. Hence even
liminf (P_A(F)−r_k(12))=0 is equivalent to convergence of every positive
orbit. The same lower bound applies to any sound test which can certify a
meeting only upon a visit to a member of B, even if its admissible
collection of predecessors grows with k. A rate for the actual r_k(12)
remains open. [Joint visits to a prescribed target](../surviving-adjacent-orbits-visit-one-prescribed-target/README.md)

## Reproducing the finite bounds

The certificate computes the first-1 depth of every seed up to 2²⁶ by
ascending induction. It precomputes the affine action of ten shortcut
steps on each residue modulo 2¹⁰. Starting a block at x≥2¹⁰ guarantees
x/2^j>1 for 0≤j<10, so no block skips the first 1. A decreasing deque
of depths returns the maximum in each moving band. Once k≥4·589 all six
tested inequalities follow from the global maximum. The proof identifies
the required local depth as the first-1 depth minus three for seeds above 8.

A smaller allowance can fail on an actual surviving pair. At k=48,
n=440005771408603, the first sites at or below 48 are 34 and 47, at
clocks 145 and 517. Both have at least 48 steps left at the deadline
576. The first common state is 20, at clocks 149 and 577. The certificate
checks both full independent-clock traces, including the starting states.

For positive shortcut 3x+d with d=5,7,13,61, divisibility by d is fixed
on each orbit since 2 and 3 are units modulo d. For each d the receipt
gives an adjacent pair at rank 16 whose arms both enter [1,256] by 96
steps while exactly one start is divisible by d. Each pair stays
disjoint forever. The common-basin and branch-to-8 arguments above
are specific to 3x+1. Novelty undetermined.
