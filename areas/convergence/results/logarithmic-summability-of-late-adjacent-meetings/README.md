---
id: logarithmic-summability-of-late-adjacent-meetings
kind: result
title: Logarithmic summability of genuine adjacent meetings after the linear deadline
status: written
claim: >
  For positive shortcut 3x+1, condition adjacent starts in the rank-k binary shell on
  disjoint traces through k. For every fixed C>12 the probabilities of first meeting
  after 12k and by Ck have a summable q-th power with weight 1/k for some q<2.
  A nondecreasing deadline ratio F(k)/k at least 12 gives weight
  1/[k(1+log(F(k)/k+6))], hence weight comparable to 1/(k log k) for k^A, A>1.
  The weight 1/k also works in fixed bands of size k^α above drift for 1/2<α≤1.
  These are unconditional estimates for genuine late meeting bands,
  relative to the cited synchronization and first-passage inputs.
authors:
  - Codex research team (GPT-6, directed by Santiago Armstrong)
depends_on: [both-surviving-arms-reach-small-values, one-surviving-arm-reaches-small-values, local-reversal-of-adjacent-meeting-failures, surviving-adjacent-orbits-visit-one-prescribed-target]
assumes: [leen-2026-synchronization-rates, leen-2026-late-synchronization, shaik-2026-polylogarithmic-descent, weaver-2026-first-landing-power-bounds]
created: 2026-12-01
evidence: [explore_late_bands.py, explore_late_bands.json]
tags: [convergence, shortcut, coalescence, first-passage, conditioning]
---

# Logarithmic summability of genuine adjacent meetings after the linear deadline

## Statement

Use the positive shortcut map `T(2n)=n`, `T(2n+1)=3n+2`. For any two positive starts x,y let d(x,y) be the least `max(i,j)` such that `T^i x=T^j y`, assigning infinity if their forward paths never meet. Let n be uniform on `[2^k,2^(k+1))∩ℕ`, put `M=d(n,n+1)`, and write `P_A` for probability given `M>k`. For an upper deadline F let `b_k(F)=P_A(12k<M≤F(k))`, allowing real deadlines by flooring. These events count pairs which truly meet.

Let `p>1` be a fixed exponent in the averaged affine triple-merger estimate and set `θ=1−1/(2p)`. For **every** `q>1/θ` we have

    Σ_(k≥2) b_k(Ck)^q/k                < ∞,       each fixed C>12,
    Σ_(k≥2) b_k(k^A)^q/(k log k)       < ∞,       each fixed A>1.

Here `b_k(Ck)` and `b_k(k^A)` denote the two indicated choices of F. More generally, if `F(k)/k≥12` is nondecreasing, set `ℓ(k)=1+log(6+F(k)/k)`. Then `Σ b_k(F)^q/(kℓ(k))≤C_q`, with a constant independent of F. The quadratic and other power cases follow by taking `F(k)=max(12k,k^A)`. Since θ exceeds one half, q can be taken strictly below two. The first two weighted means up to N are `O((log N)^(−1/q))` and `O((log log N)^(−1/q))`, respectively, by Hölder's inequality. The general result yields a decaying weighted mean whenever `Σ 1/(kℓ(k))` diverges, including `F(k)=max(12k,k^(log log k))`.

All finite misses can be included by weighting their actual first meeting deadlines. For every `s>1/q`, put `w_k=E_A[(1+log(M/k))^(−s); 12k<M<∞]`. Then `Σ w_k^q/k<∞`. The estimate supplies no rate for the unweighted mass of all finite meetings after `12k` or of permanent separation.

The same logarithmic summability holds closer to the typical descent clock. For each fixed `1/2<α≤1` and `0<a<b`, put `γ=2 ln 2/ln(4/3)`. Then

    Σ_(k≥2) P_A(γk+a k^α < M ≤ γk+b k^α)^q/k < ∞.

## Proof

### A weighted cover among the low sites

The function d is an extended metric. To concatenate contacts between x,y and y,z, advance the earlier arrival on the y path to the later arrival. Each resulting clock is at most `d(x,y)+d(y,z)`. Fix an integer `R≥2` and let `J=(R/2,R]∩ℕ`. When both genuine arms first enter `[1,R]` by `6k` from above, their sites belong to J since each step decreases a value by at most a factor of two. Write these sites as x,y. If `12k<M≤F(k)`, then

    6k < d(x,y) ≤ F(k)+6k.                                             (1)

Indeed, a contact from x,y gives `M≤6k+d(x,y)`. Conversely, advance both clocks of the original contact by at most 6k to put them past the two landings, then subtract each arm's own entrance time.

For a positive real t connect the vertices of J by edges with `d≤t`. Denote the size of the connected component of w by `s_w(t)`. Its d-diameter is at most `(|J|−1)t` by a simple path and the triangle inequality. At rank k take lower threshold `t=6k/R` and upper threshold `T=F(k)+6k` for all ranks with `F(k)>12k`. In each upper component retain a largest lower component, breaking ties by smallest vertex, and mark all other vertices. Call the marked set `E_(k,R)`. The two sites in (1) are in different lower components and the same upper component. At least one is marked. A marked w has `s_w(T)≥2s_w(t)`.

For fixed w the nondecreasing step function `log₂ s_w` has total increase at most `log₂ R`. For linear F the sum of `1/k` over indices whose threshold interval `(t,T]` contains any given positive jump location d is `O_C(log(2R))`: necessarily `d/(C+6)≤k<dR/6`. Sum the jumps over k and then average over w. This gives

    Σ_k |E_(k,R)|/(kR) ≤ O_C((log(2R))²).                              (2)

For general F let j be the first rank at least two with `F(j)+6j≥d`. A charged rank lies between j and `dR/6`. Since ℓ is nondecreasing and `d≤F(j)+6j`, the weight of those ranks is at most `[1+max(0,log(dR/(6j)))]/ℓ(j)=O(log(2R))`. The same summation gives

    Σ_k |E_(k,R)|/(kRℓ(k)) ≤ O((log(2R))²).                           (3)

Undefined or empty bands contribute zero to both sums.

### Sampling a sparse set at the two true landings

We need a uniform estimate for the actual two arms to enter outside a prescribed `S⊆J` by `6k`. Write `W_u` for survival of the two counted labels (state and total odd count) to u. The cited pair theorem gives `P(W_u)/P(A)≤C sqrt(k/u)` for `1≤u≤k`. With `u=floor(vk)` use a burn of `Du` further bits, where D is a large absolute integer and `v<1/(8(D+1))`. Let `L≥2` with `L=o(√u)`. We will use the following bound for `R≤k` and `u` sufficiently large compared with `log(2R)`:

    P_A(a first landing lies in S or is later than 6k)
      ≤ C v^(−1/2) [ exp(C√log(2R)) (|S|/R + R^(−g)) + k^(−3)
                        + exp(−cL²) + k^(−1/2) ]
        + C_p (1+L)^(2p) v^(p−1/2) + C sqrt(k) exp(−cu),               (4)

where `g=1−H₂(log₃2)+1/351>0` and `H₂` is binary entropy. The constants are uniform over these choices. The ordinary single-arm landing bound used below holds with `k^(−3)` or any fixed higher power. [Ordinary timed first passages and sparse-site bound (5)](../one-surviving-arm-reaches-small-values/README.md)

Write `n=2^u Q+j`. At each u-bit prefix let `c₀,c₁` be the genuine odd counts. Outside the marginal binomial tails `c_i∉[u/4,3u/4]`, set `a₋=min(c₀,c₁)−ceil(L√u)` and `a₊=max(c₀,c₁)+ceil(L√u)`. For large u these are positive and at most u. At global clock u start two artificial arms `3^a Q+Z`, one at each exponent, with Z uniform in the integers `[0,3^a)`, independently of Q and of the other Z. Conditional on the entire u-prefix each artificial source is uniform on the full real octave `[Y,2Y)`, `Y=3^a2^(k−u)`. Its failure probability of landing outside S by global `6k` is at most the first two terms in brackets in (4). Cover the octave by its two binary shells of comparable length. Their ranks K differ from `k−u+a log₂3` by at most one, so the ordinary passage window `γK+O(√(K log K))` plus u is below `6k` for the stipulated small v, with `γ=2 ln 2/ln(4/3)`. The same ordinary estimate applies for `R≤k` by using a fixed larger polynomial cutoff exponent relative to K. All of these are marginal estimates before any selection on the future. [Full-octave artificial sources](../surviving-adjacent-orbits-visit-one-prescribed-target/README.md)

Assign the synthetic labels their formal counts a. We explain how the four-arm comparison transports both landings. Under `W_u`, each arm has fresh fair marginal parities through the burn. Initially all four arms are `3^a Q+b_i` with `0≤b_i≤3^(2u)`, using `T^u(j)` and `T^u(j+1)` for the real offsets. This includes `j+1=2^u`. With new odd count e and affine intercept B after `m=Du` steps, the value is `3^e(3^a Q+b_i)/2^m+B`. On any pair divide the higher-count expression by its count ratio (a power of three) and subtract the lower one. The absolute remaining offset is at most

    3^(2u)(3^e_i+3^e_j)/2^m+B_i+B_j.

For a fixed small `0<α<1`, `E[(3^e/2^m)^α]=ρ^m` with `ρ=(1+3^α)/2^(1+α)<1`. The intercept recursion `B′=(3^bit B+bit)/2` gives uniformly bounded α-moments. Taking D large absorbs `3^(2αu)` uniformly. Marginal binomial fluctuations preserve the strict bracketing of both real counts at the end of the burn except on `O(exp(−cL²))` mass under `W_u`. The count span has r-th moment `O_r((1+L)^r u^(r/2))` for every fixed r: the real counts on `W_u` have the backward-binomial diffusive bounds and each burn increment has its ordinary marginal law. The excluded initial count tails cost `O(sqrt(k) exp(−cu))` in the final conditional law. [Conditional moments at entrance](../one-surviving-arm-reaches-small-values/README.md)

Read the labels at a uniform independent clock in `[ceil(3k/4),k]`. With the preceding averaged bounds, the affine triple estimate gives `O_p((1+L)^(2p)(u/k)^p)` for three or more different labels under `W_u`, by a union over the four triples. The raw-return bound gives a bounded α-moment of the offset at the first equal-count clock of each pair after the burn. The scalar nonfusion tail from that tie, averaged over the independent reading clock, costs `O(k^(−1/2))` per pair. Thus distinct labels preserve their strict bracketing order there outside these costs. All the required bits fit inside the real k-bit shell. On A the two real labels are distinct. With at most two labels the outer probes must represent both: if their labels were equal, a real arm with the other label would have a count strictly between two equal counts. The two representations persist to k. Each artificial arm stays above R up to k since its state is at least `3^a` there and its earlier lower bound is larger. For either real arm a crossing before k has exponentially small probability for `R≤k`, even conditional on A, by the ordinary binomial parity estimate. Thereafter the represented arms have identical first landing sites and clocks. Multiplying the errors under `W_u` by `P(W_u)/P(A)` proves (4). [Averaged affine triple estimate](../local-reversal-of-adjacent-meeting-failures.md) · [Four-arm bracketing and the random-clock tie estimate](../both-surviving-arms-reach-small-values/README.md)

### Integration over ranks

Fix `0<ε<1/4`. Choose `L²=C₁ log(e/ε)` sufficiently large and put

    v=c₁ (ε/(1+L)^(2p))^(1/(p−1/2)),        R=ceil(ε^(−H)).

Choose `c₁` small, then `C₁` large enough for the exponential bracket error after multiplication by `v^(−1/2)`. Choose the absolute H sufficiently large at the end. Uniformly for `k≥R²`, all terms in (4) except the `|S|/R` term cost less than `ε/2`, reducing ε below an absolute constant if needed. Indeed `vk` grows as a positive power of R, and `v^(−1/2)` is `ε^(−1/(2p−1))` times a power of `log(e/ε)`. The factor `exp(C√log(2R))` is `ε^(−o(1))` for this fixed H. These choices ensure `L=o(√u)` and `3^(u/4−ceil(L√u))>R` uniformly in the indicated range.

If `b_k(F)>ε`, (1) forces either a marked landing or a late one. Apply (4) with `S=E_(k,R)`. For every `δ>0` and sufficiently small ε, depending on δ, the result is

    |E_(k,R)|/R ≥ ε^(1/θ+δ),       k≥R² and b_k(F)>ε.                 (5)

Here `1+1/(2p−1)=1/θ`. Equations (2) and (3) bound the weighted number of ranks in (5). The smaller ranks have total weight `O(log(2R))` in either measure. Hence for every `h>1/θ` the weight of `{k:b_k(F)>ε}` is `O_h(ε^(−h))` in the corresponding measure, absorbing powers of `log(2R)` and choosing δ smaller than `h−1/θ`. For `q>1/θ` choose `1/θ<h<q` and integrate this level-set estimate against `qε^(q−1)dε` up to 1. All constants for (3) are independent of F.

To include all finite deadlines, apply the uniform bound at `F(k)=k exp(x)`, `x≥log 12`. The `L^q` norm of `b_k(F)` with respect to the discrete measure `1/k` is at most `C_q(1+x)^(1/q)`. For every finite late deadline, its weight is the integral of `s(1+x)^(−1−s)` over `x≥log(M/k)`. Interchange the nonnegative integral and the expectation, then use the integral triangle inequality in `L^q`. The resulting bound is finite since `s>1/q`.

### Bands above the drift clock

Keep the level ε, low cutoff R and `k≥R²` as above. Use the known two-arm first-landing estimate at both R and `U=k⁴`. Outside conditional mass `O(R^(−c)+k^(−c))`, both arms’ first clocks at each cutoff lie in `γk±C√(k log k)`, and both first U-landings avoid every state reached in at most `Bk` steps from sites at most R. Here `B>2γ+b+2` is fixed. The forbidden set has size at most `R(1+floor(Bk))`, so its fraction in `(U/2,U]` is `O_B(k^(−5/2))`. Apply the first-landing estimate with this mark at U and the empty mark at R, absorbing its subpower factors. Enlarge the exponent H in `R=ceil(ε^(−H))` so this cost is at most `ε/4` for small ε. [Two-arm time and landing-site estimate (2)](../both-surviving-arms-reach-small-values/README.md)

Suppose M belongs to the displayed band. For sufficiently large k the arm realizing clock M is past its R-landing. If the other's clock at that contact is before its U-landing, advance both arms to the latter landing. This reaches a forbidden U-site from the first arm's low site within `M+γk+C√(k log k)≤Bk`, a contradiction. Thus both contact clocks are at or after their own U-landings. Advance them equally, if needed, to put both past their R-landings at cost `O(√(k log k))`. The minimum global deadline using just the two low suffixes is therefore within this amount of M. Writing x,y for their first R sites, the deadline of any suffix contact differs from `γk` plus its local deadline by at most `C√(k log k)`, since the two entrance clocks are individually in the stated window. Minimization gives `|M−γk−d(x,y)|≤C′√(k log k)`. The condition `α>1/2` now puts `a k^α/2<d(x,y)≤2b k^α` for all sufficiently large k.

Repeat the marked-component construction with thresholds `a k^α/(2R)` and `2b k^α`. A given jump d can occur only for `(d/(2b))^(1/α)≤k<(2Rd/a)^(1/α)`, of harmonic weight `O_(a,b,α)(log(2R))`. This gives (2) for the new covers. Use (4) for their marked sites and absorb the additional `ε/4` by decreasing the fixed error allocations in (5). Integrating the same level estimate proves the drift-band series.

## Finite exploration and scope

The [complete-shell exploration](explore_late_bands.py) computes both independent-clock bands, first-landing sites at `R=min(2^(k−1),8192)` and the explicit nested-component cover. It checks (1) and membership of a marked endpoint whenever both timed landings are available. In rank 16 for `3x+1`, 40,295 pairs survived through k and 72 remained disjoint through `12k`. All 72 met by `k²=256`, and 26 made both low landings by `6k`. The remaining 46 illustrate the landing exception in (4). At these small ranks the chosen `6k/R` is below one, so the lower components are singletons. The control `3x+61` has 534 rank-12 misses at `12k`, of which 13 meet by `24k` and nine of those make both low landings by `6k`. The same deterministic graph check runs for `3x+D`, `D=5,7,13,61`. The analytic landing and comparison estimates concern `D=1`. Finite observations carry no implication for pairs whose first common deadline exceeds the observed upper clock. [Generated counts](explore_late_bands.json)

Novelty undetermined.
