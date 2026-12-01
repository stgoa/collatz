---
id: ordinary-decoders-share-late-clocks-with-pure-dilations
kind: result
title: Late decoded meeting times agree with tests on pure powers of three
status: written
claim: >
  For a positive shortcut integer u uniform in a dyadic shell of rank j, put
  a=u mod Q and y=ceil(u/3^a). Replacing u by 3^a y preserves every independent-clock
  meeting threshold from 7j onward outside O((log Q+sqrt Q)/sqrt j) of the inputs,
  for power-of-two Q=o(j) growing at least as a positive power of j. Averaging
  uniform untagged lower octaves at fixed exponents costs O((1+log Q)/Q).
  For Q comparable to sqrt(j log j) log log j, the late-clock error is
  j^(-1/4+o(1)); even the whole first-clock law has error j^(-1/8+o(1)).
authors:
  - Codex research team (GPT-6, directed by Santiago Armstrong)
created: 2026-12-01
depends_on: [more-frequent-decoding-of-surviving-adjacent-orbits, common-clock-restart-before-adjacent-descent, one-surviving-arm-reaches-small-values, subdiffusive-windows-for-adjacent-meeting-deadlines, one-integer-encodes-a-late-adjacent-meeting-test]
assumes: [leen-2026-synchronization-rates, bugeaud-2022-two-logarithms]
certificates: [check_decoder_dilations.py]
evidence: [check_decoder_dilations.json]
tags: [convergence, shortcut, coalescence, ternary, first-passage]
---

# Late decoded meeting times agree with tests on pure powers of three

## Statement

Use the positive shortcut T and independent nonnegative clocks. Write M(u,y)=min max(i,l) over T^i(u)=T^l(y), with M=∞ allowed. Let N=2^j, choose a power of two Q=o(j), growing at least as a positive power of j in the two applications, and draw U uniformly on [N,2N). Set a=U mod Q, Y=ceil(U/3^a), and V=3^aY. The [original decoder](../one-integer-encodes-a-late-adjacent-meeting-test/README.md) has Q≍j/(log j log log j). The [wider test](../more-frequent-decoding-of-surviving-adjacent-orbits/README.md) has Q≍√(j log j) log log j.



The following probability bounds hold under the actual ordinary input. In all estimates m=log₂Q.
```
P(max(7j,M(U,Y)) ≠ max(7j,M(V,Y))) ≪ (m+√Q)/√j + O_D(j^−D).
```
The two sides use the *same* a,Y. Thus every threshold at least 7j, including 12j and the decoder’s longer budget, agrees simultaneously outside that probability. For an independent draw U′ uniformly in the same finite fiber {u′ in [N,2N): u′ mod Q=a, ceil(u′/3^a)=Y}, the corresponding disagreement between max(7j,M(U,Y)) and max(7j,M(U′,Y)) obeys twice the same bound, by using V as a common representative. It follows that the posterior distribution of this extended-integer clock given (a,Y) has mean maximal atom at least one minus that error. Indeed the conditional probability that two draws disagree is 1−Σp_z² ≥1−max_z p_z.

For uniform untagged integer y from [N/3^a,2N/3^a), separately for each a uniform in [0,Q), the actual late-time distribution differs in total variation from the law of max(7j,M(y,3^a y)) by at most
```
C [(m+√Q)/√j + (1+log Q)/Q] + O_D(j^−D).
```
This is o(1) for the original decoder; its leading bound is of order 1/√(log j log log j). For the alternative decoder it is O(j^−1/4(log j)^1/4√(log log j)). The comparison removes the input's data-dependent tag and the rounding-selected lifts; it retains the essential possible disagreement between the true forward components of y and 3^a y. Its additive precision for the original decoder does not resolve the inverse-log summability target.

## Proof

### Coupling the two upper trajectories

Condition on a and e=3^aY−U. Then 0≤e<3^a and Y=Qv+c for a determined 0≤c<Q because 3^a is odd. The free v ranges uniformly over a contiguous interval of length N/(Q3^a)+O(1). The two upper sites are 3^a(Qv+c)−e and 3^a(Qv+c). Their first m parity words are determined by c,e,a. At clock m their coefficients of v are 3^(a+b_0) and 3^(a+b_1), where 0≤b_i≤m. The constant terms come from setting v=0 in the formal affine words, so their absolute magnitudes are ≤(3/2)^m(2·3^a Q+1). In canonical order, the relative slope is 3^h with h≤m; the normalized additive offset has log(2+|offset|)=O(a+m+1). The common smaller slope is odd, giving uniformly fresh binary digits over an exact period even though it includes 3^a.

For a fair binary root x the same-clock states from x and 3^h x+d agree by t except on mass at most C(1+h+√log(2+|d|))/√t. Indeed compare 3^h x+d to 3^h x by Leen's signed-translate theorem. For the pure pair strip v₂(x) common even steps, discarding the at-most 2^(−⌊t/2⌋) region where this takes over half the budget. Given the exact removed valuation, the new root z is uniformly odd. Each successive rung z′=3^i z is uniformly odd and T(z′)=T(3z′+1); the signed-translate failure bound for 3z′ and 3z′+1 costs at most twice its ordinary bound by odd conditioning. Summing over h rungs and using determinism proves the assertion. These finite comparison certificates are decided by t input bits. [Signed-translate estimate](../../../../sources/leen-2026-synchronization-rates.md) · [Scalar comparison in the wider test](../more-frequent-decoding-of-surviving-adjacent-orbits/README.md)

In the present affine pair its raw offset d also has log(2+|d|)=O(a+m+1), since h≤m. Apply the estimate in the remaining s−m steps. Uniformly for 2m<s≤j/2 the probability of failing to agree at clock s is bounded by
```
C(1+m+√a)/√s + O(2^(−j/2+o(j))).
```
The period end error is uniform in a,e since Q3^Q=2^o(j). Once equality is attained at a common clock s, all subsequent upper states are identical. Taking s=⌊j/2⌋ gives the claimed coupling cost.

### Why an arbitrarily late other clock does not spoil the comparison

For any chosen D take R a sufficiently large dyadic polynomial in j. Both starting-site marginals have first R-entrance by 6j outside O_D(j^−D), by the [ordinary power descent](../one-surviving-arm-reaches-small-values/README.md). For the lower margin, at fixed a each y has at most ceil(3^a/Q) lifts; with a averaged, this prices an exceptional set of fraction b in the at most two participating ordinary lower octaves by O((1/Q+3^(−a))b). Summing these weights over a costs O(1). The ranks of those octaves are j−o(j).

Let O_R be the union of **all future states** of all seeds ≤R. Its intersection with [1,H] has cardinality O(R H^(1−σ)) for an absolute σ>0, by [uniform orbit sparsity](../subdiffusive-windows-for-adjacent-meeting-deadlines/README.md). Choose dyadic H=j^B up to rounding with B much larger than both D and the exponent for R. U enters H by 6j at the same accuracy. The [ordinary first-landing bound (2)](../common-clock-restart-before-adjacent-descent/README.md) prices each such site by O(j²/H). Thus U's H-landing avoids O_R outside O_D(j^−D). Since its first H-landing is after s≤j/2 by the deterministic halving bound, its state at s lies outside O_R by forward closure. On upper coalescence this is also V's state at s. No earlier state on either upper arm belongs to O_R, independent of the past distribution of the singular site V.

If either upper arm has a contact with Y before s, the other clock lies strictly before Y's R-entrance, hence below 6j. Advance this witness forward to the upper clock s, at cost at most s. It then is a contact on both identical upper tails with both clocks ≤7j. All witnesses with upper clock ≥s are common to the two comparisons. This proves exact equality after the lower cap 7j even if the other clock was originally unbounded. Replacing the Y mixture by the uniform untagged lower octave costs O((log Q)/Q): away from its two end cells each integer y has 3^a/Q+O(1) preimages in its a-class. The conditional total-variation bound is O(min(1,Q/3^a)+3^a/N); average over a.

### Uncapped clocks

To compare the precise first minimax M, take 2m<s≤j/2. Both upper starts are ≥N, so their states through s are ≥N2^(−s); Y likewise stays exponentially high until s. Given a,e and the fixed m-bit prefixes, every arm separately has fair next bits through s up to an exponentially small finite end error. With O_D(j^−D) exceptions, on every arm and every i≤s its odd count differs from i/2 by at most C_D√(s log j)+m.

If either upper has a contact at i<s, the previous argument yields a lower clock l≤6j before the first R-entry. The positive affine log correction is O(j/R) on the lower path and exponentially small on the short upper path. The source is 3^aY exactly or U with U/(3^aY)=1+O(1/Y). Thus
```
|(a+o_i−o_l) log 3 − (i−l) log 2| ≪ j/R+1/Y.
```
Both coefficients are O(j); choose R's exponent large enough for the nonzero polynomial lower bound in the [fixed two-logarithm theorem](../../../../sources/bugeaud-2022-two-logarithms.md). Unique factorization forces i=l and the odd count difference to equal a. Both counts now concern early clocks below s, so a≤2C_D√(s log j)+2m. Its unconditional probability is O((1+√(s log j)+m)/Q) since a is exactly uniform. If neither process has a pre-s contact, then both exact first minima, finite or infinite, are equal. Together with the coupling price this proves an all-clock error
```
O_D((1+m+√Q)/√s + (1+m+√(s log j))/Q + j^−D).
```
For the wider alternative Q choose s comparable to Q^(3/2)/√(log j) to obtain O(j^−1/8+o(1)) uncapped. For the original Q, s=⌊j/2⌋ still gives o(1). The untagged-octave replacement adds O((1+log Q)/Q) as above.

## Certificates

The [certificate](check_decoder_dilations.py) reconstructs all nonempty arithmetic fibers on small complete shells, checks their upper and lower representatives, and compares literal independent-clock contacts, including clocks below the cap. Its [generated receipt](check_decoder_dilations.json) distinguishes disagreement of the actual first clocks from disagreement at 7j and 12j. The finite computations illustrate the asymptotic scope.

For the positive control maps 3x+d, d=5,7,13,61, the pure upper 3^a y has the same divisibility-by-d label as y. The actual decoded upper can have the opposite invariant label, preventing coalescence of those two upper sites at every clock. The certificate counts these instances. All analytic transfer estimates here concern 3x+1. Novelty undetermined.
