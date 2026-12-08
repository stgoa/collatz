---
id: leading-digits-are-independent-of-orbit-components
kind: result
title: Leading digits and residues together carry no information about the orbit component on logarithmic intervals
status: proposed
claim: >
  Proof sketch, not independently checked. Positive shortcut 3x+1 map T on the integers n >= 1. Sample N from
  [Y,Z] with probability proportional to 1/n, with Y >= 1 and log(Z/Y) tending to infinity. For every fixed
  modulus q, residue r and integer k other than 0, the sum over n in [Y,Z] with n = r mod q of
  f(n) exp(2 pi i k log2 n)/n is o(log(Z/Y)), uniformly in Y and in all complex f with |f| <= 1 and
  f(n) = f(T(n)) for n > Y. Consequently, for every fixed q and every fixed partition of the circle of
  fractional parts of log2 n into finitely many intervals, the triple (N mod q, interval containing the
  fractional part of log2 N, L(N)) is within o(1) in total variation of the product of the uniform law
  modulo q, the lengths of the intervals and the actual law of L(N), uniformly over countable-valued labels
  L with L(n) = L(T(n)) for n > Y, such as the joining component or the first landing in [1,Y]. For a
  bounded h with h = h o T, the octave profiles G_j(t) = h(floor(2^(j+t))), 0 <= t < 1, minus their means,
  converge weakly to 0 after averaging over any run of octaves whose length tends to infinity. No rate is
  claimed and nothing is asserted about a single octave. The sketch uses two statements from inside the
  proof of orbit-components-are-independent-of-finite-residue-data, a written node that has not been
  reviewed: its mixing statement (3) and the uniform integrability that it takes from Tao's Proposition
  1.14. It adds the remark that asymptotic mixing excludes eigenfunctions as well as invariant functions,
  applied to the transfer operator twisted by exp(-2 pi i k log2 3). This does not show that any orbit
  reaches 1. Novelty undetermined. Exploration only, floating point: for the actual components of 3x+5,
  3x+7, 3x+13 and 3x+61 among n < 2^22, the first three Fourier coefficients of the leading-digit profile,
  over the octaves 10 to 21 with reciprocal weights, are at most 0.036 times the logarithmic density of the
  component; a set cut out by leading digits alone (the lower half of each octave) has ratio 0.637.
authors:
  - Claude cycles lane (Fable 5.2; directed by Santiago Armstrong)
created: 2026-12-08
depends_on: [orbit-components-are-independent-of-finite-residue-data]
assumes: [tao-2019-almost-all]
evidence:
  - "explore_control_mantissa.py and explore_control_mantissa.json: leading-digit Fourier coefficients of the actual orbit components of 3x+5, 3x+7, 3x+13 and 3x+61 for n < 2^22 (standard library; floating point). Exploration, not run by CI"
tags: [convergence, leading-digits, logarithmic-density, transfer-operator, arithmetic-progressions, sketch, frontier]
---

# Leading digits and residues together carry no information about the orbit component on logarithmic intervals

## Statement

**This is a sketch.** It is written to be checked later, and it leans on an unreviewed node. The gaps are
listed at the end of the proof section.

**In plain words.** Take any way of labelling positive integers that is constant along 3x+1 orbits, for
instance "which component the orbit ends in". The node
[`orbit-components-are-independent-of-finite-residue-data`](../orbit-components-are-independent-of-finite-residue-data/README.md)
(the *parent* below) shows that the last digits of `n`, in any base, tell nothing about the label. This
node adds the other end: the first digits of `n` tell nothing either, and the two ends together still tell
nothing. Both statements are in logarithmic density, on intervals `[Y,Z]` with `log(Z/Y)` large.

**Notation.** `T(n) = n/2` for even `n` and `T(n) = (3n+1)/2` for odd `n`, on positive integers (raw
shortcut clock). `theta = log2 3`. `e(x) = exp(2 pi i x)`. `chi_k(n) = e(k log2 n)` for an integer `k`;
it depends only on the fractional part `t(n)` of `log2 n`, that is, on the leading binary digits of `n`.
`N` is sampled from `I = [Y,Z]` with probability proportional to `1/n`; `H_I` is the sum of `1/n` over `I`
and `l = log(Z/Y)`.

**Theorem (sketch).** Fix `q >= 1`, a residue `r` modulo `q`, and an integer `k` other than 0. As
`l -> infinity`,

    sup over f of | E[ f(N) 1[N = r mod q] chi_k(N) ] |  ->  0,                          (A)

uniformly in `Y >= 1`. The supremum is over all complex `f` on the positive integers with `|f| <= 1` and
`f(n) = f(T(n))` for every `n > Y`. The case `k = 0`, with `1[N = r mod q]` replaced by
`1[N = r mod q] - 1/q`, is equation (5) of the parent.

**Corollary 1 (joint law).** Fix `q` and a partition of `[0,1)` into intervals `J_1, ..., J_m`. Let `L` be a
countable-valued label with `L(n) = L(T(n))` for `n > Y` (it may depend on the interval). Then the law of
`(N mod q, index of the J containing t(N), L(N))` is within `o(1)` in total variation of the product of the
uniform law modulo `q`, the law giving `J_c` its length, and the law of `L(N)` on the same interval.

**Corollary 2 (octave profiles).** Let `h` be bounded on the positive integers with `h(n) = h(T(n))` for
all `n`, and put `G_j(t) = h(floor(2^(j+t)))` for `0 <= t < 1`. For every continuous `phi` on the circle,

    (1/J) * sum over a <= j < a+J of ( integral G_j phi dt - integral phi dt * integral G_j dt )  ->  0

as `J -> infinity`, uniformly in `a >= 0`.

**What is and is not said.** Corollary 2 is the weak form of the limit used in the hub question
[`summable-adjacent-orbit-nonmeeting`](../../questions/summable-adjacent-orbit-nonmeeting/README.md). There,
summability of the missed adjacent meetings makes the profiles `F_k(x) = h(floor(2^k x))` converge in
`L^1`, and the rotation by `theta` makes the limit constant. Here there is no hypothesis, and the
conclusion is weaker: averaged over long runs of octaves, the profiles are evenly spread, at every fixed
resolution of leading digits and jointly with every fixed residue. A profile that is evenly spread at every
fixed resolution can still be a fine mixture of the two labels. So nothing here bounds the size of any
component, and no orbit is shown to reach 1.

## Proof

Sketch. `lambda` is Haar probability on the profinite integers. `K` is its odd part with the product
probability `mu`, and `U(n) = (3n+1)/2^(v2(3n+1))` on `K`, all as in the parent.

**Two imported facts.** Both are stated and argued inside the parent's proof; they are not re-derived here.

- (F1) `(U^L)_* mu = g_L mu`, and the densities `g_L` are uniformly integrable. The parent takes this from
  Proposition 1.14 of [`tao-2019-almost-all`](../../../../sources/tao-2019-almost-all.md), equations
  (1.26) and (1.27).
- (F2) For cylinders `A` and `D`: `mu(A and U^(-L) D) - mu(A) mu(U^(-L) D) -> 0` as `L -> infinity`. This
  is the parent's equation (3).

**Step 1: a twisted transfer operator.** For a function `b` on the profinite integers put

    (P_k b)(y) = (1/2) b(2y) + (3/2) e(-k theta) 1[y = 2 mod 3] b((2y-1)/3),
    (K_k h)(n) = h(n/2) for n even,     (K_k h)(n) = e(-k theta) h((3n+1)/2) for n odd.

`P_0` is the parent's operator `P`. The same change of variables on the two branches gives
`integral (P_k b) h dlambda = integral b (K_k h) dlambda`. Also `|P_k b| <= P_0 |b|`, so `P_k` is a
contraction of `L^1(lambda)`; it maps functions of period `Q` to functions of period `3Q`; and
`|K_k h| <= sup |h|`.

The reason for the twist: `chi_k(2y) = chi_k(y)`, because `k` is an integer, and

    chi_k((2y-1)/3) = e(-k theta) chi_k(y) e(k log2(1 - 1/(2y))).

So `P_k` does for the weights `chi_k(n)/n` what `P` does for the weights `1/n`.

**Step 2: no twisted fixed point.** Claim: if `k` is not 0, `h` is bounded and measurable, and `K_k h = h`
almost everywhere, then `h = 0` almost everywhere.

On odd `n` the equation reads `h(n) = e(-k theta) h(T(n))`; on even `n` it reads `h(n) = h(n/2)`. Following
an odd `n` through its halvings gives `h(U(n)) = c h(n)` almost everywhere on `K`, with `c = e(k theta)`.
Here `c` is not 1, because `theta` is irrational.

Fix `eps > 0`. By (F1) there is a cylinder simple function `psi` with `|psi| <= sup |h|` and
`integral |h - psi| g_L dmu < eps` for every `L` (approximate in `L^1(mu)` and use uniform integrability,
as the parent does for an invariant function). For a cylinder `A`,

    integral over A of h(U^L) dmu
        = integral over A of psi(U^L) dmu + O(eps)
        = mu(A) integral psi(U^L) dmu + o(1) + O(eps)          by (F2) on the level sets of psi
        = mu(A) integral h(U^L) dmu + o(1) + O(eps).

Since `h(U^L) = c^L h`, this says `|integral over A of h dmu - mu(A) integral h dmu| <= o(1) + O(eps)`.
Let `L -> infinity` and then `eps -> 0`. So `h` is constant almost everywhere on `K`, and then
`(c - 1) h = 0` forces `h = 0` on `K`. On the even part `h(n) = h(n/2)`, and the sets with a given finite
binary valuation have full measure together, so `h = 0` almost everywhere.

This is the classical fact that mixing leaves no eigenfunction. The parent uses (F1) and (F2) for the
eigenvalue 1; the same two facts handle every eigenvalue.

**Step 3: Cesaro means of the twisted operator vanish.** Let `b` be periodic, `k` not 0, and

    b_N = (1/N) sum over 0 <= j < N of P_k^j b,      g_N = (1/N) sum over 0 <= j < N of (N-1-j) P_k^j b.

Then `b = b_N + (I - P_k) g_N`, and both are periodic with period `q 3^(N-1)` if `b` has period `q`.
Claim: `m_N = ||b_N||_1 -> 0` in `L^1(lambda)`. Otherwise take a subsequence with `m_N >= delta > 0`, let
`s_N` be the complex conjugate of the sign of `b_N`, and `h_N = (1/N) sum over j < N of K_k^j s_N`. Then
`integral b h_N dlambda = m_N` and `sup |h_N - K_k h_N| <= 2/N`. A weak-star limit `h` of the `h_N`
satisfies `integral u h = integral (P_k u) h = integral u (K_k h)` for every cylinder function `u`, so
`K_k h = h`, so `h = 0` by Step 2. This contradicts `integral b h dlambda >= delta`. The argument is the
parent's, with `P_k`, `K_k` in place of `P` and composition with `T`.

**Step 4: physical intervals.** Let `|f| <= 1` with `f(n) = f(T(n))` for `n > Y`, and `g` bounded and
periodic. Twisted form of the parent's (4):

    | sum over n in I of f(n) ((I - P_k) g)(n) chi_k(n) / n |  <=  (16 + 9|k|) sup |g|.            (4')

Proof: follow the parent's proof of (4) with the extra factor `chi_k(n)`. On the even branch `chi_k(2y)` is
`chi_k(y)` exactly. On the odd branch replace `chi_k((2y-1)/3)` by `e(-k theta) chi_k(y)`. For `y >= 2`
one has `|log2(1 - 1/(2y))| <= 1/y` and `3/(2y-1) <= 2/y`, so this costs at most
`4 pi |k| sup|g| * sum over y >= 2 of 1/y^2 < 9 |k| sup |g|`. The other costs are those of the parent.

Now write `b = 1[. = r mod q]`. With Step 3 and (4'), and the parent's treatment of
`sum over n in I of |b_N(n)|/n` (it is at most `m_N H_I + E_N` with `E_N` finite and independent of the
interval),

    | E[ f(N) b(N) chi_k(N) ] |  <=  m_N + ( (16 + 9|k|) sup |g_N| + E_N ) / (l - log 2).          (5')

Let `l -> infinity` and then `N -> infinity`. This is (A).

**Step 5: from characters to intervals of leading digits.** For an interval `J` of the circle and
`eps > 0` there are trigonometric polynomials `p- <= 1_J <= p+` with `integral (p+ - p-) dt < eps`. For
`0 <= f <= 1` as above,

    E[f(N) b(N) p-(t(N))]  <=  E[f(N) b(N) 1_J(t(N))]  <=  E[f(N) b(N) p+(t(N))].

Expand `p+` and `p-` in the characters `chi_k`. The terms with `k` not 0 are `o(1)` by (A). The term with
`k = 0` is `(|J| + O(eps)) E[f(N) b(N)]`, and `E[f(N) b(N)] = E[f(N)]/q + o(1)` by the parent. So
`E[f(N) b(N) 1_J(t(N))] = (|J|/q) E[f(N)] + o(1)`, uniformly in `f`. For Corollary 1 choose, for each pair
(residue, interval), the set of label values where the joint probability exceeds the product; its
indicator is an admissible `f`. Summing the `q m` discrepancies gives the total variation bound.

**Step 6: octave profiles.** Take `q = 1` and `I = [2^a, 2^(a+J))`. In octave `j`, the sum of
`h(n) phi(t(n))/n` equals `ln 2 * integral G_j phi dt` up to an error that tends to 0 as `j` grows (a
Riemann sum, with the modulus of continuity of `phi`). Expand `phi` in characters, up to a uniformly small
remainder, and apply (A) with `f = h`. The bounded number of early octaves with a poor Riemann sum does not
matter after dividing by `J`.

**Gaps and things not done.**

1. (F1) and (F2) are quoted from the parent, a `written` node with no review, and through it from Tao's
   Proposition 1.14. They were read, not re-derived.
2. The constants in (4') and (5') were worked out by hand. Nothing here is certified. The parent's
   terminating rational computation of a sufficient width does not carry over as it stands, because
   `e(-k theta)` is irrational; an interval-arithmetic version was not attempted. So no width is given.
3. Only the characters `chi_k` with integer `k` are treated. A real frequency `tau` with `2^(i tau)` not 1
   gives a cocycle that depends on the valuation `v2(3n+1)`; excluding its fixed points needs the block
   argument behind (F2) with a twisted finite chain, not just the statement (F2). Not written.
4. The statements are for averages over long logarithmic intervals. A single octave, or natural density,
   is not covered.
5. For the controls `3x+d` only the exploration below exists. The expected statement is the same inside
   each class of `gcd(n, d)`; the proof was not adapted.

## Remarks

**What the summability hypothesis buys.** By Corollary 2, the weak form of "the profile of an invariant
label is constant" holds unconditionally, on averages over octaves. The hypothesis of the hub question is
therefore needed for one thing only: turning this weak convergence into `L^1` convergence, which forces
the constant to be 0 or 1. Put differently, if the label "reaches 1" had a second component of positive
logarithmic density, the two labels would have to be interleaved at ever finer scales in almost every long
run of octaves. That is consistent with
[`finite-rank-windows-detect-orbit-boundaries`](../finite-rank-windows-detect-orbit-boundaries.md), which
bounds the boundary counts from below in long rank windows; this node gives no such count.

**Both ends at once.** For fixed `q` and a fixed number of leading binary digits, no rule that reads
`n mod q` and those leading digits predicts an orbit-constant label better than ignoring them, in
logarithmic density. Any feature that separates components has to live in the middle digits, or at a
resolution that grows with `n`.

**Controls.** The statement excludes no cycle and no component, so it cannot conflict with the cycles of
the `3x+d` controls ([`NOTATION.md`](../../../../conventions/NOTATION.md) section 3). It makes a
prediction about them instead: each actual component should be evenly spread over leading digits. The
parent already notes that residues modulo 5 do see the components of `3x+5`, since divisibility by 5 is
preserved; leading digits should not. The [exploration](explore_control_mantissa.py) labels every
`n < 2^22` by the cycle it enters and computes, for each component and each octave from 10 to 21, the
Fourier coefficients `k = 1, 2, 3` of its leading-digit profile with reciprocal weights
([receipt](explore_control_mantissa.json)):

| Map | Components found | Largest ratio of a coefficient to the density, octaves 10 to 21 | Largest ratio for `k = 1` in octave 21 alone |
|---|---:|---:|---:|
| `3x+5` | 6 | 0.016781 | 0.001485 |
| `3x+7` | 2 | 0.000176 | 0.000001 |
| `3x+13` | 10 | 0.033416 | 0.002153 |
| `3x+61` | 3 | 0.035380 | 0.000253 |

For comparison, the set "lower half of every octave" has ratio `2/pi`, about 0.637, for `k = 1`. The ratios
also fall as the window grows: for the component of 19 of `3x+5`, which has mean density 0.491783 in these
octaves, the ratio for `k = 1` over the octaves 10 to 13, 10 to 15, 10 to 17, 10 to 19 and 10 to 21 is
0.003372, 0.002862, 0.002078, 0.001646 and 0.001407. This is floating-point exploration on a finite range.
It illustrates the prediction and proves nothing.

**Novelty undetermined.** The parent cites Leen's and Sultanow's manuscripts for related statements about
residues and about the existence of logarithmic densities. They were not checked for a statement about
leading digits.

## History

- 2026-12-08: recorded as a sketch after reading the parent node and the hub question. Not reviewed.
