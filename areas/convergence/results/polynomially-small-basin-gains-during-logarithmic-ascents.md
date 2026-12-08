---
id: polynomially-small-basin-gains-during-logarithmic-ascents
kind: result
title: Polynomially small basin gains during logarithmically long odd ascents
status: written
claim: >
  In every large octave many positive odd 3x+1 starts reach any fixed odd
  target coprime to three and rise for a fixed positive multiple of their
  logarithmic height. The relative natural predecessor-density gain over the
  entire ascent and the relative density of a competing unit sibling have
  the same strictly negative power exponent. The selected starts reach the target
  at common first-hit times in each of the odd, shortcut and ordinary clocks.
assumes: [weaver-2026-small-gains-at-first-doublings, weaver-2026-first-landing-power-bounds, weaver-2026-uniform-first-landing-floor]
authors:
  - Codex structural research (OpenAI, directed by Santiago Armstrong)
created: 2026-12-08
tags: [first-passage, predecessor-density, inverse-orbits, odd-orbits]
---

# Polynomially small basin gains during logarithmically long odd ascents

On positive odd integers write $U(x)=(3x+1)/2^{v_2(3x+1)}$. Let $d(x)$ be the relative natural density of odd starts visiting $x$, including time zero. Set $A=3/2$. There is an absolute $c>0$ with the following property. Fix any positive odd target $a$ prime to three. In every sufficiently large $(X,2X]$ set $s=\lfloor c\log_2 X\rfloor$ and $\gamma=c\log_2 A>0$. There are $\gg_a X6^{-s}/\sqrt{\log X}$ distinct nonperiodic units $x$ reaching $a$, all with the same first-arrival times in the odd, shortcut and ordinary clocks. Their first $s$ odd exponents are one. At $u=U^s(x)$ they satisfy, uniformly on the selected family,
$$
 x d(x)=X^{\gamma+o(1)},\qquad
 \frac{d(u)-d(x)}{d(x)}=X^{-\gamma+o(1)},\qquad
 \frac{d(16x+5)}{d(x)}=X^{-\gamma+o(1)} .
$$
The integer $16x+5$ is a distinct unit parent of $U(x)$. In particular, take $a=1$ for a family of convergent starts. At the middle site $U^{\lfloor s/2\rfloor}(x)$, the actual next $s-\lfloor s/2\rfloor$ odd steps increase. Under either the canonical or the natural first-arrival law, the preceding $\lfloor s/2\rfloor$ exponents are all one with probability at least $1-X^{-\gamma+o(1)}$. The ordinary height of the middle site is a fixed power of $X$ up to constant factors, so both observations cover a positive multiple of its logarithmic height.

Weaver's Theorem 1 establishes the paired basin estimates with constant-factor precision for a polylogarithmic modulus budget. We use his negative-anchor estimate, fixed-total sampling and occupation argument. The change is to stop the density calculation at a threshold *above* the whole family, and apply a first-landing bound to the resulting set of actual integer sources. This permits a fixed positive power of $X$ as the modulus budget. The result concerns finite ascents on moving starts. It supplies neither a quadratic-in-logarithm ascent nor a positive lower bound for $d(x)$. [Weaver, paper 202](../../../sources/weaver-2026-small-gains-at-first-doublings.md) · [Weaver, paper 102](../../../sources/weaver-2026-first-landing-power-bounds.md)

## One depth in a target tree

Use the absolute constants $F,\delta>0$ of paper 202, §2 Input 2. Take $c=10^{-8}\min(1,\delta)$, $k=s$, $r=k+s$ and $h=2^{-s}3^{-k}=6^{-s}$. Choose a fixed nonperiodic odd unit parent $b>8F$ of $a$. There are arbitrarily large parents $(2^ea-1)/3$ with $2^ea\equiv4,7\bmod9$, because 2 generates the units modulo 9. At most one parent can be on the cycle of $a$. Write $e_b=v_2(3b+1)$.

Put $V=A^s X$. For $N$ one of the two consecutive integers starting at $\lfloor\log_{4/3}(V/b)\rfloor$, choose the unique $D=D_N$ with $R_N=b2^D/3^N\in[V,2V)$. If the first $R_N<4V/3$, the next one is $4R_N/3$. Hence we can retain one $N$ with $4V/3\le R_N<2V$. We have $D=2N+O_b(1)$ and $r+1\le\delta N$ for large $X$.

An outward word of $N$ positive exponents of total $D$, with partial sums $D_i$, has offset $\beta=\sum_{i=1}^N3^{i-1}2^{-D_i}$ and far endpoint $u=2^D(b-\beta)/3^N$. Specify $u\equiv-1+3^r\bmod3^{r+1}$. This specifies a unit residue for $\beta$ modulo $3^{N+r+1}$, congruent to $b\bmod3$. Input 2 gives $\gg 2^D/(3^{N+r+1}\sqrt N)$ such words with $\beta\le F$. They yield distinct positive odd endpoints by determinism, with $(1-F/b)R_N\le u\le R_N$. Each
$$
             x=x_u=A^{-s}(u+1)-1
$$
is a positive odd unit in $(X,2X]$, has $v_3(x+1)=k$, and reaches $u$ by $s$ valuation-one steps. Thus there are $\gg_a Xh/\sqrt{\log X}$ endpoints. Each reaches $b$ for the first time at odd time $N$, since a second visit would make $b$ periodic. Their basins are disjoint: an orbit visiting two of them would visit $b$ twice. No path to $b$ can already have visited $a$ for the same reason. The first times from $x$ to $a$ are $s+N+1$, $s+D+e_b$ and their sum on the odd, shortcut and ordinary clocks, respectively. [Fixed-total sampling and exact exponents, paper 202, §§2–3](../../../sources/weaver-2026-small-gains-at-first-doublings.md)

Set $M=\lceil2V\rceil$ and $m=M^{0.99}$. Discard every endpoint $u$ having a positive shortcut ancestor at most $m$. Disjointness costs at most $m$ endpoints, including even ancestors because their odd parts reach the same endpoint. Since $M=X^{1+\gamma+o(1)}$ and $Xh=X^{1-c\log_2 6+o(1)}$, the discarded count is $o(Xh/\sqrt{\log X})$. Write $\mathcal S$ for the remaining endpoints. Every path reaching one stays above $m$ until that visit.

## Stop at a higher first landing

Let $Q_{\rm all}(n)$ indicate that an odd source $n$ visits a member $u$ of $\mathcal S$. Let $Q_{\rm omit}(n)$ indicate that it visits $u$ without passing through its designated $x_u$. The endpoint $u$ is unique by disjointness. A later visit to $x_u$ would make $u$ periodic, hence is impossible. For each of these two indicators $Q$, its mean $\bar Q$ exists by finite additivity of the odd basin densities.

Take $W=\lceil M^{1.004}\rceil$. Every $x_u$ and $u$ is at most $M$. For a start above $W$, the value of $Q$ is determined by its first odd site at most $W$; a failed passage contributes zero. Apply paper 102, Theorem 1, to the finite set of labels where $Q=1$, and pass to the limiting odd-source law. With $g=1-H_2(\log_3 2)+1/351$ and $F_W=C\exp(C\sqrt{\log W})$, this gives
$$
       \bar Q\le F_W\left(W^{-1}\sum_{1\le n\le W,\ n\ {\rm odd}}Q(n)+W^{-g}\right).
       \tag{1}
$$
In particular the absolute error is a power of the physical height $W$. [First-landing set estimate](../../../sources/weaver-2026-first-landing-power-bounds.md)

Split the sum into octaves $[Y,2Y)$ with $Y\ge M^{1.001}$ and $2Y\le W+1$, starting at the high end (real endpoints suffice). The leftover bottom part contributes $O(M^{-0.003})$ after division by $W$. On each retained octave write $J=\lfloor\tfrac12\log_2Y\rfloor$. We check the uniform error in the finite-window argument of paper 202, §4, because $r$ now grows proportionally to $\log X$.

For a uniform odd start, the first $J+1$ shortcut parities have total variation distance $O(2^J/Y)$ from a forced initial odd bit followed by fair bits, by the parity-residue bijection. If a hit occurs after time $J$, all previous states exceed $m$. With $q$ odd departures among the first $J$ steps the actual height at $J$ is at most
$$
                  2Y\,3^q2^{-J}\exp(J/(3m)).
$$
For $q\le0.6J$ this is less than $m$ for large $X$, since $1.004(1/2+0.3\log_2 3)<0.99$. A hit by time $J$ requires at least $\ell=\lceil\log_2(Y/M)\rceil$ shortcut steps. A hit with fewer than $r$ odd departures thus requires fewer than $r$ odd parities among the initial $\ell$ steps. Here $\ell\ge0.001\log_2 M$, $r\le\ell/4$, and $\ell<J$ for large $X$. For fair bits, the first exceptional upper tail costs at most $\exp[-2(0.09)^2(J-1)]$, and the second lower tail at most $\exp[-(\ell-1)/10]$ by the elementary binomial tail bound (the first bit is fixed). For a fair bit $B$, $\mathbb E e^{t(B-1/2)}=\cosh(t/2)\le e^{t^2/8}$. Applying Markov's inequality to a product of these moments and taking $t=4v$ bounds either tail at distance $v n$ from the mean by $e^{-2nv^2}$. Thus the total probability of the two exceptions, including the parity approximation, is $O(X^{-10^{-5}})$. Both $Q$ are at most one, also on exceptional paths.

For a remaining hit after $d+r$ odd steps, its last $r$ forward valuations, read in reverse, form a word $w$ of total $S_w$, integral at $u\equiv-1\bmod3^r$. An omitted hit has at least one letter different from one amongst the first $s$ letters of $w$. Let $S_d$ be the sum of the earlier $d$ valuations and $Z_d=d\log 3-S_d\log 2$. The actual product formula at the hit has logarithmic correction between zero and $J/(3m)$. Since $M/2<u\le M$ for large $X$, $Z_d$ must lie in an interval $I_w$ of width $\log8$ determined by $Y,M,S_w,r$. For example take
$$
 I_w=[\log(M/(8Y)),\log(M/Y)]-r\log3+S_w\log 2 .
$$
Count indices whose word is completed by $J$ and satisfies these necessary tests. This count is at most $J+1$ and is measurable from the $J+1$ bits. Its expectation costs $O((J+1)2^J/Y)$ to transfer to fair bits. In the resulting infinite fair stream, the next $r$ gaps after $d$ are independent of $Z_d$, with probability $2^{-S_w}$ for the specified word. Dropping the completion deadline can only increase the estimate. The increments of $Z_d$ have exponential moment $\xi=\mathbb E\exp((Z_{d+1}-Z_d)/2)=\sqrt3/(2^{3/2}-1)<1$. After the first visit to an interval of width $\log8$, the expected number of further visits is at most $\sqrt8\sum_{t\ge1}\xi^t$ by the strong Markov property. Thus the expected count is bounded by an absolute constant times the sum of $2^{-S_w}$ over allowed words.

For all hits that sum is $3^{-r}M_r$, where $M_i$ denotes the signed cylinder density at $-1$, with $M_0=1$. For omitted hits it is at most $3^{-r}(M_r-A^sM_k)$, because $s$ inverse ones fix $-1$. The signed estimates $M_i\ll A^i$ and $0\le M_i-AM_{i-1}\ll1$ give
$$
        3^{-r}M_r\ll h A^k,\qquad
        3^{-r}(M_r-A^s M_k)\ll 3^{-r} A^s=h .
$$
These are the occupation and signed-word estimates of [paper 202, §4, equations (5)–(7)](../../../sources/weaver-2026-small-gains-at-first-doublings.md).

Consequently $\mathbb E(Q_{\rm omit}+A^{-k}Q_{\rm all})\ll h+X^{-10^{-5}}$ in each retained octave. Weight the octaves by their lengths before applying (1) to the two indicators separately. We have $g>1/351$, and $h\ge X^{-10^{-8}\log_2 6}$. Each of $X^{-10^{-5}}$, $M^{-0.003}$ and $W^{-g}$ is $o(h)$. Therefore
$$
       \sum_{u\in\mathcal S}
       \bigl(d(u)-d(x_u)+A^{-k}d(u)\bigr)
                    \ll h\,\exp(C\sqrt{\log X}).                       \tag{2}
$$

## Individual gains and the two path laws

For at least half of $\mathcal S$, (2) and the sampling count give
$$
       d(u)-d(x)+A^{-k}d(u)\le X^{-1}\exp(O_a(\sqrt{\log X})).
$$
For every such $x$, the genuine further ancestor $z=A^{-(k-1)}(x+1)-1$ is positive, odd and a ternary unit. The unit predecessor floor $d(z)\gg1/z$ and nesting give $x d(x)\gg A^{k-1}$. At the first step $16x+5$ is an odd unit with $U(16x+5)=U(x)$. Its basin is disjoint from that of $x$ because $U(x)$ is nonperiodic. Hence $d(u)-d(x)\ge d(16x+5)\gg1/x$. These two lower bounds and the preceding upper bound give all three exponent equalities. [Unit floor and sibling, paper 202, §§2 and 5](../../../sources/weaver-2026-small-gains-at-first-doublings.md)

For $0\le i\le s$, nesting gives $d(x)/d(U^i x)\ge d(x)/d(u)$. This is the natural first-arrival probability of the reverse word of $i$ ones at $U^i x$. The canonical law of the complementary event is at most an absolute constant times its natural law, uniformly in the nonperiodic root and depth. Choose $i=\lfloor s/2\rfloor$ for the middle-site claim. For $a=1$ the shared first-arrival clock is $O(\log X)$, so these examples eventually descend before a test of $(\log_2 x)^2$ odd steps. [Two-sided path-law comparison, §10.1](../../../sources/weaver-2026-uniform-first-landing-floor.md)

## History

- 2026-12-08. Combined the fixed-total and signed-word argument of Weaver's paper 202 with a higher first-landing cutoff from paper 102.
