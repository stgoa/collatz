---
id: ordinary-decoded-pairs-reach-one-on-every-rank
kind: result
title: A positive fraction of ordinary decoded pairs reaches 1 on every large rank
status: written
claim: >
  For the positive 3x+1 shortcut and every sufficiently large ordinary binary
  rank j, a fixed positive fraction of u in that shell has decoded gap
  g >= c q_j and first visits of u and P(u) to 1 at gamma*j + O(sqrt(j))
  and gamma*(j−g*log2(3)) + O(sqrt(j)), respectively. Both reach 1 by
  6j. These pairs never merge at one clock with equal odd counts when
  the upper input starts with g extra odd counts. In particular the
  ordinary finite miss fraction b_j is uniformly bounded away from one.
authors:
  - Codex arithmetic lane (GPT-6, directed by Santiago Armstrong)
created: 2026-12-01
depends_on: [one-integer-encodes-a-late-adjacent-meeting-test, surviving-adjacent-orbits-visit-one-prescribed-target]
assumes: [leen-2026-synchronization-rates, leen-2026-brownian-collatz-orbits, lau-2026-positive-density]
certificates: [check_decoded_clocks.py]
evidence: [check_decoded_clocks.json]
tags: [convergence, adjacent-orbits, coalescence, ternary, first-passage]
---

# A positive fraction of ordinary decoded pairs reaches 1 on every large rank

Use the positive shortcut T, with T(2v)=v and T(2v+1)=3v+2. Set
α=log₂3 and γ=1/(1−α/2). Give each integer u∈I_j=[2^j,2^(j+1))
equal probability. Put s=bitlength(j), and let q=q_j be the largest
power of two at most max(1,⌊4j/(s·bitlength(s))⌋). For integer a≥0
write p_a(u)=ceil(u/3^a). The [ordinary decoder](../one-integer-encodes-a-late-adjacent-meeting-test/README.md)
takes g(u)=u mod q and P(u)=p_g(u). Thus q is comparable to
j/(log j log log j), so q/√j tends to infinity and q/j tends to zero.

Write t₁(x) for the first visit to 1. There are c,B>0 such that, on
every sufficiently large j, a proportion at least c of I_j satisfies

    g(u)≥cq,     |t₁(u)−γj|≤B√j,     |t₁(P(u))−γ(j−αg(u))|≤B√j.       (1)

Consequently the signed first-1 lag is γαg(u)+O(√j). Both inputs
genuinely reach the same state by 6j on independent clocks.
Even on this event they never coincide at the same clock with equal
accumulated odd counts **when u starts with g(u) extra counts**. This
initial difference is the exponent of the relative slope in the
decoded pair.

The ordinary statistic b_j uses the minimax meeting clock and the
deadline F(j)=max(12j,⌊j²/s⁴⌋). Since F(j)≥12j, (1) proves
b_j≤1−c on each sufficiently large rank. Its decay to zero remains
open. The probability in this statement has no conditioning on
survival of the original adjacent pair.

## Several starts in the same shell

Leen’s fixed-target clock law at 1 and Lau’s positive predecessor density give
B<∞ and δ>0 such that ordinary I_j mass at least δ first reaches 1 in
γj±B√j for every large j. The shell version follows by subtracting
cumulative counts at its two endpoints. [Fixed-target law and shell
passage](../surviving-adjacent-orbits-visit-one-prescribed-target/README.md)

Choose 0<η<1/8 sufficiently small compared to δ. Partition [0,1)
into a fixed number of bins of width at most η. Put N=⌊q/4⌋ and keep
the indices 0≤i<N whose fractional parts {αi} fall in the fullest bin
[θ,θ+η′), η′≤η. This retains at least c_ηN indices. Put s_i=⌊αi⌋.
Use a common integer Y uniform on [2^(j+θ+η),2^(j+1+θ−η)), and take
independent uniform integers R_i in [0,2^s_i), independent of Y. Set

    U_i=2^s_i ceil(Y/3^i)+R_i.

The two integer roundings change endpoints by O(2^s_i). Without them
the multiplication factor 2^s_i/3^i belongs to [2^(−θ−η),2^(−θ)].
Thus U_i is supported in I_j, and it has point mass O(2^−j).
Except for its two end blocks its point mass is constant and at
least c2^−j. Those full blocks cover all but O(η2^j+2^s_i) of I_j,
uniformly since s_i=O(q)=o(j). Every retained i therefore has
probability at least cδ of the specified central first-1 visit.
If K counts successful indices, E[K(K−1)]≥(EK)²−EK. Hence pairs
i<l with both visits have total mass ≥c'N². Restricting further to
l−i≥c″N loses ≤c″N²; choose c″ small.

## Matching the true decoded child to a second orbit

For each such pair pick an integer a nearest to (l−i)−(s_l−s_i)/2. Then a=(l−i)/γ+O(1),
so cq≤a<q. For fixed i an a occurs only O(1) times as l varies.
Let V=p_a(U_i). Decompose Y=3^(2N)X+Z, 0≤Z<3^(2N).
After fixing Z,R_i,R_l, the X-dependence of V is affine with slope
2^s_i 3^(2N−i−a), and that of U_l with slope 2^s_l 3^(2N−l).
Their first s_i and s_l parity words are therefore fixed. Let their
odd counts be A_V,A_l respectively. The two resulting slopes are
3^(2N−i−a+A_V), 3^(2N−l+A_l). Their gap h in exponents equals the
absolute value of

    (l−i)−a+A_V−A_l.

Unconditionally E|A_l−s_l/2|=O(√q+1) by the marginal atom cap of
U_l, summing full parity periods. Likewise V has atom cap O(3^a/2^j),
is supported on an interval of length O(2^j/3^a)≫2^s_i, and
E|A_V−s_i/2|=O(√q+1). Hence Eh=O(√q+1) uniformly in the selected
indices. The two postprefix intercepts in X have magnitude exp(O(q)):
at X=0 the seeds are ≤2^O(q), and at most O(q) steps are used.
The canonical normalized offset likewise has log(2+|D|/3^h)=O(q).

Conditionally on the fixed data, X ranges uniformly on a contiguous
interval of length ≍2^j/3^(2N)≫2^(j/3). Either postprefix state has
odd slope, supplying complete periods for L=⌊j/3⌋ fresh paired bits,
with exponentially small end effects. On this full period Leen’s scalar estimates give failure of weighted
counted merger by L at most C(1+h+√q)/√j. In detail, starting with
normalized offset W=D/3^h, the six-row update contracts E|W|^β by
a fixed factor and adds O(1), for a fixed 0<β<1. Burn Cq steps to
make that moment O(1). The expected squared gap increases by at most
one per step: the positive gap has centered increments of magnitude
at most one, and a tie moves by at most one. Apply the remaining
survival bound C(1+h+|W|^β)/√t from the resulting state, for
t=L−O(q). This also gives the estimate at initial level zero.
[Scalar return and synchronization bounds](../../../../sources/leen-2026-synchronization-rates.md) Average this over the
fixed data to get O(√(q/j))=o(1). In the physical clocks, V at
s_i+L and U_l at s_l+L thus coincide off this error. Neither could
already have reached 1 there, since both initial sizes exceed
2^(j−O(q)) and each shortcut step halves at worst. On U_l's target
visit event, t₁(V)=t₁(U_l)+s_i−s_l, exactly. Because
s_l−s_i=γαa+O(1), both displayed clock estimates now hold for U_i,V.

## The single ordinary integer

The total pair mass obtained above is ≥cN². For fixed i, each a has O(1) preimages l.
The marginal U_i has bounded density relative to ordinary I_j.
Consequently the sum of all these successes is at most C N q times
their probability for U uniform I_j and independent a uniform
[0,q). This gives a positive constant for those independent variables.

To restore the actual binary selector, replace U's lowest log₂q bits
by this independent a, obtaining U′=q floor(U/q)+a. U′ is exactly
uniform on I_j and g(U′)=a. With probability 1−O(√(log q/j)),
U and U′ have counted-fused by j: for each fixed U at most one
choice of a gives each displacement, and average Leen Thm 2.11 over
|d|<q. On the retained central visit t₁(U)>j, equality at clock
j transfers the same first-1 time. Indeed if U′ had hit 1 earlier
its state at j would be 1 or 2, making t₁(U)≤j+1, excluded.
For a≥cq, p_a(U′)=p_a(U) outside probability O(q/3^(cq)+q/2^j),
since a is independent of U and shifting within q changes the
ceiling only near a multiple of 3^a. The success carries to the
ordinary single decoded pair.

## Why the natural counted pair stays separate

Let Δ=t₁(u)−t₁(v) with v=P(u), and a=g(u)
on the obtained set. Then Δ∼γαa≫√j. If Δ is odd the two eventual
1,2 cycles are permanently out of phase. If Δ is even they are both
at 1 at the later clock. On the path to first 1, states are distinct,
so the logarithmic affine correction Σ log_3(1+1/(3x)) over odd
inputs is O(log j), by the harmonic sum over distinct positive
integers and the first-visit bound O(j). At the later clock the
weighted odd-count difference equals

    a−log_3(u/v) + Δ(log_3 2−1/2)+O(log j).

Here |a−log_3(u/v)|=O(1/v) since v=ceil(u/3^a). The expression
is positive for large j. Persistence excludes any preceding or
subsequent weighted counted merger.

## Exact finite checks and controls

The [certificate](check_decoded_clocks.py) follows complete ordinary
shells at ranks 12 and 16 and deterministic stratified samples at larger
ranks. It measures both first-1 clocks through 6j and checks eventual
weighted counted agreement directly from the first-1 phases and their
odd counts. The diagnostic uses g≥q/4 and rational clock centers 4.819j
and 4.819j−7.638g, each within a fixed 12√j tolerance. On the complete rank 16, 13,842 of 65,536 roots meet this diagnostic, have positive lag, and never weighted-count merge. On the stratified rank 8,192 sample, 127 of 256 meet those same checks and all 256 reach 1 on both arms by 6j. The proof of (1) supplies its own constants.

For the 3x+d controls with d=5,7,13,61, divisibility by d is preserved
at every step. The certificate counts actual opposite-divisibility
decoded pairs and literal visits to 1 in complete small shells. Such
opposite-divisibility pairs remain disjoint. The asymptotic proof uses
the positive 3x+1 fixed-target and synchronization inputs.
[Generated finite counts](check_decoded_clocks.json)

Novelty undetermined.
