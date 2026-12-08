---
id: escape-forces-a-persistent-signed-ternary-layer-imbalance
kind: result
title: Escape forces a persistent signed imbalance in the ternary inverse layers
status: written
claim: >
  Under the cited first-landing and inverse-layer estimates, on each nonrepeating positive odd 3x+1 orbit the normalized ternary inverse
  layers have a limiting profile uniform over all integer offsets from the
  elapsed odd clock. From some fixed site of the orbit the signed weight of
  depth-n ancestors in classes 2 and 0 modulo three, divided by the target
  height at time n, converges to a strictly positive constant. Uniform
  one-sided sublinear weight in the stated finite no-return tests is equivalent
  to eventual periodicity of all positive orbits, allowing arbitrary cycles.
depends_on: [first-contact-entropy-on-a-fixed-orbit, finite-ternary-transfer-detects-the-least-hitting-source]
assumes: [weaver-2026-uniform-first-landing-floor]
certificates: [check_diagonal_flux.py]
evidence: [check_diagonal_flux.json]
authors:
  - OpenAI Codex research sessions (GPT-6, directed by Santiago Armstrong)
created: 2026-12-08
tags: [inverse-trees, ternary-transfer, orbit-escape, natural-density]
---

# Escape forces a persistent signed imbalance in the ternary inverse layers

## Statement

Assume the analytic inputs named below. Use the odd map $U(x)=(3x+1)/2^{v_2(3x+1)}$ on positive odd integers. For $r\ge0$, let $D_r(x)$ be the division sum along $r$ odd steps and put $\Omega_r(x)=3^r2^{-D_r(x)}$. At every positive odd $y$ the mean-one ternary density at level $r$ is $\rho_r(y)=\sum_{U^r x=y}\Omega_r(x)$, with $\rho_0=1$. Define the signed quantity

$$
 S_r(y)=\sum_{U^r x=y}\Omega_r(x)
 \bigl({\bf1}_{x\equiv2\bmod3}-{\bf1}_{3\mid x}\bigr).
$$

**On every nonrepeating orbit there exists an odd site $a$ such that**
$$
       \lim_{n\to\infty}\frac{S_n(U^n a)}{U^n a}>0.                     \tag{1}
$$
Both the basepoint and the positive limit may depend on the orbit. In (1) one also has $n-\log_{3/2}(U^na)\to+\infty$.

Fix any real $C_0$. Every positive orbit is eventually periodic **if and only if**
$$
 \max_{\substack{0\le r\le(y-1)/2,\ r\ge\log_{3/2} y+C_0\\
                 U^j y\ne y\ (1\le j\le r+1)}}
       \frac{\max(0,S_r(y))}{y}\ \longrightarrow\ 0
 \qquad (y\to\infty,\ y\ {\rm odd},\ 3\nmid y).                     \tag{2}
$$
An empty maximum is zero. In particular $C_0=0$ gives a finite exact arithmetic test for each root, since $3^r\ge2^r y$ decides the lower cutoff. The equivalence also holds when both depth cutoffs are removed and the maximum is replaced by a supremum. A proof of the uniform upper bound in (2) remains open.

## Proof

**The moving layer profile.**

Write $y_n=U^n(b)$ on a nonrepeating ray. We may start at a unit since every positive odd successor is coprime to three. Write $d_y$ for the natural density of odd starts reaching $y$, relative to odd starts. Doubling shows this is also the density among all ordinary starts. Put
$$
 q_y=\frac{3y}{3y+1},\qquad Q_0=1,\qquad Q_n=\prod_{i<n}q_{y_i}.
$$
The simple-path product bound gives $Q_n\downarrow Q_\infty>0$ with an absolute lower bound. Indeed uniform orbit sparsity bounds the number of distinct ray sites in $[2^k,2^{k+1})$ by $C2^{\theta k}$ for some $\theta<1$, bounding $\sum_i1/y_i$ by a convergent geometric series. [First-hit product bound](../finite-ternary-transfer-detects-the-least-hitting-source/README.md)

Extend $\rho_t=0$ to integer $t<0$. For $h\in\mathbb Z$ let
$$
 H_n(h)=\frac{\rho_{n+h}(y_n)}{y_nQ_n}.
$$
There exists a bounded nonnegative $H$ on $\mathbb Z$ such that
$$
 0\le H(h)-H_n(h)\le C\bigl(d(\mathcal C)-d_{y_n}\bigr)
 \quad\hbox{for every }h,\qquad
 H(0)\ge1/b,\quad \lim_{h\to-\infty}H(h)=0,                       \tag{3}
$$
where $\mathcal C$ is the component of $b$. The right side tends to zero. In particular (3) concerns all offsets simultaneously.

To prove this, fix $z=y_{n+1}$ and $t=n+h$. The transfer recurrence at $t\ge0$ is
$$
 \rho_{t+1}(z)=\sum_{Ux=z}3\,2^{-v_2(3x+1)}\rho_t(x).
$$
For each parent the coefficient divided by $z$ equals $q_x/x$. Since $Q_{n+1}=q_{y_n}Q_n$, the parent $x=y_n$ contributes exactly $H_n(h)$ to $H_{n+1}(h)$. Every other unit parent is nonperiodic, so Weaver's Corollary 5 bounds $\rho_t(x)/x\le C d_x$ uniformly even at $t=0$. The predecessor basins of the other parents are disjoint and contained in the difference of the visiting basins of $z$ and $y_n$. Thus $\sum_{Ux=z,\ x\ne y_n}d_x\le d_z-d_{y_n}$, by first taking finite sums. [Weaver, equations (18) and (21)](../../../../sources/weaver-2026-uniform-first-landing-floor.md)

A parent divisible by three has $\rho_t(x)=0$ for $t\ge1$. At $t=0$ these parents together contribute at most $3/(zQ_{n+1})$, by summing $3\,2^{-e}$ over $e\ge1$. At $t=-1$ the increase is exactly $1/(zQ_{n+1})$; both layers vanish at smaller $t$. All these costs are $O(d_z-d_{y_n})$. Indeed, two exponents $1\le e\le6$ give $2^ez\bmod9$ respectively $4,7$. Their parents are distinct positive odd units of size at most $64z/3$. At least one differs from $y_n$, and its basin has density $\gg1/z$ by the unit predecessor floor. We obtain
$$
 0\le H_{n+1}(h)-H_n(h)\le C(d_{y_{n+1}}-d_{y_n})\quad\text{for every }h .
$$
The increasing basin densities converge to $d(\mathcal C)$ by the first-contact theorem. Telescoping proves uniform convergence and its upper bound in (3). The lower bound holds since $H_0(0)=1/b$. Finally $H_N(h)=0$ for $h<-N$; uniform approximation by $H_N$ gives the negative-end limit. [First contact on a whole orbit, equation (3)](../first-contact-entropy-on-a-fixed-orbit/README.md)

**One additional zero ternary digit.**

The depth-one density is $0,1,2$ at residues $0,1,2$ modulo three, respectively. This follows by summing $3\,2^{-e}$ over the compatible exponents. Applying the transfer $r$ times to $\rho_1-1$ gives
$$
                         S_r(y)=\rho_{r+1}(y)-\rho_r(y).             \tag{4}
$$
The identity includes the newly lost sources divisible by three. It is a finite arithmetic computation: at level $s\ge1$ the density is constant modulo $3^s$, and the compatible inverse terms repeat in their residues after $2\cdot3^{s-1}$ exponents. Their infinite geometric weight is summed exactly.

Some $h\le0$ has $H(h)>H(h-1)$ by (3), since otherwise $H(0)\le\lim_{j\to-\infty}H(j)=0$. Consequently $S_{n+h-1}(y_n)/y_n$ tends to $Q_\infty(H(h)-H(h-1))>0$. Taking the new start $a=y_{1-h}$ gives (1) at exactly its elapsed clock. Infinitely many of its valuations are at least two: an eventual run of ones from a positive $v$ would force $2^k\mid(v+1)$ for every $k$ by $U^k(v)+1=(3/2)^k(v+1)$. Each of these non-one steps satisfies $U(v)+1\le v+1$; the others multiply $v+1$ by $3/2$. Hence $n-\log_{3/2}(U^na)\to+\infty$. In particular the new ternary digit at these depths is zero, since $U^na<3^n$ eventually.

On the rebased ray take the infinitely many strict running maxima $y=U^na$. The $n$ earlier distinct positive odds are all smaller than $y$, giving $n\le(y-1)/2$. Hence (1) violates (2) even on its finite depth range. Conversely, suppose all positive orbits are eventually periodic. The minimum odd start reaching $y$ tends to infinity as $y$ increases, because finitely many starts then have a finite forward union. The uniform first-hit layer bound shows $\sup_s F_s(y)/y\to0$, where $F_s$ counts only first hits. If the root does not return through $r+1$, every depth-$(r+1)$ arrival is a first arrival, so $\max(0,S_r(y))\le\rho_{r+1}(y)=F_{r+1}(y)$. This proves (2) even with arbitrary nonnegative depths. The return condition protects this converse on hypothetical large cycles. [Uniform first-hit peaks, equation (1)](../finite-ternary-transfer-detects-the-least-hitting-source/README.md)

## Certificates

[The finite check](check_diagonal_flux.py) computes raw densities by forward transfer on residue classes and signed weights by inverse transfer. It verifies all 120 signed values through depth three, including $S_0(3)=-1$ and the periodic $S_1(1)=1/7$. It also prices the depth-zero boundary on 128 positive odd edges. The return test is replayed separately on the positive odd maps with offsets $1,5,7,13,61$, including cycles of lengths two and three. The [receipt](check_diagonal_flux.json) records these finite checks.

## Remarks

The earlier layer criterion uses the size of a whole first-hit layer. Here escape would force a one-sided difference of two consecutive raw layers on a single exact clock sequence. Uniform martingale estimates averaged over ternary residues do not directly control this integer test. Even if every jump in (1) is of size comparable to $U^n a$, the squared contribution of the single occupied residue of Haar mass $3^{-(n+1)}$ is $O_a((3/4)^n)$, since $U^na+1\le (3/2)^n(a+1)$. Thus those particular contributions are summable. The comparison concerns a necessary consequence of escape and does not establish the pointwise estimate.

Novelty beyond the comparisons above is undetermined.
