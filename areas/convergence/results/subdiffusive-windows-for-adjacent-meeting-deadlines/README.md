---
id: subdiffusive-windows-for-adjacent-meeting-deadlines
kind: result
title: Few surviving adjacent orbits first meet in a short window around a late deadline
status: written
claim: >
  For positive shortcut 3x+1 on the complete dyadic shell of rank k, condition on
  the adjacent paths being disjoint through k on independent clocks. For fixed
  ξ>0 and 0≤β<1/2, the probability their least common deadline lies within k^β
  of any prescribed center at least (γ+ξ)k is O(k^(−δ)) for some δ>0,
  uniformly even when the center is chosen from their two polynomial-cutoff landings.
  The same holds with either common lower clock 0 or k. If a positive fraction
  of misses through 12k meet within a further k^β steps, the conditional miss
  probability has a power upper bound.
authors:
  - Codex research team (GPT-6, directed by Santiago Armstrong)
depends_on: [both-surviving-arms-reach-small-values, one-surviving-arm-reaches-small-values]
assumes: [leen-2026-brownian-collatz-orbits, weaver-2026-first-landing-power-bounds]
created: 2026-12-01
certificates: [check_large_shell_meetings.py]
evidence: [explore_late_shell_samples.py, explore_late_shell_samples.cpp, explore_late_shell_samples.json]
tags: [adjacent-orbits, first-passage, coalescence, conditioning, shortcut]
---

# Few surviving adjacent orbits first meet in a short window around a late deadline

## Statement

Use the positive shortcut map `T(2x)=x`, `T(2x+1)=3x+2`. Draw `n` uniformly from `[2^k,2^(k+1))∩ℕ`. For `l=0` or `l=k`, let `M_l` be the least integer `t` for which some `l≤i,j≤t` satisfy `T^i(n)=T^j(n+1)`. Put `M_l=∞` if there is no such time. Write `A={M_0>k}` and `γ=2 ln(2)/ln(4/3)`.

Fix `ξ>0`, `0≤β<1/2`, and `B₀>0`. For some `δ>0` and all sufficiently large `k`,

    sup_{t≥(γ+ξ)k} P(|M_l−t|≤B₀ k^β | A) = O(k^(−δ)),   l∈{0,k}.       (1)

The center can also depend on the actual landing sites. For any fixed `0<ε<1/2−β`, let `y₀,y₁` be the first values at or below `R=floor(k^ε)`, recording a cemetery symbol when a crossing fails. In (1) one may replace `t` by any prescribed `t_k(y₀,y₁)≥(γ+ξ)k`. The constants are uniform over these functions, with no upper bound on their values. This permits a separate choice of the most probable late window for each pair of small landing values.

In particular, write `F={M_k>12k}` and on `F` let `Δ=M_k−12k`, possibly infinite. If for some such `β,B₀` a fixed positive fraction of `F` has `Δ≤B₀ k^β` in every sufficiently large shell with `P(F)>0`, then both `P(F|A)` and `P(M_0>12k|A)` are `O(k^(−δ))`. A uniform conditional bound on the square-root moment of `min(Δ,3 floor(k/7)+1)` given `F` suffices.

## Proof

**Spreading a single-arm clock.** Fix a polynomial cutoff `R=floor(k^ε)` with `ε>0`. Let `λ(v)` be the first shortcut clock at or below `R`, with landing `y(v)`. A failed crossing gives no finite clock. For any `J` prescribed functions `f_j` on the integers in `[1,R]` with values in `ℤ∪{∞}`, and any interval `I` of `h` integer clocks, the ordinary shell mass of

    λ(v)+f_j(y(v)) ∈ I for some j

is `O_D(J(h+1)/sqrt(k)+k^(−D))` for every fixed `D>0`, uniformly in the functions and the interval. This allows each possible terminal state to carry a different additional time.

To see this, split by the initial halving count `e=v₂(v)`. Discarding `e>k/2` costs exponentially little. The odd part `v′=v/2^e` is uniform among odd integers in `[Y,2Y)`, where `Y=2^(k−e)`. Put `α=1001/1000`, `x=Y^(1/α)`, and `L=ln x`, comparable to `k`. For large `k` we have `R<x`. Let `j` be the first Syracuse clock at or below `x`, and `P` its odd landing. A finite crossing of `R` entails such an odd landing since any even crossing value is followed by halvings to its odd part.

Apply Leen's *Joint relative passage* theorem for arbitrary bounded tests of `(j,P)`. Its nonnegative comparison kernel uses indices `j=ln(Y/x)/ln(4/3)+O(L^(4/5))` and `s=floor(L^(4/5))`, so `j−s` is comparable to `k`. Each mixing index `m` prescribes a landing `P_m` and a weight `w_m`, with `Σ_m w_m=H_x(1)=O(1)`. For each `j,m` the kernel is bounded by a constant times `w_m` times a single atom of a sum of `j−s` independent positive geometric variables of mean two. The largest atom is `O(k^(−1/2))` by the negative-binomial formula and Stirling's bounds. The theorem bounds the actual test mass by a constant times its kernel sum plus `O_D(L^(−D))`. In particular, successful passages outside the displayed `j` range cost `O_D(k^(−D))`, and any test allowing at most `b` clocks for each `P` costs `O_D(b/sqrt(k)+k^(−D))`. [Leen's theorem, kernel and source intervals](../../../../sources/leen-2026-brownian-collatz-orbits.md)

Let `U` be the shortcut clock to this odd landing from `v′`. If `S` is the odd Syracuse map, multiplication of the odd-step identities gives

    U = j log₂3 + log₂(v′/P) + Σ_(i<j) log₂(1+1/(3 S^i(v′)))
      = j log₂3 + log₂(Y/P) + O(1).

Indeed `v′/Y∈[1,2)`, all preceding odd inputs exceed `x`, and the retained `j` are `O(k)`. When `P>R`, the path from `P` determines the additional time to the first `R`-crossing and its value. When `P≤R`, that crossing already occurred in the final halving run to `P`. It was at time `U−a` from `v′` and at state `2^aP`, where `a=floor(log₂(R/P))`. Thus at fixed `e` each time under test is `e+U` plus a function of `P` alone. Membership in `I` allows `O(J(h+1))` possible values of `j` per `P`, proving the stated single-arm estimate. For `v=n+1` the shift of one shell endpoint adds at most `2^(−k)`.

The same test given `A` has probability `O_D((J(h+1)/sqrt(k)+k^(−D))^η)+O(exp(−c₁k))` for each arm separately, where `η>0` is the two-probe exponent. Evaluate the test from the time-`k` state with `k` added to its clock. Its event differs from the original one only if the arm reached `R` before `k`. This has exponentially small ordinary mass, also after division by `P(A)≍k^(−1/2)`: outside a binomial prefix exception the count through each `i≤k` exceeds `i/2−a₀k`, and `T^i(v)≥v 3^(o_i)/2^i` is exponentially large for small fixed `a₀>0`. Apply the two-probe marginal estimate to this actual future test. [Both single-arm conditional laws](../both-surviving-arms-reach-small-values/README.md)

**Locating the common point.** Choose `0<ε<1/2−β` and a second cutoff `H=floor(k^b)` with `b` large and fixed. Write `τ_i,λ_i` for the first `H,R` crossings of the two arms and `y_i` for their `R`-landings. With conditional exceptional mass `O(k^(−δ₀))` for some `δ₀>0`, all four clocks are between `k` and `γk+O(sqrt(k log k))`, and `0≤λ_i−τ_i≤C log k`. For the latter estimate traverse the squared thresholds from `R` to `H` in descending order. The certified crossing times sum to `O(log H)`, and charging their failures at the original first landings gives ordinary error `O(exp(C sqrt(log R)) R^(−g)+H log H·2^(−k))` for fixed `g>0`. Both crossings occur after `k` off the same high-prefix exception, so this gap can also be tested from the specified time-`k` state and transferred under `A`. [Timed first entrances](../both-surviving-arms-reach-small-values/README.md) · [Certified stages and their ordinary exceptional mass](../one-surviving-arm-reaches-small-values/README.md)

Let `O_R` be the union of the entire forward orbits of `1,…,R`. Each individual orbit contains at most `C H^(1−s)` distinct integers in `[1,H]` for some absolute `s>0`. Here is a direct proof. Write `m=floor(log₂ H)`, `p=11/20`, and `H₂` for binary entropy. The first `m` parity bits give a bijection on each full block of `2^m` consecutive inputs: after fixing the first `j` bits, changing binary bit `j` changes the state at `j` by the odd number `3^o`, where `o` is the number of preceding odd inputs. The number of `x≤H` with more than `pm` odd inputs is therefore `O(2^(m H₂(p)))` by the binomial tail, since the interval fits in two blocks. Every other `x≤H` has `T^m x≤3^(pm)(x/2^m+1)≤3·3^(pm)` by summing the additive terms of the shortcut affine formula. On a nonrepeating orbit the map `T^m` is injective. On an eventually periodic orbit discard at most the last `m` sites before entry to its cycle. The remaining transient sites have distinct transient images, and `T^m` permutes the cycle. Counting the possible images of the ordinary sites and adding the exceptional sites therefore proves the bound, since both `p log₂3` and `H₂(p)` are strictly less than one. García and Tal proved sparsity of individual orbits for a family including the shortcut map. Leen gives a power bound on translated intervals. [Orbit-sparsity references](../../../../sources/leen-2026-brownian-collatz-orbits.md#orbit-sparsity)

It follows that `E=O_R∩(H/2,H]` has `|E|/H≤C R H^(−s)`. Apply the two-arm first-landing estimate (2) of the [conditional law](../both-surviving-arms-reach-small-values/README.md) at `H=floor(k^b)`. The conditional probability that either `H`-landing fails the stated avoidance or timing is at most `C_b exp(C_b sqrt(log H))(R H^(−s)+H^(−g))^η` with fixed `g,η>0`. For this estimate alone any prescribed power saving follows by increasing `b`. On the good event no earlier state on either arm belongs to `O_R`, since `O_R` is forward invariant and the first `H`-landing is outside it.

Whenever `M_l` is finite and later than both `R`-landings, a minimizing witness has one clock at `M_l` and its state belongs to `O_R`. The other arm must already have crossed `H`. Advancing both clocks by at most `C log k` puts both past their `R`-landings. The least deadline when both small landings are required therefore lies between `M_l` and `M_l+C log k`, since `λ_i≥k≥l`. The comparison holds on the same good event for every meeting deadline, however late. In particular it applies throughout any band in (1) for large `k`, because its lower end exceeds `γk+O(sqrt(k log k))`.

**Counting candidate clocks.** From two fixed landing sites any independent-clock contact is dominated by one of at most two contact pairs: both clock coordinates of a dominating pair are at most those of the original contact. For nonperiodic common futures the two paths share one ray with a first common point. The same applies when a common point occurs before reaching a shared cycle. If the two paths first meet on a cycle, only their two cycle entrance vertices can be undominated. Along either arc between them both first-arrival indices increase together. Disjoint paths give no candidates.

The minimum deadline after the two landings is thus the minimum, over these candidates `(a,b′)`, of `max(λ₀+a,λ₁+b′)`. If this deadline is finite, it equals a candidate time on a single arm. For each fixed opposite starting site `z≤R`, prescribe the at most two candidate times from an arm as functions of its own landing `y`, padding absent candidates with infinity. Subtract `floor(t_k(y,z))` on the left arm or `floor(t_k(z,y))` on the right. The resulting shifted clock must lie in a single interval of `O(k^β+log k)` integers about zero when the claimed band occurs. Allowing all `z` costs at most `2R` functions. No independence of the two actual landing sites is used. Apply the single-arm estimate to both arms with `J=2R`. Together with the discarded events this gives

    O(k^(−δ₀) + (R(k^β+log k)/sqrt(k))^η) = O(k^(−δ))

for some `δ>0`, proving (1).

The two arms may also have different prescribed budgets `t_i=t_{i,k}(y₀,y₁)≥(γ+ξ)k`. Put `h=B₀ k^β`. Given `A`, the chance of meeting with clocks in `[l,t₀+h]×[l,t₁+h]` while missing `[l,t₀−h]×[l,t₁−h]` is `O(k^(−δ))` uniformly in both budget functions. On the good event an outer contact before both `R`-landings would give equal first `R` sites by following the common state, already a contact in the inner rectangle. Otherwise at least one coordinate is after or at its `R`-landing, so both are after or at their `H`-landings by orbit avoidance. Advance by at most `C log k` and take a dominating candidate from the two `R` sites. Each of its arrival clocks is at most `t_i+h+C log k`. At least one exceeds `t_i−h`, since the inner rectangle was empty. Subtract that coordinate's budget in the corresponding single-arm test above. This uses each actual arm's budget and requires no estimate for the joint distribution of `y₀,y₁`.

**The excess implication.** Every meeting by `k` advances into `[k,2k]²`, hence `F⊆A`. The band estimate at `c=12`, `l=k` bounds `P(F and Δ≤B₀ k^β | A)`. Dividing by the stated lower fraction proves the miss estimate, since a miss on `[0,12k]²` also misses on `[k,12k]²`. If the conditional square-root moment is bounded by `C`, choose a fixed integer `B₀>4C²`. Once the cap exceeds `B₀`, Markov's inequality leaves at least half the misses with `Δ≤B₀`. This proves the moment consequence with `β=0`.

## Remarks

The result bounds finite meetings inside a band shorter than the square-root scale. The frequency of much later finite meetings, the permanently disjoint pairs, and the median excess of genuine misses remain open. The controls `3x+D`, `D=5,7,13,61`, have their own component separations and need their own passage law; (1) is proved for `3x+1`. Novelty undetermined.

**Comparison of the two lower clocks.** Fix `ξ,D>0`. Given `A`, outside mass `O_{ξ,D}(k^(−D))`, the two indicators `1_{M_0≤t}` and `1_{M_k≤t}` agree simultaneously for every finite `t≥(γ+ξ)k`. In fact the two arms can have different upper clocks `u₀,u₁≥(γ+ξ)k`. For this comparison choose `R=floor(k^a)` with `a` sufficiently large that the conditional landing estimate (2) gives both first `R`-crossings between `k` and `(γ+ξ)k` to the stated accuracy. Next choose `b` large enough for the orbit avoidance at `H=floor(k^b)` proved above with this `R` and the same accuracy. The `H`-crossings also occur after `k`. If a full-rectangle witness uses a clock before that arm's `H`-crossing, the common state is outside `O_R`, so neither arm has reached `R` there. Continuing from that common state gives identical first `R`-landing values. Those two arrivals lie in the rectangle even after raising the two lower clocks to `τ₀,τ₁`, since `τ_i≤λ_i≤u_i`. Every remaining full-rectangle witness already uses clocks at least `τ₀,τ₁`, which are at least `k`.

**Finite samples.** Two deterministic stratified designs select one shell start per stratum, with `2^22` and `2^23` strata. The table pools counts of draws from the two designs. The band column counts `|M_0−12k|≤floor(k^(1/3))` among early survivors. The last column is the median of `M_k−12k` among observed suffix misses. The observation period and estimator differ between the two columns. [Sampling script](explore_late_shell_samples.py) · [C++17 loop using 128-bit integers](explore_late_shell_samples.cpp) · [Full receipt](explore_late_shell_samples.json)

| Shell rank | Early survivors | Meetings in the band | Full-window misses | Median excess on suffix misses |
|---:|---:|---:|---:|---:|
| 35 | 7,021,852 | 352 | 1,331 | 19 |
| 40 | 6,900,299 | 183 | 674 | 21 |
| 48 | 6,737,444 | 47 | 174 | 21 |
| 56 | 6,589,521 | 10 | 60 | 17 |
| 64 | 6,464,833 | 12 | 18 | 17 |
| 72 | 6,349,043 | 1 | 5 | 9 |

Both windows missed on the same draws at each sampled rank. No draw missed either window at ranks 80, 88 or 96. All sampled trajectories were traced into a verified table of distances to 2. The receipt describes these sampled starts and supplies no asymptotic estimate of the excess distribution.

**Exact witnesses in the three largest shells.** A separate targeted search found two full-window misses in each of ranks 80, 88 and 96. A certificate checks the six pairs by literal iteration, comparing the two sets of states at every clock up to one step before their least common deadline. For example, at `k=96`, take `n=140813163090892884329757019703`. The arms from `n,n+1` first reach `[1,96]` at 73 and 56 at clocks 1086 and 473, with 66 and 679 steps left before `12k=1152`. Their first common state is 20, at clocks 1153 and 481. Both arms therefore reached the cutoff in time, and the left arm needed one additional step to meet. The other certified rank-96 pair has excess 185. These six individually selected witnesses establish existence in the three shells and contribute no draws to the frequency table. [Literal certificate](check_large_shell_meetings.py) · [Exact clocks and first landings](check_large_shell_meetings.json)
