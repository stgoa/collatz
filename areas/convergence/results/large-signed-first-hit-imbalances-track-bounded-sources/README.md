---
id: large-signed-first-hit-imbalances-track-bounded-sources
kind: result
title: Large signed first-hit imbalances occur only near bounded-source arrivals
status: written
claim: >
  Under the cited first-landing estimates and fixed-target ternary limit for the
  positive odd 3x+1 map, the number of odd depths at which a target's signed
  first-hit weight exceeds a fixed fraction of its height in absolute value is
  bounded uniformly over every positive odd target. Each exceptional depth is
  within a bounded number of steps after the first visit from a bounded
  positive odd source. Absolute normalized imbalances therefore average to zero
  uniformly over roots and over any growing number of distinct chosen depths,
  including for raw layers under a finite no-return mask.
depends_on: [finite-ternary-transfer-detects-the-least-hitting-source, escape-forces-a-persistent-signed-ternary-layer-imbalance]
assumes: [weaver-2026-ternary-harmonic-moments, weaver-2026-uniform-first-landing-floor, weaver-2026-first-landing-power-bounds, valbuena-2026-positive-stationary-envelope, leen-2026-brownian-collatz-orbits]
authors:
  - OpenAI Codex research sessions (GPT-6, directed by Santiago Armstrong)
created: 2026-12-08
certificates: [check_signed_first_hits.py]
evidence: [check_signed_first_hits.json]
tags: [inverse-trees, first-passage, ternary-transfer, orbit-clocks]
---

# Large signed first-hit imbalances occur only near bounded-source arrivals

## Statement

Use the positive odd map $U(x)=(3x+1)/2^{v_2(3x+1)}$. Write $\tau_y(x)$ for the first odd clock at $y$, zero when $x=y$ and infinite on a miss. Let $\Omega_r(x)=3^r2^{-D_r(x)}$, where $D_r$ is the total number of binary divisions in the first $r$ odd steps. Define the signed source weight $f(x)={\bf1}_{x\equiv2\pmod3}-{\bf1}_{3\mid x}$ and the signed first-hit layer
$$
 B_r(y)=\sum_{\tau_y(x)=r}\Omega_r(x)f(x).
$$

For every $\eta>0$ there are finite integers $R,H$ depending only on $\eta$ such that **for every positive odd root $y$**,
$$
 \{r\ge0:|B_r(y)|>\eta y\}
 \ \subseteq\!
 \bigcup_{\substack{u\le R\ {\rm odd}\\ \tau_y(u)<\infty}}
 [\tau_y(u),\tau_y(u)+H].                                             \tag{1}
$$
In particular the number of exceptional depths in the entire infinite depth range is bounded solely in terms of $\eta$. We obtain
$$
 \lim_{L\to\infty}\ \sup_{y\ {\rm odd}}
 \sup_{\substack{I\subset\mathbb Z_{\ge0}\\ |I|=L}}
 \frac1L\sum_{r\in I}\frac{|B_r(y)|}{y}=0.                            \tag{2}
$$
All constants here are existential. For raw signed layers $S_r(y)=\sum_{U^rx=y}\Omega_r(x)f(x)$, the same assertions apply to $S_r(y){\bf1}_{\{U^jy\ne y,\ 1\le j\le r\}}$. This mask can be computed at each tested depth. In particular it covers the mask through $r+1$ in the signed escape criterion. That criterion concerns a single prescribed depth per moving root, which (2) leaves open. [Signed escape criterion](../escape-forces-a-persistent-signed-ternary-layer-imbalance/README.md)

## Proof

**Fixed low-site rows.** The raw density $\rho_r(y)=\sum_{U^r x=y}\Omega_r(x)$ satisfies $S_r(y)=\rho_{r+1}(y)-\rho_r(y)$ because $\rho_1-1=f$. Weaver's Theorem 2, equations (4) and (5), proves ordinary convergence of this very $\rho_r(y)$ for each fixed positive odd integer. Thus $S_r(y)\to0$ at each fixed root. If $y$ has least positive odd period $q$, the weight of one lap is $\lambda=\Omega_q(y)<1$. Appending the last lap to any path of length $r-q$ gives exactly the paths arriving at $y$ at depth $r$ after an earlier visit. Consequently $B_r(y)=S_r(y)-\lambda S_{r-q}(y)$, interpreting negative-depth entries as zero. At nonperiodic $y$ one has $B_r=S_r$. In particular $B_r(y)\to0$ also at each fixed root. [Fixed-target scalar limit](../../../../sources/weaver-2026-ternary-harmonic-moments.md) · [Lap subtraction](../finite-ternary-transfer-detects-the-least-hitting-source/README.md)

Fix an integer $M\ge2$, let $A$ be the positive odds through $M$, and write $G_s(u)$ for the signed weight of starts whose **first** visit to $A$ is at site $u$ and clock $s$. For $v\in A$, let $t(v)$ be its first **positive** return time to $A$, wherever it lands. Partition raw arrivals at $u\in A$ with an earlier low visit by the **last** such visit. Multiplicativity of $\Omega$ gives the exact identity
$$
 G_s(u)=S_s(u)-
 \sum_{\substack{v\in A,\ t(v)\le s\\ U^{t(v)}v=u}}
 \Omega_{t(v)}(v) S_{s-t(v)}(v).                                     \tag{3}
$$
The prefix arriving at $v$ in (3) is unrestricted. All shifts belong to a fixed finite list, hence $G_s(u)\to0$ for every $u\in A$.

**Paths avoiding the cutoff.** Suppose $y>M$. For any $r\ge0$ the total unsigned weight, divided by $y$, of first-hit paths to $y$ whose sites through arrival all exceed $M$ is $O_\alpha(M^{-\alpha})$, for any fixed $0<\alpha<1-H_2(\log_3 2)+1/351$, where $H_2$ is binary entropy. We give the argument because there can be other, much smaller, sources of the same root and depth.

Each path from $x$ has normalized weight at most $1/x$, by multiplying $3z/(3z+1)$ over its departures. The visiting basins of distinct off-cycle sources at the same first-hit depth are disjoint. If one came after the other but before its first visit to $y$, their remaining first-hit times would differ. If it came after that visit, it would subsequently return to $y$, putting that second source on the cycle through $y$. For any finite set of such sources $x$ coprime to three, take one sufficiently high odd source interval $(X/4,X]$. The uniform first-landing lower bound supplies $\gg X/x$ sources first landing at or below $x$ precisely at $x$. All these disjoint families stay above $M$ until $y$. Their first landing at or below $M$ is therefore the same as the first such landing from $y$, allowing failure. The singleton-or-failure upper bound in this interval, applied on its two odd octaves, is $O_\alpha(M^{-\alpha})$. Summing and then taking the supremum over finite sets gives $\sum_x1/x\ll_\alpha M^{-\alpha}$. At most one cyclic source has first-hit depth $r$ and it costs at most $1/M$. For $r>0$ each source divisible by three maps injectively to its unit sibling $4x+1$ with the same next state and $1/x\le5/(4x+1)$. Its path still avoids $A$ and has the same first-hit time unless the sibling is $y$, a single exception costing at most $1/M$. At $r=0$ the only source is $y$. [First-landing lower bound, Theorem 14](../../../../sources/weaver-2026-uniform-first-landing-floor.md) · [First-landing upper bound, Theorem 1](../../../../sources/weaver-2026-first-landing-power-bounds.md)

**A finite list of arrival clocks.** Temporarily set aside $A$ and the points on cycles that meet $A$, a finite set of roots. For every remaining $y$ put $j(u)=\tau_y(u)$. The first visit to $A$ on a first-hit path to $y$, if present, occurs at some $u$ at time $r-j(u)$. Conversely, every signed prefix counted by $G_{r-j(u)}(u)$ concatenates with this actual first-hit suffix. An earlier visit to $y$ on that prefix would put $u$ and $y$ on one cycle meeting $A$. Writing $G_s=0$ for $s<0$ gives
$$
 \frac{B_r(y)}y=
 \sum_{u\in A:\,j(u)<\infty}
     \frac{\Omega_{j(u)}(u)}{y}\,G_{r-j(u)}(u)+E_{r,M}(y),
 \qquad |E_{r,M}(y)|\le C_\alpha M^{-\alpha}.                         \tag{4}
$$
Each coefficient is at most $1/u$. Choose $M$ to make the error smaller than $\eta/2$. By (3) there is a single $H$ with $\sum_{u\in A}u^{-1}\sup_{s>H}|G_s(u)|<\eta/2$. Equation (4) gives (1) for the remaining roots. For the finite set put aside, fixed-root convergence gives one upper bound on all their exceptional depths. Enlarge $H$ by that bound and $R\ge M$ to include those roots. Each such root is then its own source with delay zero.

The uniform first-hit peak estimate gives $|B_r(y)|/y\le C$ for unit roots. A multiple of three has no positive-depth arrivals. By (1), at most $R(H+1)$ terms for any root exceed $\eta$. Every $L$-term average in (2) is consequently at most $\eta+CR(H+1)/L$. The same argument applies to the masked raw rows since they agree with first-hit rows before a return. [Uniform first-hit peaks, equation (1)](../finite-ternary-transfer-detects-the-least-hitting-source/README.md)

## Fixed depths and height ranges

At a fixed depth $r$ there are also at most $R(H+1)$ exceptional roots, independently of $r$. For each witness in (1) the root is $U^{r-s}u$ for some odd $u\le R$ and $0\le s\le\min(H,r)$. Each choice gives at most one root.

A further consequence concerns a common depth for every target in one height range. For each integer $X\ge2$ use $J_X=\lceil X/2\rceil$. Fix $H_2(\log_3 2)<\gamma<1$ and $\eta>0$. In any interval of integer scales $N\le X\le 2N$, there are at most $O_{\eta,\gamma}(N^\gamma)$ scales for which
$$
 \max_{X\le y<3X/2,\ y\ {\rm odd}} |B_{J_X}(y)|/y>\eta.
$$
Indeed, for each of the boundedly many pairs $(u,s)$ above, every exceptional target is a distinct value of the orbit of $u$ below $3N$. Orbit sparsity bounds the number of these values by $O_\gamma(N^\gamma)$. For each value its first visit has a unique clock, which fixes $J_X$ after adding $s$. At most two integers $X$ give that depth. This counting uses first arrivals even on periodic orbits. It concerns the signed difference at the selected depth. A large unsigned layer can persist there after its initial increase. [Orbit sparsity](../../../../sources/leen-2026-brownian-collatz-orbits.md)

## The two sides of the elapsed clock on an escaping orbit

Suppose a nonrepeating positive odd orbit $y_n=U^n b$ exists, with $b$ a ternary unit. Set $\rho_s=0$ for $s<0$. There is a constant $t_{\mathcal C}>0$ depending only on its component. For every $\varepsilon>0$ there are $N,M$ depending on the ray and $\varepsilon$ such that, simultaneously for every $n\ge N$,
$$
 \sup_{h\le-M}\frac{\rho_{n+h}(y_n)}{y_n}<\varepsilon,
 \qquad
 \sup_{h\ge M}\left|\frac{\rho_{n+h}(y_n)}{y_n}-t_{\mathcal C}\right|<\varepsilon .
$$
No assumption on the growth speed of this hypothetical orbit is required.

Indeed, let $Q_n=\prod_{i<n}3y_i/(3y_i+1)\downarrow Q_\infty>0$. The diagonal profile theorem gives uniform convergence on $\mathbb Z$ of $H_n(h)=\rho_{n+h}(y_n)/(y_nQ_n)$ to $H$, with $H(-\infty)=0$. By the fixed-target ordinary limit, $H_n(+\infty)=g(y_n)/(y_nQ_n)$ for every $n$. Uniform convergence makes these right-end limits Cauchy, and the limit $H(+\infty)$ of $H(h)$ as $h\to+\infty$ equals their limit. Positivity of the transfer along the first $n$ edges gives $\rho_{k+n}(y_n)\ge\Omega_n(b)\rho_k(b)$, so $H_n(+\infty)\ge g(b)/b>0$ by the unit trace floor. Taking $t_{\mathcal C}=Q_\infty H(+\infty)$ gives the two bounds. This is also $\lim_n g(y_n)/y_n$; rays in the same component share a tail and give the same constant. The proof supplies no effective width. [Uniform offset profile](../escape-forces-a-persistent-signed-ternary-layer-imbalance/README.md) · [Positive integer trace](../../../../sources/valbuena-2026-positive-stationary-envelope.md)

## Relation to the fixed-root results

For initial intervals $I=\{0,\ldots,L-1\}$ one can use Valbuena's earlier fixed-root absolute Cesàro convergence in place of Weaver's ordinary limit. It gives absolute Cesàro decay for every $S_s(u)$ and then by (3) for every $G_s(u)$. Nonnegative delays satisfy $\sum_{r<L}|G_{r-j}(u)|\le\sum_{s<L}|G_s(u)|$ uniformly in $j$. Applying (4), handling the set-aside roots by the same fixed-root mean and sending $M\to\infty$ proves the initial-interval assertion. The external fixed-target results do not state (1). The new quantifier bounds the total number of exceptional depths uniformly over all roots. Novelty beyond these sources is undetermined. [Valbuena's fixed-root corollary](../../../../sources/valbuena-2026-positive-stationary-envelope.md)

## Certificates

The [finite check](check_signed_first_hits.py) uses complete forward odd paths from a finite source mask. It compares signed sums formed directly with last-low subtraction and first-low concatenation. It tests lap subtraction and the return mask, including cycles for the offsets $1,5,7,13,61$. The [receipt](check_signed_first_hits.json) records these finite identities. The first-landing bounds and limiting scalar laws are external analytic inputs.
