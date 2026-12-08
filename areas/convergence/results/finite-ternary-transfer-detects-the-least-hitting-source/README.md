---
id: finite-ternary-transfer-detects-the-least-hitting-source
kind: result
title: Finite ternary transfer detects the least source reaching an odd target
status: written
claim: >
  For positive odd 3x+1, the largest first-hit ternary cylinder density through
  an arbitrary odd clock, divided by the target, is bounded below by a constant
  divided by the least source reaching the target by that clock, and above by
  a negative power of that source. The first crossing of a fixed transfer level
  recovers elapsed time along an escaping ray to bounded additive error. Through
  the ceiling of log base 3/2 of the target, every normalized raw layer is smaller
  than every fixed inverse power of log target for sufficiently large targets.
depends_on: [inverse-history-entropy-vanishes-at-high-trace-roots]
assumes: [weaver-2026-first-landing-power-bounds, weaver-2026-uniform-first-landing-floor, leen-2026-brownian-collatz-orbits, lyapunov-weaver-2026-periodic-dictionary-complexity]
authors:
  - Codex arithmetic and mathematical research lanes (OpenAI; directed by Santiago Armstrong)
created: 2026-12-08
certificates: [check_ternary_transfer.py]
evidence: [check_ternary_transfer.json]
tags: [first-passage, inverse-orbits, ternary-measures, stopping-time]
---

# Finite ternary transfer detects the least source reaching an odd target

Use the unabsorbed positive odd map $U(x)=(3x+1)/2^{v_2(3x+1)}$. Fix a positive odd target $y$ coprime to three. Let $\tau_y(x)$ be its first odd hitting time, including time zero, and put
$$
 m_J(y)=\min\{x>0:\ x\text{ odd},\ \tau_y(x)\le J\}.
$$
The source may be divisible by three. For an actual $t$-step path ending at $y$, let $D_t(x)$ be its sum of valuations and $\Omega_t(x)=3^t2^{-D_t(x)}$. The ternary Syracuse cylinder density and its first-hit part are
$$
 \rho_t(y)=\sum_{U^t(x)=y}\Omega_t(x),\qquad
 F_t(y)=\sum_{\tau_y(x)=t}\Omega_t(x),\qquad \rho_0(y)=F_0(y)=1.
$$
For every $0<\alpha<1-H_2(\log_3 2)+1/351$, with $H_2$ the binary entropy, there are an absolute $c>0$ and a constant $C_\alpha$ such that for every $J\ge0$,
$$
 \frac{c}{m_J(y)}\ \le\ K_J(y):=\frac1y\max_{0\le t\le J}F_t(y)
        \ \le\ C_\alpha m_J(y)^{-\alpha}.                         \tag{1}
$$
Both sides concern the largest individual layer. For nonperiodic $y$, $F_t=\rho_t$ at every depth. If $y$ has least odd period $q$ and lap multiplier $\lambda_C=3^q2^{-D_q(y)}$, then
$$
 F_t(y)=\rho_t(y)-\mathbf1_{t\ge q}\lambda_C\rho_{t-q}(y).         \tag{2}
$$
Every word removed in (2) consists of a path to $y$ followed by its true last lap. This includes a path starting at $y$ that completes a lap. Thus for the raw peak, the right side of (1) can be multiplied by $\sum_{i=0}^{\lfloor J/q\rfloor}\lambda_C^i$. To compute (2) through $J$, a direct forward trace from $y$ need only detect returns through $J$. The finite ternary recursion prices each outward exponent $e$ with weight $3\,2^{-e}$ and depends only on the root modulo $3^t$. [Weaver, §§7–9](../../../../sources/weaver-2026-uniform-first-landing-floor.md)

## Bounds on a first-hit layer

Every first-hit path has distinct sites through its arrival. The exact identity
$$
  \frac{\Omega_t(x)}y=\frac1x\prod_{i<t}\left(1+\frac1{3U^i x}\right)^{-1}
$$
puts this weight between $c/x$ and $1/x$ uniformly. Indeed, the distinct sites in $[2^h,2^{h+1})$ number at most $C2^{\theta h}$ for a fixed $\theta<1$, so the sum of their reciprocals over all octaves is bounded by an absolute constant. Taking $x=m_J(y)$ at its genuine first arrival proves the lower bound. [Orbit sparsity](../../../../sources/leen-2026-brownian-collatz-orbits.md) · [First-hit product, equation (23)](../../../../sources/weaver-2026-uniform-first-landing-floor.md)

Fix $t\le J$ and write $m=m_J(y)$. For any finite collection $S$ of unit **off-cycle** endpoints with first-hit time $t$, their visiting basins are disjoint. A trajectory visiting two such endpoints before hitting $y$ would have two different positions exactly $t$ steps before the same first visit. Visiting a second endpoint after $y$ would make that endpoint cyclic. Take the source scale $X$ large enough for all $x\in S$. At least $c'X/x$ odd starts in $(X/4,X]$ first land at or below $x$ exactly at $x$. With $R=\lfloor m/2\rfloor$, every counted source stays above $R$ until $x$. Every site between $x$ and $y$ also exceeds $R$, since it reaches $y$ in at most $J$ steps. Consequently the first odd landing at or below $R$ of every counted source is the **same** label as that of $y$, allowing failure. The uniform upper bound for a singleton or failure in this source window is $C_\alpha R^{-\alpha}$. Disjointness and then the supremum over finite $S$ yield $\sum_{x\in S}1/x\ll_\alpha m^{-\alpha}$ for the whole off-cycle unit layer. For bounded $m$, use its trivial landing probability upper bound one. The one possible cyclic endpoint at depth $t$ contributes at most $1/m$. [First-landing lower bound, Theorem 14](../../../../sources/weaver-2026-uniform-first-landing-floor.md) · [First-landing upper bound, Theorem 1](../../../../sources/weaver-2026-first-landing-power-bounds.md)

For $t\ge1$, each endpoint with $3\mid x$ has a distinct unit sibling $x'=4x+1$ with $U(x')=U(x)$ and $1/x\le5/x'$. The sibling has first hitting time $t$ unless $x'=y$. This exception occurs for at most one $x$ and costs at most $1/m$. The depth-zero layer consists of $y$ alone. This proves the upper bound of (1) for all targets in the statement.

## Recovering the elapsed odd clock

Fix a nonrepeating odd orbit $y_n=U^n(b)$. Its sites are units after the first odd step. Fix $0<\sigma<c/b$, and let $j_n$ be the least $J$ with $K_J(y_n)\ge\sigma$. Since $b$ first reaches $y_n$ at time $n$, (1) gives $j_n\le n$. Conversely (1) gives a start at most $(C_\alpha/\sigma)^{1/\alpha}$ reaching $y_n$ by $j_n$. For each of the finitely many such possible starts $z$ that meets the ray, let its first intersection be $U^{s_z}z=y_{h_z}$. Every subsequent visit to $y_n$ occurs at clock $s_z+n-h_z$. Thus
$$
         n-\max_z\max(0,h_z-s_z)\ \le\ j_n\ \le\ n .
$$
The additive error may depend on the ray and the level but is independent of $n$. The argument gives neither a uniform numerical error nor a decision procedure for the existence of an escaping ray.

## At the maximal growth clock

Fix $C_0$ and put $A=3/2$. There is an absolute $c_1>0$ such that, uniformly for integers $0\le J\le\log_A y+C_0$ and sufficiently large $y$ (depending on $C_0$),
$$
 \max_{0\le t\le J}\frac{\rho_t(y)}{y}
 \ \le\ \exp[-c_1\log\log y\,\log\log\log y].                    \tag{3}
$$
Here and below, logarithms without a base are natural. In particular (3) beats every fixed inverse power of $\log y$.

Let $b=m_J(y)$ reach $y$ in $t\le J$ steps, of which $d$ have valuation at least two. At a valuation-one step the shifted height $v+1$ is multiplied by $A$. At each other step $U(v)+1\le v+1$. Thus $y+1\le A^{t-d}(b+1)$, so $d\le C_0+\log_A(b+1)$. Put $v=\log(b+C)$ with a sufficiently large absolute $C$. For $b$ above a threshold depending on $C_0$, this bounds $d$ by an absolute constant times $v$. Such a threshold is eventually exceeded uniformly: every fixed seed has infinitely many valuations at least two, since an eventual run of ones would require its positive initial shifted height to be divisible by every power of two. Together with the shifted-height inequality, no bounded seed can reach arbitrarily large $y$ by this deadline.

Weaver's uniform dictionary-length theorem with the single-letter dictionary $(2)$ gives
$$
 t+1\le C v\exp\!\left(C\frac{d+1}{\log(d+2)}\right).
$$
The path to large $y$ avoids $1$, the only positive cycle of this dictionary. Each valuation greater than one can be a single counted piece, so the minimal cost is at most $d$. Monotonicity and the bound on $d$ now give $\log(t+1)\le C'v/\log v$ for large $b$. If $b\le\sqrt y$, the ordinary growth bound $y+1\le A^t(b+1)$ gives $t\gg\log y$. Hence $v\gg\log\log y\,\log\log\log y$: first $v\gg\log\log y$, then substitute $\log v\gg\log\log\log y$. The same lower bound is immediate for $b>\sqrt y$. [Uniform orbit-length estimate](../../../../sources/lyapunov-weaver-2026-periodic-dictionary-complexity.md)

Apply (1) at any fixed admissible $\alpha$. For a periodic root the elementary cycle identity gives $y\le 2^{5q}$, so the extra sum in (2) has boundedly many terms when $J\le\log_A y+C_0$. This proves (3) for the raw peak as well as the first-hit peak. In particular, at a sequence of roots whose stationary trace $g(y)$ is at least $\epsilon y$, all the finite cylinder densities in (3) are $o(g(y))$. The stationary trace is defined using a fixed-root Cesàro average over arbitrarily large depths. Estimate (3) controls a different order of limits and does not establish the full-depth bound on canonical path probabilities. [Critical depth, cycle size and inverse law](../inverse-history-entropy-vanishes-at-high-trace-roots/README.md)

## What uniform decay at all depths would establish

Every positive integer is eventually periodic if and only if
$$
             \sup_{J\ge0} K_J(y)\ \longrightarrow\ 0
        \quad (y\longrightarrow\infty,\ y\ {\rm odd},\ 3\nmid y).
$$
Indeed, if every orbit is eventually periodic, the forward orbits of starts up to any fixed bound visit only finitely many sites. Thus $m_J(y)$ tends to infinity uniformly in $J$, and the upper bound in (1) applies. Conversely a nonrepeating ray from a fixed odd start $b$ tends to infinity, consists of units after its first step, and has $K_n(U^n b)\ge c/b$. This equivalence allows any number of cycles. The unrestricted depth range is essential to this argument.

## Prior work and finite checks

Weaver's paper 12, Corollary 5, identifies the raw weights with actual paths and bounds every normalized layer at a nonperiodic root by a constant times its entire predecessor density. Its proof already separates the cyclic endpoint and sums complete laps at periodic roots. Theorem 15 combines first-landing lower bounds at individual ancestors to construct unusually large landing atoms. Paper 102 uses a common landing label to control the least ancestor of an immediate parent. Here the minimum is taken among all realized paths up to a specified hitting clock, and the observable is the peak of finite ternary densities. Wren's paper 105 compares tails of the physical last parent with its least ancestor at a fixed root. Its observable and quantifiers differ from (1). [Paper 12, §§7 and 13–14](../../../../sources/weaver-2026-uniform-first-landing-floor.md) · [Paper 102, Proposition 6](../../../../sources/weaver-2026-first-landing-power-bounds.md) · [Wren, paper 105](https://rstation.ai/problems/collatz/papers/105)

The checker sums the geometric exponent tails exactly through depth four in every ternary class modulo 81. It compares these values with literal integer paths with exponents at most 12, charging the omitted paths by a union bound. At the target 1, the raw depth-two density is $8/7$ and its first-hit part is $11/28$. At target 17 the least sources through depths zero, one and two are 17, 11 and 7. The checker also verifies the return subtraction on finite positive source sets for the native cycles of $3x+d$ with $d=1,5,7,13,61$. These checks concern exact finite arithmetic. The analytic estimates in (1) and (3) apply to $d=1$. [Checker](check_ternary_transfer.py) · [Receipt](check_ternary_transfer.json)

## History

- 2026-12-08. Written for finite transfer layers and a time-limited minimum over actual integer sources.
