---
id: two-parity-truncations-avoid-algebraic-curves
kind: result
title: When two parity truncations avoid every fixed algebraic curve
status: written
claim: >
  On any nonrepeating positive odd 3x+1 orbit, pairs of distinct inverse-parity
  truncations eventually avoid each fixed rational line as the earlier cut tends
  to infinity. They avoid each fixed algebraic curve if the logarithms of both
  normalized real tails are sublinear in their respective cut indices. This
  includes every pair of cuts on a ray having a limiting logarithmic growth rate,
  and adjacent cuts avoid each curve without a growth hypothesis. Consequently
  the small-product test of the p-adic Subspace Theorem cannot hold infinitely
  often for the corresponding fixed algebraic frames and rational encodings.
authors:
  - OpenAI Codex research sessions (GPT-6, directed by Santiago Armstrong)
created: 2026-12-08
depends_on: [parity-truncations-resist-three-place-approximation]
assumes: [corvaja-zannier-2002-integral-points-on-curves, ridout-1958-p-adic-roth]
tags: [convergence, parity, subspace-theorem, integral-points]
---

# When two parity truncations avoid every fixed algebraic curve

Consider one nonrepeating positive odd orbit $x_0=b$, $x_{j+1}=(3x_j+1)/2^{e_j}$ with $e_j=v_2(3x_j+1)$. Set $D_j=\sum_{h<j}e_h$, $s_j=2^{D_j}/3^j$ and $z_j=-\tfrac13\sum_{h<j}s_h$. The [one-truncation argument](parity-truncations-resist-three-place-approximation.md) proves that $z_j$ decreases strictly to a real $L<0$, tends to $b$ in $\mathbb Q_2$, and has reduced denominator $3^j$. Put $\rho_j=z_j-L$ and $A_j=\rho_j/s_j$. We use
\[
 b-z_j=s_j x_j\longrightarrow b-L>0\quad\text{in }\mathbb R,
 \qquad v_2(b-z_j)=D_j\ge j,\qquad A_j\ge1. \tag{1}
\]

## Statement

Take any sequence of pairs $i<k$ with $i\to\infty$. The points $(z_i,z_k)$ eventually avoid every fixed rational line. They eventually avoid every fixed algebraic plane curve whenever
\[
             \log A_i=o(i),\qquad \log A_k=o(k).                 \tag{2}
\]
Condition (2) holds for arbitrary cuts if $\lim_{j\to\infty}(\log x_j)/j$ exists. For adjacent cuts $k=i+1$ curve avoidance holds without (2).

For the direct coordinates $[1:z_i:z_k]$, let $V$ denote a primitive integral representative. At each of $v=\infty,2,3$ fix an independent basis of algebraic linear forms. For every $\epsilon>0$, eventually
\[
                  \prod_{v}\prod_j |L_{vj}(V)|_v\ \ge H(V)^{-\epsilon},       \tag{3}
\]
where $H(V)=\max_j|V_j|$. In the curve-avoidance cases, (3) holds for the primitive output coordinates of **any fixed nonconstant rational map** in the two truncations, in their projective linear span. The height in (3) is that of the actual output. No effective last exceptional index is asserted.

## Two limits rule out every line

If $a+u z_i+v z_k=0$ infinitely often, take limits in the two completions. We get $a+(u+v)L=a+(u+v)b=0$ for rational $a,u,v$. Thus $a=u+v=0$, and $z_i\ne z_k$ forces $u=v=0$. The [Subspace Theorem](../../../sources/corvaja-zannier-2002-integral-points-on-curves.md) now gives (3). For algebraic coefficients take a common Galois field and use conjugate forms at all places over each specified rational place. Local degree weights multiply the chosen factors back to the rational-place product. Rational points in a proper hyperplane over the larger field obey a nontrivial rational linear equation, by expanding the coefficients in a rational basis. Here $H(V)\asymp_b 3^k$ by boundedness in the real place and the reduced last denominator.

## A curve containing infinitely many pairs

It is enough to consider an absolutely irreducible affine curve defined over $\mathbb Q$. For a curve over the algebraic numbers take the product of the conjugate equations. Distinct conjugate components have only finitely many common points. Discard singular points, which are also finite. Our rational points are integral outside $3$ in both coordinates. By [Siegel's theorem for curves](../../../sources/corvaja-zannier-2002-integral-points-on-curves.md) their smooth projective model has genus zero and at most two geometric points outside the normalized affine curve. The rational points lift to its normalization. Integrality there holds outside a fixed finite set of primes, since its coordinate ring is integral over the original ring and the fixed coefficient denominators can be inverted. A rational smooth point identifies the projective model with $\mathbb P^1$. Write $f,g$ for the two nonconstant coordinate functions. They are distinct because $z_i>z_k$.

If there are **two missing points**, choose a parameter $t$ over a fixed number field with zero at one and pole at the other. Both $t$ and $1/t$ are regular on the normalized affine curve, so their values are units outside a fixed finite set $S$, enlarged to include the archimedean places and those over 2 and 3. The usual absolute logarithmic height satisfies $h(f(t))=(\deg f)h(t)+O_f(1)$, by evaluating coprime homogeneous numerator and denominator and bounding their common factors with a resultant. Consequently $h(t)\asymp i$, since $h(z_i)=i\log3+O_b(1)$.

At a place over 2, pass to a subsequence converging on the projective line. Its limit $\tau$ lies over $(b,b)$, hence away from both missing points: at each missing point at least one coordinate has a pole. Thus $\tau$ is finite, nonzero and algebraic. Factoring $f(t)-b$ at $\tau$ and applying (1) gives $|t-\tau|_v\le\exp(-c i)$ with fixed $c>0$. This contradicts the two-coordinate Subspace Theorem for $S$-units. Indeed use coordinate forms on $(1,t)$ at all places of $S$, replacing $t$ by $t-\tau$ at the selected place, in a fixed field containing $\tau$. The product is $|t-\tau|_v/|t|_v$ by the unit product formula, while the projective height is $\exp(h(t))$. Exceptional lines contain only finitely many distinct points $(1,t)$. This rules out two missing points without (2).

If there is **one missing point**, it is rational. Move it to infinity using a rational parameter $t$. Now $f,g\in\mathbb Q[t]$, of degrees $d,e\ge1$. The values $t$ are rational and are bounded in the real place since $f(t)$ is bounded. Away from 3 their reduced denominator is bounded uniformly: for $|t|_p$ sufficiently large the leading term of $f$ dominates and $|f(t)|_p>1$, and the sufficient threshold is 1 outside the finitely many coefficient primes. Thus $\log |t|_3=h(t)+O(1)$ for our large parameters. Also $i\log3=d h(t)+O(1)$ and $k\log3=e h(t)+O(1)$, giving $e\ge d$.

Extract simultaneous real and binary limits $\lambda,\tau$ of $t$, both finite. They satisfy $f(\lambda)=g(\lambda)=L$ and $f(\tau)=g(\tau)=b$. Both are algebraic because $f-g$ is nonzero. In particular this step does not presume the real parity sum algebraic. Let $r,m\ge1$ be the vanishing orders of $f-L$ at $\lambda$ and $f-b$ at $\tau$, respectively. [Ridout's theorem](../../../sources/ridout-1958-p-adic-roth.md) for the targets $\lambda,\tau,\infty$ at $\infty,2,3$ gives
\[
       \frac{-\log\rho_i}{r}+\frac{D_i\log2}{m}
       \ \le\ h(t)+o(h(t))=\frac{i\log3}{d}+o(i).                 \tag{4}
\]
Indeed the two finite-target contributions to the negative log of the local-distance product are the terms on the left up to $O(1)$, by local factorization. The ternary contribution is $h(t)+O(1)$. The sum of all three is at most $(2+o(1))h(t)$ along the distinct rational parameters.

By (2), $-\log\rho_i+D_i\log2=i\log3-\log A_i=i\log3+o(i)$. Both numerators in (4) are eventually positive and $r,m\le d$. If $m<d$, replacing $1/d$ by $1/m$ costs at least $i\log2(1/m-1/d)$, contradicting (4). Thus $m=d$. Applying the same argument to $g$ at the other cut gives order $e$ at $\tau$. In particular $f=b+a(t-\tau)^d$ and $g=b+a'(t-\tau)^e$. Their common center is rational from the next-to-leading coefficient of $f$. Divide the absolute values of $f(t)-b$ and $g(t)-b$ by their values at $\lambda$. This gives
\[
       \frac{b-z_k}{b-L}=\left(\frac{b-z_i}{b-L}\right)^{e/d}.
\]
The left side is strictly greater than the base on the right, which lies between zero and one. This contradicts $e\ge d$ and finishes the curve proof.

## Adjacent cuts and growth rates

For $k=i+1$, $z_i-z_k=s_i/3$. A fixed curve containing infinitely many such pairs also gives a fixed curve in $(z_i,s_i)$. Embed it using the coordinates $z,s,s^{-1}$. All three are integral outside 2 and 3. The nonconstant $s$ has a pole and at least two distinct geometric zeros on the smooth completion. Indeed a unique zero would be rational. The limits $s_i\to0$ in both the real and binary fields would then approach that same point on the completion after passage to subsequences. The rational function $z$ is regular there by its finite real limit and would take both values $L$ and $b$, which differ. Every zero and pole of $s$ is omitted in the chosen affine embedding, so Siegel gives finiteness.

The growth rate, if it exists, is finite since $x_{j+1}+1\le(3/2)(x_j+1)$. For rate zero, $1\le A_j\ll_b x_j$ by (1) and boundedness of $\rho_j$. For rate $\ell>0$, (1) gives $s_j=\exp(-\ell j+o(j))$. Summing its geometric upper bound with any rate $\ell-\eta>0$ and retaining the first term for the lower bound gives $\rho_j=\exp(-\ell j+o(j))$, hence $\log A_j=o(j)$.

Finally take any fixed rational map defined by rational polynomials after clearing denominators. Its indeterminacy locus and the inverse image of every hyperplane not containing its image lie in proper algebraic subsets of the plane. Curve avoidance discards their intersections with our sequence, up to finitely many dates for each fixed subset. Work in independent rational coordinates on its span. The Subspace Theorem proves (3) there. Its output height tends to infinity since bounded-height rational points are finite and the map has proper fibers. Intrinsic linear dependencies among a redundant choice of coordinates are removed before choosing local frames.

## Scope

The separated-tail bound in the [earlier result](parity-truncations-resist-three-place-approximation.md) gives a constant lower bound for direct forms, even without algebraic coefficients, under its separation assumptions. The present conclusion for two cuts allows coalescing tails and arbitrary cut gaps. It uses algebraic coefficients and gives a qualitative height bound. It imposes no new upper bound on the speed of a hypothetical escaping integer orbit. Periodic orbits, including the additive control cycles, do not satisfy the nonrepetition hypothesis. Novelty beyond the cited comparisons is undetermined.
