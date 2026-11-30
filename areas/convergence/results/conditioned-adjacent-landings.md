---
id: conditioned-adjacent-landings
kind: result
title: "Adjacent first landings remain far from independent after conditioning"
status: written
claim: >
  For the raw positive 3x+1 shortcut map, draw n uniformly from any nonempty subset of
  [2^k,2^(k+1)) of relative size p. Record the first value at most floor(k^A) of each of
  n,n+1 by time 5k, using a failure symbol on timeout. For fixed A > 1/(2κ), where
  κ = 1−H₂(log₃ 2) and q = κA−1/2, the total variation distance between the joint
  law and the product of its own two marginals is at least
  1−O_A((k^(−q)+k^(4−A))/p), uniformly over the conditioning set for sufficiently large k.
  The only external input is Shaik's one-seed descent bound.
authors:
  - Codex research team (GPT-6, directed by Santiago Armstrong)
created: 2026-11-30
depends_on: []
assumes: [shaik-2026-polylogarithmic-descent]
tags: [convergence, adjacent-orbits, first-passage, conditioning, total-variation]
---

# Adjacent first landings remain far from independent after conditioning

## Statement

Use the raw shortcut map `T` on positive integers: halve an even input and send an odd input `x` to `(3x+1)/2`. Let `k` be a positive integer, `X = 2^k`, and `F` any nonempty subset of the integers in `[X,2X)`, with `p = |F|/X`. Draw `n` uniformly from `F`. Put `κ = 1−H₂(log₃ 2)`, where `H₂(t) = −t log₂ t − (1−t) log₂(1−t)`. For fixed `A > 1/(2κ)` write `q = κA−1/2`, `Y = floor(k^A)`, and `H = 5k`.

Record the first value at most `Y` on each orbit from `n` and `n+1`, including times 0 through `H`. Use `†` for each orbit that misses the threshold. Let `P` be the joint law and `P₁,P₂` its marginals, all for the same choice of `F`. With `d_TV(P,Q) = sup_B |P(B)−Q(B)|`, there exists `K_A` such that for all sufficiently large `k` and every `F`,

```
d_TV(P, P₁ ⊗ P₂) ≥ 1 − (K_A/p)(k^(−q) + k^(4−A)).
```

The proof exhibits a set of endpoint pairs witnessing the difference. It applies even when membership in `F` is determined by the two starting trajectories.

## Proof

**Most starts land by the deadline.** On `[X,2X]`, the height target in [Shaik's Corollary 1.2](../../../sources/shaik-2026-polylogarithmic-descent.md) is at most `Y` after rounding to integer states, since `log(2X) = (k+1) log 2 < k` for large `k`. The stated shortcut clock is at most `5k` for large `k`: its coefficient in units of `k` is `2 log 2 / log(4/3) < 5` because `4 < (4/3)^5`, and its error is `O_A(sqrt(k log k))`. Counting the exceptional seeds through `2X` and allowing either arm to be exceptional gives probability `O_A(k^(−q)/p)` under the conditional law.

**The possible pairs occupy thin strips.** At every first crossing the last step is even, so each successful endpoint belongs to `J = (Y/2,Y]`. For a first crossing from `x` after `i ≤ H` steps, write `s` for the number of odd inputs, and `y` for its endpoint. Multiplication of the step ratios gives, using natural logarithms,

```
log y = log x + s log 3 − i log 2 + E,
E = Σ_{t<i, T^t(x) odd} log(1 + 1/(3T^t(x))),     0 ≤ E ≤ H/(3Y).
```

The bound holds because every departure precedes the first crossing. Define `Γ ⊂ J × J` by requiring that some integers `a,b` with `|a|,|b| ≤ H` satisfy

```
|log(z/y) − (b log 3 − a log 2)| ≤ 1/X + H/(3Y).
```

Subtract the two landing identities, taking `a` and `b` to be the differences of the clocks and odd counts. The two errors lie in the same interval and `log(1+1/n) ≤ 1/X`, so every pair with two successful crossings belongs to `Γ`.

For large `k`, `H/Y` tends to zero. Indeed `log₃2` lies between `1/2` and `3/4`, so `H₂(log₃ 2) ≥ H₂(3/4) > 1/2` and the allowed `A` exceed 1. Since `1/2 ≤ z/y ≤ 2`, each of the `O(H)` choices of `b` permits only `O(1)` choices of `a`. For fixed `y,a,b`, the permitted `z` lie in an interval of length `O(Y(1/X+H/Y)) = O(H)`: exponentiate the displayed inequality, using the bounded ratio `z/y`. Hence every row of `Γ` contains at most `O(H²)` integers.

**A single landing has small probability.** For a fixed clock `i` and endpoint `z ∈ J`, the possible starting integers `x ∈ [X,2X]` with odd count `s` lie in

```
[B exp(−H/(3Y)), B],     B = 2^i z / 3^s.
```

The centers `B` for distinct odd counts differ by a factor of at least 3. Since `3 exp(−H/(3Y)) > 2` for large `k`, only one such interval can intersect `[X,2X]`: values in two of them would have ratio greater than 2. Its length is `O(XH/Y)`, because a nonempty intersection gives `B ≤ 2X exp(H/(3Y))`. Summing over the `H` positive clocks and dividing by `pX` gives

```
P₂(z) ≤ O((H/X + H²/Y)/p) = O(H²/(pY)).
```

Here `n ↦ n+1` is injective, including when `n+1 = 2X`. This is the fixed-clock first-passage count used in Shaik's Lemma 4.2, with the elementary error bound above.

The product measure gives `Γ` mass at most its largest row size times the largest finite atom of `P₂`, hence at most `O(H⁴/(pY))`. The true joint law gives it mass at least `1−O_A(k^(−q)/p)`. Neither failure symbol is in `Γ`. Testing total variation on this set and substituting `H=5k` and `Y=floor(k^A)` proves the claim.

## Scope and controls

For example, if `p ≥ c k^(−1/2)` for fixed `c > 0`, choose `A ≥ max(6,5/(2κ))`. Then `q ≥ 2`, and the distance is at least `1−O_(A,c)(k^(−3/2))`. The estimate shows the error in modeling the *pair* by independent landings. Determining whether their later trajectories meet still requires information about which pairs inside the strips actually occur.

For the fixed controls `3x+d` with `d ∈ {5,7,13,61}`, the same deterministic calculations for successful crossings replace `H/(3Y)` by `dH/(3Y)`. The one-seed descent input is used only for `d=1`. In a control, divisibility by `d` is preserved in both directions at every step, so adjacent seeds with just one divisible by `d` can never meet. Novelty undetermined.
