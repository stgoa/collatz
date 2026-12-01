---
id: rank-averaged-rescues-imply-convergence
kind: result
title: A positive share of late adjacent pairs meeting within a near-linear extension would imply convergence
status: written
claim: >
  For positive shortcut 3x+1 on binary shells, consider adjacent paths disjoint through
  the bit-length horizon k and still disjoint through 12k, allowing independent clocks.
  For some finite absolute L, it would suffice for convergence of every positive start
  that a fixed positive share of those misses resolves within another K/(log K)^L
  steps on every sufficiently large block K≤k<2K of dyadic ranks K=2^j,
  weighting each rank by its conditional 12k miss probability. The required share is open.
authors:
  - Codex research team (GPT-6, directed by Santiago Armstrong)
depends_on: [logarithmic-saving-on-adjacent-survivors-forces-convergence, both-surviving-arms-reach-small-values]
assumes: [wren-2026-fixed-valuation-syracuse-atoms, lau-2026-positive-density, weaver-2026-first-landing-power-bounds, shaik-2026-polylogarithmic-descent, leen-2026-synchronization-rates]
created: 2026-12-01
evidence: [explore_rank_rescues.py, explore_rank_rescues.json]
tags: [convergence-criterion, adjacent-orbits, first-passage, shortcut]
---

# A positive share of late adjacent pairs meeting within a near-linear extension would imply convergence

## Statement

Use the positive shortcut map `T(2x)=x`, `T(2x+1)=3x+2`. For each k, draw n uniformly from the integers in `[2^k,2^(k+1))`. Let M be the minimum of `max(i,j)` over all meetings `T^i(n)=T^j(n+1)`, allowing independent nonnegative clocks and setting M to infinity for disjoint infinite paths. Write `P_k` for the conditional law given `M>k`, and `r_k=P_k(M>12k)`. All clock cutoffs include their endpoints.

There exists a finite absolute L>0 with the following property. Suppose some q>0 satisfies, for every sufficiently large power of two K,

    Σ_{K≤k<2K} P_k(12k<M≤12k+floor(K/(log K)^L)) ≥ q Σ_{K≤k<2K} r_k.      (1)

Then every positive integer reaches 1. For any fixed a>0 the same implication holds with extension `floor(K^(1−a))`. Each term in (1) samples ranks with equal weight after conditioning on early disjointness. Equivalently, first choose a rank uniformly in the block, draw from its conditional law, then restrict to a 12k miss. The inequality includes blocks of zero miss mass. The proof does not establish (1), a median for the actual extra time, or summability of the unconditional misses.

## Counting possible ranks for a late meeting

There are absolute c,C>0 such that for every sufficiently large K and every integer `0≤w≤K`,

    (1/K) Σ_{K≤k<2K} P_k(12k<M≤12k+w) ≤ C ((w+sqrt(K log K))/K)^c.           (2)

Put `x=(w+sqrt(K log K))/K`. It suffices to treat small x, since probabilities are at most one. Fix the same thresholds `R=max(2,floor(x^(−1/4)))` and `H=K^4` throughout the block, so `R≤2K^(1/8)`. Under each P_k, outside mass `O(R^(−c₀)+K^(−c₀))` for an absolute c₀>0, both arms first reach each of R and H at their own times in `γk±C₀sqrt(K log K)`, with `γ=2 ln(2)/ln(4/3)<12`. Moreover their first H-landings avoid the finite set

    Z = {T^j(y) : 1≤y≤R, 0≤j≤60K}.

Indeed the two-arm first-landing bound at V gives, for a marked set inside `(V/2,V]`, conditional failure at most `C exp(C sqrt(log V)) (|mark|/V+V^(−g))^η` with fixed positive g,η. Both thresholds are at most k^4. Take an empty mark at R and intersect Z with `(H/2,H]` at H. There are at most `R(60K+1)` marked integers. The exponential in the square root of the logarithm is absorbed by lowering c₀. [Two-arm first-landing bound, equation (2)](../both-surviving-arms-reach-small-values/README.md)

Let λ₀,λ₁ be the first R clocks, and y₀,y₁ their actual sites. On the good event, if `12k<M≤12k+w`, a minimizing witness uses clock M on an arm already past its R-landing. If the other arm were still before its H-landing at that witness, advance both paths to that H-landing on the other arm. Its value would be reached from the first arm's y by at most `M+γk+C₀sqrt(K log K)≤60K` steps. This contradicts the avoidance of Z. Both witness clocks therefore follow or equal their respective H-landings. Advancing both equally until they both follow or equal their R-landings costs at most `2C₀sqrt(K log K)`. The least common upper clock M_R with both lower clocks λ_i is consequently within this distance of M.

For fixed positive sites y,z≤R write D(y,z) for their least finite meeting deadline measured from those sites, assigning infinity if they never meet. Each pair of local arrival times (i,j) has global deadline `max(λ₀+i,λ₁+j)`, within `C₀sqrt(K log K)` of `γk+max(i,j)`. Minimizing preserves the bound whenever D is finite. Hence the observed meeting implies

    |(12−γ)k−D(y₀,y₁)| ≤ w+3C₀sqrt(K log K).

Each of at most R² finite candidate values permits `O(1+w+sqrt(K log K))` integer ranks because 12−γ>0. The same list works for the entire block, with no bound on its largest element. At other ranks only the exceptional mass can contribute. Dividing by K gives `O(R²x+R^(−c₀)+K^(−c₀))=O(x^c)` for some c>0, proving (2).

## From a dyadic mean to the color criterion

We prove that for an absolute finite B₁ it suffices to have

    (1/K) Σ_{K≤k<2K} r_k = O((log K)^(−B₁))                               (3)

at all large dyadic K. For a binary coloring h invariant under T, put `Q_k=P_k(h(n)≠h(n+1))≤r_k`. The [pointwise color criterion](../logarithmic-saving-on-adjacent-survivors-forces-convergence/README.md) supplies constants d,ν,B₀>0 with dν>1. Its local estimate (2) bounds the mean minority fraction in aligned blocks of width D over a real octave at rank r by `O((log r)^(−d(1+ν)))` when `log₂D` is comparable to `r/(log r)^d` and the neighboring ranks j used to count the sliding windows have `Q_j≤(log j)^(−B₀)`. This is a local use of that proof. The octave `[2^r,2^(r+1))` and all blocks and windows meeting its endpoints require only ranks within three of floor(r), for large r. The constants are uniform at the fixed comparison ratios below.

Call a real rank r good when the stated Q bound holds for every integer within three of floor(r). Choose `B₁>B₀+d+1`. By (3) and Markov's inequality, the number of bad unit rank intervals meeting `[K/2,3K]` is `O(K/(log K)^(B₁−B₀))` over the bounded number of neighboring dyadic blocks. In particular arbitrarily large integer ranks are good.

For each good r put `S=floor(r/(log r)^d)`. Sample an integer s uniformly from S through 2S. Given s, take a binomial `a~Bin(s,1/2)` restricted to `|a−s/2|≤sqrt(s)` and let `r′=r−s+αa`, with `α=log₂3`. The probability that r′ lies in any specified unit interval is `O(1/S)`. Indeed `r′=r−(1−α/2)s+O(sqrt(S))`, so there are `O(sqrt(S))` eligible values of s. For each such s there are O(1) eligible a, each of conditional binomial mass `O(1/sqrt(S))` by the central binomial bound and the positive mass of the central band. Thus uniformly at good r the probability of a bad r′ is `O((log r)^(d+B₀−B₁))=o(1)`.

Use the octave profiles `F_r(t)=h(floor(2^(r+t)))`, `0≤t<1`. For each s the exact descendant of a source word `2^s j+p` with a odd inputs is `3^a j+T^s(p)`. The fixed-total unit-atom estimate used in the linked proof gives a fixed positive chance of its target block's majority color whenever the target minority fraction is ≤1/10. Keep only the central counts with good target ranks. For a fixed source block, the binomially weighted probability of finding a source-minority point on these retained counts is bounded by the ordinary source minority, divided by the probability of the central band. This charges all retained mismatches of the two majority colors at once. The cases of target minority >1/10 cost at most ten times its mean. Both the source mean and every retained target mean satisfy the local estimate above. Replacing each actual profile readout by its block majority costs at most a constant times its own mean minority, since the common real position within the block has density bounded by a fixed multiple of uniform. Partial blocks at the octave endpoints have cost `O(2^(s−r))`. These are exactly the majority and position estimates of the linked proof, restricted *before* averaging. Consequently

    E[ 1_{good r′} ||F_r−F_{r′}||₁ ] = O((log r)^(−d(1+ν))).

The retained choices have probability tending to one. Some deterministic good r′ therefore realizes this bound for the entire profile, and `r−r′` lies between fixed positive multiples of S. Iterating until the rank first drops below U costs at most `O((log U)^(1−dν))` in L¹, by summing over dyadic rank intervals, and ends in `[U/2,U]`. Profiles on that compact interval form a compact L¹ family by continuity of translation. Thus the profiles at good integer ranks are relatively compact.

For each integer j the ordinary adjacent color variation is the ordinary survival probability times Q_j, which is `O(j^(−1/2))` in its own shell by the adjacent survival bound. It tends to zero at all ranks. Along any sequence of good integer ranks the rotation argument in the linked proof makes every L¹ limit binary and invariant under irrational rotation by log₂3, hence constant. If both colors occur, each contains a fixed odd target prime to three. Lau's positive density of odd predecessors and their distinct dyadic lifts into every large shell give both colors a fixed positive fraction there, contradicting such a constant limit. Applying this to the basin of 1 proves the consequence of (3). [Rotation and fixed-target density arguments](../logarithmic-saving-on-adjacent-survivors-forces-convergence/README.md)

Finally (1) and (2) give (3) by taking `Lc>B₁`. With extension `K^(1−a)` equation (2) gives a power saving for the dyadic mean. The argument uses the positive-map landing and color-transfer theorems. In the usual positive `3x+D` controls, divisibility by D supplies permanently disjoint neighboring pairs. Novelty undetermined.

## Finite exploration

The [standard-library script](explore_rank_rescues.py) enumerates the complete rank blocks K=4 and K=8. It measures (1) with several integer extensions and records the underlying counts at each rank. Extending by four steps rescued 13/58 of the weighted misses at K=4 and approximately 32.23% at K=8. These finite block ratios illustrate the weighting in (1). [Exact receipt](explore_rank_rescues.json)
