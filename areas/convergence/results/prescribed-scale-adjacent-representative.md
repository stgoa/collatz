---
id: prescribed-scale-adjacent-representative
kind: result
title: Bisection finds a smaller adjacent representative at a prescribed shell loss
status: written
claim: >
  For adjacent positive 3x+1 shortcut trajectories on a uniform shell of index k,
  conditional on all-clock disjointness through k, a randomized rule started at any
  sufficiently large s≤k/4 returns a smaller adjacent pair matching both states at
  the shifted horizon except with probability at most C((s/k)^(p−1/2)+exp(−c s^(1/3))),
  for some absolute p>1. Its shell loss is between s/9 and s/2. The lower-shell
  window extends at both ends by three times that loss when testing a parent miss
  in [k,12k]. Any sublinear power s=k^β, 0<β<1, allows a power-saving failure rate.
authors:
  - Codex research team (GPT-6, directed by Santiago Armstrong)
created: 2026-11-30
depends_on: [finite-mean-first-triple-merger, randomized-smaller-representative-shell-mass]
assumes: [leen-2026-synchronization-rates]
tags: [coalescence, adjacent-orbits, shortcut, conditioning, recursion]
---

# Bisection finds a smaller adjacent representative at a prescribed shell loss

## Statement

Use the positive `3x+1` shortcut map, halving even inputs and sending an odd `z` to `(3z+1)/2`. Take `n` uniformly in `I_k=[2^k,2^(k+1))∩ℤ`. Let `A_k` denote disjointness of the two traces from `n,n+1` at all pairs of times in `[0,k]`. Let `F_k` test disjointness of their state sets at times `[k,12k]`. All clocks count shortcut steps and intervals include both ends. Auxiliary random digits below are independent of `n`.

There are absolute `p>1`, `c,C>0` and `s₀` such that, given any integers `s₀≤s≤k/4`, the rule fails with conditional probability at most

```
P(failure | A_k) ≤ C ((s/k)^(p−1/2) + exp(−c s^(1/3))).
```

On success it selects a time `s≤t≤2s` and an adjacent integer pair `w,w+1`. Writing `d=floor(log₂ w)`, `m=k−d`, it certifies

```
{T^(k−t)(w), T^(k−t)(w+1)} = {T^k(n), T^k(n+1)},
4m ≤ t ≤ 9m,                       t+[d−3m,12d+3m] ⊆ [k,12k].
```

The matched endpoints are distinct on `A_k`. Thus `s/9≤m≤s/2`. When the parent belongs to `F_k`, the child has disjoint traces on the padded window `[d−3m,12d+3m]`, also allowing different times on the two arms. For `s=floor(k^β)` with fixed `0<β<1`, the conditional error is `O(k^(−(1−β)(p−1/2)))`. For `s=floor(a k)` with fixed `0<a≤1/4`, the limiting upper bound is `C a^(p−1/2)`. In particular one can prescribe an arbitrarily high fixed confidence and still lower the shell index by a fixed positive fraction.

## Proof

**Preparing the trials.** Use the randomized family from the [shell-mass result](randomized-smaller-representative-shell-mass.md). For sufficiently small absolute `e₀>0`, put `J=floor(e₀ s^(1/3))` and `B=floor(s/(2J))`. Beginning at `s`, take `J` disjoint periods each consisting of `B` steps of preparation and `B` steps of testing. Write `t` for a test start and `H=s^(2/3)`. In particular `s≤t≤2s` and all tests finish by `2s`.

At each test start order the actual states `x,y` by increasing previous odd-input count, with the original `n` first at a tie. On a fixed residue `n mod 2^t`, the nonnegative count gap `h` and signed integer `D` in `y=3^h x+D` are fixed. Draw fresh independent digits `δ_i` uniform on `{−2,0,2}` and put `q_0=x, q_i=3q_(i−1)+δ_i=3^i x+S_i` for `1≤i≤h`.

We recall the trial estimates to specify all conditioning. For an arm starting from `v=n` or `n+1`, write its state on any fixed word of length `r` as `3^a v/2^r+B_r`, where `a` is the odd count and `B_r≥0` the intercept. Require both intercepts at the preparation entrance to be at most `exp(H)` and, at the test start, the two counts to lie within `H` of `t/2` and `|D|/3^h≤exp(H)`. At every deterministic period the probability of violating one of these requirements is `O(exp(−c s^(1/3)))`: the counts have binomial tails and the intercepts and normalized offset have uniformly bounded square-root moment by the linked proof. This applies to the translated arm including the shell endpoint.

A qualifying trial also requires both test-start intercepts at most an absolute constant `R`, odd `x`, and counted merger of `y,q_h` by the end of the test. Here counted merger means equality of endpoints and of additional odd-input counts from the test start. From a guarded preparation entrance the fresh bits of either arm give `E sqrt(B_t)≤ρ^B exp(H/2)+C`, with `ρ=(1+√3)/(2√2)<1`. Taking `e₀` small and `R` large makes the chance of either intercept exceeding `R` at most `1/8`. Given the test-start residue, the parity of `x` is fair because the state is affine with odd slope in the remaining binary quotient. For fixed current digits and a guarded test-start residue, `q_h` is likewise uniform on the remaining binary residues, and `y−q_h=D−S_h` has `1+log(1+|D−S_h|)=O(H)`. The uniform signed-translate bound gives probability at most `1/4` of no counted merger by `B` steps on taking `e₀` sufficiently small. This estimate is applied before requiring odd `x`. A union bound costs at most `1/8+1/2+1/4=7/8` on a guarded preparation entrance for the three additional requirements to fail while the ordinary test-start guards hold. [Exact cylinders and uniform translate bounds](../../../sources/leen-2026-synchronization-rates.md)

Let `W_r` mean failure of counted merger of the original adjacent pair by `r`. Its complete-residue mass is `O((1+r)^(−1/2))` for `r≤k` by Leen's adjacent tail. Put `D_j=W_s∩{the first j trials did not qualify}`, so `A_k⊆W_s` and `D_j` is known at the next preparation entrance. Iterating the preceding conditional comparison and adding the unconditional ordinary guard exception each time gives

```
P(D_j) ≤ C s^(−1/2) (7/8)^j + C exp(−c s^(1/3)).
```

With starting mass one instead, the same recursion bounds the unconditioned probability of no qualification by `O(exp(−c s^(1/3)))`. This last event is determined by the first `2s` binary digits and the independent auxiliary digits. The all-prefix inequality `P(E|A_k)≤C(1+2s)P(E)` holds for such events since `2s≤k/2`, also after averaging over fixed auxiliary digits. Consequently the conditional probability of no qualification is `O(exp(−c' s^(1/3)))`. [Prefix comparison under survival](pure-tripling-replacement-for-adjacent-survivors.md)

**Comparing only the necessary triples.** On each time-`t` residue and fixed current digits, list `x` first with formal starting count zero. In order `i=1,...,h`, append every consecutive integer from `3q_(i−1)+1` to `q_i`, including both endpoints and respecting traversal order. Give every vertex of this segment formal starting count `i`. This makes a list of at most `4h+1` vertices. On an odd `x` the `q_i` are odd. The link from the preceding vertex `q_(i−1)` to the first vertex of segment `i` has equal endpoint and equal effective count after one step, by `T(q_(i−1))=T(3q_(i−1)+1)`. All other links are between adjacent integers. Here an effective count is the assigned count plus the subsequent odd-input count.

At time `L=k−t≥1`, the list endpoints of a qualified trial have the two actual parent endpoints in order up to exchange. On `A_k` their labels differ in endpoint. Bisect the index interval recursively, rounding its midpoint down. When the two endpoint labels have been retained, a midpoint equal to one of them determines a subinterval with both labels. If the midpoint has a third label, report failure. At a one-link interval, the two retained labels differ, so the link cannot be an equal-label identification; its adjacent integers give the required child. This rule is run on the earliest qualifying trial. A trial with `h=0` cannot qualify on `A_k`.

For each predetermined internal index interval of width `l` (number of links), the two endpoints and midpoint have initial count span at most `l`, since a link changes assigned count by at most one. Each vertex at count `i` is `3^i x+S_i+b_i` with `|b_i|≤3`. For `i≤j`, `|S_j−3^(j−i) S_i|≤3^(j−i)−1` by the digit recursion. Thus every pair's canonical offset divided by `3^(j−i)` is bounded by seven. Before testing qualification, the base `x` is uniform modulo `2^L` given the actual time-`t` residue, also after fixing the fresh auxiliary digits. If three labels are distinct at time `L`, no pair has merged earlier because counted equality persists. The [affine triple moment](finite-mean-first-triple-merger/README.md) therefore bounds the probability of this event by `C_p (1+l)^(2p) L^(−p)` for a fixed absolute `p>1`. It applies exactly on the finite residues: when two effective counts agree, their slopes in the remaining common quotient agree, so endpoint equality is constant there. A repeated initial label only reduces the event's probability.

At depth `b` the balanced tree has at most `2^b` intervals of widths at most `ceil(4h/2^b)`, and there are no internal intervals after depth `ceil(log₂(4h))` for `h≥1`. Summing the preceding bounds over all internal intervals gives

```
P(a split encounters a third label | time-t residue and current digits)
 ≤ C_p k^(−p) (1+h)^(2p).
```

Indeed `L≥k/2` and the geometric sum of `2^b (1+ceil(4h/2^b))^(2p)` over these depths is `O_p((1+h)^(2p))`. The bound uses the fixed full tree; selecting its path after observing endpoint labels introduces no independence requirement. It bounds third-label failure on any accepted trial even though the binary law can change after acceptance.

**Odd counts on the surviving histories.** Write `o_r` for the count on either one of the two original arms. For every `z≥1`, `1≤t≤k`, we claim

```
P(W_t and |o_t−t/2|>z√t) ≤ C t^(−1/2) exp(−c z²).
```

Take `t_j=floor(t/2^j)`, ending at the first zero, and split the count into increments on the nonempty blocks `[t_(j+1),t_j)`. Choose `1/√2<q<1`. If the total deviation exceeds `z√t`, some block deviation exceeds `z√t(1−q)q^j` since these thresholds sum to at most `z√t`. On `W_t` the pair survived counted merger through that block's start, of probability at most `C 2^(j/2)/√t`. Conditional on the full start history, the marginal parity bits of the chosen arm throughout that block are independent fair bits by its odd affine slope. The block length is at most `2t/2^j`, including rounding. The binomial exponential bound therefore gives a conditional tail at most `2 exp(−c z² (2q²)^j)`. Summing `2^(j/2) exp(−c z²(2q²)^j)` over `j` gives `O(exp(−c' z²))` for `z≥1`, because `2q²>1`. This proves the claim.

The gap `h=|o_t(n+1)−o_t(n)|` vanishes after counted merger. On `h>z√t` at least one of the two arms differs from `t/2` by more than `z√t/2`. For `z≥2` use the preceding joint tail, and for smaller positive `h` use `P(W_t)≤C/√t`. Tail integration gives `E h^r≤C_r t^(r/2−1/2)` for every fixed `r>0`. In particular `E[1_(W_s)(1+h)^(4p)]≤C_p s^(2p−1/2)` when `s≤t≤2s`.

For trial `j+1`, retain `D_j` while dropping its later qualification when charging a failed split. Cauchy–Schwarz and the last display give

```
E[1_(D_j)(1+h)^(2p)]
 ≤ C_p s^(p−1/2) (7/8)^(j/2) + C_p s^(p−1/4) exp(−c s^(1/3)).
```

The sum over `0≤j<J` is `O_p(s^(p−1/2))`, since the first term is geometric and `J=O(s^(1/3))`. Multiplying by the deterministic-prefix bisection bound charges `O_p(k^(−p)s^(p−1/2))` unconditioned shell probability to `A_k` and a failed split at the earliest qualifying trial. Divide by `P(A_k)∼κ/√k` from the prefix comparison and add the no-qualification bound to obtain the stated conditional error.

**Time and shell loss.** The returned edge of some index `i≤h` satisfies `|w−3^i x|≤3^i`. On its test-start residue the lower arm has count `a` within `H` of `t/2` and satisfies `x=3^a v/2^t+B_t` with `v=n` or `n+1`, `0≤B_t≤R` and `x≥2^(k−t)`. Since `h≤2H` and `2^k≤v≤2^(k+1)`, taking logarithms and allowing the shell-index rounding gives `m=(1−(log₂3)/2)t+O(1+H)`. Here `H=o(t)` uniformly as `s→∞`, and `1/9<1−(log₂3)/2<1/4`. This proves `4m≤t≤9m`. It follows that `d−3m=k−4m≥k−t` and `12d+3m=12k−9m≤12k−t`. Iterating the matched states proves the window inclusion and implication.

## Scope

The preparation interval is prescribed separately for each shell, and begins at `s`. Its large drops and high coverage do not identify the law of the returned child with a uniform lower-shell law. The [fixed-schedule transfer estimate](summable-defect-intershell-meeting-inequality.md) uses earlier failed trials to bound the mass sent to arbitrary child sets. This bisection result proves no estimate on the probability that the represented child also misses its meeting. The adjacent-vertex bridge is specific to `3x+1`; the argument makes no claim for the `3x+d` controls with `d=5,7,13,61`. Novelty undetermined.
