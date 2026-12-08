---
id: one-first-hit-layer-detects-orbit-escape-at-every-scale
kind: result
title: One first-hit layer detects orbit escape at every height scale
status: written
claim: >
  On positive odd 3x+1, there is an absolute c>0 such that every positive
  odd ternary-unit root y and every r≥t≥0 satisfy F_r(y)≥c F_t(y) for the
  unsigned first-hit weights. For integer X→∞, the maximum of F_J(y)/y at
  the single common odd depth J=ceil(X/2), over odd unit y in [X,3X/2),
  tends to zero if every positive orbit is eventually periodic and has
  strictly positive liminf if an orbit escapes. The same dichotomy holds
  at J=ceil(X^β) for every H₂(log₃2)<β<1.
authors:
  - OpenAI Codex research sessions (GPT-6, directed by Santiago Armstrong)
created: 2026-12-08
depends_on: [finite-ternary-transfer-detects-the-least-hitting-source]
assumes: [valbuena-2026-positive-stationary-envelope, leen-2026-brownian-collatz-orbits]
certificates: [check_clock_front.py]
evidence: [check_clock_front.json]
tags: [first-passage, predecessor-trees, orbit-height, ternary-transfer]
---

# One first-hit layer detects orbit escape at every height scale

## Statement

Use the unabsorbed positive odd map $U(x)=(3x+1)/2^{v_2(3x+1)}$. Let $D_t(x)$ be the total number of binary divisions in $t$ odd steps, $\Omega_t(x)=3^t2^{-D_t(x)}$, and $\tau_y(x)$ the first odd time at $y$, with time zero included. The raw and first-hit weights at a positive odd root are
$$
 \rho_t(y)=\sum_{U^t x=y}\Omega_t(x),\qquad
 F_t(y)=\sum_{\tau_y(x)=t}\Omega_t(x).
$$
At time zero both equal one. For every positive odd $y$ coprime to three there is one absolute comparison, uniform in the root and both odd clocks:
$$
 F_r(y)\ \ge\ c\,F_t(y)\qquad(0\le t\le r).                       \tag{1}
$$
This applies on cycles as well. Thus a single terminal layer is within a fixed factor of the largest first-hit layer at any earlier depth. Odd multiples of three have no positive-depth preimages, which explains the restriction on the root. Sources in the sums may be multiples of three.

For integer $X\ge16$, fix the single common depth $J_X=\lceil X/2\rceil$. Define
$$
 P(X)=\max_{\substack{X\le y<3X/2\\y\text{ odd},\ 3\nmid y}}
            \frac{F_{J_X}(y)}y.
$$
If every positive orbit is eventually periodic, then $P(X)\to0$. If one positive orbit escapes, then $\liminf_{X\to\infty}P(X)>0$. In particular the test works at every sufficiently large height scale, and also along the dyadic scales alone. All periodic orbits, including possible further positive cycles, fall on the eventually periodic side. The same statements hold for $J_X=\lceil X^\beta\rceil$, where $H_2(\log_3 2)<\beta<1$ and $H_2$ is binary entropy in bits.

## Proof

**A lower bound on every raw layer.** Let $\mu$ be the stationary ternary Syracuse law, with Haar probability assigning $3^{-j}$ to a residue class modulo $3^j$. The exact cylinder identity is $\rho_j(p)=3^j\mu(p+3^j\mathbb Z_3)$. For $j\ge1$ and $3\nmid p$ this ball lies in the units. Valbuena's stationary density has a uniform positive lower bound there. Integration over the ball, and $\rho_0=1$, give
$$
             \rho_j(p)\ge c_0>0 \quad(3\nmid p,\ j\ge0)
$$
with $c_0\le1$. The cylinder and integer path weights agree because an integral inverse word at an odd positive root has positive odd sites throughout. [Stationary density floor](../../../../sources/valbuena-2026-positive-stationary-envelope.md) · [Finite transfer weights](../finite-ternary-transfer-detects-the-least-hitting-source/README.md)

**Keeping a first hit when extending a path.** Fix $t\ge1$. Group its first-hit paths by the state $b$ immediately after their first step. Then $b$ is a ternary unit and $\tau_y(b)=t-1$. The common remaining weight is $\Omega_{t-1}(b)$. The first-step weights $3\,2^{-e}$ into $b$ have sum at most two: the admissible exponents are one parity class of positive integers, determined by $2^e b\equiv1\pmod3$.

For each such $b$, the exponents $1\le e\le6$ give each ternary unit residue exactly once as $2^e b\bmod9$. The values $4,7$ therefore yield two distinct odd unit parents $p=(2^e b-1)/3$. At most one belongs to the forward orbit of $y$. Indeed $b$ reaches $y$, so a parent on that forward orbit must be the cyclic predecessor of $b$ on a cycle through $y$. Choose the other $p$. Its first arrival at $y$ is at depth $t$, and no ancestor path ending at $p$ can already have visited $y$. Its first-step weight is at least $3/64$.

All additional $r-t$ inverse steps at this $p$ may therefore be used and contribute at least $c_0$. Parents selected for distinct $b$ lead to disjoint extended paths, since the state $b$ occurs at the same prescribed clock on each. This retains at least $3c_0/128$ times $F_t(y)$. If $t=0<r$, take such a unit parent of $y$ outside its forward orbit and extend by $r-1$ steps. It contributes at least $3c_0/64$. The identity at $t=r=0$ completes (1).

Let $m_J(y)$ be the least odd source reaching $y$ by odd clock $J$. The existing first-hit peak estimate and (1) now give at that one depth
$$
 \frac{c_1}{m_J(y)}\le \frac{F_J(y)}{y}
   \le C_\alpha m_J(y)^{-\alpha},                                   \tag{2}
$$
for every $0<\alpha<1-H_2(\log_3 2)+1/351$, uniformly in $y,J$. [First-hit peak estimate, equation (1)](../finite-ternary-transfer-detects-the-least-hitting-source/README.md)

**What one height scale measures.** Write $A(X)$ for the least positive odd seed whose odd orbit ever reaches a value at least $X$, including its initial value. For $X\ge16$, the largest $a<X$ with $a\equiv3\pmod4$ has $U(a)=(3a+1)/2\ge X$, so $A(X)<X$. On the trajectory from $A(X)$, let $y$ be the first odd value at least $X$. Its predecessor is an odd $v<X$, giving $X\le y\le(3v+1)/2<3X/2$, and $3\nmid y$. All odd values strictly before this arrival are distinct since an earlier repeat would trap the orbit below $X$. There are at most $\lfloor X/2\rfloor$ such integers. Conversely every source counted by $m_{J_X}(y)$ in this target range reaches height $X$. We have proved the exact identity
$$
 \min_{\substack{X\le y<3X/2\\ y\text{ odd},\ 3\nmid y}}m_{J_X}(y)=A(X).
$$
Consequently (2) yields $c_1/A(X)\le P(X)\le C_\alpha A(X)^{-\alpha}$. The integer $A(X)$ is nondecreasing. If all positive orbits are eventually periodic, every finite set of seeds has bounded maximum height and $A(X)\to\infty$. If $a_*$ is the least escaping odd seed, the finitely many smaller odd seeds have bounded orbits, while $a_*$ crosses every height. Thus $A(X)=a_*$ for all sufficiently large $X$. Even starts have the same fate as their first odd value. This proves both limits claimed above.

For the shorter depth, fix $H_2(\log_3 2)<\gamma<\beta$. Uniform orbit sparsity bounds the number of distinct sites of any shortcut orbit in $[1,X]$ by $C_\gamma X^\gamma$. The distinct odd sites before the first crossing form a subset of this interval on that same orbit. For sufficiently large $X$ their count is at most $\lceil X^\beta\rceil$, uniformly in the minimizing seed. The same exact minimum identity and comparison then apply. [Orbit sparsity](../../../../sources/leen-2026-brownian-collatz-orbits.md)

## Certificates

The [finite replay](check_clock_front.py) checks the first crossing and the choice of a unit parent outside the target's forward orbit on explicit positive paths, including returns. The [receipt](check_clock_front.json) includes 116 integer height scales. At $X=1024$ the least odd seed is 27. It first crosses at 1079 after 26 odd steps, within the common deadline of 512. The uniform raw-layer floor is an analytic input.

## Remarks

At a fixed $X$, $A(X)$ itself can be found by following paths of odd values below $X$ until a first crossing or a repeat. A finite plateau in $A(X)$ does not decide whether it persists. The scales above give a single-depth formulation of the open uniform decay problem for the unsigned layers. No decay rate for $P(X)$ is assumed or obtained.

The [signed first-hit localization](../large-signed-first-hit-imbalances-track-bounded-sources/README.md) controls the change in inverse weight associated with source residues. Its small signed imbalance at most common-clock height scales is compatible with a positive unsigned layer that has already formed. Broader novelty is undetermined.
