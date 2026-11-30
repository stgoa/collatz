---
id: early-adjacent-orbit-mergers
kind: result
title: "Early meetings of adjacent shortcut orbits have equal step counts outside an exponentially small set"
status: written
claim: >
  Let T be the raw 3x+1 shortcut map on positive integers, and let s_i(x) count odd inputs in its
  first i steps from x. For every 0 < C < 1/(1−log₂√3) there exists δ > 0 such that the fraction
  of n in [2^k, 2^(k+1)) admitting indices 0 ≤ i,j ≤ Ck with T^i(n) = T^j(n+1) and
  (i,s_i(n)) ≠ (j,s_j(n+1)) is O_C(2^(−δk)) as k tends to infinity. This uses
  Inselmann's trajectory bound and a lower bound for two logarithms. For every fixed positive
  odd d, the raw 3x+d shortcut map satisfies the shorter bound 2 exp(−2η²k) for all sufficiently
  large k at horizon (1+θ/2−ε)k, where θ = log₂ 3, 0 < ε < θ/2 and η = ε/(2θ).
authors:
  - Codex research team (GPT-6, directed by Santiago Armstrong)
created: 2026-11-30
assumes: [bugeaud-2022-two-logarithms, inselmann-2024-shortcut-trajectory-approximation]
tags: [convergence, shortcut, coalescence, parity, linear-forms]
---

# Early meetings of adjacent shortcut orbits have equal step counts outside an exponentially small set

## Statement

Use the raw shortcut map `T(x) = x/2` on even inputs and `T(x) = (3x+1)/2` on odd inputs, including the step from 1 to 2. Write `s_i(x)` for the number of odd inputs among `x, T(x), …, T^(i−1)(x)`, with `s_0(x) = 0`. At a meeting `T^i(n) = T^j(n+1)`, compare the two arrival times and the two odd counts.

Draw `n` uniformly from the integers in `[2^k, 2^(k+1))`. Fix `0 < C < 1/(1−log₂√3)` and let `L = floor(Ck)`. For some `δ = δ(C) > 0`, outside an exceptional fraction `O_C(2^(−δk))`, **every** meeting with `0 ≤ i,j ≤ L` has both `i = j` and `s_i(n) = s_j(n+1)`. This bounds the extra pairs that unequal arrival times or odd counts could certify. Estimating the fraction still separated at this horizon requires a bound on equal-time meetings with equal odd counts.

## Proof

**A meeting with different counts requires a low state.** Each odd step from `y` contributes a factor `(3/2)(1 + 1/(3y))`. Multiplication gives, with natural logarithms,

```
log T^i(x) = log x + s_i(x) log 3 − i log 2 + E_i(x),
E_i(x) = Σ_{0≤t<i, T^t(x) odd} log(1 + 1/(3T^t(x))).
```

If both trajectories stay at least `H` through their respective arrivals and `i,j ≤ L`, each error lies in `[0,L/(3H)]`. For a meeting set `u = s_i(n) − s_j(n+1)` and `v = i−j`. Subtraction and `log(1+1/n) ≤ 1/n ≤ 1/H` give

```
|u log 3 − v log 2| ≤ (1 + L/3)/H.
```

When `(u,v) ≠ (0,0)`, unique factorisation makes this form nonzero. For some fixed `K > 0` its absolute value is at least `max(3,L)^(−K)` by [Bugeaud, Theorem 1.1, equation (1.2)](../../../sources/bugeaud-2022-two-logarithms.md) for the fixed inputs 2 and 3. If one coefficient vanishes the bound also follows directly. Thus a meeting with different counts requires a visited state at most `(1+L/3) max(3,L)^K`.

**The longer window for 3x+1.** Put `b = 1−log₂√3` and `γ = (1−bC)/2 > 0`. Outside a set with at most `O_γ(X^(1−δ))` members through `X`, every seed `x` satisfies `T^j(x) ≥ 2^(−bj) x^(1−γ)` simultaneously for all integers `0 ≤ j ≤ (log₂ x)/b`. This is the lower bound in [Inselmann, Theorem 2.18 and Definition 2.6](../../../sources/inselmann-2024-shortcut-trajectory-approximation.md). Count exceptions for both seeds through `X = 2^(k+1)` and divide by `2^k`. On the remaining pairs, each seed is at least `2^k`, so the stated range includes `j ≤ Ck`. Every state in that range is at least `2^((1−γ−bC)k) = 2^(γk)`. This exceeds the polynomial bound for a meeting with different counts when `k` is sufficiently large.

### A shorter window for every fixed positive odd d

For the raw shortcut map with odd step `(3x+d)/2`, the single-step logarithmic correction is `log(1+d/(3y))`. The polynomial height bound thus becomes `(1+dL/3) max(3,L)^K`. We give a direct estimate of the visited states that covers the controls `d = 5, 7, 13, 61`. Put `θ = log₂ 3`, fix `0 < ε < θ/2`, and take `η = ε/(2θ)` and `L = floor((1+θ/2−ε)k)`.

The first `k` parities biject the residues modulo `2^k` with binary words of length `k`. Indeed, the two lifts of a class with a given length-`j` prefix differ by `2^j`. At each of their first `j` steps their difference is halved and is also multiplied by 3 at odd inputs. The difference after `j` steps is `3^{s_j}`, so the lifts have opposite next parities. Induction from the empty prefix proves the bijection. Both `n` and `n+1` range over a complete residue system, giving each `s_k` separately the binomial law with parameters `k,1/2`.

Except on a fraction at most `2 exp(−2η²k)`, both counts are at least `(1/2−η)k`. For either count `s` and `t>0`, the exponential moment of `t(k/2−s)` is `cosh(t/2)^k ≤ exp(kt²/8)`, by the power series. Markov's inequality with `t=4η` gives the one-seed bound. A union bound covers the two seeds.

Fix either seed `x` on this event. For `j ≤ k`, the product formula and `s_j ≥ max(0,s_k−(k−j))` give

```
log₂ T^j(x) ≥ k−j + θ max(0,s_k−(k−j)) ≥ s_k.
```

At `j=k` the stronger bound is `log₂ T^k(x) ≥ θ s_k`. Each later step at worst halves the state. Hence for `k ≤ j ≤ L`,

```
log₂ T^j(x) ≥ θ s_k − (L−k) ≥ (ε−θη)k = εk/2.
```

The minimum state through `L` is at least `2^(k min(1/2−η, ε/2))` on both paths. This exceeds the polynomial height bound for sufficiently large `k`, proving the assertion.

The shorter estimate therefore holds even for maps with several positive cycles. Both estimates concern the counts at early meetings and allow pairs on disjoint orbits. Novelty undetermined.
