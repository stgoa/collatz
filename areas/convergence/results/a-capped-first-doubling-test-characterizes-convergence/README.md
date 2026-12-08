---
id: a-capped-first-doubling-test-characterizes-convergence
kind: result
title: A capped first doubling test characterizes convergence
status: written
claim: >
  For the positive shortcut 3x+1 map, let G consist of starts reaching 1 without
  ever exceeding twice their start. Its upper natural density equals one minus
  the fair-parity doubling probability if and only if every positive orbit
  reaches 1. Tao's first-passage stabilization gives the logarithmic peak law
  through the attained global minimum with no convergence assumption. The
  converse uses an elementary density deficit and Lau's predecessor lower bound.
authors:
  - OpenAI Codex research sessions (GPT-6, directed by Santiago Armstrong)
created: 2026-12-08
depends_on: [lau-density-formal-replay]
assumes: [tao-2019-almost-all, lau-2026-positive-density]
certificates: [check_peak_ceiling.py]
evidence: [check_peak_ceiling.json]
tags: [convergence, shortcut, logarithmic-density, first-passage, excursions]
---

# A capped first doubling test characterizes convergence

## Statement

Use $T(n)=n/2$ on even positive integers and $T(n)=(3n+1)/2$ on odd positive integers, with its actual cycle $1,2$. Let $G$ contain the starts reaching 1 without ever exceeding $2n$. Membership takes at most $2n$ shortcut steps: stop at 1, a strict crossing, or a repeated state. A trajectory reaching 1 cannot subsequently exceed $2n$.

Let $B_i$ be independent fair bits, $S_j=3^{B_1+\cdots+B_j}/2^j$, $S_0=1$, $M=\sup_{j\ge0}S_j$ and $w=\Pr(M>2)$. Then
$$
  \text{every positive start reaches 1}
  \quad\Longleftrightarrow\quad \overline d(G)=1-w.                    \tag{1}
$$
Here $\overline d$ is upper natural density. Neither side of (1) is established. The forward implication uses Tao's first-passage stabilization. The reverse uses Lau's predecessor theorem, after an elementary estimate requiring neither external input.

Write $P_*(n)=\max_{0\le j\le\tau_*(n)}T^j(n)$, where $\tau_*$ is the **first shortcut clock attaining the minimum of the entire orbit**. The minimum is attained even on an unbounded orbit. In logarithmic distribution $P_*(n)/n$ converges weakly to $M$, without assuming convergence of any positive orbit to 1. More precisely, for every $a>1$,
$$
 d_{\log}\{P_*(n)>an\}=\Pr(M\ge a).
 \tag{2}
$$
The right side includes equality: an attained slope $a>1$ has positive affine correction. At $a=1$ the logarithmic probability of a strict crossing is $\Pr(M>1)$. In particular $d_{\log}\{P_*(n)\le2n\}=1-w$, since no positive-length slope equals 2. If every orbit reaches 1, $P_*$ is the peak through its first visit to 1, and the last set is $G$.

## Proof

**Exact parity and short paths.** Each word of $j$ shortcut parities fixes one class modulo $2^j$. Lifting a class by $2^j$ preserves its first $j$ bits and reverses the next, because the numerator slope after clearing $2^j$ is odd. On that word
$$
  T^j(m)=(3^u m+A_j)/2^j,qquad 0\le A_j\le 3^j-2^j,                  \tag{3}
$$
where $u$ counts odd departures. An even step preserves $A_j$, an odd step sends it to $3A_j+2^j$, proving the bound and strict positivity after any odd departure. The fair slopes form a positive mean-one martingale, so $\Pr(M>t)\le1/t$ for $t\ge1$ by stopping at the crossing or a finite horizon. Also $\mathbb E\sqrt{S_j}=\rho^j$ for $\rho=(1+\sqrt3)/(2\sqrt2)<967/1000$. In particular $S_j\to0$ almost surely by Markov's inequality and summation, so $M$ is attained.

Let $\alpha=1.001$ and $N_y$ be an odd start in $[y,y^\alpha]$ sampled with weight proportional to $1/m$. Through $J=\lfloor(\log_2 z)/4\rfloor$ shortcut steps, for $y=z$ or $z^\alpha$ its parity law differs from fair bits **conditioned on the first being one** by $O(2^J/y)$. Indeed summation by parts on each residue progression bounds the unnormalized harmonic error there by $O(1/y)$, and the odd harmonic mass of the interval is comparable to $\log y$. A probability bound for unconditioned fair bits is at most doubled after this conditioning.

We use two consequences. At the top, for $m=N_x$, the orbit has an odd landing at or below $x^{\alpha^{-4}}$ by the end of the first $J=\lfloor(\log_2 x)/4\rfloor$ steps **or the halving sequence immediately following them**, with probability $1-O(x^{-c})$. Before that landing the probability of a shortcut state at least $m$ after fixed clock $H$ is
$$
 O\!\left(\sum_{j>H}\rho^j\right)+O(x^{-c}) .                        \tag{4}
$$
For the second consequence start fresh at $N_{z^\alpha}$, and put $z'=z^{1/\alpha}$. With probability $1-O(z^{-c})$ the path reaches an odd state at most $z'$ and every shortcut state through that landing is below $z^{\alpha^3}$.

Here and below $c>0$ may decrease between bounds. For either consequence $\Pr(S_J>z^{-1/100})\ll z^{-c}$, using $\rho^{25}<1/2$, Markov's inequality and the parity comparison (at the top put $z=x$). The additive term in (3) is $O((3/2)^J)$ after division by $2^J$. Since $\alpha-1/100<\alpha^{-4}$ and $\alpha^2-1/100<1/\alpha$, the endpoint lies below the required threshold. If it is even, the successive halvings to the next odd state only decrease it. For (4), with $j\le J$ the intercept $3^j<m$, so $T^j(m)\ge m$ forces $S_j>1$ for $j>0$; $3^u=2^j$ is impossible. Sum the square-root moment bound over $j>H$. For the fresh source, a visit to $z^{\alpha^3}$ by $J$ requires $\max_{j\le J}S_j\ge z^{\alpha^3-\alpha^2}/2$ for large $z$, by (3). The martingale bound makes its probability $O(z^{-c})$.

**Transport of the interposed peaks.** For an odd state $v$, let $Q_z(v)$ be the first odd state at most $z$, or a distinguished cemetery value on failure, kept fixed by further passages. These maps compose for decreasing cutoffs. Put $\nu_z=\mathcal L(Q_z(N_{z^\alpha}))$. Tao's corrected Proposition 1.11, equations (1.18)–(1.20), compares $Q_z(N_{z^\alpha})$ to $Q_z(N_{z^{\alpha^2}})$ in total variation with error $O((\log z)^{-c})$. Tao uses 1 on failure; his separate $O(z^{-c})$ failure bound for both source laws permits replacement by the cemetery value. [Tao, *Almost all orbits of the Collatz map attain almost bounded values*](../../../../sources/tao-2019-almost-all.md)

Set $z_i=x^{\alpha^{-i}}$ and $\lambda_i=\mathcal L(Q_{z_i}(N_x))$. The identity $\lambda_1=\nu_{z_1}$ starts the induction. Projecting from the preceding cutoff by $Q_{z_i}$ contracts total variation. The projected reference law uses the fresh source $N_{z_i^{\alpha^2}}$, so Tao's estimate gives
$$
 d_{\rm TV}(\lambda_i,\nu_{z_i})
 \ll\sum_{j=2}^i(\log z_j)^{-c}\ll_\alpha(\log z_i)^{-c}.             \tag{5}
$$
Importantly, the event that the segment from an upper landing to its **next** lower landing exceeds a specified height is a deterministic test of the upper landing. Declare failure bad. Under $\nu_{z_i}$ this segment is contained in the literal path from a fresh $N_{z_i^\alpha}$ through its first odd state at most $z_{i+1}$. Thus (5) and the fresh-source estimate bound the chance of failure or reaching $z_i^{\alpha^3}$ on that segment by $O((\log z_i)^{-c})$ under $\lambda_i$. This uses no independence between consecutive segments and no conditioning on a successful history.

Fix large $R$ and take the last $z_L\ge R$, so $R\le z_L<R^\alpha$. For $i\ge4$ the cap $z_i^{\alpha^3}<x\le m$. Summing the errors from $i=4$ through $L-1$ costs $O((\log R)^{-c})$ by the same geometric series as (5). The top segment down to $z_4$ is covered by (4). We therefore reach an actual odd $u\le R^\alpha$ with no visit at or above $m$ after clock $H$ and before that landing, apart from probability
$$
 O\!\left(\sum_{j>H}\rho^j+(\log R)^{-c}\right)+o_{x\to\infty}(1).
 \tag{6}
$$
Every shortcut state before the landing is at least $u$: earlier odd states exceed $z_L$ and every intervening even segment decreases to its next odd state. For each of the finitely many possible $u$, its orbit up to its own first global minimum has finite peak. All these peaks are below $m$ once $x$ is sufficiently large for fixed $R$. Also $\tau_*(m)>H$ on a successful landing for all large $x$, because $T^j(m)\ge m/2^H$ through $H$ while $u\le R^\alpha$. Thus (6) bounds the error when the pre-minimum crossing test is replaced by the first $H$ shortcut steps. First let $x\to\infty$, then $R,H\to\infty$.

**Strict thresholds and all positive sources.** For fixed $H$, (3) compares every segment from the starting integer with its fair slope. At a level $a>1$ pure equality entails an odd departure and $A_j>0$, so equality contributes to a strict physical crossing. Unequal slopes have a positive separation from $a$ in the finite list and give the same comparison for large starts. At $a=1$ equality occurs only at time zero, where neither comparison crosses. For odd harmonic sources this gives the corresponding fair limit conditioned on its first bit being one.

Under harmonic sampling of **all** $n$ in $[x,x^\alpha]$, write $n=2^k m$ with $m$ odd. Each fixed $k$ has limiting mass $2^{-k-1}$ by residue counting; the remaining tail $k\ge K$ has upper limit $2^{-K}$. Given $k$, the odd interval for $m$ agrees with the standard window starting at $x/2^k$ up to a bounded multiplicative change of its upper endpoint, of normalized harmonic mass $o(1)$. The first $k$ steps halve and the subsequent threshold relative to $m$ is $2^k a$. This is exactly the decomposition of a fair word at its first one, including the strict rule for $k=0,a=1$. Equivalently one can compare the first $H$ bits directly for all starts and use (6) to discard their late crossings. The first global minimum of $n$ is on or after the initial halvings. These facts establish the claimed limit on the broad harmonic windows. Tiling backwards from $X$ by the endpoints $X^{\alpha^{-i}}$ gives ordinary logarithmic density: windows above a fixed large bottom height have uniformly small distributional error, and the remaining bounded range has harmonic mass $o(\log X)$. This proves (2), the case $a=1$, and weak convergence at every continuity point. If all starts reach 1 then the level-two noncrossing event is precisely $G$. Partial summation gives $d_{\log}(G)\le\overline d(G)$ whenever the logarithmic density exists.

More generally, if every integer up to $V$ has been verified to reach 1, then
$$
 \underline d_{\log}(G)\ge1-w-O((\log V)^{-c}) .
$$
Indeed choose $R=V^{1/\alpha}$ in (6). Every successful landing then has $u\le V$ and all its subsequent states stay below a fixed height depending on $V$. The finite-horizon comparison and odd-to-all reduction give the bound after taking $x,H\to\infty$ in order. Equivalently, Tao's Theorem 3.1 directly prices the missing nonconvergent sources, since none can enter $[1,V]$. The unspecified constants in Tao's estimate preclude a numerical deduction from a verification cutoff alone.

**Converse and finite deficit.** Write $B$ for the starts never reaching 1, $b=\underline d(B)$ and $W(t)=\Pr(M>t)$. For $q=2^{-k}$ the numbers $2^k m$ with $m\in B$ also fail to reach 1. Passing the no-doubling test for $H\ge k$ steps removes at most the $m$ whose next $h=H-k$ steps cross $(2/q)m$. Fixed-length parity words give these two tests their fair frequencies: no slope equals either integer power-of-two threshold. As $G$ avoids the surviving dilated members of $B$, taking $H\to\infty$ gives
$$
 \overline d(G)\le1-w-\sup_{k\ge0}q\{b-W(2/q)\}
                 \le1-w-\tfrac49 b^2 .                               \tag{7}
$$
For the second inequality use $W(2/q)\le q/2$. Choose adjacent dyadics $q,2q$ enclosing $0<b\le1$. The maximum of $s-s^2/2$ and $2s-2s^2$ is at least $4/9$ for $s=q/b\in[1/2,1]$, with equality at $2/3$. The case $b=0$ follows by $q\to0$. In particular the upper bound $1-w$ is elementary.

If a counterexample existed, remove its initial factors of two and take the next odd iterate to obtain a nonconvergent odd unit $t$ modulo three. Lau gives at least $\delta(t)M$ members of $B$ below $M$ for every $M\ge X_0(t)$, from actual distinct predecessors of $t$. Hence $b>0$, and (7) excludes equality. This finishes (1). [Lau's theorem](../../../../sources/lau-2026-positive-density.md) · [Pinned formal replay](../lau-density-formal-replay/README.md)

There is a finite version for a specified hypothetical bad unit $t$. Set $\delta=\delta(t)$, take $q=2^{-k}$ satisfying $q(\delta-q/2)\ge4\delta^2/9$, and put $h=H-k\ge0$. For $\lfloor qN\rfloor\ge X_0(t)$,
$$
 \frac{\#(G\cap[1,N])}{N}\le 1-w-\tfrac49\delta^2
 +\frac{\rho^{H+1}}{1-\rho}+\frac{2^H+2^h+3^h+1}{N}.                \tag{8}
$$
Indeed the global $H$-step no-crossing count is at most its fair fraction times $N$ plus $2^H$, since positive intercepts preserve slope crossings. Among $m\le\lfloor qN\rfloor$, the possible crossings cost at most the fair $h$-step fraction times $\lfloor qN\rfloor$ plus $2^h+3^h$: the first error counts an incomplete residue block, the second allows every $m$ too small for the integer gap to dominate (3). Subtract the remaining bad predecessors, bound the fair larger-threshold crossing probability by $q/2$, allow one for rounding, and sum the square-root moment bound beyond $H$. Taking both errors in (8) at most $\delta^2/9$ gives a deficit of $2\delta^2/9$ for every such $N$. This cutoff depends on the target and Lau's constants.

## Certificates

The [finite replay](check_peak_ceiling.py) checks parity-word counts, passage composition on positive trajectories, even halving tails, dyadic padding, and the scale comparisons in the proof. It includes actual positive-cycle controls for $3x+d$ with $d=1,5,7,13,61$. Equations (1) and (2) concern $d=1$. [Receipt](check_peak_ceiling.json)

On the first 65,536 positive starts, 37,202 reach 1 before strictly exceeding twice their start. On the first 1,048,576 starts the count is 602,691. The replay tabulates the maximum through the first visit to 1 inside the cap, with a separate outcome for a cycle or exit. Direct trajectories through 4,096 independently check that computation. The fair ceiling can be evaluated through an independent word count with a rigorous tail estimate. [Integer counts](check_peak_ceiling.json) · [Fair-walk calculation](../successive-doublings-identify-cycle-and-escape-densities/README.md#certificates)

## Remarks

The positive shortcut control with offset 5 gives a strict comparison. Every multiple of 5 remains a multiple of 5, so none reaches 1. On each of the other four residue classes modulo 5, the Chinese remainder theorem still gives every fixed binary parity word its fair frequency. Success requires absence of a crossing through every fixed horizon. Taking the horizon to infinity therefore bounds the upper density of the corresponding target-1 test by $4(1-w)/5$. A proof of saturation for offset 1 must distinguish the two maps even though their finite parity words have the same frequencies.

Weaver's Paper 215, Section 8, and Discussion 111 give a pre-minimum peak law in **natural** sampling under Leen's preprint inputs, as well as bounded-basin and capped-component applications. The logarithmic proof here uses Tao's published passage stabilization and its corrected version, and the upper-natural-density converse uses Lau's separate predecessor theorem. No effective rate of approach of $\#(G\cap[1,N])/N$ to the ceiling is known from this argument. [Prior peak argument](https://rstation.ai/problems/collatz/papers/215/v1) · [Discussion 111](https://rstation.ai/r/collatz/posts/111)
