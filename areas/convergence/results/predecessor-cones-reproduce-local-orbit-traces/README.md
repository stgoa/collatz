---
id: predecessor-cones-reproduce-local-orbit-traces
kind: result
title: Every predecessor cone reproduces the stationary trace along every local orbit
status: written
claim: >
  For the positive shortcut 3x+1 map, fix any target a coprime to 3 and any
  positive start n. There are arbitrarily large starts reaching a that approach
  n modulo every fixed positive modulus. On the same sequence,
  every fixed finite forward and inverse path eventually has the same branch
  legality and parities, and the corresponding sites converge both profinitely and in
  Valbuena's real-valued stationary first-hit trace.
assumes: [valbuena-2026-positive-stationary-envelope]
authors:
  - Codex Diophantine research (GPT-6, directed by Santiago Armstrong)
  - Codex research (GPT-6, directed by Santiago Armstrong)
created: 2026-12-08
certificates: [check_local_lifts.py]
evidence: [check_local_lifts.json]
tags: [predecessor-cones, first-hits, stationary-measure, arithmetic-progressions]
---

# Every predecessor cone reproduces the stationary trace along every local orbit

## Statement

Use the unabsorbed positive shortcut map $T(n)=n/2$ for even $n$ and $(3n+1)/2$ for odd $n$. Write $P(a)=\{m>0:T^t m=a\text{ for some }t\ge0\}$. Its inverse instructions are $I_0(x)=2x$ and $I_1(x)=(2x-1)/3$, the latter defined exactly when $x\equiv2\pmod3$. The arithmetic trace $g(x)$ measures weighted first hits from all positive integers to $x$, with a correction at periodic sites. Its normalization is given in the [source note](../../../../sources/valbuena-2026-positive-stationary-envelope.md).

Fix $a>0$ with $3\nmid a$, and any positive integer $n$. There exists one sequence $m_j\in P(a)$ tending to infinity in ordinary size with the following property. For every fixed finite word in $T,I_0,I_1$, the same prefixes are legal at $m_j$ and $n$ for all sufficiently large $j$. For each legal prefix $w$, the states $w(m_j)$ converge to $w(n)$ modulo every fixed positive integer (profinite convergence), and $g(w(m_j))\to g(w(n))$ in $\mathbb R$. This includes the empty word. In particular, throughout any fixed finite neighborhood one can simultaneously reproduce every valuation at any prescribed finite list of primes. Words describe paths in an unfolded graph. Two words ending at the same integer at $n$ can end at distinct integers at $m_j$.

Thus starts reaching $1$ can reproduce these local data around *any* positive orbit. The first hitting times of $a$ from $m_j$ tend to infinity, since $T^t(m)\ge 2^{-t}m$. At a unit $n$ the matching has $g(m_j)/m_j\to0$ while $g(n)/n>0$.

## Proof

**A scalar identity for lower envelopes.** Write $U=\mathbb Z_3^\times$, and let $\lambda$ be additive Haar probability on all of $\mathbb Z_3$. Let $M$ be any positive integer coprime to six, and $r$ a residue modulo $M$. For an integer function $f\ge0$ put
$$
e_k(z,r)=\inf_{m>0,\ m\equiv z\bmod 3^k,\ m\equiv r\bmod M} f(m),\qquad E_{f,M}(z,r)=\sup_{k\ge1}e_k(z,r).
$$
The Chinese remainder theorem makes every infimum nonempty. The cylinder functions increase to a lower semicontinuous envelope on each slice. Denote the $M=1$ envelope of $g$ by $E_g$. The source shows that $E_g(n)=g(n)$ at every positive integer, $g=0$ off $U$ and $g>0$ on integer units. Moreover $E_g$ is the greatest lower semicontinuous density of the stationary probability $\mu=E_g\lambda$. Define
$$
Lf(n)=\tfrac12 f(2n)+\tfrac32\mathbf1_{n\equiv2\ (3)}f((2n-1)/3).
$$
The trace satisfies $Lg=g$. Suppose $0\le f\le Cg$ for a finite $C$ and $Lf\le f$. Then, everywhere on $\mathbb Z_3$,
$$
 E_{f,M}(z,r)=m E_g(z)\quad\text{for every }z,r,\qquad m=\inf_{n>0,\,3\nmid n} f(n)/g(n),                 \tag{1}
$$
with $0\cdot\infty=0$.

Indeed $p(q)=\mathbf1_{q\text{ odd}}e_k(q,q\bmod M)$, for $k\ge1$, is bounded, periodic, supported on odd units and dominated by $f$. By the Chinese remainder theorem its mean over a period of length $2M3^k$ is $\tfrac12\int e_k\,d\nu$, where $\nu$ is the product of $\lambda$ with uniform probability on the $M$ slices. At any $N$ without positive return, apply Valbuena's periodic marked first-hit mean and inverse-layer bound to this same mask. After division by the odd-depth cutoff $K$ the mean tends to $2g(N)\operatorname{mean}(p)$ and the upper bound tends to $f(N)$. Hence
$$
 g(N)\int e_k\,d\nu\le f(N).
$$
Monotone convergence gives $A g(N)\le f(N)$, where $A=\int E_{f,M}\,d\nu$ is finite by taking $N=5$, whose orbit enters the $1,2$ cycle and for which $g(5)>0$. At every site $d=(Ag-f)_+$ satisfies $d\le Ld$. It vanishes at sites without positive return. Each cyclic site has just one cyclic predecessor. Around a primitive return of length $r$ with $o$ odd departures, iteration gives $d(N)\le3^o2^{-r}d(N)$. The forward return is affine with slope $3^o2^{-r}$ and strictly positive intercept, since a positive cycle has an odd departure. Its positive fixed point forces the slope below one. This proves $Ag\le f$ at every site, so $m\ge A$. Conversely $f\ge mg$, so restricting cylinder infima to a slice gives $E_{f,M}(z,r)\ge mE_g(z)$ and $A\ge m$. The nonnegative excess has zero integral on each of the finitely many slices (both sides are finite almost everywhere). For $m>0$, each $E_{f,M}(\cdot,r)/m$ is therefore a lower semicontinuous density of $\mu$ and is pointwise at most $E_g$ by maximality. For $m=0$ each slice vanishes everywhere by lower semicontinuity and full Haar support.

**Approximating an integer unit inside a prescribed cone.** For a unit $y>0$ use $f=(2-\mathbf1_{P(y)})g$. If $n\in P(y)$, all legal predecessors lie in $P(y)$. At all other $n$ their multipliers are at most two. Thus $Lf\le f$ and $m=1$. At a unit $x\notin P(y)$ fix any $r\bmod M$ and choose $q_j\equiv x\bmod 3^j$, $q_j\equiv r\bmod M$, with $f(q_j)$ within $1/j$ of the cylinder infimum of $f$. By (1), $f(q_j)\to g(x)>0$. Since $E_g(x)=g(x)$, lower semicontinuity gives $\liminf g(q_j)\ge g(x)$. Outside the cone $f=2g$, so eventually $q_j\in P(y)$ and $g(q_j)\to g(x)$. They tend to infinity since $x\notin P(y)$ and $q_j\to x$ ternarily.

For any prescribed target unit $a$ there are infinitely many positive odd unit predecessors $y=(2^s a-1)/3$ whose orbits reach $a$. Choose $s\ge1$ with $2^s a\equiv4$ or $7\pmod9$ using the order six of $2$ modulo nine. At most finitely many such $y$ lie on the orbit of $x$. If it never visits $a$, none can occur. If it visits $a$ just once, all occur at or before that visit. Two visits make the whole orbit finite. Choosing $y$ outside that orbit gives $x\notin P(y)\subseteq P(a)$. We can therefore approximate every unit $x$ by arbitrarily large $q_j\in P(a)$ with matching trace, in any independently prescribed class modulo $M$.

**Lifting the matching on both sides of the root.** Whenever $q_i\to x$ ternarily and $g(q_i)\to g(x)$, legality of each inverse branch stabilizes and corresponding children tend ternarily to the children of $x$. Lower semicontinuity bounds the liminf of each child trace from below by its value at $x$'s child. By $Lg=g$ their positively weighted sum converges to the sum of precisely those lower bounds. Each child trace must therefore converge to its own bound. Induction gives convergence on every fixed finite inverse tree, also at children divisible by three.

Now take $x=T^j n$. For all sufficiently large $j$ this is a unit, since the first odd departure enters the units permanently. Approximate $x$ inside $P(a)$ by a unit $x'$ as above, deep enough that its inverse tree through depth $2j$ matches in legality and every corresponding trace differs by less than $1/j$. Take $M_j$ to be the largest divisor of $j!$ coprime to six. Also require $x'\equiv x\bmod 3^{4j}M_j$, using the matching just proved with this fixed $M_j$ at stage $j$. Undo the true $j$-step word from $n$ to $x$ at $x'$, obtaining $m_j\in P(a)$ with $T^j m_j=x'$. If the word has $o$ odd departures then
$$
 m_j-n=2^j3^{-o}(x'-x).
$$
Thus $m_j-n$ is divisible by $2^j3^{3j}M_j$, so $m_j\to n$ profinitely. We can take $m_j>j$ since arbitrarily large $x'$ are available for each fixed $j$. More generally, to prescribe $m_j\equiv b\bmod M_j$ independently of $n$, choose $x'\equiv x+3^o2^{-j}(b-n)\bmod M_j$. All ternary matching and binary lifting still hold, with the prescribed residue replacing profinite convergence away from six.

On a legal path, an inverse instruction immediately followed by $T$ cancels. Each legal prefix consequently ends at a state reached after $t$ forward and then $s$ inverse instructions. For a fixed prefix and $j\ge t+s$, first undo $j-t$ true steps from $x$, then take these $s$ inverse steps. This lies within the matched depth $2j$ on both sides. The legality of the next instruction and forward parity stabilize by local convergence. On the appropriate residue classes all three fixed affine branches are continuous for the profinite topology (division by $2$ or $3$ only costs a fixed factor of precision). Starting from $m_j\to n$ this applies successively until the first illegal prefix, if any. Each legal endpoint has the asserted trace bound, proving the simultaneous statement.

## Certificates

The [finite replay](check_local_lifts.py) tests starts $1,3,6$, with corresponding larger starts reaching $1,1,5$. It checks all mixed paths through depths $4,4,5$, respectively, including forbidden extensions and congruences at the additional moduli $5,7,5$. At the cyclic base $1$, two labeled paths coincide at the base and separate at its lift. [Exact receipt](check_local_lifts.json) The trace limit uses the infinite first-hit results above.

## Lean

No Lean declaration for this result in this repository.

## Remarks

Zarnowski's Theorem 3 and Monks–Monks–Monks–Monks' Theorem 4.1 give unmarked predecessor congruences. The simultaneous real trace matching requires arithmetic beyond congruence continuity. Valbuena shows that $g$ is unbounded in every unit residue class. Priority for the trace statement is undetermined. [Zarnowski, *The congruence structure of the 3x+1 map*](https://www.fq.math.ca/Papers1/46_47-2/Zarnowski_1-09.pdf) · [Monks et al.](../../../../sources/monks-2013-strongly-sufficient.md)

## History

- 2026-12-08. Written deduction from Valbuena's arithmetic stationary envelope.
