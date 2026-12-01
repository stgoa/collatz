---
id: early-tripling-tests-for-surviving-adjacent-orbits
kind: result
title: A parity identity for three adjacent-orbit meeting tests
status: written
claim: >
  For the positive 3x+1 shortcut draw v uniformly from the integers of
  binary rank k−1. The disjoint-trace indicators for (2v,2v+1) and
  (2v+1,2v+2) through 12k have exclusive-or equal to the indicator for
  (v,v+1) through 12k−1, except on ordinary probability O(k^(−p)) for
  some p>1. After clipping the three aligned meeting times below at 7k,
  the two largest agree and the third equals 7k, with infinite meeting
  times allowed. The survivor summability target
  is equivalent both to summability of the ordinary odd-start miss
  fractions at the original 12k deadline and to summability of the
  simultaneous miss probabilities of both pairs at rank k.
authors:
  - Codex research team (GPT-6, directed by Santiago Armstrong)
created: 2026-12-01
depends_on: [finite-mean-first-triple-merger, pure-tripling-replacement-for-adjacent-survivors, one-surviving-arm-reaches-small-values, subdiffusive-windows-for-adjacent-meeting-deadlines]
assumes: [leen-2026-synchronization-rates, leen-2026-late-synchronization, shaik-2026-polylogarithmic-descent, weaver-2026-first-landing-power-bounds]
evidence: [explore_native_tripling.py, explore_native_tripling.json]
tags: [convergence, shortcut, adjacent-orbits, coalescence, parity, ternary]
---

# A parity identity for three adjacent-orbit meeting tests

Let T be the positive shortcut, T(2v)=v and T(2v+1)=3v+2. Continue through
the cycle at 1. Write M(x,y) for the least max(i,j) with T^i(x)=T^j(y),
or infinity. The two clocks can differ and include both endpoints.

## Statement

Draw v uniformly in I_(k−1)=[2^(k−1),2^k) on the integers. Define three
miss indicators, each on its entire time rectangle,

    L = [M(2v,2v+1)>12k],
    R = [M(2v+1,2v+2)>12k],
    C = [M(v,v+1)>12k−1].

For some p>1 and an absolute constant K, for all sufficiently large k,

    P((L xor R) ≠ C) ≤ K k^(−p).                                      (1)

There is one exceptional set of this size for **all** late deadlines.
Write M_L and M_R for the first meeting times of the two rank-k pairs
and M_C for that of (v,v+1). Replace each of M_L, M_R and 1+M_C by its
maximum with 7k. Outside the exceptional set, the three resulting
numbers, in some order, are exactly 7k, t, t for some
t∈[7k,∞], including t=∞. Thus two siblings can acquire the same late
meeting clock, or one can inherit the lower pair's clock plus one.

The clipping can begin at an actual observed time. Take a sufficiently
large fixed A and let Λ be the **last of the three first visits to
[1,k^A]** by the starts 2v,2v+1,2v+2. On the good set Λ≤6k.
The same multiset assertion holds with Λ replacing 7k on both sides.
Thus it takes effect once all three arms have entered that low region,
even if the remaining time at entry is different on every arm.

Let d_k(h)=P_(n uniform in I_k)(M(n,n+1)>h), and abbreviate d_k=d_k(12k).
Let b_k=P(R=1), the ordinary miss fraction restricted to odd starts in
I_k, and B_k=P(L=R=1), the probability the middle trajectory misses both
its neighbors. Then

    d_k = (1/2) d_(k−1)(12k−1) + B_k + O(k^(−p)),                     (2)
    b_k/2 ≤ d_k ≤ b_k + (1/2)d_(k−1) + O(k^(−p)).                     (3)

The nested budget 12k−1 in (2) is exact. The bound (3) uses the shorter
ordinary deadline 12(k−1) at the preceding rank.

For original neighbors conditioned on M(n,n+1)>k, their true probability
of missing through 12k is r_k(12)=d_k/P(M(n,n+1)>k). The denominator is
comparable to k^(−1/2). Consequently the following three series are
finite or infinite together:

    Σ_k r_k(12)/√k,                Σ_k b_k,                Σ_k B_k.      (4)

Likewise r_k(12)→0 is equivalent both to √k b_k→0 and to √k B_k→0.
If either b_k or B_k is O(k^(−1/2−δ)) for some δ>0, then
r_k(12)=O(k^(−min(δ,p−1/2))). The result leaves open whether either
ordinary probability has such a rate.
[Conditioning mass](../pure-tripling-replacement-for-adjacent-survivors.md)

There is also a test using the **joint low landing values and remaining
clocks**. For each arm starting from 2v, 2v+1, 2v+2 record its first
site at or below H and its first entry clock. Take H dyadic and comparable
to k^B for B sufficiently large as in the proof. Count a v if

* both even outer arms have exactly the same first recorded site and clock, and
* the middle and one outer arm have no shared value starting at their
  recorded sites, using the two separate remaining budgets 12k minus
  their respective entry clocks.

Missing records can be discarded. The probability that this test and
the actual event L=R=1 differ is O(k^(−p)). Its ordinary probabilities
can therefore replace B_k in the summability equivalence (4).

The odd test has a fixed one-integer formulation. Put u=3v+2.
Deleting the last ternary digit of u−1 and adding one gives ceil(u/3)=v+1.
For each fixed D>0,

    b_k = P(M(3v+2,v+1)>12k−1) + O_D(k^(−D)).                        (5)

The law is uniform on this specified residue class in its octave.
The elementary upper bound b_k=O(k^(−1/2)) follows from counted survival
through k and restriction to the odd half of I_k. A power gain for (5)
would therefore give a power gain for the original survivors with no
additional logarithmic cost.

The same law bounds isolated late events. Divide I_k into its aligned
blocks of H=2^m consecutive starts, 0≤m≤k/2. Inside each block, pair
starts having the same true meeting time above 12k, with infinity
treated as one possible time. There is a pairing whose unpaired
late starts have ordinary fraction at most

    C/(H√k) + C k^(−p).                                                (6)

After conditioning on survival through k this is O(1/H+k^(1/2−p)).

## Proof

The two rank-k pairs have respective one-step images (x,y) and (y,z),
where x=v, y=3v+2 and z=v+1. The rank-(k−1) pair is exactly (x,z).
Set s=floor(k/8). Give x,y,z initial odd-count labels 0,1,0 respectively.
These are the three affine forms v, 3v+2, v+1 on the same binary root.
Their pairwise normalized offsets have magnitude at most two and the
initial count span is one. The affine triple-merger theorem gives a
p-th moment, for some p>1, for the first time any two paths have the
same state and effective odd count. Merged labels stay together. The
chance that all three labels are still different at clock s is O(s^(−p)).
This holds on the genuine integer octave: equal effective counts on
a specified s-bit cylinder give equal remaining slopes, so the event
is determined by v modulo 2^s. The octave is an exact number of periods.
[Affine triple moment](../finite-mean-first-triple-merger/README.md)

**Why discarding early clocks preserves all three flags.** Fix D.
Each of x,y,z and each of 2v,2v+1,2v+2 has bounded density relative
to ordinary counting in a bounded number of octaves of ranks k+O(1),
apart from a possible endpoint of mass O(2^(−k)). Take a sufficiently
large polynomial cutoff Q=k^A, rounded up. Each seed reaches [1,Q] by
6k outside probability O_D(k^(−D)). The ordinary one-arm passage bound
gives arrival by γj+O_A(√(j log j)) at a sufficiently high polynomial
threshold in rank j, with γ<5. Increasing Q to cover the finitely many
rank offsets only shortens the first-arrival time.
[Ordinary first passage to a polynomial threshold](../one-surviving-arm-reaches-small-values/README.md)

For the fixed 12k deadline take Z to contain every T^t(y') with
1≤y'≤Q and 0≤t≤12k+2. Its size is at most Q(12k+3). A positive
integer has at most two one-step predecessors, so at most 2^i
predecessors after i steps. Summing over i≤s+1, the probability any
named seed visits Z that early is O(Q k 2^(s−k)), exponentially small.

For all deadlines at once, take Z to contain the entire future of
every seed ≤Q. To check its avoidance at the same early clocks, let
H be a dyadic integer comparable to k^B for a sufficiently large
fixed B depending on Q's exponent and D. Individual orbit sparsity
gives |Z∩[1,H]|≤C Q H^(1−σ) for a fixed σ>0. Each named seed stays
above H through s+1, since every step decreases a value by at most a
factor of two. The ordinary first-landing estimate (5) in the passage
node bounds failure to land at H or landing in Z there by
O(exp(C√log H)(Q H^(−σ)+H^(−g)))+O_D(k^(−D)), where g>0.
Choose B large enough that this is O_D(k^(−D)). If a seed had visited Z
at an early clock, forward closure would put its first H-landing
inside Z. The finite count for the single deadline requires neither
this stronger avoidance nor any assumption on the future of small seeds.
[Individual orbit sparsity](../subdiffusive-windows-for-adjacent-meeting-deadlines/README.md)
· [First-landing estimate](../one-surviving-arm-reaches-small-values/README.md)

If a meeting through the specified deadline has an early clock (≤s+1),
its other clock precedes that arm's first visit to [1,Q]. Otherwise the
common value is in Z. Both clocks are then at most 6k. Advance them
equally until both have passed the desired initial segment; this still
leaves both below 7k. Consequently, outside O_D(k^(−D)), the two
rank-k tests can start at their clock s+1 and the lower-rank test at
clock s, keeping the original endpoints 12k and 12k−1. Equivalently,
all three tests now use the SAME suffix interval [s,12k−1] on x,y,z.
Under the all-future avoidance, the same proof applies simultaneously
with upper suffix endpoint h−1 for every integer h≥7k, even for a
witness whose other clock was arbitrarily large.
For the observed lower bound Λ, advance each such common witness to
the first value ≤Q on its common future. Both arms were pre-Q, so this
gives their own first Q-arrivals. They occur after s+1 by deterministic
halving. Both global clocks are ≤Λ; for x and z in the lower-rank test
their local clocks are one smaller because 2v and 2v+2 first halve.
This gives the same three suffix comparisons for every h≥Λ.
The same reasoning, keeping only the first shortcut step of the odd
pair, gives (5).

On that common interval there are at most two distinct forward
trajectories from its initial sites, except for the triple-merger
error. If all three coincide, all flags vanish. If two coincide,
their mutual flag vanishes and the two flags involving the third are
identical, since the entire indexed suffix agrees on the coincident
arms. Which two coincide is fixed at s, independently of h. Their
mutual clock is below 7k and the two other clipped clocks are
identical, proving (1) and the statement for all late times.

For the low-record test, when L=R=1 the middle cannot already coincide
with either outer by clock s+1. Except on the triple exception the
outer two coincide at that clock. Every site on those prefixes exceeds
2^(k/2) by deterministic halving, so their first landing values and
clocks agree for every threshold below 2^(k/2), whenever finite. At the
chosen H all three entries occur by 6k off the stated passage error.
If a genuine full-rectangle witness uses a clock before that arm's
H-entry, its common value is outside the all-future Z: its subsequent
first H-landing avoided Z. Both arms must therefore still be before
their first Q-entries. Following their common path gives identical
first Q-landing values at their respective entry clocks, each by 6k
and after or at that arm's H-entry. This provides a witness in the two
residual budgets. All other witnesses already lie in those budgets.
Consequently equal outer records and the middle-versus-outer residual
miss recover the true double miss, with the asserted error.

A uniform rank-k start is equally likely to be 2v or 2v+1. Thus
2d_k=E(L+R). For zero-one flags, L+R=(L xor R)+2LR, giving (2).
Also L≤R+C outside the exception, and the event C=1 requires a miss
at the earlier time 12(k−1), giving (3).
We have B_k≤d_k and b_k≤2d_k. In both upper recursions the coefficient
of d_(k−1) is 1/2 and the error k^(−p) is summable. Summing gives
(4). Iterating the recursions convolves their inputs with weights
2^(−l); the terms with l>k/2 have exponentially small total weight.
The assertions about vanishing and powers follow.

For (6), attach to each edge of rank j its mark M−j if M−j>11k,
and otherwise leave it unmarked. Infinity keeps its own mark. Each
child rank is one larger than its parent rank, cancelling the one-step
shift in the three-clock law. The common mark threshold is above
the clipping floor at every rank j≤k. At a good split the two
children's mark multiplicities modulo two equal the parent's: either
one child inherits the mark or two identical child marks cancel.
A bad split contributes at most three unmatched marks. A block of H
leaves therefore has at most one unpaired leaf for a marked root plus
three per bad internal split, by pairing equal marks recursively.
The roots range uniformly over I_(k−m); a marked root has ordinary
probability O(1/√k) since it avoided counted merger through its own
rank. At each intervening rank the full blocks cover its entire octave,
and its exceptional fraction is O(k^(−p)) since j≥k/2. Divide the
root contribution by H and sum the geometric relative sizes of
intermediate levels to obtain (6). At the leaves equal marks are
equal genuine meeting times at the same rank. The earlier
[local reversal result](../local-reversal-of-adjacent-meeting-failures.md)
pairs exchanged time-k endpoint labels using translated blocks.

## Remarks

At the earlier deadlines k on the two siblings and k−1 on the lower
pair, the probability that both siblings truly miss is asymptotic to
κ/(2√k), where d_k(k)∼κ/√k. Indeed take the three effective labels
at exactly k−1 steps on the octave I_(k−1), still a complete binary
period. The affine triple estimate has error O(k^(−p)). The two
sibling labels now match their total counts at k and the lower pair's
labels are its counts at k−1. The probability that genuine and counted
merger disagree at those native deadlines is exponentially small for
each marginal, by the conditioning-mass proof (odd or even restriction
costs at most a factor two). Thus if B_k^early denotes the simultaneous
early misses, its probability is d_k(k)−d_(k−1)(k−1)/2+O(k^(−p)),
as claimed. Asymptotically half of the missed edges at the initial
deadline belong to a pair of sibling misses. The product of the two
ordinary marginal miss probabilities is only O(1/k). In particular
B_k is the probability of B_k^early times the true further-survival
probability of this doubly surviving population. The latter probability
still needs to be bounded.
[Early genuine and counted clocks](../pure-tripling-replacement-for-adjacent-survivors.md)

The complete k=20 comparison has 524,288 triples. Exactly 277 left
pairs and 382 right pairs missed at 240. Of the 659 missed parent edges,
438 belong to 219 triples in which both parents missed. There were 104
exceptions to the parity identity on this shell. The selected rank-96
example in the receipt also shows how the identity iterates across
successive divisions by two. These finite counts give no asymptotic
bound on the shared late clock. [Enumeration](explore_native_tripling.py)
· [Joint flags, deadlines and controls](explore_native_tripling.json)

If U is uniform on a full ordinary octave of rank j, an
O(j^(−1/2−δ)) bound for the unrestricted test
M(U,ceil(U/3))>11j would also suffice: on u=3v+2 its participating
ranks are k and k+1, with bounded relative density and with
11(k+1)≤12k−1 for large k. Equation (5) identifies the smaller test
at the original clock precision. The simultaneous-miss term B_k in
(2) is a joint probability under the actual deterministic trajectories.

For each control d=5,7,13,61, divisibility by d persists under the
positive 3x+d shortcut. The odd-start miss fraction is bounded below
by the fraction with precisely one of two neighbors divisible by d,
whose limit is 2/d by counting residues modulo 2d. Likewise d dividing
2v+1 forces both misses and has limiting frequency 1/d. The particular
one-step image 3v+2 and the stated affine merger input use d=1.
LaDue studies consecutive trajectories that coincide at a prescribed
pair-dependent clock. Equation (1) tests every pair of arrival times
inside the specified rectangles. Novelty undetermined.
[LaDue, Clusters of integers with equal total stopping times](https://arxiv.org/abs/1709.02979)
