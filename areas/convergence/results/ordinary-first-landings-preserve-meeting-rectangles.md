---
id: ordinary-first-landings-preserve-meeting-rectangles
kind: result
title: Ordinary first landings preserve two-clock meetings up to any prescribed power error
status: written
claim: >
  For the positive 3x+1 shortcut map, draw n uniformly from [2^k,2^(k+1)). For each fixed
  K≥10 and D>0 there is a fixed B such that, except with probability O(k^(−D)), the
  first entries of n and n+1 at or below floor(k^B) occur at gamma k+O(sqrt(k log k)),
  gamma=2 log(2)/log(4/3), and simultaneously on all two-clock rectangles with separate lower
  endpoints in [0,k] and upper endpoints in [10k,Kk], a meeting occurs exactly when the
  two actual landing states meet within their respective remaining shortcut clocks. The
  same error bound holds conditional on disjoint traces through k. The proof also gives
  rectangles starting up to gamma k−O(sqrt(k log k)) and ending from 2 gamma k+O(sqrt(k log k)).
authors:
  - Codex research team (GPT-6, directed by Santiago Armstrong)
depends_on: [pure-tripling-replacement-for-adjacent-survivors]
assumes: [shaik-2026-polylogarithmic-descent, leen-2026-synchronization-rates]
created: 2026-11-30
tags: [adjacent-orbits, coalescence, first-passage, conditioning, shortcut]
---

# Ordinary first landings preserve two-clock meetings up to any prescribed power error

## Statement

Use the positive `3x+1` shortcut map `T(x)=x/2` on even inputs and `T(x)=(3x+1)/2` on odd inputs. Sample `n` uniformly from the integers in `I_k=[2^k,2^(k+1))`; set `v₀=n` and `v₁=n+1`. Let `A_k` be the event that the traces of `v₀,v₁` at integer times `0,…,k` are disjoint, allowing different times on the two arms. Write `τ(v,Y)=min{j≥0:T^j(v)≤Y}` and use `∞` for a missed entrance.

Fix `K≥10` and `D>0`. There are fixed `B,C>0` and a single event of probability `1−O_{K,D}(k^(−D))` under both the shell law and its conditioning on `A_k`, on which the following assertions hold. Put

```
γ = 2 log(2)/log(4/3),       Y = floor(k^B),
ℓ = floor(γk−C sqrt(k log k)),       H = ceil(γk+C sqrt(k log k)).
```

Both first-entry times `τ_i=τ(v_i,Y)` lie in `[ℓ,H]`. Their landing values `y_i=T^{τ_i}(v_i)` lie in `(Y/2,Y]`. Simultaneously for **every** choice of four integer endpoints `0≤L_i≤ℓ` and `2H≤U_i≤Kk`, the following are equivalent:

1. `T^u(v₀)=T^v(v₁)` for some `L₀≤u≤U₀` and `L₁≤v≤U₁`.
2. `T^a(y₀)=T^b(y₁)` for some `0≤a≤U₀−τ₀` and `0≤b≤U₁−τ₁`.

Here `1<γ<5` (the upper bound follows from `4<(4/3)^5`). Thus the rectangles include all `L_i≤k` and `10k≤U_i≤Kk` for large `k`. Visits after the first landing can exceed `Y`. The two budgets are the actual residual times on each arm.

## Proof

**Locating the ordinary crossings.** Use natural logarithms except in `log₂`. Let `κ=1−H₂(log₃ 2)>0` from Shaik's preprint and put `Q=D+2`. Choose a fixed `A` with `κA−1/2>Q`, then a fixed `B>A+Q+4`. Set `a=floor(k^A)`. Corollary 1.2 gives, for each arm except on shell mass `O(k^(−Q))`, a witness `T^j(v_i)≤a` at `j=γk+O_A(sqrt(k log k))`. Indeed `(log v_i)^A≤k^A` for large `k`, and `log v_i=k log(2)+O(1)`. Passing from the shell of `n` to that of `n+1` adds at most one exceptional parent, of mass `2^(−k)`. [Source and version of the preprint](../../../sources/shaik-2026-polylogarithmic-descent.md)

To localize the first entrance at the fixed cutoff `Y`, use the construction in the proof of Shaik's Proposition 6.4. Fix `K₀=2`, take `N=Q+1` and the height sequence `R_k=k^(Q+1)`. Run it for each of the two deterministic terminal ranks `L⁻=floor(log₂Y)−2` and `L⁺=ceil(log₂Y)+4`. Both are bounded above and below by fixed positive multiples of `log(k+2)`. For each schedule, (6.24) bounds its shell failure probability by

```
O(sqrt(k log k/(L+1)) 2^(−κL) + k^(−N) + R_k^(−1)) = O(k^(−Q)).
```

On success, (6.31) gives a time `γk+O_{B,D}(sqrt(k log k))`. Equation (6.32) puts the final rank `q` in `[L−2,L]`. The direct-passage identity immediately following (6.32) identifies that time as the **first** visit at or below `2^q`, including the endpoint-halving case. The threshold for `L⁻` is below `Y`, and the threshold for `L⁺` exceeds `Y`. Monotonicity of the ordinary first entrance in its threshold brackets `τ(v_i,Y)` between the two witness times. Taking both schedules on both arms and increasing `C` puts every `τ_i` in `[ℓ,H]` and both witnesses at or below `a` at times at most `H`. A first downward crossing is an even halving from above `Y`, so its value exceeds `Y/2`. [Shaik, Proposition 6.4 and its proof, equations (6.24), (6.31)–(6.33)](https://shaikidris.github.io/polylog/paper/)

**Avoiding the future of small states before entrance.** Form the deterministic finite set

```
Z = {T^r(y) : 1≤y≤a, 0≤r≤floor(Kk)},       |Z| ≤ a (floor(Kk)+1).
```

Fix an arm `v∈{n,n+1}`, an integer `i≤Kk` with `i≥0`, and an integer `z∈Z`. If `i<τ(v,Y)` and `T^i(v)=z`, let `o` be the number of odd inputs on that prefix. Write `δ=Kk/(3Y)`. Multiplying the shortcut factors gives

```
z = v 3^o 2^(−i) exp(E),      0≤E≤δ,
```

since the odd correction at state `w>Y` contributes `log(1+1/(3w))≤1/(3Y)`. Both arms begin in `[2^k,2^(k+1)]`. For given `i,z`, all possible `3^o` therefore lie in an interval with endpoint ratio at most `2 exp(δ)<3` for large `k`. There is at most one exponent. The interval of possible `v` then has upper endpoint `z 2^i 3^(−o)` and lower endpoint equal to this times `exp(−δ)`. If it meets the shell its length is `O_K(2^k k/Y)`. The uniform law of either arm thus gives mass `O_K(2^(−k)+k/Y)` for this specified `i,z`. Summing over both arms, all `i` and all `z` shows that the probability of any pre-entrance state in `Z` through time `Kk` is

```
O_K(k^(A+2) 2^(−k) + k^(A+3)/Y) = O_{K,D}(k^(−Q)).
```

**Transporting an asynchronous contact.** Outside these exceptional sets every state of either arm at times `H,…,floor(Kk)` belongs to `Z`, since that arm visited `[1,a]` by `H`. Consider any contact in the original rectangle. If both arms are already past or at their own entrances this is a contact of the landing traces. Otherwise interchange the arms if necessary and write `i<τ₀`, `j` for the contact times. We have `j<H`, since the pre-entrance state of arm zero avoids `Z`. Advance both arms by `τ₀−i≤H`. The resulting equal value `y₀≤Y` occurs at times `τ₀` and `j+τ₀−i≤2H≤U₁`. At the second time arm one has already entered `[1,Y]`. Also `τ₀≤H≤U₀`. This gives the required landing contact. Conversely a landing contact shifts to original times `τ_i` plus the corresponding local clocks, so both times lie in the original rectangle because `L_i≤ℓ≤τ_i`. A single good event worked for all endpoints.

The unconditioned exceptional probability is `O_{K,D}(k^(−Q))`. The conditioning-mass argument in the pure-tripling node, using Leen's neighboring-pair theorem, gives `Pr(A_k)∼c₀/sqrt(k)` with `c₀>0`. Dividing the same exceptional mass by `Pr(A_k)` gives the claimed conditional bound. [Conditioning-mass proof](pure-tripling-replacement-for-adjacent-survivors.md) · [Leen source](../../../sources/leen-2026-synchronization-rates.md)

## Remarks

Write `r_k(12)` for the probability, given `A_k`, that the two traces through `12k` are disjoint. With error `O_D(k^(−D))`, it equals the probability of disjoint traces from `y₀,y₁` through their respective remaining times `12k−τ₀,12k−τ₁`, under the actual joint conditional law of `(y₀,τ₀,y₁,τ₁)`. A missed entrance through `12k` can be assigned a cemetery value in this expression. Both remaining times equal `(12−γ)k+O_D(sqrt(k log k))` on the good event. Estimating the joint mass of disjoint landing traces remains open.

At any integer `0≤m≤k/7`, the upper endpoint `12k+3m` fits `K=13`. Replacing either original lower endpoint `k−3m` by `k` leaves the meeting indicator unchanged on this same good event, simultaneously over all such `m`. This comparison keeps each upper deadline fixed.

The inputs concern the positive `3x+1` shortcut map. The controls `3x+5`, `3x+7`, `3x+13` and `3x+61` are outside the claim. Novelty undetermined.
