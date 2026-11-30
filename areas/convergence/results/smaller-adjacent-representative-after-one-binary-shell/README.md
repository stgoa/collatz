---
id: smaller-adjacent-representative-after-one-binary-shell
kind: result
title: Most surviving adjacent pairs have a smaller adjacent pair with the same two future trajectories
status: written
claim: >
  For the positive raw 3x+1 shortcut map, draw n uniformly in [2^k,2^(k+1)) and
  condition on the trajectories from n,n+1 having disjoint state sets through k.
  For 1/2<p<1 and any growing integer s=o(k), except with conditional probability
  O_p(exp(-c s^(1/3)) + k^(1/2-p) s^(3/2+p)), a smaller odd w divisible by 3
  has the following property. Writing k'=floor(log2 w), there is a clock shift
  a with k-2s <= k' <= k-s/32 and a+[k',12k'] contained in [k,12k],
  such that the two states from w,w+1 at local time k-a are the two original
  states at k, up to exchange. Thus disjoint post-k traces through 12k imply
  disjoint post-k' traces through 12k' for this same w.
authors:
  - Codex research team (GPT-6, directed by Santiago Armstrong)
created: 2026-11-30
depends_on: [pure-tripling-replacement-for-adjacent-survivors]
assumes: [leen-2026-synchronization-rates, leen-2026-late-synchronization]
evidence: [explore_selected_child_law.py, explore_selected_child_law.json]
tags: [convergence, adjacent-orbits, coalescence, conditioning, tripling, recursion]
---

# Most surviving adjacent pairs have a smaller adjacent pair with the same two future trajectories

## Statement

Let `T` halve even positive integers and send odd `x` to `(3x+1)/2`. Take `n` uniformly in the integer shell `I_k=[2^k,2^(k+1))`. Write `A_k` for disjointness of the state sets of `n,n+1` through shortcut time `k`, including time zero. For a seed `b∈I_d`, write `F_d(b)` for disjointness of the two sets of states from `b,b+1` at times `d,d+1,...,12d`. Both disjointness tests allow different times on the two arms.

Fix `1/2<p<1`. Choose positive integers `s=s(k)→∞` with `s=o(k)`. There are a rule and an exceptional set of conditional probability at most

```
Pr(exception | A_k) ≤ C_p ( exp(−c s^(1/3)) + k^(1/2−p) s^(3/2+p) ).
```

On every other member of `A_k` the rule returns an integer `w≡3 (mod 6)` and a shift `a≥0`. Put `k'=floor(log₂ w)`. Then

```
k−2s ≤ k' ≤ k−s/32,                a+[k',12k'] ⊆ [k,12k],
{T^(k−a)(w), T^(k−a)(w+1)} = {T^k(n), T^k(n+1)}.
```

The two states on the right are distinct. Equality persists under paired forward iteration in the corresponding order. In particular `F_k(n) ⇒ F_k'(w)`. Every member of `F_k` already lies in `A_k`, so this implication holds on the whole shell outside the stated exceptional subset of `A_k`.

Taking `s=floor(k^β)` gives an exceptional proportion `O_(p,β)(k^(−δ))` conditional on `A_k`, where `δ=p−1/2−β(3/2+p)>0`. For every `0<β<1/5` one can choose such a `p<1`. Alternatively, given any `ε>0`, taking `s=ceil(b (log k)^3)` with sufficiently large fixed `b` gives conditional exceptional proportion `O_ε(k^(−1/2+ε))`. The rule examines the actual source through time `k`.

## Proof

**Three paths with different initial counts.** On Haar-uniform binary input `u∈ℤ₂`, consider the paths starting at `3^i u` for integers `0≤i≤h`. At time `m` label path `i` by the pair consisting of its endpoint and `i+o_m(3^i u)`, where `o_m` counts odd inputs through step `m`, excluding the terminal state. Equal labels stay equal. On fixing the first `m` bits of `u`, each endpoint is an integer intercept plus `3^(i+o_m)U` for one fresh common Haar coordinate `U`. A pair whose ordered effective counts differ by `g` therefore has the canonical form `(x,3^g x+D)` with an integer offset and a fresh Haar base. The same assertion holds at revealed finite stopping times, by partitioning into their finite histories.

Consider three indices `i<j<l≤h`. Let `σ` denote the first time any two of their labels agree and fix `0<α<1`. Each constituent pair starts with positive gap at most `h` and offset zero. At its first return to gap zero, the raw offset `Δ` satisfies `E|Δ|^α≤b_∞`, uniformly in the initial gap. Indeed the term involving the initial normalized offset in Leen's raw-return bound vanishes. From `Δ` the number `M` of zero-gap departures and the total number `C` of zero-gap even-offset steps prior to pair absorption satisfy `E exp(λ_α M)≤K_α(1+b_∞)` and `E C≤B_α(1+b_∞)`. No such departures or steps occur before that first return. These are Leen's raw-return and boundary-reward estimates together with his exponential departure lemma. [Exact rates](../../../../sources/leen-2026-synchronization-rates.md) · [Late synchronization](../../../../sources/leen-2026-late-synchronization.md)

Split the time up to `σ` into steps starting with a tie of effective counts and intervals of strictly ordered counts. Before `σ`, every tie step contributes a departure or an even-offset step to a nonabsorbed pair. Each strict interval after the initial interval begins when one pair leaves a tie with gap one, charging a distinct departure. Thus the total tie time has bounded expectation and the number `J` of later strict intervals has all fixed moments bounded, uniformly in the three indices.

For one pair its gap has zero conditional mean increment except at a zero-gap departure, where its increment is one. Stop this compensated gap at absorption, first hitting `z`, or time `N`, then send `N→∞`. The probability of ever attaining gap at least `z` is at most `(h+E M)/z` for integer `z>h`. For `G=1+max` of the three pairwise gap suprema, integration gives `E G^b≤C_b(1+h)^b` for every `0<b<1`.

The strict-sector estimate in the late-synchronization source applies to this common filtration. In its proof the ordered gap increments have fair opposite signs or are zero, the product of the two gaps killed at a tie is a nonnegative supermartingale, and the return bound for each pair is uniform in its integer offset. The fresh-coordinate formula above verifies these hypotheses with effective counts. Starting with gaps `P,Q`, the next tie time `R` satisfies `Pr(R>L)≤min(1,KPQ/L)`. Hence the initial strict interval contributes at most `C_p((j−i)(l−j))^p` to the `p`-moment. Each later entrance has gaps `1,Q` in either order. Its conditional duration tail is at most `min(1,C/√L,KQ/L)`. Splitting its moment integral at `Q²` gives conditional `p`-moment at most `C_p Q^(2p−1)`. Summation over entrances and Hölder's inequality bound their total moment contribution by `C_p E[J G^(2p−1)]≤C'_p(1+h)^(2p−1)`. Indeed choose conjugate exponents `r,r'` with `(2p−1)r'<1`. Subadditivity and the tie-time bound now give

```
E σ^p ≤ C_p(1+h)^(2p).
```

Three different surviving labels in the whole family must have three original representatives that have never merged. A union bound and Markov's inequality give probability at most `C_p(1+h)^(3+2p) L^(−p)` at step `L≥1`. The bound doubles for Haar `u` restricted to odd residues. It transfers exactly to complete binary cylinders through `L`: labels with different effective counts cannot be equal, and equal effective counts give equal slopes on a cylinder, making endpoint equality constant on that cylinder.

**Replacing one arm and testing the family.** Use the disjoint trials of the [pure-tripling replacement](../pure-tripling-replacement-for-adjacent-survivors.md), shifted to start at `ceil(s/4)`. For clarity take `m=floor(ε₀ s^(1/3))` and block length `b=floor(s/(3m))` for a sufficiently small absolute `ε₀>0`. All block starts satisfy `s/4≤t≤3s/4` for large `s`. At a start let `x,y` be the two original states in order of increasing odd count, with original arm first at a tie, and write `y=3^h x+D`. The linked proof bounds the chance of either guard `h≤s^(2/3)`, `|D|/3^h≤exp(s^(2/3))` failing by `O(exp(−c s^(1/3)))` at every deterministic start. Given a guarded prefix, its trial fails to counted-merge `y` with `3^h x` by the block end with probability at most one half. These bounds hold at the shifted starts because they use only `t≤s`, the block length, and the unspent bits of the same shell. Accept the earliest guarded success. If `P_j` means the first `j` trials failed to qualify, then

```
Pr(P_j) ≤ 2^(−j) + O(j exp(−c s^(1/3))),        Σ_(j<m) sqrt(Pr(P_j)) = O(1).
```

The first inequality follows by separating guard failures from the event of `j` consecutive failures on guarded prefixes and conditioning at successive starts. The all-failure event is determined by time `s`. The linked prefix bound `Pr(E|A_k)≤C(t+1)Pr(E)` for every `t`-bit event, `t≤k/2`, therefore bounds its conditional probability by `O(exp(−c' s^(1/3)))`.

Fix an individual `t`-bit history. Write `v=v₂(x)`, `u=x/2^v` and `L=k−t−v`. The base `x` has odd stride in the free quotient, including when it came from `n+1`. On `v≤s`, conditioning on each fixed `v` makes `u` uniform on odd residues modulo `2^L`, and `L≥k−2s`. Thus the conditional probability, given the prefix, of `v≤s` and three or more family labels at step `L` is at most `C_p k^(−p)(1+h)^(3+2p)`. The discarded cases `v>s` have probability at most `2^(−s)` per start and are determined by at most `2s+1` bits. The prefix bound and a union bound make their conditional cost `O(exp(−c s))`.

For a trial indexed by `j` starting at `t`, retain the event `P_j` of reaching that trial. It is measurable before sampling the remaining bits. Drop the additional requirement that the trial itself succeed when bounding the probability of a bad family at this start. Each single original arm has binomial `(t,1/2)` odd count, so `Pr(h>z)≤4 exp(−z²/(2t))` and `E(1+h)^(2r)≤C_r(1+s)^r` for fixed `r=3+2p`. Cauchy–Schwarz and the sum of square roots above give unconditioned probability at most `C_p k^(−p) s^(3/2+p)` that the selected trial has three or more labels and `v≤s`. Divide by `Pr(A_k)∼κ/√k` from the linked replacement theorem to obtain the stated conditional cost. This ordering accommodates the selection using bits revealed after the trial start.

**Extracting the smaller pair.** On `A_k` the accepted exponent is positive. At global time `k`, the two actual states equal the endpoints at local time `L` of the family members `u,3^h u`, after removing `v` initial halvings from both. They differ, since the original traces are disjoint. With at most two labels in the family those two labels have different endpoints, and some consecutive members `3^(j−1)u,3^j u` have those two labels in either order. Choose the least such `j` and put `w=3^j u`, `a=t+v`. Because `u` is odd, `T(3^(j−1)u)=T(w+1)=(w+1)/2`. Since `L≥1`, `w,w+1` have the required unordered pair of states at time `L=k−a`.

At all candidate starts, require each arm's odd count to be at most `(1/2+η)t`. Failure costs `O(m exp(−c_η s))` before conditioning by the same binomial estimate. This is an `s`-bit event, so the linked prefix bound makes its conditional cost `O(exp(−c'_η s))` under `A_k`. Choose `η>0` with `1−(1/2+η)log₂3>1/8`, possible since `3^4<2^7`. On a fixed parity word with count `q`, its state at time `t` is `3^q times its initial seed / 2^t + B_t`, where `0≤B_t≤(3/2)^t−1` by the shortcut recursion. Thus `3^h x≤(n+1)3^q/2^t+(9/2)^t` with `q` the higher count. As `t≥s/4→∞` and `s=o(k)`, the strict exponent margin gives `3^h x≤2^(k−t/8)` for all sufficiently large `k`. Also `x≥2^(k−t)`. Therefore

```
k−t−v ≤ k' ≤ k−t/8−v.
```

Here the integer lower bound survives the floor in `k'`. Using `t≥s/4`, `v≤s` gives the claimed reduction in shell index. Adding `a` to the two ends of the child's clock interval gives `a+k'≥k` and `a+12k'≤12k`. Its two full observed state sets are subsets of the parent's two post-`k` sets in corresponding order. For any deterministic map, a meeting at clocks `i,j≤k` advances by `k−min(i,j)` common steps to another meeting at clocks `k` and `k+|i−j|` in some order. Both lie in `[k,2k]⊆[k,12k]`. Consequently `F_k⊆A_k` pointwise.

## Finite selection pilot

The [exploration](explore_selected_child_law.py) enumerates every adjacent pair in two shells. It uses the deterministic trial times `4,6,8,10`. Among parents in `A_k` it takes the first time and first ladder index that match both endpoints at `k` and satisfy the shifted-window inclusion. This finite rule tests endpoint equality directly. The asymptotic proof uses counted mergers, count guards and a growing schedule.

| Parent shell | Parents in `A_k` / all | Selected / parents in `A_k` | Selected parent misses / all parent `F_k` misses | Child `F_d` misses / selections | Child `F_d` misses / distinct children |
|---:|---:|---:|---:|---:|---:|
| 16 | 40,295 / 65,536 | 9,520 / 40,295 | 6 / 72 | 10 / 9,520 | 7 / 4,336 |
| 18 | 158,786 / 262,144 | 40,270 / 158,786 | 6 / 207 | 45 / 40,270 | 23 / 17,432 |

To compare like children, the script groups them by their own shell `d` and exact `3`-adic valuation. In each occupied group it computes the `F_d` fraction among **all** odd integers in that group and multiplies this fraction by the number of selections in the group. Summing gives reference counts of 12.30 and 48.95, respectively, for the observed 10 and 45. Restricting both counts and reference fractions to children in `A_d` gives reference counts of 14.77 and 60.30 for the same 10 of 8,893 and 45 of 38,247 surviving selections. Giving each distinct child unit weight gives reference counts of 5.59 and 20.83 for the observed 7 and 23. These are finite standardized counts. Both the parent selection rate and the number of parents selecting the same child affect the comparison.

The [receipt](explore_selected_child_law.json) gives the exact rational reference counts, the full table of incoming multiplicities, the individual strata and literal trajectory checks. In the node directory, `python3 explore_selected_child_law.py` regenerates the default receipt. For a separate census, use for example `python3 explore_selected_child_law.py --shells 20 --output shell20.json`. The script is an exploration outside CI.

## Scope

The estimate counts exceptional starting pairs. Bounding how often the selected smaller pairs land in `F_k'` requires their actual distribution, including multiplicities of their preimages. The pathwise implication alone supplies no bound for that distribution. For the controls `3x+d`, `d=5,7,13,61`, divisible and nondivisible seeds cannot meet, and the extraction identity relating `3^(j−1)u` to `3^j u+1` uses `d=1`. Novelty undetermined.
