---
id: powered-parity-blocks-force-nearly-full-seed-height
kind: result
title: Repeated parity blocks force nearly full starting height
status: written
claim: >
  For the positive, unabsorbed shortcut 3x+1 map and each 0<ε<1, assume
  the announced effective subspace theorem. If a j-step itinerary from n
  is a concatenation of r nonempty powered blocks of total generating
  length W and n≤2^((1−ε)j), then either a piece starts on an actual
  positive cycle of period at most its generating length, or j≤C(r,ε)(1+W),
  with log log C≤(3+o(1))r log r at fixed ε. With r and the dictionary
  fixed, the classical subspace theorem gives a qualitative threshold.
authors:
  - Codex structural research (GPT-6, directed by Santiago Armstrong)
  - Codex arithmetic research (GPT-6, directed by Santiago Armstrong)
assumes: [alpoge-2026-announced-effective-subspace, schlickewei-1976-p-adic-subspace-theorem]
created: 2026-12-08
tags: [shortcut, parity-words, subspace-theorem, periodic-blocks]
---

# Repeated parity blocks force nearly full starting height

## Statement

Use T(n)=n/2 at even n and T(n)=(3n+1)/2 at odd n, including the 1,2 cycle. For any actual length-j parity trace from n, suppose its word is B₁^{e₁}…B_r^{e_r}, with e_i≥1 and nonempty B_i of length d_i. Put W=Σ_i d_i. Fix 0<ε<1. Either the start of some piece is an actual integer fixed point of its full block, so the orbit thereafter has a positive period at most d_i, or n>2^{(1−ε)j}, or

    j ≤ C(r,ε)(1+W).

Under the announced statement the coefficient can satisfy log log C(r,ε)≤(3+o_ε(1))r log r as r→∞. In particular for fixed ε and β<1, W≤j^β and a start n≤2^{(1−ε)j} with no such early cycle, every solution satisfies r≥(1/3−o_{ε,β}(1)) log log j / log log log j. The generators, exponents, trajectory and start vary freely. The argument with finitely many fixed generators and fixed r gives a qualitative finite threshold through classical S-adic subspace theorem and finite-branch descent. The dependence uniform in the unbounded generator lengths uses the announced bound.

Only the uniform, effective version assumes Alpöge’s publicly announced statement. Its released Lean declaration has a proof placeholder. [Announced source and numerical threshold](../../../sources/alpoge-2026-announced-effective-subspace.md)

## Proof

### Telescoping at the joins

Write o_t for the odd count before t and u_t=2^t3^{−o_t}. A block B acts by x↦(3^q x+C_B)/2^d, so has the unique rational fixed point c_B=C_B/(2^d−3^q). This number is 2-integral. A generator with q=0 has c_B=0. The logarithms of the nonzero numerator and denominator magnitudes are O(d) by expanding the affine recurrence, since |C_B|≤6^d and |2^d−3^q|≤3^d. Along r whole powered pieces, with t₀=0,t_i=Σ_{l≤i}d_l e_l,

    u_j x_j = n + Σ_i c_i (u_{t_i}−u_{t_{i−1}}).

Indeed u_q/u_p is the reciprocal of the slope on a completed piece, which shares its generator's fixed point. With a common odd denominator D≤3^W all initial form coefficients, including the endpoint differences, have log numerators/denominator at most B₀=C(1+W). The 3x+d′ shortcut with d′ positive and odd multiplies every such fixed point by d′. Thus one may take B₀=O(1+W+log d′) there.

### A nonzero rational number with a large 2-adic valuation

With m=r+1, put η=ε/[8(m+1)]. Among [(1−ε/2)j,(1−ε/4)j] choose an interval (a,a+ηj) without an internal t_i. Include any endpoint at its left side in the truncated expression F and any endpoint at its right in the tail. The coordinates for the former are n and the available units u_t for t≤a, including u_0 for the constant. There are at most m. The omitted terms and u_j x_j have 2-adic valuation ≥a+ηj because every original coefficient was 2-integral. Grouping the endpoint at the start p of the piece containing the gap,

    F=u_p(x_p−c_B).

Thus F≠0 unless we have the advertised real periodicity. No sign assumption on F is needed. Its 2-adic valuation and actual value are fixed through the remaining argument.

### Eliminating exceptional hyperplanes

Suppose n≤2^{(1−ε)j}. In the retained positive coordinate list X write F=(Σ A_i X_i)/D with integral coefficients of logarithmic height at most B; the coefficient of n in the rational expression remains exactly 1 as long as n is retained. Initially B=B₀. A coordinate can remain in the list even when its coefficient in F vanishes. Each list of d≥2 coordinates contains an S-unit with S={∞,2,3}; all its other coordinates are S-integers. Hence Π_S||X||_v=H(X). The projective logarithmic height is at most j log 6, by clearing powers of three and using n≤2^j, u_t≤2^j. At ∞ and 3 use the coordinate forms, and at 2 replace the n coordinate form by F if n survives, otherwise replace some unit coordinate of nonzero coefficient. The d forms at each place are independent. The numerator product is at most

    n |n|₃ |F|₂ ≤2^{−ηj}   (n retained),   or   |F/u_t|₂ ≤2^{−ηj}  (units only).

The denominator in the local product is H(X)^d. Here a≥(1−ε/2)j, so n≤2^a. Choose t=ceil(3/η). This gives the small-local-product hypothesis with exponent d+1/(t+1), since h(X)≤j log6. For any surviving unit v, h(F/v)≥ηj log2 by the positive 2-valuation of that rational. Primitive integer coordinates for X give h(F/v)≤h(X)+B+log d. The list of rational forms has height at most B.

If h(X) exceeds singleBound(d,d+1,1,t)(1+B+log 6) from the archive, it yields a nonzero primitive integral y orthogonal to X, with log ||y||∞≤4^d(d+1)^2(1+B). Eliminate n whenever y_n≠0. Otherwise eliminate an index l with y_l≠0; then a surviving n retains coefficient exactly 1. Embedded zero coefficients in the remaining form are harmless. The new denominator is D y_l and numerators are A_i y_l−A_l y_i. After reducing signs, the height parameter satisfies

    1+B'≤(2+4^m(m+1)^2)(1+B).

After at most m−1 steps use W_*=(2+4^m(m+1)^2)^m in 1+B≤W_*(1+B₀). For d=1 the only possible F is n (if n survived), or F=A u_t/D where v₂F≤a+B/log2. Both are impossible when ηj log2>B; for n use n≤2^{(1−ε)j}. Therefore the iteration shows that j is at most

    2 (singleBound(m,m+1,1,t)+1) W_* (2+B₀+log(6m))/(η log2).

All parameters depend only on r,ε except the linear B₀=O(1+W). The declared formula for singleBound has log log bounded by (3m+70)log(16(2m+2))+O_ε(log m), whereas log W_* = O(m²). This gives the claimed growth in r and the W≤j^β conclusion. Explicit constants are theoretical, not computationally usable.

### A rate for the loss in starting height

The same explicit threshold controls a shrinking ε. Suppose $W\le j^\beta$ with $0\le\beta<1$, and no generator fixes its actual entrance state. For fixed $c,\sigma>0$ with $3c+6\sigma<1$, sufficiently large $j$ obey
$$
 r\le c\,\frac{\log\log j}{\log\log\log j}
 \quad\Longrightarrow\quad
 \log_2 n>j-\frac{j}{(\log j)^\sigma}.
$$
Indeed set $\epsilon=(\log j)^{-\sigma}$. Since $t=O(m/\epsilon)$, the two-logarithm bound for $C$ above becomes
$$
 \log\log C\le 3m\log m + 6\log(1/\epsilon)
   +O\big(m+\log\log(3m/\epsilon)\big).
$$
The two main terms are at most $(3c+6\sigma+o(1))\log\log j$. It follows that $C=j^{o(1)}$, so the alternative $j\le C(1+W)$ eventually fails. With $r$ fixed, the bound for $\log C$ is $O_r(\epsilon^{-6}(\log(2/\epsilon))^7)$. Taking $\epsilon=A_{r,\beta}(\log\log j)^{7/6}/(\log j)^{1/6}$ with a sufficiently large constant makes $C(1+W)<j$. This gives the corresponding explicit order for $j-\log_2 n$.

In particular a word with $R$ maximal even runs is a concatenation of at most $2R+1$ powers of the single letters for even and odd. These generators have fixed points $0$ and $-1$, respectively, which are impossible for positive entrance states. Thus for $R\le c\log\log j/\log\log\log j$ one obtains the displayed lower bound for each $c,\sigma>0$ with $c+\sigma<1/6$. At fixed $\epsilon$ the coefficient of $\log\log j/\log\log\log j$ can be any constant strictly below $1/6$. The [fixed-even-run result](bounded-parity-runs-require-nearly-full-seed-height/README.md) gives its classical specialization and the comparison to the odd-only clock.

### The fixed-dictionary comparison

For bounded r and a finite set of generators, there are finitely many gap cuts and initial forms. Suppose arbitrarily large j violate the alternatives. In dimension d≥2, the unnormalized product of form values is at most 2^(−ηj), and the affine height of the surviving list is at most 6^j. The classical subspace theorem over the three stated places supplies finitely many proper rational hyperplanes for each fixed list of forms. An unbounded subsequence belongs to one of them. Elimination as above then gives a fixed next form on that subsequence. Dimension decreases, and the dimension-one contradiction applies. This proves the qualitative threshold for each fixed dictionary and piece count from the published theorem alone. Its proof does not locate the exceptional hyperplanes. [Classical source](../../../sources/schlickewei-1976-p-adic-subspace-theorem.md)

## Remarks

### Two orbits with a finite late meeting

Let M(x,y) be the least integer T for which the two shortcut traces through time T intersect, with value ∞ for disjoint forward orbits. If J<M(x,y)<∞, x,y≤2^{(1−ε)⌊J/2⌋}, and both true parity prefixes of length ⌊J/2⌋ have at most r pieces and total generating length at most W<J/2, then outside the displayed bound the two arms each enter a periodic orbit of period ≤W by J/2. Since their full orbits meet these cycles are the same, and traversing that cycle puts a common site within the original J clocks. This contradiction proves that at least one arm of every genuinely finite late miss has high repetition complexity. For an infinite miss both arms may reach distinct short cycles. The inequality excludes simultaneous repetition descriptions in this range. A probability bound for the remaining pairs is open. For a primitive positive cycle, the same argument applies to a start at its minimum whenever that minimum is subexponential in its length; a shorter block period cannot occur on a primitive cycle.

The periodic alternative applies literally to the shortcut controls 3x+5, 3x+7, 3x+13 and 3x+61. At any site of a true cycle choose its full parity period as B. The site equals its block fixed point, and the same word can recur indefinitely. The generating-length estimate for each fixed control follows from the coefficient bound above.

The periodic-dictionary literature already treats adaptive dictionaries and obtains substantially stronger piece counts when the initial logarithmic height and the dictionary are subpower-sized. The distinction here is the near-full binary-height threshold for a finite integer prefix, uniformly in the exponents, with the generators themselves charged by total length. The present argument assumes the announced subspace statement for its explicit dependence on growing dictionaries. Novelty of the general near-full estimate is undetermined. [Dictionary-height source](../../../sources/lyapunov-weaver-2026-periodic-dictionary-complexity.md) · [Two-stretch source](../../../sources/fourier-wren-2026-two-periodic-stretches.md)
