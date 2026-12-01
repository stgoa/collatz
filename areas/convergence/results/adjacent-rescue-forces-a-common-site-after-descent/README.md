---
id: adjacent-rescue-forces-a-common-site-after-descent
kind: result
title: A power saving on adjacent survivors forces one common site shortly after descent
status: written
claim: >
  For the positive shortcut map, suppose the dyadic rank averages of the
  genuine adjacent 12k miss fraction conditioned on disjointness through
  k save a power k^(-delta). At any fixed width exponent 0<beta<1, almost
  all starts in almost every ordinary power-length window then visit one
  common physical site by gamma k+k^omega, with power-saving exceptions.
  Here gamma=1/(1-log2(3)/2) and any omega strictly between
  max(3/4,(1+delta)/(1+2delta)) and 1 works. In particular positive
  powers for the ordinary two-offset and conditioned adjacent 12k tests
  transfer in both directions, including from rank averages to pointwise
  bounds. The power premise remains open.
authors:
  - Codex research team (GPT-6, directed by Santiago Armstrong)
created: 2026-12-01
depends_on: [ordinary-power-width-pairs-test-adjacent-survival, meeting-onset-in-power-length-windows]
assumes: [leen-2026-synchronization-rates]
certificates: [check_window_scaffold.py]
evidence: [check_window_scaffold.json]
tags: [convergence, shortcut, adjacent-orbits, coalescence, first-passage]
---

# A power saving on adjacent survivors forces one common site shortly after descent

Use T(2v)=v, T(2v+1)=3v+2 on positive integers. Write M(x,y) for the first common deadline with independent inclusive clocks on both arms. At binary rank j, n is uniform on I_j=[2^j,2^(j+1)) and r_j=P(M(n,n+1)>12j | M(n,n+1)>j). Fix 0<β<1. At rank k choose an ordinary anchor n uniformly in I_k. Its window has W=2^floor(βk) starts n+l, 0≤l<W. Let a_k(t) be the mean fraction of a window missing its most frequently visited physical site by the inclusive deadline t. Write b_k(t) for the probability that two independent uniform offsets in the same window miss on [0,t]². Real deadlines are floored.

## Statement

Assume for some δ>0 the average of r_j over each dyadic interval of ranks J≤j<2J is O(J^(−δ)). Put α=log₂3 and γ=1/(1−α/2). For every fixed

    max(3/4,(1+δ)/(1+2δ)) < ω < 1

there is ε>0 such that

    a_k(γk+k^ω) = O(k^(−ε)),       b_k(γk+k^ω) = O(k^(−ε)).              (1)

Markov's inequality also gives one site reached by at least a 1−O(k^(−ε/2)) fraction of offsets in all but an O(k^(−ε/2)) fraction of windows. The witness site and each arm's arrival time can vary. The proof uses the original finite adjacent-clock premise directly and works without first deducing global convergence.

The upper bound is uniform over a larger range of widths. For any fixed max(1/2,1/(1+2δ))<ρ<1, it holds at the same ω for every integer 1≤W≤2^(k−k^ρ), with constants independent of W. These windows can grow faster than every fixed power 2^(βk) with β<1. The assertion for all widths is an upper bound; a test at W=1 alone is vacuous.

In particular the existence of a positive power for the rank averages of r_j, for the pointwise r_k, for b_k(12k), and for a_k(12k) are all equivalent, with possible exponent loss. Indeed (1) gives the stronger earlier horizon; b_k(t)≤2a_k(t); the [ordinary comparison](../ordinary-power-width-pairs-test-adjacent-survival/README.md) gives r_k≤C(b_k(12k)+1/k)^d for some d>0; a pointwise rate gives the rank-average rate. Together with (1) these implications close the finite-power reverse direction left open there. The [meeting onset result](../meeting-onset-in-power-length-windows/README.md) gives a positive lower limiting ordinary miss probability through γk+H√k for every fixed H. Neither the adjacent power premise nor the decay conclusion of (1) has been established unconditionally.

The same equivalence allows dyadic rank averages of b_k(12k) or a_k(12k) as the starting test. Reduce d to at most one and average the ordinary comparison using concavity. The resulting rank-average bound for r is the premise of (1).

This also gives a necessary condition for the original summability test. The genuine early survivor mass is comparable to k^(−1/2), as in the ordinary comparison's mesoscopic input. If the ordinary adjacent 12k miss fractions are summable, then Σ r_k/sqrt(k)<∞. Its tail on J≤k<2J gives dyadic means o(J^(−1/2)). Apply (1) with δ=1/2: for **every** fixed ω>3/4 below one, the mean best-site deficit at γk+k^ω must save a positive power. In the other direction, a dyadic mean O(J^(−δ)) for r with δ>1/2 makes the original series summable by grouping its terms dyadically. The estimates here do not supply that premise.

## Proof

Choose 1/2<θ<1 and K=floor(k^θ). Draw an independent integer S uniformly on [γ(k−2K),γ(k−K)]. This leaves an ordinary physical rank of order K when the starts have taken S steps. Let R=ceil(k^η), for a small fixed 0<η<θ/8. Write

    T^t(x)=q_t x+B_t,     q_t=3^a/2^t,     a=number of odd departures by t.

At S, except on ordinary probability O(k^(−η/3)), we have

    |a−S/2|≤C sqrt(k log k),       0≤B_S≤R.                            (2)

This remains valid for a single uniformly chosen window offset on averaging n, since the marginal differs from the original shell by at most W/2^k. The time chosen is the same for all offsets. A bound on the mean omitted fraction suffices.

**Ordinary release estimate.** We give the details for the moving remaining rank in (2). Use descending integer ranks j starting at k+1, replacing j by floor(7j/8) until the first target rank at or below K/4. The last rank is at least K/5 for large k. Begin each new stage at the first entrance to [1,V], V=2^j, in its top half. At the initial stage use x∈I_k. An exceptional set involving qV possible stage starts costs O(k²q) ordinary source probability up to the first failed stage, provided the elapsed time is O(k). For a first V-landing y and clock i≤Ck, the logarithmic form of the shortcut gives

    x=y 2^i 3^(−a) exp(−E),       0≤E≤Ck/V.

All prelanding states exceed V. For fixed y,i at most one odd count a fits the source octave, since 2 exp(Ck/V)<3. The possible x then lie in an interval of length O(2^k k/V). Sum over the O(k) clocks and the qV sites to obtain the bound, including the integer rounding term. At the initial stage use the parity bijection modulo 2^j, paying only a constant for the half-octave restriction.

On a complete j-bit parity word the centered odd count along every prefix is bounded by C_D sqrt(j log k) off probability O_D(k^(−D)), by the fair-bit tail and a union bound. Such a stage reaches its next cutoff by j steps: if it stayed above the lower cutoff its accumulated log correction would be O(j/2^(floor(7j/8))), and the drift 1/γ>1/8 would already have put it below that cutoff. The sum of all available stage lengths is O(k). Apply the exceptional-set pricing up to the first failure; D may be arbitrarily large. The centered deviations sum geometrically to O(sqrt(k log k)) through all reached prefixes. The accumulated log correction until the bottom cutoff is O(k/2^(K/5)). The first arrival there is later than every permitted S, because at any clock through γ(k−K) the log₂ height given by these estimates is at least K−O(sqrt(k log k))>K/4. This proves the count part of (2).

For the intercept, a subblock of length h in a full parity word has product Q=3^a/2^h with E sqrt(Q)=ρ^h for an absolute ρ<1. For small c>0 the chance Q>k^A exp(−ch) is at most k^(−A/2). Use a union bound over all subblocks and the same stage pricing, taking A sufficiently large. Each within-stage intercept is at most half the sum of the subblock suffix products, hence O(k^A). On each completed stage the full product is at most the end height divided by the start height, hence at most one. Across O(log k) such stages the inherited intercept is O(k^A log k) at entrances, and multiplying by any final partial block still gives a fixed polynomial B_t≤k^D throughout. Choose m=ceil(C_D log k) so every within-stage product of the last m steps is at most k^(−D−1). Away from the first m slots of each stage, B_t then differs by at most one from the intercept using just its last m bits.

For a fair m-word this last intercept has bounded square-root moment, by summing the square roots of its suffix products. Its probability of exceeding R−1 is O(R^(−1/2)). In every interval of at least K^(1/2) slots of a j-word, partition the slots with a full preceding m-word by their residues modulo m. Within each class these words are disjoint and independent. A binomial upper tail bounds the chance of more than C R^(−1/2) times the interval length bad slots by O(m exp(−c K^(1/2)/(m sqrt(R)))). This applies simultaneously to all interval endpoints at a polynomial union cost; the stage pricing remains harmless. Intersect each actual stage with the allowed S interval. The short intersections and the first m slots per stage cost O((K^(1/2)+m)log k/K) of the S draws; the bad fraction in the others is O(R^(−1/2)). This proves (2) with room. The argument controls the affine intercept from the original integer at time zero.

**A connected family of possible release sites.** At each t in the S interval enumerate every grade a with |a−t/2|≤C sqrt(k log k)+1. Put V_a=floor(3^a n/2^t). For every start satisfying (2), its value at t belongs to the row

    V_a, V_a+1, …, V_a+R+2

with grade a, because W·3^a/2^t≤1 for large k: log₂(3^a/2^t)=−k+O(K+sqrt(k log k)). Link consecutive sites in each row and join V_a to 3V_a+2 at the next grade. The latter site is in the next row since V_(a+1)−3V_a belongs to {0,1,2}. The connected graph so obtained has O(R sqrt(k log k)) edges. The graph includes all rows before deciding which offsets actually occupy them.

For each fixed t,a and horizontal displacement, the left site X is floor(q n)+d with q=3^a/2^t. All x in its support lie in a bounded number of integer octaves at ranks within O(1) of j=floor(k+log₂q). Here K/2≤j≤3K and 0≤d≤R+2 is negligible on the physical height scale. Each physical site has probability at most (1+1/q)/2^k≤C 2^(−j). In the vertical case use the even seed 2V_a, whose distribution has the same bounded domination on the appropriate nearby octaves. No reverse conditioning on low digits or on the occupancy of rows is used.

The ordinary raw adjacent miss fraction at rank j' and deadline 12j' is at most C r_(j')/sqrt(j'). Indeed its numerator is r_(j') times the genuine early-survival probability, which is at most the counted nonmerger probability O(1/sqrt(j')). The latter comes from the [finite-residue synchronization bound](../../../../sources/leen-2026-synchronization-rates.md). The vertical endpoints are exactly the two states after one step of (2V_a,2V_a+1). Advancing both starts by the same number of steps cannot increase M: advance a meeting witness by that same number, leaving its two relative clocks unchanged. Thus all edge misses at deadline 40K can be priced by the corresponding raw adjacent estimate (12j'≤40K).

For fixed i=a−floor(t/2), the real rank k−t+α floor(t/2)+αi decreases by 2−α>0 per two time increments. In each parity of t its floor takes each integer value at most a fixed number of times. The adjoining physical octave and doubling change the permitted rank by only a bounded integer amount. Averaging over the independently uniform t therefore prices the chance that *any* edge misses by 40K by

    C R sqrt(k log k /K) · A(K),
    A(K) = K^(−1) Σ_(K/3≤j≤4K) r_j.                                    (3)

**Common site at the original clocks.** Advance all release sites synchronously by l=floor(K/8). For a horizontal edge the chance its states are still distinct is O(K^(−1/2)). Use the counted nonmerger bound on l-bit residues and the preceding domination by full rank-j' octaves; every such octave contains complete residue systems. For a vertical edge apply the same estimate through l+1 clocks to (2V_a,2V_a+1), at bounded extra cost for its even-seed distribution. Let N be the number of edges with different physical states after advancing. Linearity bounds its mean by O(R sqrt(k log k/K)). Equal physical states can be identified in the graph. If no true edge miss in (3) occurred, the remaining at most N edges each have M-distance ≤40K, also after the advance. The triangle inequality follows by following the earlier of two contacts on an intervening path up to the later contact on that path. Consequently all image sites have distance at most 40KN from a common chosen vertex v of the graph.

For integer D=40KN (or its ceiling) every vertex therefore reaches the one site T^D(v) within 2D further steps: it meets the v-path at clocks i,j≤D, then takes D−j more steps on its own path. This applies even with cycles and different clocks. Since t+l≤γk, Markov's inequality on N, the exception (3), and (2) give, for H=k^ω,

    a_k(γk+H) ≤ C k^(−η/3) + C R sqrt(k log k/K) A(K)
                              + C R sqrt(k K log k)/H.                     (4)

Flooring and bounded small ranks can be absorbed in the constant. For the move from a sampled t and v to the window's optimum, average the corresponding missed fraction; the best site in that same window can only improve it. Two independently drawn paths through the best site give b_k≤2a_k at the same deadline.

Under the dyadic rank-average premise, A(K)=O(K^(−δ)) by a bounded covering of [K/3,4K]. Choose θ with

    max(1/2,1/(1+2δ)) < θ < 2ω−1.

Then choose η>0 sufficiently small that η<θ/8, η+1/2<θ(1/2+δ) and η+(1+θ)/2<ω. All terms in (4) save a positive power, giving (1).

For the uniform width extension also take θ<ρ. The two uses of W are the single-arm shift error W/2^k and the row-width bound W·3^a/2^t≤1. The former is at most 2^(−k^ρ), and the latter has base-two logarithm at most −k^ρ+2K+O(sqrt(k log k))<0 at every enumerated grade. The rest of (4) is uniform.

## Scope and controls

The conclusion prices true physical contacts across a bounded-distance graph. Counted synchronization is used only to bound how many graph edges still cost time after the synchronous advance. The 3x+d controls for d=5,7,13,61 each preserve divisibility by d. Adjacent starts of opposite divisibility give the early conditioned survivors a permanently disjoint fraction bounded away from zero. Those maps do not satisfy the power premise. No exponent above one half, summability of the actual raw miss fractions, or unconditional convergence is established here.

The [finite certificate](check_window_scaffold.py) tests row membership, the vertical edge from two consecutive starts, actual edge clocks, and the common witness after contraction. It uses three complete 64-start windows on each of the five maps. It also replays two positive-map misses with independent arrival clocks. At rank 64 one pair first meets at 20 at clocks 781 and 193, beyond the deadline 768. At rank 128 one first meets at 8 at clocks 1543 and 885, beyond the deadline 1536. The [receipt](check_window_scaffold.json) gives the exact anchors and offsets; these individual witnesses give no estimate of the miss frequency. Novelty undetermined.
