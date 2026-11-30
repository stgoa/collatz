---
id: finite-mean-first-triple-merger
kind: result
title: The first counted merger of three affine Collatz trajectories has a moment above one
status: written
claim: >
  For the 3x+1 shortcut map on one Haar-uniform binary root u, start three
  paths from 3^a_i u+b_i with formal odd counts a_i≥0 and integer b_i.
  If all initial canonical offsets divided by 3 to the corresponding count gap
  have absolute value at most R, the first time σ that any two endpoints and
  effective counts agree satisfies E σ^(1+η) ≤ C_R(1+max a_i−min a_i)^(2+2η)
  for some absolute η>0.
authors:
  - Codex research team (GPT-6, directed by Santiago Armstrong)
created: 2026-11-30
assumes: [leen-2026-synchronization-rates, leen-2026-late-synchronization]
certificates: [check_middle_parity.py]
evidence: [check_middle_parity.json]
tags: [coalescence, shortcut, affine, stopping-time, parity]
---

# The first counted merger of three affine Collatz trajectories has a moment above one

## Statement

Let `T` be the `3x+1` shortcut on the binary integers: `T(x)=x/2` if even and `T(x)=(3x+1)/2` if odd. Sample one Haar-uniform binary integer `u`. For `i=1,2,3`, choose nonnegative integers `a_i` and integers `b_i`. At time zero set `X_i=3^(a_i)u+b_i` and give it formal count `a_i`. At each step apply `T` to all three paths and increase each path's count by one if its input was odd. A label consists of its endpoint and its current count. Write `σ` for the first time at which **any two labels agree**, with `σ=0` if this holds initially.

Let `h=max_i a_i−min_i a_i`. For each pair order its indices so that `a_i≤a_j`, and write `g=a_j−a_i` and `D=b_j−3^g b_i`. There exists an absolute `η>0` such that if `|D|/3^g≤R` for each pair, then

```
E σ^(1+η) ≤ C_R(1+h)^(2+2η).
```

In particular this moment is finite for every fixed triple of integer translates of the common root, with equal starting counts. This statement concerns the earliest merger among three paths. The simultaneous merger of all three has a different tail.

## Proof

After conditioning on any finite initial binary residue, the endpoints are integer intercepts plus `3^(current count)` times one fresh uniform binary coordinate. This follows step by step by writing the coordinate as twice its quotient plus its next bit. All coefficients are odd, so any one endpoint is itself a Haar coordinate on that history. Pairs ordered by effective count have integer canonical offset because subtraction cancels the common slope. Conditional assertions below use the filtration revealing these original binary digits, also at finite stopping times by partition into finite histories.

**Time spent with three strictly ordered counts.** From any such entrance name the fixed identities left, middle and right in order of count. Let `P,Q≥1` be the adjacent gaps, with initial values `P₀,Q₀`. Let `τ` be the next time that any two counts tie. The identities stay in that order until `τ`. In a step their three parities are deterministic choices of the same fair bit or its complement. If all agree, the gaps stay fixed. If the left or right parity differs from both others, respectively `P` or `Q` moves by a fair sign. If the middle parity differs from both, the two gaps move by `(+1,−1)` or `(−1,+1)` with equal probabilities. Thus the conditional drift of `P Q` is minus one exactly when the middle parity differs from both others, and zero otherwise. This difference pattern is known on the current history. At a count tie the product is zero. Stopping at `τ_N=min(τ,N)` gives

```
E[number of middle-parity singletons before τ_N] ≤ P₀ Q₀.
```

Call a time regular if neither adjacent gap is divisible by 32. At a regular time take the middle endpoint as binary coordinate `z`. The outer endpoints have the forms `3^(−P)z+d` and `3^Q z+e` over the binary integers. The inverse power is well-defined since three is odd. The coefficients modulo 256 are powers of three with `1≤v₂(coefficient−1)≤6`. Indeed `v₂(3^j−1)=1` for odd `j` and `2+v₂(j)` for positive even `j`, and inversion preserves the valuation. This identity follows by factoring off `3^j+1` at successive doublings.

For any two such affine maps modulo 256 there is a residue of `z` on which the middle trajectory has parity different from both others at some time from zero through seven. The [certificate](check_middle_parity.py) forms the eight-step parity words for every residue. For each affine map it records the pairs of residue and time at which its word differs from the middle word. It checks that every two feature sets intersect, including two copies of the same map. Using the witness candidates `0≤z<24` already covers all pairs. The [receipt](check_middle_parity.json) records the finite counts. The first eight parities depend only on the residue modulo 256, also for inverse slopes.

Consequently, given each regular history, within eight steps there is conditional probability at least `1/256` of seeing a middle-parity singleton, reaching the sector exit, or reaching the deterministic cutoff `N`. If a tie occurs before a certificate witness, the exit itself pays for that window. Sum this bound over regular times before `τ_N`. A run's singleton contributes to at most eight of these windows and its terminal time contributes to at most eight. Hence

```
E[number of regular times before τ_N] ≤ 8·256 (P₀ Q₀+1).
```

**Time spent at multiples of 32.** Consider the pair defining `P`. In the original pair identities its absolute gap is a simple symmetric walk at its direction steps until it hits zero. A direction step changes the gap by one. Given the full entrance history at a positive level `j`, the expected number of physical steps up to and including the next direction step is at most `v₂(3^j−1)+2`, uniformly in the offset. Both facts are Leen's “Holding and return” lemma. The common-coordinate formula verifies its conditional hypotheses for this pair inside the triple. [Exact rates in Collatz synchronization](../../../../sources/leen-2026-synchronization-rates.md)

For positive `j` put `c(j)=(4+v₂(j)) 1_(32 divides j)` and `μ=10/32`. At a multiple of 32, `c(j)` is the preceding upper bound on the whole holding time. Put `A(0)=0` and `A(n)=Σ_(j=1)^n(c(j)−μ)`. For `n=32m+r`, `0≤r<32`,

```
A(n) = −popcount(m)−μ r ≤ 0.
```

Indeed the sum of the costs is `9m+Σ_(i≤m) v₂(i)=10m−popcount(m)`, using the sum of the binary quotients of `m`. Define `f(0)=f(1)=0` and `f(j+1)−f(j)=2A(j)` for `j≥1`. Thus `f≤0`, `|f(j)|≤C j log(2+j)` and the simple-walk transition operator `K` satisfies `(K−I)f(j)=c(j)−μ` for every positive `j`.

Let `ρ_0=0`, with later `ρ_l` the physical times just after successive direction steps of this pair. Continue the pair using its original identities if the triple sector exits between direction times. Stop the pair walk when its own gap hits zero. Take `ν` to be the first index with `ρ_ν≥τ_N`. It exists, since the pair cannot hit zero before the sector exits and each positive holding time is almost surely finite. It is a stopping time in the full history at the direction epochs, since whether the sector has already exited or the cutoff has passed is known there. Each epoch before `ν` begins strictly before `τ_N`, so `ν≤τ_N≤N`.

Write `Z_l` for the pair gap at `ρ_l`. At each epoch with `l<ν`, a multiple-of-32 level contributes at most the duration of its entire holding period. This also bounds the last incomplete period when the other gap ties first or the cutoff intervenes. Charge the whole duration on the event `l<ν`, known at entry: its conditional expected charge is at most `c(Z_l)`. The next direction has fair sign given the full entry history, by conditioning at the end of its even-offset holds. Bounded optional stopping in the direction clock gives

```
E[physical time at bad P levels before τ_N]
 ≤ E Σ_(l<ν) c(Z_l)
 = μ Eν + E f(Z_ν) − f(P₀)
 ≤ μ Eτ_N − f(P₀).
```

There are no more than `N` direction steps in this calculation, so the test function is bounded on the states visited. Apply the same argument to `Q`. Every nonregular time has at least one of these two bad levels. Since `2μ=20/32<1`, adding the regular-time estimate and absorbing `2μ Eτ_N` yields, by monotone convergence,

```
E τ ≤ C [ 1+P₀Q₀+P₀ log(2+P₀)+Q₀ log(2+Q₀) ].
```

This estimate is uniform in the full entrance history, including the two offsets.

**From count ties to a label merger.** For each pair let `M` count its departures from zero gap before its labels agree, and let `C₀` count its zero-gap even-offset holding steps before that absorption. Fix `0<α<1`. If the initial gap is positive, the raw offset `Δ` at first return to zero satisfies `E|Δ|^α≤R^α+b_∞` by Leen's “Raw and coasted return moments.” From a zero-gap offset `d`, “Finite boundary rewards” bounds `E C₀` by a constant times `1+|d|^α`, and “Exponential moments of all departures” bounds `E exp(λM)` by a constant times the same expression, for a fixed `λ>0`. Applying these bounds at the first return, or immediately if the initial gap is zero, yields `E C₀≤C_R` and `E exp(λM)≤C_R` for each pair. [Return and reward estimates](../../../../sources/leen-2026-synchronization-rates.md) · [Departure moments and the strict-sector decomposition](../../../../sources/leen-2026-late-synchronization.md)

Write `Σ_N=min(σ,N)`. Every count-tie step before `Σ_N` is a zero-gap departure or even-offset hold in at least one unmerged pair. Its total expected contribution is bounded by `C_R`. Every strictly ordered sector after the initial one starts just after some tied pair separates by one. Charge it to that departure. Their total count `J`, including any such sectors that extend beyond `N`, is bounded by the sum of the three full departure counts; hence `E J^4≤C_R`. An initial sector costs `O((1+h)^2)` by the preceding bound. Any later sector begins with one adjacent gap one and the other `q`, so its conditional expected length is at most `C(1+q) log(2+q)` given its entrance. The event that an entrance occurs before `Σ_N` is known there. The final sector may be charged in full when bounding its contribution through `Σ_N`.

Let `G_N=1+max` of the three pairwise gaps attained through `Σ_N`. For each pair its gap minus its initial value and accumulated zero-gap departures is a martingale with increments bounded by one: a positive-gap direction is fair, holds leave the gap unchanged, and a zero-gap departure increases it by one. Continue absorbed pairs at gap zero. The stopped martingale's second moment is at most `EΣ_N` by summing its conditional increment variances. The squared maximum is bounded by four times that second moment by the martingale maximal inequality. Adding the initial gaps and the full departure counts gives

```
E G_N² ≤ C_R [ (1+h)^2 + EΣ_N ].
```

At the entrances charged before `Σ_N`, all `q≤G_N`. Sum their conditional length bounds, then use Hölder with exponents four and four-thirds and `(1+q)log(2+q)≤C(1+q)^(3/2)`. With `u_N=EΣ_N` we obtain

```
u_N ≤ C_R(1+h)^2 + C_R E[J (1+G_N)^(3/2)]
    ≤ C_R(1+h)^2 + C_R [ (1+h)^2 + u_N ]^(3/4).
```

The sublinear power can be absorbed, giving `u_N≤C'_R(1+h)^2` uniformly in `N`. Monotone convergence gives the asserted finite first moment. It also gives `E G²≤C_R(1+h)^2` for the maximum pair gap, plus one, up to the full first-merger time.

**Doubling the total gap before a count tie.** In a strict sector let `S=P+Q`, the signed difference between the two outer counts, with initial value `s≥2`. Stopped at the next tie `τ` it is a martingale with increments of magnitude at most one. The strict-sector mean bound gives `E_z τ≤A s²` with an absolute `A≥1`, uniformly over the full entrance state `z`. Orthogonality of the increments up to `τ∧N` and the squared maximal inequality give `E_z M²≤4(1+A)s²` for `M=sup_(n<τ) S_n`, on sending `N→∞`.

Define `V(z)=E_z Σ_(l≥0) 4^l 1_(M≥2^l s)`. The pathwise geometric sum is at most `(4/3)(M/s)^2`, so `1≤V(z)≤K` for an absolute `K>1` at every strict entrance. Write `H` for the first hit of `2s` strictly before the tie, with `H=∞` if the sector ends first or at that hit. On a successful hit the gap is exactly `2s`, because it changes by at most one. For a nonnegative state function `f` define `Qf(z)=E_z[1_(H<∞) f(Z_H)]` using the revealed triple state at the hit. This state records the counts and current affine charts on the common fresh coordinate. Conditional future laws are those of the actual entrance state. Separating the initial term of the sum at the first doubling gives `V=1+4QV`, hence `4QV≤ρV` with `ρ=1−1/K<1`. Positivity permits iteration:

```
P_z(M≥2^l s) = Q^l 1(z) ≤ Q^l V(z) ≤ K (ρ/4)^l.
```

Writing `γ=−log₂ρ>0`, this bounds `P_z(M≥r)≤C(s/r)^(2+γ)` for every real `r≥s`. To return to the physical clock, stop at the tie or on reaching height `r`, whichever comes first. At every earlier history the conditional remaining mean time to the tie is at most `Ar²`. Markov's inequality applied in blocks of `ceil(2Ar²)` steps gives a tail at most `2^(−floor(n/ceil(2Ar²)))` for this stopped time. For `n≥s²`, put `u=n/s²` and `r=s u^a` with `1/(2+γ)<a<1/2`. If the sector survives to `n`, then either `M≥r` or its stopped time exceeds `n`. Thus

```
P_z(τ>n) ≤ C u^(−a(2+γ)) + C exp(−c u^(1−2a)).
```

Tail integration gives `E_z τ^(1+η₀)≤C s^(2+2η₀)` for a fixed absolute `0<η₀<a(2+γ)−1`.

**Combining the sectors above the first moment.** For a later sector duration `L` entered with gaps `1,q`, we have both `E L≤C(1+q)log(2+q)` and `E L^(1+η₀)≤C(1+q)^(2+2η₀)` conditionally on its entrance. Interpolating these moments by Hölder gives, for sufficiently small fixed `0<θ<1`, `p=1+θη₀` and some `b<2`,

```
E L^p ≤ C ((1+q)log(2+q))^(1−θ) (1+q)^((2+2η₀)θ) ≤ C'(1+q)^b.
```

The initial sector, if present, has `p`-moment bounded by `C(1+h)^(2p)` directly from the generic higher sector moment. At the later entrances, sum the conditional bounds above. Hölder's inequality with `E G²≤C_R(1+h)^2` and the bounded fixed moments of `J` gives `E[J(1+G)^b]≤C_R(1+h)^b`. Thus the sum of all sector `p`-moments is at most `C_R(1+h)^(2p)`. With `p'=(1+p)/2>1`, the deterministic inequality

```
(Σ L_i)^p' ≤ (J+1)^(p'(1−1/p)) (Σ L_i^p)^(p'/p)
```

and Hölder with exponents `p/p'` and its conjugate give `E(Σ L_i)^p'≤C_R(1+h)^(2p')`.

For completeness the tie steps also have bounded `p'`-moment. For each pair let `Δ_i` include the initial zero-gap entry (either its starting offset or the raw first return) and the raw offsets on all further returns. The same raw-return and finite-boundary-reward estimates used above give `E Σ_i |Δ_i|^α≤C_R`; the latter estimate bounds the sum over all departure excursions starting from the initial zero-gap entry. There are at most `M+1` entries. A zero-gap even-offset coast from a nonzero `Δ_i` has length at most `v₂(Δ_i)` as its valuation drops one per step, and an offset zero is already absorbed. The total coast is therefore at most `C_α(M+1)log(2+Σ_i |Δ_i|^α)`. The exponential departure moment and the integrable raw-offset sum bound each fixed moment of the coast by Hölder. The tie-time bound by the three pairs' coasts and departures now completes the proof with `η=p'−1>0`.

## Scope

Leen proves all first-merger moments of order strictly below one for a fixed triple of integer translates. The argument here uses a finite parity witness and a one-sided correction for visits to rare gap levels to obtain the first moment, then a uniform doubling estimate to pass above it. Its probability space is one binary Haar source; integer shell transfer at a specified deadline requires the corresponding finite residue information. For the control maps `3x+d` with `d=5,7,13,61`, divisibility by `d` persists on integer trajectories. The parity certificate and scalar absorption inputs here use `d=1`. Novelty undetermined.
