---
id: moving-radicals-bound-square-loss-in-short-orbit-windows
kind: result
title: Moving radicals bound the square loss in short orbit windows
status: written
claim: >
  Assume rational-point truncated Vojta in arbitrary dimension. Fix positive
  odd b, m≥2 and ε>0. At any m distinct times with odd values on a positive shortcut
  3x+b trajectory whose span is J, the distinct-prime radical of their
  product has logarithm at least (m−1−ε) log x0 − O(b,m,ε)(J+1).
  For 0≤θ<1 at most floor(2/(1−θ)) odd sites have squarefree part at most
  H^θ in a window containing height H of span at most c(b,θ) log H, for
  all sufficiently large H. In windows of span o(log H), the limsup of
  the sum of the normalized square losses above any fixed positive threshold
  is at most two. Actual adjacent Pell squareclasses attain two.
authors:
  - OpenAI Codex research sessions (GPT-6, directed by Santiago Armstrong)
created: 2026-12-08
depends_on: [squarefree-height-along-odd-orbits]
assumes: [alpoge-2026-announced-rational-truncated-vojta, log-resolution-preserving-the-snc-locus, hindry-silverman-weil-height-machine]
certificates: [check_moving_radicals.py]
evidence: [check_moving_radicals.json]
tags: [radicals, squarefree-kernel, shortcut, orbit-height, vojta]
---

# Moving radicals bound the square loss in short orbit windows

## Statement

Assume the rational-point case of the [announced truncated Vojta inequality](../../../../sources/alpoge-2026-announced-rational-truncated-vojta.md). Its ground field and every point used here are rational, so the discriminant term is zero. The constants proved below are existential.

Fix a positive odd integer $b$, an integer $m\ge2$ and $\epsilon>0$. Let $x_0,\ldots,x_{m-1}$ be positive odd sites at distinct increasing shortcut times of one genuine $3x+b$ trajectory. Let $J$ be the time from the first selected site to the last. Then

$$
 \log\operatorname{rad}\!\left(\prod_{i=0}^{m-1}x_i\right)
 \ge (m-1-\epsilon)\log x_0-C_{m,b,\epsilon}(J+1).                 \tag{1}
$$

The radical counts distinct primes in the entire product, each once. The constant is uniform in the itinerary and choice of times. The integer $m$ is fixed. We use $T_b(x)=x/2$ on even integers and $(3x+b)/2$ on odd integers, continuing through cycles. Values at distinct times may coincide. All logarithms are natural.

Let $s(x)=\operatorname{sf}(x)$ be the product of the primes whose valuations in $x$ are odd, and define the normalized square loss $E(x)=\log(x/s(x))/\log(2x)$. If a shortcut window of span $J$ contains a value $H$, the following consequences hold.

* For fixed $0\le\theta<1$, some $c_{b,\theta}>0$ and $H_{b,\theta}$ work for every $H\ge H_{b,\theta}$. If $J\le c_{b,\theta}\log H$, at most $\lfloor2/(1-\theta)\rfloor$ odd clocks in the entire window have $s(x)\le H^\theta$.
* For each fixed $0<\delta<1$ and every sequence of windows with $H\to\infty$ and $J=o(\log H)$,

$$
 \limsup\ \sum_{x\text{ at odd clocks in the window}:\ E(x)\ge\delta} E(x)\le2.       \tag{2}
$$

The coefficient two is attained for every such $\delta$ and every fixed positive odd $b$. For fixed shortcut spans the earlier [squarefree-height theorem](../squarefree-height-along-odd-orbits/README.md) obtains the corresponding loss bound from rational abc. The present result allows the span to grow with the starting height. It estimates prime factors at those sites and leaves open whether a given positive orbit descends.

## Proof

**The moving-point estimate.**

Take the ordered $m+1$ rational sections of the $z$-line given by $0,1,\infty,k_1,\ldots,k_{m-2}$, with distinct values. Let $h_*(k)=1+\sum_i h(k_i)$ for the logarithmic rational height. Let $N(z,k)$ sum $\log p$ over primes where the projective reduction of $z$ equals the reduction of at least one of these marked points. It counts a prime just once, even when marked points collide after reduction. For $z$ outside the marks,

$$
 (m-1-\epsilon)h(z)\le N(z,k)+O_{m,\epsilon}(h_*(k)).             \tag{3}
$$

We prove (3) by induction over closed parameter subvarieties of the rational configuration space. The statement on a subvariety allows its implied constant to depend on that fixed subvariety. It suffices to consider a geometrically integral subvariety $B$ defined over $\mathbf Q$. For a rationally irreducible but geometrically reducible subvariety in characteristic zero, rational points lie in the pairwise intersections of the distinct conjugate components, a proper closed subset defined over $\mathbf Q$ after taking their union.

Resolve the projective closure of $B$ in the product of the parameter lines to obtain a smooth projective $\bar B$ with morphisms $k_i:\bar B\to\mathbf P^1$. Shrink to a nonempty open $U\subset B$ identified with an open in $\bar B$. Fix an embedding of $\bar B$ and an ample height $h_{\bar B}\ge1$. On $U$ we have $h_{\bar B}(b')\ll_B h_*(k)$, since the inverse rational map from the projective closure is represented on a dense open by forms of fixed degree. All subsequent removals of proper closed base subsets are handled by the induction.

On $Y=\mathbf P^1\times\bar B$ let $E$ be the reduced sum of the graphs of all $m+1$ sections, including the constant ones. They are disjoint over $U$. Write $H$ for the pullback of a hyperplane divisor on the $z$-line and $p:Y\to\bar B$ for the projection. The graph of a section $f$ has class $H+p^*f^*\mathcal O(1)$, so

$$
 K_Y+E\sim(m-1)H+p^*L
$$

for a fixed divisor class $L$ on $\bar B$. Take an embedded log resolution $\pi:\widetilde Y\to Y$ of $E$ defined over $\mathbf Q$ and isomorphic over $\mathbf P^1\times U$. The resolution exists in characteristic zero. [Log resolution over the simple-normal-crossings locus](../../../../sources/log-resolution-preserving-the-snc-locus.md)

Set $D=(\pi^{-1}E)_{\rm red}$. It has simple normal crossings. For compatible choices of canonical divisors the difference

$$
 V=K_{\widetilde Y}+D-\pi^*(K_Y+E)
$$

is supported over $\bar B\setminus U$. Choose an effective Cartier divisor $C$ in a sufficiently ample linear system on $\bar B$ containing the projections of its negative prime components. These projections are proper closed sets since the maps are proper. For sufficiently large integer $M$, $V+M\pi^*p^*C$ is effective. Shrink $U$ away from $C$. The height of an effective Cartier divisor is bounded below away from its support, and any fixed divisor height on $\bar B$ is bounded in absolute value by $O_B(h_{\bar B}+1)$. At the lift of $(z,b')$ above this open, it follows that

$$
 h_{K_{\widetilde Y}+D}\ge(m-1)h(z)-O_B(h_*(k)).
$$

This lower estimate follows from positivity off the support of the effective sum. [Weil height machine](../../../../sources/hindry-silverman-weil-height-machine.md)

Use the pullback of $H+p^*H_{\bar B}$ for Vojta's big divisor, where $H_{\bar B}$ is very ample. Its height equals $h(z)+h_{\bar B}(b')+O(1)$ by functoriality. After excluding finitely many fixed bad reduction primes, a reduction on $D$ maps to a reduction on $E$, then to an equality of reductions of $z$ and one of the original parameter marks. This follows by spreading out the fixed projective morphisms, the graphs and the inclusion of boundary supports. The discarded primes cost a fixed sum of logarithms even for arbitrarily high intersection multiplicities. Thus the truncated Vojta count on $\widetilde Y$ is at most $N(z,k)+O_B(1)$. With $S$ consisting of the archimedean place, Vojta gives (3) outside one proper closed subset of $\widetilde Y$.

To remove this exceptional set, identify its restriction above $U$ with a proper closed subset of $\mathbf P^1\times U$. On an affine base chart choose a polynomial $P(z,k)$ vanishing on that subset, nonzero in $\mathbf Q(B)[z]$. Such a polynomial exists by clearing denominators in an equation of its affine closure, since its generic fiber is a proper subset of the $z$-line. After shrinking $U$ we may take its coefficients to be fixed polynomials in the original affine parameter coordinates, at least one nonzero at every specialization in $U$. On the exceptional locus, the rational-root theorem gives $h(z)\ll_P h_*(k)$. To see this, clear the denominators of the specialized polynomial, discard initial zero coefficients, and bound the possible numerator and denominator of its nonzero rational root by the resulting coefficient height. At a nonzero constant specialization there is no root. Thus (3) holds everywhere over this dense open. Apply induction on dimension to the finitely many irreducible components of the deleted part of $B$. In dimension zero, rational parameter values are fixed and the exceptional set on the $z$-line is finite. The maximum of the finitely many constants proves (3) on the full configuration space. For $m=2$ the parameter space is already a point.

**True shortcut values.**

At shortcut clock $t$ from the first site, write $T_b^t(x_0)=3^{a_t}2^{-t}(x_0+\delta_t)$, where $a_t$ counts previous odd departures. The correction is zero initially, increases by $b2^t/3^{a_t+1}$ at an odd departure and stays unchanged at an even departure. At successive selected odd sites the corrections are strictly increasing, since each interval begins with an odd departure. Denote these corrections by $0=\delta_0<\delta_1<\cdots<\delta_{m-1}$. Each correction and each nonzero pairwise difference has height $O_b(J+1)$ by summing with denominator $3^J$.

In (3) set $z=-x_0/\delta_1$ and take the $m-2$ parameters $\delta_i/\delta_1$ for $i\ge2$. Their total height is $O_{b,m}(J+1)$, and $h(z)\ge\log x_0-O_b(J+1)$. Outside the primes 2, 3 and those in the numerator or denominator of the nonzero corrections and their differences, the reductions of all parameters are finite and $\delta_1$ is a unit. Each equality of reductions with a finite mark implies $p\mid x_i$ for the corresponding actual site, and equality with infinity is impossible. The sum of $\log p$ over the discarded primes is $O_{b,m}(J+1)$. This proves (1).

For every positive integer $n$, $2\log\operatorname{rad}(n)\le\log n+\log\operatorname{sf}(n)$, where $\operatorname{sf}$ denotes the squarefree part representing its squareclass. Since $\log x_i=\log x_0+O_b(J+1)$, (1) gives

$$
 \sum_{i=0}^{m-1}\log\bigl(x_i/\operatorname{sf}(x_i)\bigr)
 \le(2+2\epsilon)\log x_0+O_{b,m,\epsilon}(J+1).                  \tag{4}
$$

Consequently, for fixed $0\le\theta<1$ there are $c_{b,\theta}>0$ and $H_{b,\theta}$ such that every shortcut window of span $J\le c_{b,\theta}\log H$ containing a site of height $H\ge H_{b,\theta}$ has at most $\lfloor2/(1-\theta)\rfloor$ odd clocks with $\operatorname{sf}(x_i)\le H^\theta$. Indeed choose $m=1+\lfloor2/(1-\theta)\rfloor$, so that $m(1-\theta)>2$, then first choose $\epsilon$ and finally $c$ small compared to that strict gap. All selected site logarithms differ from $\log H$ by $O_b(J+1)$. The heights and times are those of the original integer map for every fixed positive odd $b$, including $1,5,7,13,61$.

**Loss above a fixed threshold.** When $J=o(\log H)$, all site logarithms in the window are $(1+o(1))\log H$ uniformly. Consequently $E(x)\ge\delta$ implies $s(x)\le H^{1-\delta/2}$ for large $H$. The cap just proved bounds the number of such clocks by $\lfloor4/\delta\rfloor$. If there are at most two, their losses already sum to at most two. Otherwise apply (4) to precisely the selected clocks, taking the maximum of its error constants over the finitely many possible $m\le\lfloor4/\delta\rfloor$. Dividing by each $\log(2x)=(1+o(1))\log H$ gives limsup at most $2+2\epsilon$. Letting $\epsilon$ decrease to zero proves (2). This argument keeps $\delta$ fixed. It does not bound the sum of arbitrarily many losses individually tending to zero.

**Attainment.** Write $(2+\sqrt3)^{2j+1}=P_j+Q_j\sqrt3$. Then $P_j^2-3Q_j^2=1$, $P_j\equiv2\pmod4$ and $Q_j$ is odd. The last two properties start at $(2,1)$ and are preserved on multiplying by $7+4\sqrt3$. Starting from $bQ_j^2$, the odd update and the following even halving give $b(P_j/2)^2$. Both odd sites have squarefree part $s(b)$ and both grow without bound. Their losses tend to one apiece, so (2) attains two even in windows of two shortcut steps. One may extend each of these windows forward by $\lfloor\sqrt{\log(bQ_j^2)}\rfloor$ steps to attain the same limit with growing spans. This is the [actual Pell pair in the fixed-window theorem](../squarefree-height-along-odd-orbits/README.md).

## Certificates

The finite replay checks 2,856 actual configurations of three through seven odd sites on the maps with $b=1,5,7,13,61$. It compares the primitive determinants for reduction at each moving mark and at infinity with the corresponding site after removing the explicitly charged primes. This includes 1,024 configurations with a repeated site and 2,049 with a site prime outside the charged set. The uniform height threshold comes from (3). [Certificate](check_moving_radicals.py) · [Receipt](check_moving_radicals.json)

## Remarks

Vojta formulated the truncated-count framework for varieties. Ascher and Javanpeykar, extending work of Ih on curves, derived height bounds uniform in families of proper hyperbolic varieties from Vojta. The points here lie on punctured rational curves and the count retains every distinct prime of boundary contact. [Vojta](https://arxiv.org/abs/math/9806171) · [Ascher and Javanpeykar](https://arxiv.org/abs/1609.05091)

A fixed-curve radicalized inequality under rational abc allows its constant to depend on the marked curve. Granville's bound for a fixed polynomial analogously permits dependence on that polynomial. Equation (3) absorbs the heights of all $m-2$ moving rational parameters with one constant for each fixed $m,\epsilon$. [Fixed-curve radicalized height inequality](https://www.sciencedirect.com/science/article/pii/S0022314X07000753) · [Granville’s fixed-polynomial bound](../../../../sources/granville-2007-squarefree-twists.md)
