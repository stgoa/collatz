---
id: two-common-depths-recover-the-escaping-component-weights
kind: result
title: Two common inverse depths recover the ordered weights of escaping components
status: written
claim: >
  Under the cited analytic inputs for positive odd 3x+1, finite tests of
  mutually nonmeeting targets in each height interval recover, in decreasing
  order and with multiplicity, all survival-weighted escaping-component masses
  times log(4/3)/2. Two common inverse depths suffice, the second exceeding the
  first by any diverging number of odd steps. The finite ordered values are
  bounded by C(1+log(2k)/(J-K+1))/k at rank k for common depths K and J,
  and converge in every sequence norm ℓ^p with p>1. The sum over every
  admissible tuple is uniformly bounded once the gap is at least log X.
  Periodic components supply zero limiting weight.
authors:
  - OpenAI Codex research sessions (GPT-6, directed by Santiago Armstrong)
created: 2026-12-08
depends_on: [one-first-hit-layer-detects-orbit-escape-at-every-scale, large-signed-first-hit-imbalances-track-bounded-sources]
assumes: [valbuena-2026-basin-densities-and-canonical-traces, weaver-2026-uniform-first-landing-floor, weaver-2026-first-landing-power-bounds, leen-2026-brownian-collatz-orbits, weaver-2026-ternary-harmonic-moments]
certificates: [check_component_spectrum.py]
evidence: [check_component_spectrum.json]
tags: [inverse-trees, first-passage, orbit-components, orbit-escape]
---

# Two common inverse depths recover the ordered weights of escaping components

## Statement

Assume Weaver's two first-landing estimates, including the joint valuation hypothesis of Lemma 13 in the lower-bound manuscript. Also assume Valbuena's trace and component theorems and Weaver's ordinary-depth limit for the ternary layers. The shorter power depth uses the orbit sparsity estimate as well. These analytic inputs come from the cited manuscripts. The certificate below verifies finite instances.

Use the unabsorbed positive odd map $U(x)=(3x+1)/2^{v_2(3x+1)}$. Write $\tau_y(x)$ for its first hitting time of $y$ including time zero. A miss has infinite time. Write $D_r(x)$ for the total divisions in $r$ odd steps and define
$$
 \Omega_r(x)=3^r2^{-D_r(x)},\qquad F_r(y)=\sum_{\tau_y(x)=r}\Omega_r(x).
$$

For an integer $X\ge16$ use all positive odd targets $y\in[X,3X/2)$ coprime to three. Take $K=\lceil X/2\rceil$ and $J=K+s_X$ for any positive integer gaps $s_X\to\infty$. The result also holds for $K=\lceil X^\beta\rceil$ with fixed $H_2(\log_3 2)<\beta<1$, where $H_2$ is binary entropy in bits. For each target assign the value
$$
            V(y)=\min(F_K(y),F_J(y))/y .
$$
Call a set of targets admissible if their physical forward traces $\{y,Uy,\ldots,U^Jy\}$ are pairwise disjoint. Two clocks witnessing an intersection may be unequal. Let $v_k(X)$ be the largest possible minimum value among admissible sets of $k$ targets, or zero if no such set exists. Every test is finite given $X,K,J$. Ternary cylinder arithmetic gives each raw layer, and a forward return check removes complete laps to give $F$. Admissibility is also an exact finite computation. [Single-depth tests and layer computation](../one-first-hit-layer-detects-orbit-escape-at-every-scale/README.md)

An escaping component consists of odd starts sharing a tail up to a time shift, with no periodic site. Put $f_\infty(x)=\prod_{i\ge0}3U^i(x)/(3U^i(x)+1)$ and let $d_{\mathcal C}$ be the odd-relative logarithmic mean of $f_\infty{\bf1}_{\mathcal C}$. For these components set $t_{\mathcal C}=\tfrac12\log(4/3)d_{\mathcal C}$. The cited component theorem identifies $t_{\mathcal C}$ with the forward limit of the canonical trace divided by the site. Initial doubling preserves component membership and $f_\infty$, so the all-start and odd-relative logarithmic means agree. Each $t_{\mathcal C}>0$ and their sum is at most $\tfrac12\log(4/3)$. Arrange these numbers in decreasing order, counting ties, and pad by zeros if finite. Denote this sequence by $t_1,t_2,\ldots$. [Valbuena, forward component mass](../../../../sources/valbuena-2026-basin-densities-and-canonical-traces.md) · [Weaver, component-weight normalization](../../../../sources/weaver-2026-ternary-harmonic-moments.md)

Then for each fixed $k$ and every $p>1$,
$$
 \lim_{X\to\infty}v_k(X)=t_k,\qquad
 \lim_{X\to\infty}\sum_{k\ge1}|v_k(X)-t_k|^p=0.                     \tag{1}
$$
The tests have an ordinary limit over integer scales. They recover the largest component weight at $k=1$, including zero if all positive orbits are eventually periodic. The limits and their convergence rates are not evaluated here.

## Why the same component cannot be counted twice

The single-depth estimate gives $F_K(y)/y\le C m_K(y)^{-\alpha}$ for a fixed $\alpha>0$, where $m_K(y)$ is the least positive odd seed reaching $y$ by depth $K$. Thus for any $\eta>0$, every target with $V(y)>\eta$ is reached by depth $K$ from one of finitely many seeds $u\le R_\eta$. Eventually periodic seeds in this finite set have a finite forward union. Hence at sufficiently large $X$ each remaining seed under consideration belongs to an escaping component. Discard its initial site if it is a multiple of three, reducing its elapsed time by one. Write $y=U^n u$ for the resulting unit seed, with $n\le K$. On this finite list, $n\to\infty$ uniformly as $X\to\infty$.

On each such orbit the normalized raw layer at depth $n+h$ tends uniformly to $t_{\mathcal C}$ when both $n$ and $h$ tend to infinity independently. There are no returns, hence these raw layers are first-hit layers. Since $J-n\ge s_X$, the later value $F_J(y)/y$ differs from the corresponding $t_{\mathcal C}$ by $o_\eta(1)$ uniformly. [Two sides of the elapsed clock](../large-signed-first-hit-imbalances-track-bounded-sources/README.md)

For each component represented by the finite seeds, choose one point on their common forward tail. All prefixes before these chosen points have bounded height. At large $X$, any two eligible roots from that component lie on the same tail at positions between zero and $K$ after the chosen point. The earlier root reaches the later in at most $K\le J$ odd steps. Admissibility therefore assigns all its above-threshold roots to different actual escaping components. Taking $\eta$ smaller than any proposed positive excess over $t_k$ proves $\limsup v_k(X)\le t_k$.

Conversely, for $t_k>0$, take the $k$ components of largest weight and one fixed seed from each. Their first crossings of $X$ have targets in $[X,3X/2)$ because a step from $v<X$ ends at most at $(3v+1)/2<3X/2$. The targets are units and their traces are disjoint for every horizon. The clocks $n$ of the crossings tend to infinity. There are at most $X/3+O(1)$ distinct earlier positive odd ternary units below $X$, giving $K-n\to\infty$ for the linear depth. For the power depth choose $H_2(\log_3 2)<\gamma<\beta$. Uniform forward-orbit sparsity bounds the distinct earlier sites by $C_\gamma X^\gamma$, yielding the same gap. Both layers at each selected root then tend, after division by the root, to its component weight. This gives the reverse inequality, also trivial when $t_k=0$. [Orbit sparsity](../../../../sources/leen-2026-brownian-collatz-orbits.md)

## A uniform bound on the finite ranks

For any odd unit targets $y_1,\ldots,y_k$ with disjoint forward traces through $J$, and any $0\le K\le J$, we have
$$
 \sum_{i=1}^k\frac{F_K(y_i)}{y_i}
   \le C\left(1+\frac{\log(2k)}{J-K+1}\right).
$$
Consequently $v_k(X)\le C(1+\log(2k)/(J-K+1))/k$. In the stated height interval $k\le X$, so taking $J-K\ge\log X$ gives an absolute bound on the sum for every admissible tuple.

For a cutoff $M\ge2$ write $A=\{u\le M:u\text{ positive odd}\}$. Let $G_s(u)$ be the unsigned weight of starts first entering $A$ at $u$ at clock $s$. For $s\ge1$ there are nonnegative numbers $p_M(u)$ of sum at most one such that
$$
                       G_s(u)/u\le C p_M(u).                         \tag{2}
$$
One can use any simultaneous subsequential limit of the probabilities of the first low site of a uniform odd start in $(W/4,W]$ as $W\to\infty$; the same limit serves all $s$. To prove (2), each weight divided by $u$ is at most $1/x$ for its source $x$, by multiplying the factors $3z/(3z+1)$ along the path. Every source $x$ is above $M$. Among unit sources at the fixed first-hit depth, the off-cycle sources have disjoint visiting basins: a second such source visited later either has a different remaining first-hit time or returns to $u$ after $u$ was already visited, in which case it is cyclic. For any finite set of those $x$, Weaver's first-landing lower bound gives at least $cW/x$ starts first landing at or below $x$ exactly at $x$. Their first landing at or below $M$ is $u$. Summing, taking the common subsequential limit and then exhausting all $x$ bounds the sum of their reciprocals by $C p_M(u)$. At most one cyclic source has this first-hit depth, and its individual reciprocal is bounded by the same argument. Each $x$ divisible by three has the distinct unit sibling $4x+1>M$ with the same successor and the same first-low landing time, and $1/x\le5/(4x+1)$. This proves (2). At $s=0$ instead $G_0(u)=1$. [Uniform first-landing lower bound, Theorem 14](../../../../sources/weaver-2026-uniform-first-landing-floor.md)

Write $j_y(u)=\tau_y(u)$. Entry at the first low site on a first-hit path to $y$ gives the upper bound
$$
 \frac{F_K(y)}{y}\le C_\alpha M^{-\alpha}
        +\sum_{u\in A:\,j_y(u)\le K}\frac{G_{K-j_y(u)}(u)}u.          \tag{3}
$$
Indeed paths avoiding $A$ through arrival cost at most $C_\alpha M^{-\alpha}$ by the cutoff-avoidance estimate, with zero such cost if $y\le M$. All remaining paths factor at their first low visit and the subsequent actual first arrival at $y$. Each suffix coefficient divided by $y$ is at most $1/u$. Concatenation may overcount on a cycle meeting $A$, which preserves this upper bound. [Cutoff-avoiding paths](../large-signed-first-hit-imbalances-track-bounded-sources/README.md) · [First-landing power bound](../../../../sources/weaver-2026-first-landing-power-bounds.md)

Apply (3) at each depth $d\in[K,J]$. If a seed $u$ reaches two of the selected targets by $J$, then the earlier target reaches the later target within $J$, contrary to disjointness. For fixed $d$, (2) therefore bounds the sum of all terms with $d-j_y(u)>0$ across all targets by $C\sum_{u\in A}p_M(u)\le C$. A zero residual clock requires $d=j_y(u)$, the **first** arrival at $y$. Across all the targets and all the depths $d\in[K,J]$ there is at most one such pair $(y,d)$ per $u$. This remains true when $u$ lies on a cycle and visits the same target repeatedly. The cumulative cost of the zero terms is at most $\sum_{u\in A}1/u\le1+\log M$.

The path extension inequality gives $F_d(y)\ge cF_K(y)$ for every unit target and every $d\ge K$, including cyclic targets. Averaging (3) over $K\le d\le J$ gives
$$
 \sum_{i=1}^k F_K(y_i)/y_i\le C_\alpha\left(1+kM^{-\alpha}
                         +\frac{\log(2M)}{J-K+1}\right).
$$
All the terms used for this averaging are unsigned. Take $M=\max(2,\lceil k^{1/\alpha}\rceil)$ to obtain the bound above. The resulting envelope $C\log(2k)/k$ has summable $p$th powers for each $p>1$. Applying dominated convergence to the coordinate limits proves (1). [First-hit path extension](../one-first-hit-layer-detects-orbit-escape-at-every-scale/README.md)

## Certificates and comparison

The [finite check](check_component_spectrum.py) evaluates complete positive-integer first-hit layers for the native map through depth four by summing the geometric exponent classes. It independently enumerates bounded-exponent inverse words and checks the difference against the geometric tail. At greater depth and on the four additive controls it uses the declared source mask of positive odds through 1023. At each pair of clocks it compares direct enumeration of all admissible tuples with a separate computation of the maximum cardinality above each value threshold. It also checks the single zero-residual charge per low seed and the shared-tail clock on the control cycles. The [receipt](check_component_spectrum.json) reports the exact fractions and the source mask for each case.

Weaver's ternary harmonic and tilted reciprocal moments detect the total weighted escaping mass and individual divergent sources. Here each finite test uses a maximum over genuinely nonmeeting physical target traces in one height interval. It identifies the separate component weights with their multiplicities. Equation (1) gives no interchange of the scale limit with an unweighted sum over all ranks. [Weaver, Theorems 1–3](../../../../sources/weaver-2026-ternary-harmonic-moments.md)
