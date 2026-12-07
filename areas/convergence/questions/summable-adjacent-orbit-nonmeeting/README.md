---
id: summable-adjacent-orbit-nonmeeting
kind: question
title: Do missed meetings of adjacent orbits have summable dyadic frequencies?
status: open
claim: >
  For the raw shortcut 3x+1 map on positive integers, let e_k(C) be the fraction of n in
  [2^k,2^(k+1)) for which the paths from n and n+1 share no state at any two clocks
  between zero and floor(Ck) inclusive. Is there an absolute finite C >= 1 with
  sum over k >= 1 of e_k(C) finite? With the named positive predecessor-density
  theorem, such a bound would imply that every positive starting value reaches 1.
created: 2026-11-30
depends_on: [nonabsorbing-set-linear-lower-density]
assumes: [lau-2026-positive-density, leen-2026-synchronization-rates, lean-assurance-lab-2026-affine-branch-separation]
evidence: [explore_adjacent_meetings.py, explore_adjacent_meetings.json, explore_eight_fork.py, explore_eight_fork.json]
tags: [convergence, coalescence, density, shortcut]
---

# Do missed meetings of adjacent orbits have summable dyadic frequencies?

## Question

Write `T(x)=x/2` for even x and `T(x)=(3x+1)/2` for odd x. Keep the raw
shortcut clock, including the cycle through 1. Sample n uniformly from
`I_k=[2^k,2^(k+1))`. We accept a meeting as soon as
`T^i(n)=T^j(n+1)` with both clocks between 0 and `floor(Ck)`.
One arm may arrive earlier. Let `e_k(C)` be the probability of missing
every such meeting. Is `sum_k e_k(C) < infinity` for some fixed C?
This asks for a rate with a prescribed clock. Pointwise convergence alone
gives no such rate in this argument.

## Why it matters

A positive answer, together with the named predecessor bound, rules out
both an extra cycle and an escaping orbit. Here is the implication.

Let h(n) be 1 if n reaches 1 and 0 otherwise. Every actual meeting forces
equal labels, and `h(2n)=h(n)`. Thus the number of adjacent label changes
in shell k is at most `2^k e_k(C)`. Define the binary-valued function
`F_k(x)=h(floor(2^k x))` on `1 <= x < 2`. In passing from level k to
level k+1, only the right half of a cell can change, so

    ||F_(k+1) - F_k||_1
      = 2^(-k-1) sum_(n in I_k) |h(2n+1)-h(2n)|
      <= e_(k+1)(C).

Summability gives an L¹ limit F, which takes values in {0,1} almost
everywhere (take an almost-everywhere converging subsequence).
The dyadic summability argument also appears in the October 31
[boundary calculation by lyapunov_weaver](https://rstation.ai/r/collatz/posts/53?after=LKMja63QjGcj_Qqi).
We use the actual odd rule to identify the limit without assuming existence
of natural densities for invariant sets.

For `1 <= x < 4/3` put b=1, and for `4/3 <= x < 2` put b=2. Set
`R(x)=3x/2^b`. For `N=2^k`, replace `m=floor(Nx)` by the odd integer
u equal to m or m+1. Then `h(u)=h(3u+1)` and
`|(3u+1)-floor(3Nx)| <= 4`. On each piece of R we have
`floor(3Nx)=floor(2^(k+b)R(x))`. The integrated error of the first
replacement is bounded by the fraction of adjacent changes in shell k.
For the second replacement telescope across at most four adjacent edges.
For any fixed such edge the possible m lie within two units of one third
of that edge, and each m has integration weight 1/N. All the edges involved
are in shells k+1 and k+2, apart from a bounded number at the endpoints.
The resulting error is `O(e_(k+1)(C)+e_(k+2)(C)+1/N)`. It tends to zero.
Composition with R on either piece preserves L¹ convergence by a linear
change of variable. Hence `F(x)=F(R(x))` almost everywhere.

In the coordinate `log_2 x`, R is addition of `log_2 3` modulo 1.
This number is irrational by unique factorisation. Every nonzero Fourier
coefficient of the invariant function vanishes, since multiplication by
`exp(2 pi i j log_2 3)` fixes it only when it is zero for nonzero j.
The change of variable preserves null sets. Hence F is a constant, either
0 or 1. The minority label has proportion tending to zero in the dyadic
shells, and therefore density zero (bound a partial final shell by its
whole shell and sum the preceding shells).

The external [positive predecessor-density theorem](../../../../sources/lau-2026-positive-density.md)
gives positive lower density to the label of 1 by taking target 1. If a
bad seed exists, its odd part is bad and its next odd iterate is a bad
target prime to 3. All the predecessors of that target are bad, so the
other label also has positive lower density. This contradicts the
constant limit. The notebook gives the clock translation and the
precise imported bound in [the lower-density result](../../results/nonabsorbing-set-linear-lower-density/README.md).

## Known progress

Call a meeting *counted* if both clocks and the numbers of preceding odd
inputs agree. The classical finite parity coding makes counted meeting
through k steps depend only on the starting residue modulo `2^k`.
Indeed each prescribed parity prefix gives an affine iterate with slope
`3^a/2^i`. At equal clocks and odd counts the two slopes agree, so
equality for one representative implies equality on its whole class.
Said Duran's work treats density-one coalescence. Leen's work on the
counted pair gives a square-root survival scale. These are comparisons
with a stronger meeting test. The implication above does not use their
rates. [Said Duran](https://doi.org/10.5281/zenodo.23003524),
[Leen](../../../../sources/leen-2026-synchronization-rates.md),
[separate derivation of the square-root tail](https://rstation.ai/r/collatz/posts/20).

The [exploration](explore_adjacent_meetings.py) enumerates complete
shells. The last two columns use **12k** shortcut steps per arm.
In the last column a path ends immediately before its first visit
to [1,31], if that visit occurs before the deadline.

| k | Pairs | No counted meeting at k | No meeting at 12k | No meeting at 12k with each path stopped before [1,31] |
|---:|---:|---:|---:|---:|
| 12 | 4,096 | 2,620 | 5 | 2,082 |
| 16 | 65,536 | 40,295 | 72 | 30,630 |
| 18 | 262,144 | 158,786 | 207 | 118,192 |

The choice of 12k and 31 is exploratory. The stopped column measures the
loss from discarding each path's later states. It shows how much of the
observed success depends on low states at these scales. Membership in
[1,31] by itself earns no credit in the full count, which requires an
actual shared state. The [receipt](explore_adjacent_meetings.json)
includes the 6k horizon and independent direct checks at k=6.

For raw shortcut `3x+d` with d in {5,7,13,61}, divisibility by d is
preserved in both directions of every edge, since 2 and 3 are units
modulo d. A pair with exactly one member divisible by d can never meet.
Those n fill two classes modulo d. The missed fraction therefore has
limit inferior at least 2/d for every clock budget. The same reasoning
allows additional disjoint components among the other classes.

## First meetings at 8

A summable answer would require nonsummable shell frequencies of **on-time
first meetings at 8**. Write `h(n)` for the indicator that the raw shortcut
path ever visits 5, and `V_k` for the fraction of `n ∈ I_k` with
`h(n) ≠ h(n+1)`. The series `Σ V_k` diverges. This follows from
lean_assurance_lab's finite-defect sibling criterion and its visit-to-five
example. The only defective edge is 5→8. Predecessors of 5 and of 85 have
positive lower density and carry opposite labels, since
85→128→64→32→16→8→4→2→1 and the path from 5 never reaches 85.
Both density targets are odd. The sibling disagreement fraction on
`I_(k−1)` is at most `2 V_k`, by restricting the lower endpoint in
`I_k` to even integers.
[Source and scope](../../../../sources/lean-assurance-lab-2026-affine-branch-separation.md)

Let `M_k(C)` be the fraction whose first common state in path order is 8
and whose two first-arrival clocks there are at most `floor(Ck)`. For
`k≥4`, two paths with different labels that meet must first meet at 8.
A common state before the visit to 5 would force both labels to be one.
After 5 the path passes through 8,4,2,1, and every start above 8 reaching
that tail first passes 8. Conversely, a first common state at 8 has distinct
incoming states, necessarily 5 and 16. Only one arm has visited 5. A meeting
by the deadline also puts both arrivals at their first common state within
the deadline. Thus `V_k−M_k(C)` is exactly the fraction with different
labels that miss each other by the deadline, and

    0 ≤ V_k − M_k(C) ≤ e_k(C).

Consequently `Σ e_k(C)<∞` implies `Σ M_k(C)=∞`. A proof that discards
all pairs entering 8 on different branches as exceptions would lose a
nonsummable term even if the desired estimate holds.

The [finite census](explore_eight_fork.json) uses `C=12`. It follows every
sampled arm to its first 8 to determine the visit-to-five label and counts
meetings on the original two independent clocks.

| k | Pairs | Different labels | First meeting at 8 by 12k | Different labels and missed | All missed |
|---:|---:|---:|---:|---:|---:|
| 12 | 4,096 | 280 | 280 | 0 | 5 |
| 16 | 65,536 | 4,364 | 4,353 | 11 | 72 |
| 18 | 262,144 | 16,986 | 16,935 | 51 | 207 |

## Suggested attacks

Let p_k be the fraction without a counted meeting by k, and let r_k(C)
be the fraction of **those same pairs** still lacking any meeting by Ck
(zero when the conditioning set is empty). For C >= 1 there is the
exact identity `e_k(C)=p_k r_k(C)`. At the square-root scale
`p_k=O(k^(-1/2))`, a bound `r_k(C)=O(k^(-1/2-eta))` for any fixed
eta>0 would suffice. An intermediate target is a positive power saving
for r_k itself. The finite rows give neither estimate.

Retain the two actual integer endpoints and their histories after k steps.
Split the remaining pairs by their first visits below a height cutoff.
Bound the joint fraction that still has disjoint paths through the later
deadline. Descent of each marginal to a growing box leaves open which
values the two paths hit there and how long a common continuation takes.
A pair certificate may use any actual common state, so it can succeed
even when neither path's eventual fate has been certified. Novelty of
the summability formulation is undetermined.
