---
id: summable-defect-intershell-meeting-inequality
kind: result
title: A summable representation error and a decaying transfer bound for adjacent meeting failures
status: written
claim: >
  For adjacent positive 3x+1 shortcut trajectories on a uniform binary shell of index k,
  every surviving pair outside an event of probability O(k^(-1−η)) has a randomized
  smaller adjacent representative with the same two endpoints at the matched deadline.
  For a representative in shell k−m, its unconditional mass on any prescribed subset
  is at most C exp(−c m^(1/3)) times that subset's uniform shell probability. A miss in
  the parent window [k,12k] forces a child miss in [k−m−3m,12(k−m)+3m]. This yields
  a sufficient contraction criterion for summability of the actual two-clock misses. Every
  summable majorant valid for arbitrary lower-shell subsets has total mass at least one.
authors:
  - Codex research team (GPT-6, directed by Santiago Armstrong)
created: 2026-11-30
depends_on: [randomized-smaller-representative-shell-mass, finite-mean-first-triple-merger]
assumes: [leen-2026-synchronization-rates]
tags: [adjacent-orbits, coalescence, recursion, shortcut, summability]
---

# A summable representation error and a decaying transfer bound for adjacent meeting failures

## Statement

Let `T` be the positive `3x+1` shortcut, halving an even input and mapping an odd input `v` to `(3v+1)/2`. Write `I_k=[2^k,2^(k+1))∩ℤ`, and use `P_k` for uniform `n∈I_k` together with the independent auxiliary digits used below. The two state sets come from `n,n+1`, with independent choices of observation time on the two arms. Let `A_k` denote disjointness on `[0,k]`, `F_k` disjointness on `[k,12k]`, and `G_(d,b)` disjointness on `[d−b,12d+b]` for a child pair in `I_d`, where times are integers and `0≤b≤d`. Write `r_k=P_k(F_k)`. Then `F_k⊆A_k`: a meeting at times `i,j≤k` advances to times `k,k+|i−j|` in some order.

There are absolute constants `c,C,η>0`, `k₀≥1`, and one randomized rule for all `k≥k₀`. It returns an integer `w` or a failure symbol. Put `μ_k(E)=P_k(the rule returns an integer in E)`. Its properties are

1. `P_k(A_k and failure)≤C k^(−1−η)`. The rule returns failure outside `A_k`. The bound is an **unconditional shell mass**.
2. On success, let `d=floor(log₂ w)` and `m=k−d`. There is a time `4m≤t≤9m`, with `1≤m≤k/8`, such that `{T^(k−t)(w),T^(k−t)(w+1)}={T^k(n),T^k(n+1)}`. Each pair has two distinct endpoints here. Parent membership in `F_k` implies child membership in `G_(d,3m)`.
3. There are nonnegative `K_m≤C exp(−c m^(1/3))` such that for **every** `m≥1` and every set `E⊆I_(k−m)` with `k−m≥0`, `μ_k(E)≤K_m P_(k−m)(E)`. The kernel does not depend on `k` or the prescribed sets.

Consequently the actual probabilities satisfy

```
r_k ≤ C k^(−1−η) + Σ_(1≤m≤k/8) μ_k(G_(k−m,3m))
    ≤ C k^(−1−η) + Σ_(1≤m≤k/8) K_m P_(k−m)(G_(k−m,3m)).
```

The first term is summable and the comparison kernel has every fixed polynomial moment. Every summable nonnegative kernel satisfying property 3 for this rule has `Σ_m K_m≥1`. The mass required for contraction on the meeting target is specified below.

## Proof

**Trials on increasing time intervals.** For an integer `j≥j₀` define `u_j=2j³`, `L_j=(j+1)³−j³`, and `t_j=u_j+L_j`. The interval from `u_j` to `t_j` prepares the two original trajectories. The following `L_j` steps test the candidate, ending at `u_(j+1)`. Use only complete trials with `u_(j+1)≤k/2`. The fixed `j₀` is sufficiently large and independent of `k`. In every trial draw a fresh sequence of independent digits uniform in `{−2,0,2}`. For each individual arm the shortcut parity word is uniform on binary words up to the available number of bits. All original test decisions through time `a` use only `n mod 2^a` and previously used digits, also when `n+1` is the upper shell endpoint.

Use the [randomized representative construction](randomized-smaller-representative-shell-mass.md). At a trial start `t=t_j`, let `x,y` be the lower- and higher-count original endpoints, breaking a tie by putting the `n` arm first, and write `y=3^h x+D` with count gap `h`. Set `q_0=x` and `q_i=3q_(i−1)+δ_i` up to `i=h`. When `x` is odd, each `q_i` is odd and `T(q_(i−1))=T(3q_(i−1)+1)`. The ladder uses all consecutive integers between `3q_(i−1)+1` and `q_i`, with formal starting count `i`. The two states identified after one step have equal formal counts then. Family size is `O(1+h)` and all pairwise canonical offsets, divided by three to the starting count gap, have absolute value at most seven, as in the linked construction. Each prospective smaller edge endpoint of index `i≥1` satisfies `|w−3^i x|≤3^i`.

Write the state on either original arm started at `v=n` or `n+1` after `a` steps as `3^q v/2^a+B_a`, where `q` is its count and `B_a≥0`. Choose a small fixed `λ>0` and `H_j=λ j²`. The preparation entrance guard requires both `B_(u_j)≤exp(H_j)`. At `t` require both counts within `H_j` of `t/2` and `|D|/3^h≤exp(H_j)`; thus `h≤2H_j`. Failure of any of these guards at this specified trial has unconditional probability `O(exp(−cj))`. Indeed the binomial count tails have exponent of order `H_j²/t`, and both intercepts and the normalized offset have uniformly bounded square-root moments by the estimates in the linked construction. All these guards depend only on the revealed prefix.

A trial qualifies if these guards hold, both intercepts at `t` are at most a fixed `R`, `x` is odd, and `q_h,y` have the same endpoint and additional odd count by the test end. Given a guarded preparation entrance, each arm has `E sqrt(B_t)≤ρ^L_j exp(H_j/2)+C` with `ρ=(1+sqrt(3))/(2sqrt(2))<1`, using its one-step intercept recursion. Choose `λ` small and `R` large to make the chance of either missing the bound `R` at most `1/8`. Given the prefix at `t`, the parity of the lower-count arm is fair. With the test-start guards and digits fixed, `q_h` is Haar on the available residues and the signed translate `D−(q_h−3^h x)` has logarithmic size `O(1+H_j)`. The uniform translate bound gives test-merger failure probability `O(sqrt((1+H_j)/L_j))≤1/4` by choosing `λ` sufficiently small and then `j₀` sufficiently large. This calculation precedes the restriction that `x` is odd. [Leen's uniform signed-translate bound](../../../sources/leen-2026-synchronization-rates.md)

Let `D_j` denote that no prior trial qualified, starting with `D_(j₀)` certain. This event is known at `u_j`. Separate the unconditional ordinary guard failure from the three additional requirements. Conditioning first at `u_j` for intercept preparation and then at `t` for parity and coupling gives

```
P(D_(j+1)) ≤ (1/8+1/2+1/4) P(D_j) + C exp(−cj).
```

Iterating gives `P(D_j)≤C' exp(−c'j)`. This holds on uniform binary residues, including any complete shell with enough bits for the trials in question. The probability of exhausting all complete trials without qualification is `O(exp(−c k^(1/3)))`, since the last index is of order `k^(1/3)`.

**Keeping the first qualified family.** Starting from the first qualifying trial, inspect the labels of the whole family at the common local time `k−t`. Report failure if there are at least three distinct labels. To charge this event at a given `j`, retain `D_j` and the start count guard and drop all conditions involving the fresh test bits. Conditional on the time-`t` prefix and the digits for this trial, `x` covers all residues modulo `2^(k−t)` with equal probability by its odd slope on the original cylinder. For each fixed triple of family members, the [affine triple moment](finite-mean-first-triple-merger/README.md) with `p=1+η>1` gives probability of three distinct labels at most `C(1+h)^(2p)(k−t)^(−p)`. This is an exact finite-residue event: on each local length-`k−t` cylinder equal formal counts give equal slopes, so equality of the endpoints with those counts is constant there. Absorption preserves counted equality. These bounds can be applied before testing oddness. With `O((1+h)^3)` triples and `k−t≥k/2`, the total charged probability is at most

```
C k^(−p) Σ_(j≥j₀) (1+2H_j)^(3+2p) P(D_j) ≤ C' k^(−p).
```

On `A_k` the original endpoints at `k` are different. The qualified test identifies `q_h` with the higher-count original arm, and `x` is the other actual arm. When the family has at most two labels, some adjacent edge therefore has the two distinct original endpoints by local time `k−t`. Take its first occurrence by increasing segment index and edge position. The case `h=0` cannot qualify on `A_k`, since qualification there already identifies the two original arms. These steps prove the failure bound.

**Shell and time bounds.** Let `a` be the lower-arm count at `t` and `v` its original seed. On each returned edge of index `i`, `|a−t/2|≤H_j`, `i≤2H_j`, `x=3^a v/2^t+B_t`, `0≤B_t≤R`, and `2^k≤v≤2^(k+1)`. Also `x≥2^(k−t)` and `|w−3^i x|≤3^i`. Taking binary logarithms including the integer shell rounding gives, with `g=1−(log₂3)/2`,

```
m = g t + O(1+H_j),                 1/9 < g < 1/4.
```

Since `H_j/t→0`, enlarging `j₀` makes `4m≤t≤9m` simultaneously at every candidate index. Each returned `m≥1`, and `t≤k/2` gives `m≤k/8`. The shifted observation window is admissible because `d−3m=k−4m≥k−t` and `12d+3m=12k−9m≤12k−t`. The matched endpoints at local time `k−t` evolve together pathwise in their matching order. This proves the padded-window implication.

**Counting the parents of one specified child.** Fix `k,t=t_j,i,w∈I_d` consistent with the shell and time bounds. Given an original integer `n`, write `q_(i−1)=3^(i−1)x+S_(i−1)`. Balanced ternary makes `S_(i−1)` uniform on `3^(i−1)` even shifts. The smaller endpoint equals `3^i x+3S_(i−1)+b` for one of `b∈{−2,−1,0,1}`. Thus a candidate has current-digit probability at most `4·3^(1−i)`, independently of the digits of previous trials. Acceptance and edge selection can be dropped for this upper bound.

There are at most three integer possibilities for `x`, since `|x−w/3^i|≤1`. For each such `x` and each arm choice, the exponent in `x=3^a v/2^t+B_t` is unique if it exists: the interval of possible values of `3^a` has endpoint ratio at most `2x/(x−R)<3` for large `k`. The candidate parents lie in an interval for `v` of length `I=R 2^t/3^a≤R 2^(k+1)/(x−R)`, shifted down by one for `n` when `v=n+1`. The count guard gives `I≥2^(t/8)` by increasing `j₀`, since `g>1/8` (equivalently `3^4<2^7`). This is the length of the full inverse interval before intersecting it with the shell.

Put `z=floor(t/10)` and `l=floor((z/2)^(1/3))`. Then `u_l≤z` and `l` is of order `j`. For large `j`, reaching trial `j` requires `D_l`. The finitely many smaller indices can be included by increasing the absolute constant below. The event `D_l` is periodic in `n` modulo `2^z` for fixed preceding auxiliary digits, as every earlier trial ends by `u_l`. Over one complete period, averaging these digits yields at most `C 2^z exp(−cl)` eligible parents. Cover the full inverse interval by at most `I/2^z+2` aligned complete periods and drop its intersection with the parent shell. Since `I≥2^z`, its expected count of eligible parents is at most `C I exp(−c'j)`. This estimate uses a separate independent digit sequence at the current trial. One can therefore multiply it by the current-digit bound at fixed `n`, allowing both arms and all three possible `x`. Since `w≤3^i(x+1)`, division by `2^k` gives

```
P_k(return w with fixed j,i) ≤ C exp(−cj)/w.
```

For `4m≤t_j≤9m`, we have `j` of order `m^(1/3)`. There are `O(1+m^(1/3))` possible indices `j` and `O(1+m^(2/3))` possible indices `i` for each. Absorbing these powers into a smaller exponential constant gives `μ_k({w})≤C exp(−c m^(1/3))/w`. Summing over `w∈E⊆I_d` gives the stated kernel since `1/w≤2^(−d)`. This proves the inequalities for `r_k` by splitting according to success and using the padded-window implication.

**Why the comparison for arbitrary sets has mass at least one.** Write `a_k=P_k(A_k)`. Under Haar binary input let `q_L` be the probability that the adjacent pair has had no equal-time, equal-count merger through `L`. Leen gives `q_L∼κ/√L`, and exact parity cylinders give the same probability on `I_d` for `L≤d`. The [early survival estimate](pure-tripling-replacement-for-adjacent-survivors.md) gives `a_k∼κ/√k` with the same `κ>0`. [Leen's counted-merger asymptotic](../../../sources/leen-2026-synchronization-rates.md)

At a returned child the endpoints differ at local time `k−t`. They therefore could not have counted-merged earlier. For `m≤k/8`, set `d=k−m`, `L=max(floor(d/2),d−8m)`, and let `W_L` mean counted nonmerger through `L` in this child shell. Then `L≤k−t` by `t≤k/2` and `t≤9m`; also `L≤d`. Each returned child belongs to `W_L`. Its uniform shell probability is `q_L`. Hence

```
a_k−C k^(−1−η) ≤ μ_k(all children) ≤ Σ_(1≤m≤k/8) K_m q_L.
```

For fixed `m`, `q_L/a_k→1`. Throughout the sum this ratio is bounded by an absolute constant since `L≥7k/16−1`. Divide by `a_k` and apply dominated convergence to obtain `1≤Σ_m K_m` for every summable kernel that bounds the returned mass of arbitrary sets.

The actual law nearly preserves the amount of early survival as well. Since `A_d⊆W_L`, the returned mass in `I_d` outside `A_d` is bounded by `K_m(q_L−a_d)`. For fixed `m`, this difference divided by `a_k` tends to zero, with the same domination. Summing over `m` shows that a fraction tending to one of returned children lies in its own early survival set. For a column version put `μ_k=0` when `k<k₀`, and write `a_d θ_d^A=Σ_(1≤m≤d/7) μ_(d+m)(A_d)`, assigning `θ_d^A=0` if `a_d=0`. Then

```
(Σ_(d≤N) a_d θ_d^A)/(Σ_(d≤N) a_d) → 1.
```

Indeed the mass from `k≤N` with early-surviving children is asymptotic to `Σ_(k≤N) a_k`, which diverges. The extra terms in the column sum have `k>N`, `d=k−m≤N`, and `d≥7k/8`. For each `m` there are at most `m` such `k`, and `a_d≤C/√N` throughout. Their total is `O(N^(−1/2) Σ_m mK_m)` using the kernel already constructed above.

## What would give contraction

Use `μ_k=0` for the finitely many `k<k₀`. For each `d` with `r_d>0`, let

```
θ_d = (1/r_d) Σ_(m≥1, m≤(d+m)/8) μ_(d+m)(G_(d,3m)).
```

Set `θ_d=0` when `r_d=0`, since every numerator term then vanishes. This quantity counts the incoming mass on the padded target over all possible parent shells. The comparison kernel gives an explicit upper bound in terms of tests on uniform child shells:

```
θ_d ≤ Σ_(1≤m≤d/7) K_m P_d(G_(d,3m) | F_d)          (r_d>0).
```

If `limsup_(d→∞) θ_d<1`, then `Σ_k r_k<∞`. Indeed sum the first inequality over `k≤N`, change variables to `d=k−m`, and enlarge each nonnegative inner sum to its full range. The summable defects and the finitely many initial shells cost `O(1)`. Every sufficiently large `r_d` on the right has coefficient at most a constant strictly below one and can be absorbed. The same hypothesis gives `Σ_k k^γ r_k<∞` for every `0≤γ<η`. The defects stay summable after weighting. The added column coefficient from replacing `d^γ` by `(d+m)^γ` is at most `Σ_m K_m ((1+m/d)^γ−1)=o(1)` by dominated convergence using the stretched-exponential kernel.

Conversely, divergence of `Σ_k r_k` would force `liminf_(N→∞) (Σ_(d≤N) r_d θ_d)/(Σ_(d≤N) r_d)≥1` by the same finite-sum inequality. Bounding `θ_d` is a question about where the returned pairs lie relative to the actual extra time to a two-clock meeting. The arbitrary-set comparison necessarily has total mass at least one. Its restriction to these padded misses could have a smaller incoming coefficient. A strict bound for that coefficient remains open.

## Scope

The exception estimate concerns the representation step. It leaves possible misses among the represented children in the displayed recurrence. The branch identity for adjacent links and the translate and triple inputs use `3x+1`; the result makes no assertion for `3x+d` at `d=5,7,13,61`. Novelty undetermined.
