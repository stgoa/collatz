---
id: both-surviving-arms-reach-small-values
kind: result
title: Both surviving adjacent orbits reach small values with time left to meet
status: written
claim: >
  For positive shortcut 3x+1 in a complete binary shell, condition on the two adjacent
  traces being disjoint through k on independent clocks. Each time-k endpoint has
  conditional probability at most C times a fixed positive power of its own ordinary
  probability on any set. Both first enter every cutoff k^ε at γk+O(sqrt(k log k))
  outside a conditional power-law exception. The larger of their individual minima on
  [k,6k] has a uniformly bounded positive moment. Among the conditioned pairs,
  the probability of missing through 12k but eventually meeting tends to zero.
authors:
  - Codex research team (GPT-6, directed by Santiago Armstrong)
depends_on: [one-surviving-arm-reaches-small-values, local-reversal-of-adjacent-meeting-failures]
assumes: [leen-2026-synchronization-rates, leen-2026-late-synchronization, shaik-2026-polylogarithmic-descent, weaver-2026-first-landing-power-bounds]
created: 2026-12-01
evidence: [explore_endpoint_likelihood.py, explore_endpoint_likelihood.cpp, explore_endpoint_likelihood.json]
tags: [adjacent-orbits, coalescence, first-passage, conditioning, shortcut]
---

# Both surviving adjacent orbits reach small values with time left to meet

Write T(x)=x/2 at even x and T(x)=(3x+1)/2 at odd x. Draw n uniformly from the integers in I_k=[2^k,2^(k+1)); put v₀=n and v₁=n+1. Let A_k mean that the two traces at times 0,…,k are disjoint, allowing different arrival times. Use the actual shell and assume P_k(A_k)>0.

## Statement

There are absolute η>0 and C such that for **each** i=0,1 and every subset B of the positive integers, with its own ordinary marginal b_i=P_k(T^k(v_i)∈B),

    P_k(T^k(v_i)∈B | A_k) ≤ C b_i^η.                                    (1)

This includes events about the entire future of the specified arm, read from its actual time-k state. The two ordinary marginals can differ at the two ends of the shell.

Fix b>0, and write γ=2 log(2)/log(4/3), g=1−H₂(log₃2)+1/351. Uniformly for 2≤R≤k^b and E⊆(R/2,R]∩ℕ, the following holds. Except on conditional mass

    C_b exp(C_b sqrt(log R)) (|E|/R + R^(−g))^η,                         (2)

**both** arms make their ordinary first visit to [1,R] at a value outside E and at their own clock γk+O_b(sqrt(k log k)). In particular, for R=floor(k^ε) with any fixed ε>0 and E empty, the exception is O(k^(−δ)) for every 0<δ<gεη. Each then has (12−γ)k+O_ε(sqrt(k log k)) steps remaining. Moreover, for some a>0,

    sup_k E_k[(max_{i=0,1} min_{k≤j≤6k} T^j(v_i))^a | A_k] < ∞.         (3)

Write D_∞ for the event that the two positive integer trajectories never share a value at any finite clocks. Let r_k(12) be the probability, given A_k, that the traces from the two starts share no value with both clocks between 0 and 12k inclusive. Then

    r_k(12) = P_k(D_∞ | A_k) + o(1).                                      (4)

The error in (4) has no proved uniform power rate.

## Two additional starting points

Write W_u for counted nonmerger of the original pair through u. A counted merger has equal time, equal state and equal accumulated odd counts. Denote these last two entries together by the label at a specified time. Equal labels stay equal. On these complete binary periods P(W_u) is comparable to (1+u)^(−1/2), P_k(A_k) is comparable to k^(−1/2), and A_k⊆W_u for u≤k. See the [survivor comparison and its conditioning inputs](../one-surviving-arm-reaches-small-values/README.md).

Prove (1) at one specified marginal of mass b=b_i. For b≤1/k inclusion in the original event gives C sqrt(k)b≤C sqrt(b), including b=0. Values of b bounded below cost a constant. For the remaining range 1/k≤b≤b₀<1, put l=log(e/b). Choose a small absolute h>0 and then a much smaller β>0 as below. With a sufficiently large fixed integer D₀ take

    u=floor(c₀ k b^β),            s=D₀u,            0<c₀<1/(4D₀).

We may assume k large and β<1/2, so u grows faster than any fixed power of log k uniformly in this range.

Add two starts n+J₋ and n+J₊ with integer offsets 0≤J₋,J₊<2^u. Given n mod 2^u choose each offset independently and uniformly among those for which the odd count of the shifted start through time u is respectively in the bands

    u/2 − [3h,4h] sqrt(u l),                u/2 + [3h,4h] sqrt(u l).

The number of eligible offsets for either band is exactly 2^u times its Bin(u,1/2) probability. Each probability is at least c_h exp(−C h²l), for an absolute C and sufficiently small b₀ after h is fixed. Indeed h sqrt(l)≥2 can be arranged. Sum at least c sqrt(u) binomial atoms of size at least c u^(−1/2) exp(−C h²l) within each band. This bound follows from Stirling's inequalities with the entropy Taylor bound on [1/4,3/4], since l≤1+log k=o(u). Each single offset law is dominated by C_h exp(C h²l) times the uniform offset law. Their joint density costs at most its square.

**Ordering after s steps.** Given W_u the two original count deviations from u/2 exceed x sqrt(u) with probability at most C exp(−c x²) for x≥1, separately on either arm. For a direct proof partition the count into centered increments over the backward dyadic blocks [floor(u/2^(j+1)),floor(u/2^j)). For a block beginning at v replace W_u by W_v in the numerator. Its fresh binomial increment obeys Hoeffding on length O(1+u/2^j); the probability ratio costs at most C 2^(j/2). Assign the block a fixed small multiple of x sqrt(u) 2^(−j/4) and sum the resulting bounds C 2^(j/2) exp(−c x² 2^(j/2)). The thresholds sum to x sqrt(u).

Conditional on n mod 2^u and the chosen offsets, each arm has fair marginal parity bits during [u,s). With probability at least 1−C exp(−c h²l/D₀) given W_u the original deviations at u are at most h sqrt(u l), and every increment from u to s differs from (s−u)/2 by at most h sqrt(u l)/2. At s the two additional arms then have odd counts strictly below and strictly above **both** original counts.

**The four trajectories after s.** We obtain bounds under W_u with the offset selection just defined, before any restriction to ordered counts or to A_k. For each fixed r≥2 the count span H at s satisfies E[(1+H)^r | W_u]≤C_r (u l)^(r/2): use the original conditional tail, the prescribed bands for the other two arms and the marginal binomial increments. All pairwise normalized affine offsets at s also have bounded α-moment for a fixed 0<α<1 from the [translated triple proof](../local-reversal-of-adjacent-meeting-failures.md). Here are the bounds for the tilted law. Write a trajectory at time s as 3^o(n+j)/2^s+d. For the intercept d, the conditional α-moment at u costs at most C sqrt(u) exp(C h²l) times its uniformly bounded value with independent uniform offsets. The recursion over the next s−u steps contracts the initial contribution by ρ^(s−u), with ρ=(1+3^α)/2^(1+α)<1, and adds a bounded amount. For the original displacement term, domination by independent offsets and the unconditional binomial moment give

    E[(2^u 3^o/2^s)^α | W_u] ≤ C sqrt(u) exp(C h²l) 2^(αu)ρ^s ≤ C.

Enlarge D₀ once for this last bound. The polynomial tilt in k is absorbed since u≫log k. For two ordered counts o≤o′ the normalized offset is 3^o(j′−j)/2^s+d′/3^(o′−o)−d. Taking the maximum over the finitely many pairs proves the assertion. Given the whole entrance prefix of length s and both offsets, the common binary suffix remains fresh. Uniformity of the actual shell root on k bits suffices for all events used through k. When using eventual hitting times for estimates one may extend that prefix by an infinite Haar suffix; the through-k counted labels agree on the whole cylinder.

Choose t independently and uniformly among the integers from ceil(3k/4) to k. The averaged entrance result in the translated triple proof applies to each of the four triples, with count scale u l and bounded normalized-offset α-moments. The p-th moment of its remaining time to a counted merger is at most C (u l)^p for the same fixed p>1. By Markov and a union bound, the probability given W_u that there are three or more labels at t is at most C (u l/k)^p.

**Preserving count order among different labels.** For a pair let τ be its first equal-count time at or after s, setting τ=s at a tie and τ=∞ if necessary. At a positive initial gap the raw-return estimate gives an α-moment for the signed offset Δ at τ bounded by C plus the α-power of the initial normalized offset. At a tie Δ is the initial offset. Thus E[|Δ|^α; τ<∞ | W_u]≤C. Conditional on the stopping prefix, a level-zero pair with signed offset Δ has counted-nonmerger probability at further time j bounded by C sqrt(1+log(1+|Δ|))/sqrt(1+j), with an enlarged constant at j=0. Both statements include arbitrary integer offsets. [Leen's raw-return lemma and uniform pair absorption theorem](../../../../sources/leen-2026-synchronization-rates.md)

For each possible τ≤k, the average of 1_{t≥τ}/sqrt(1+t−τ) over the independent t is at most C/sqrt(k), by summing the inverse square roots. It follows that the probability given W_u of any pair that has tied between s and t but still has different labels at t is O(k^(−1/2)). This is why we read the configuration at a randomly chosen clock. The difference of two odd counts changes by at most one per step. At t every nonmerged pair whose counts were strictly ordered at s still has that strict order, outside this exception.

On A_k the original labels are distinct at t. If there are at most two labels, and the two outer arms had the same label, take an original arm of the other label. Its count would be strictly above the lower outer count and strictly below the upper outer count, which are now equal. This contradiction proves that the outer arms represent the two different original labels. Both equalities persist to k.

## The probability cost

An ordinary independent uniform offset L∈[0,2^u) satisfies P_k(W_u,T^k(n+L)∈B)≤P(W_u)(b+2^(u−k)+2^(−k)). This uses the period of W_u inside the inverse interval for each n+L. The ordinary left and right marginal probabilities differ by at most 2^(−k). Each tilted probe costs a further C_h exp(C h²l) by its single-offset density bound.

Off the three exceptions above, any original endpoint in B forces an outer-arm endpoint in B. Multiply the conditional-on-W_u estimates by P(W_u)/P_k(A_k)≤C sqrt(k/u). Apart from an exponentially small endpoint correction, the resulting conditional probability is bounded by a constant times the sum

    b^(c h²/D₀−β/2)
    + b^(β(p−1/2)) l^p
    + k^(−1/2)b^(−β/2)
    + b^(1−C h²−β/2).

Choose h small enough that C h²<1/4 and then β small enough that β/2<c h²/D₀. Since b≥1/k, the third term is at most b^((1−β)/2). The logarithmic factor is absorbed by reducing its positive exponent. This proves (1) with a fixed η>0, after adjusting constants for finitely many small shells. At b<1/k the initial inclusion is applied separately to the specified arm, which avoids any null-endpoint exception.

## Landing times and eventual meetings

Apply (1) to the ordinary one-arm bound (5) in the [first-landing comparison](../one-surviving-arm-reaches-small-values/README.md), choosing its high initial cutoff for an arbitrarily large error exponent. For either arm the first crossing can be read from its time-k endpoint except on an exponentially small probability of crossing earlier. The one-arm law for the translated shell differs from the unshifted one by at most 2^(−k) for every event on a single seed. A union bound proves (2). Apply (1) also to the all-R power tail proved there for the minimum on [k,6k]. For the right arm the discrepancy of at most one endpoint, 2^(−k), can be absorbed into a weaker power because any minimum is bounded by 3·3^k; a dyadic tail sum proves (3).

For a fixed R let H_R be the largest of the finite minimum common deadlines over the finitely many pairs of starts y,z≤R whose trajectories ever meet, taking zero for an empty maximum. No eventual merge is presumed for the other pairs. If both original arms enter [1,R] by 6k and their infinite trajectories meet, their two suffixes also eventually meet, by advancing an earlier common point along the deterministic map. They therefore meet by 6k+H_R. For k≥H_R/6 this lies within 12k. Consequently

    0 ≤ r_k(12)−P_k(D_∞ | A_k)
      ≤ P_k(max_i min_{k≤j≤6k} T^j(v_i)>R | A_k) ≤ C R^(−a).

First let k grow at fixed R, and then let R grow. This proves (4). In particular, even under the assumption that every adjacent pair eventually meets, the conclusion obtained here is conditional miss probability tending to zero; a speed for that convergence would require quantitative information about low pairs.

A finite form keeps a quantitative term open to computation. Let J=(R/2,R]∩ℕ. Fix z in J and put E equal to the y in J whose traces through 3k miss the trace from z through 3k. If both landing states lie outside E, advance the earlier meeting along the z-orbit to the later of the two arrival times on that orbit. Each landing state then reaches this common point within 6k further steps. For large k the original arrivals in (2) occur by 6k. Thus the right side of (2) also bounds r_k(12) with |E| minimized over z in J. The minimum of |E|/|J| is bounded above by the disjoint-trace frequency for two independent uniform starts in J. This use of independent starts is an upper bound for a finite set size; no independence of the actual two landings is assumed.

For a qualitative statement about the exact obstruction, call two positive integers equivalent when their forward trajectories intersect, and call any equivalence class a component. For a fixed component C let V_k(C)=P_k(exactly one of n,n+1 belongs to C). Then r_k(12) tends to zero if and only if V_k(C)=o(k^(−1/2)) for every fixed C. Necessity follows since a crossed component is permanently disjoint and P_k(A_k) has order k^(−1/2). Conversely, on the event that both window minima are at most R, both components belong to the finite list containing an integer at most R. Distinctness then requires crossing a component in that list. Divide the sum of its crossing probabilities by P_k(A_k), use (3) for the complement, and send first k and then R to infinity. This equivalence supplies no bound on the rate of crossing a fixed component.

## Finite checks

The [exploration](explore_endpoint_likelihood.py) uses a [C++17 counting loop](explore_endpoint_likelihood.cpp) for complete positive shells 12 through 25 and Python for independent direct checks and the controls. It compares each specified arm to its own ordinary endpoint distribution. On every positive seed it checks the affine endpoint against literal iteration. For unequal endpoints it checks both tips against the opposite traces: any asynchronous contact advances to one of these two tips inside the original rectangle. The [receipt](explore_endpoint_likelihood.json) gives the ordinary and surviving counts, likelihood percentiles, second moments, tail counts and spatial run lengths. For k=25 the conditional distribution on the left endpoint had squared L² norm about 1.09760 relative to its ordinary law over 33,554,432 starts. This finite value is not a uniform L² claim for either specified arm. The theorem proves a positive power in (1); the stronger L² statement proved for one selectable arm uses the different selection in the preceding node. For the control 3x+61 at k=16, the two endpoints at time k differed for all 65,536 starts, while only 65,513 pairs had disjoint full traces through k. Independent clocks were used to select the control population.

For each control 3x+D with D=5,7,13,61, divisibility by D is invariant and adjacent pairs can remain permanently disjoint. The analytic inputs for the count process and the timed entrance law apply here to the positive 3x+1 shortcut map. A bound on the rate of actual nonmeeting through 12k remains open. Novelty undetermined.
