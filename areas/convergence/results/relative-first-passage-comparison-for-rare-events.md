---
id: relative-first-passage-comparison-for-rare-events
kind: result
title: Relative first-passage comparison for rare events
status: written
claim: >
  For native odd 3x+1 passage at x and odd reciprocal sources on
  [y,y^1.001], x^1.001≤y≤x^(1.001²), one common positive measure
  approximates every landing test with relative error O((ln x)^(-1/5))
  and additive error O_A((ln x)^(-A)) for every fixed A>0. For every
  X≥2R, on odd or all-integer reciprocal sources on [X,X^1.001], a
  specified set of at most R^(1−λ) physical first-R landings together
  with nonentry has probability O(R^(−ξ)) for each positive ξ below
  min(λ,1−H₂(log₃2)).
authors:
  - OpenAI Codex research sessions (GPT-6, directed by Santiago Armstrong)
created: 2026-12-09
depends_on: [tao-transport-gives-power-savings-on-reciprocal-windows]
assumes: [tao-2019-almost-all]
tags: [convergence, first-passage, rare-events, sparse-sets]
---

# Relative first-passage comparison for rare events

## Statement

Use the positive $3x+1$ map. For odd $u$ put $S(u)=(3u+1)/2^{v_2(3u+1)}$, and let $P_x(u)$ be its first odd state at or below $x$, including time zero. Use a separate symbol $\partial$ for nonentry. Write $\gamma=1.001$ and let $N_y$ have weights proportional to $1/n$ on the odd integers in $[y,y^\gamma]$. All logarithms are natural except in the binary entropy $H_2$ and where a base is printed.

* With $L=\ln x$, there is a finite positive measure $Q_x$, independent of $y$, such that for each fixed $A>0$, all sufficiently large $x$, every $x^\gamma\le y\le x^{\gamma^2}$, and every set $E$ of passage labels,
  \[
       \big|\Pr(P_xN_y\in E)-Q_x(E)\big|
             \le C L^{-1/5}Q_x(E)+C_A L^{-A}.                    \tag{1}
  \]
  The constants are uniform in $E$ and $y$. The conclusion applies in particular when $E$ varies with $x$.
* For the ordinary map $C$, which counts $3n+1$ and its halving separately, write $Z_R$ for the first state at or below $R$, again using $\partial$ on nonentry. Draw the original start with reciprocal weights on $[X,X^\gamma]$, on either all integers or odd integers. If $X\ge 2R\ge4$, $0<\lambda\le1$, $E\subset(R/2,R]\cap\mathbb N$ and $|E|\le R^{1-\lambda}$, then for every $0<\xi<\min(\lambda,1-H_2(\log_3 2))$,
  \[
                   \Pr(Z_R\in E\cup\{\partial\})\ll_{\lambda,\xi} R^{-\xi}.
                                                                    \tag{2}
  \]
  The sample is assumed nonempty. The estimate is asymptotic with constants uniform in $X,R,E$.

## Proof

### Two intervals of candidate passage times

We use Tao’s corrected Propositions 1.9 and 1.14, Lemma 2.1, and the disintegration in §5. The measure in (1) is his (5.21) times $2/\ln(4/3)$. [Primary input](../../../sources/tao-2019-almost-all.md) · [Tao, §5](https://arxiv.org/html/1909.03562v7#S5)

Take $d=\ln(4/3)$, $m=\lfloor10^{-5}L\rfloor$ and $n_0=\lfloor L/(10\ln2)\rfloor$ as in (5.1)–(5.2). Call a valuation word *regular* if the sum of every initial segment of length $i$ differs from $2i$ by less than $L^{3/5}$. The first $n_0$ valuations of $N_y$ are irregular with probability $O_A(L^{-A})$ for every fixed $A$. Indeed, summing reciprocal weights in residue classes modulo $2^{3n_0}$ gives total variation $O(2^{-3n_0})$ from uniform on the odd classes, since $y\ge x^\gamma$ and $2^{3n_0}\le x^{3/10}$. Proposition 1.9 compares the valuation word with independent positive geometric variables of mass $2^{-a}$ up to $O(2^{-c n_0})$. For these variables a Chernoff bound and a union over prefixes give $O(n_0\exp(-cL^{1/5}))$. This last estimate applies to every word length up to $n_0$.

For a regular prefix from $u\in[y,y^\gamma]$, the exact affine formula gives
\[
                    \ln S^j(u)=\ln u-jd+O(L^{3/5})                \tag{3}
\]
throughout that prefix. The positive affine offset is at most $3^{n_0}$, while the linear term is at least $x^\gamma(3/4)^{n_0}\exp(-O(L^{3/5}))$. Thus on a regular full word the first-passage time differs from $\ln(u/x)/d$ by $O(L^{3/5})$, and is at most $n_0$. These are (5.13)–(5.15).

Let $I^-$ be the interval obtained by trimming $L^{4/5}$ from both ends of $[\ln(y/x)/d,\ln(y^\gamma/x)/d]$, and $I^+$ the interval obtained by expanding both ends by that amount. Uniformly in the allowed source scales, $2m\le n\le n_0$ in both intervals for large $x$: the untrimmed endpoints are between $(\gamma-1)L/d$ and $(\gamma^3-1)L/d$.

First exclude $\partial$ from $E$. As in (5.10), let $E'$ consist of odd $M$ whose first passage at $x$ takes exactly $m$ odd steps, lands in $E$, and satisfies $|\ln(M/x)-md|\le L^{7/10}$. For an integer $n\in I^+$ set $k=n-m$. A candidate consists of $M\in E'$ and a regular length-$k$ word $\mathbf a$ with sum $s$. Write $3^k2^{-s}u+F_k(\mathbf a)$ for its affine endpoint. The condition $M\equiv F_k(\mathbf a)\bmod 3^k$ gives the unique odd input
\[
                        u=2^s3^{-k}(M-F_k(\mathbf a))
\]
with that word and endpoint, by Lemma 2.1. It is positive since $F_k(\mathbf a)\le3^{n_0}\ll M$. Its logarithm is $\ln x+nd+O(L^{7/10})$.

For $n\in I^-$, **every candidate belongs to the actual source window**. By (3), at each $i\le k$ it also satisfies $\ln S^i(u)=\ln M+(k-i)d+O(L^{3/5})>\ln x$, since $md\gg L^{7/10}$. It therefore realizes a true first passage at time $n$. All inner candidates are disjoint as source inputs, because the first-passage time, prefix and endpoint are determined by the input.

In the other direction, every regular original input landing in $E$ has its first-passage time $n$ in $I^+$. At $k=n-m$, (3) gives $\ln S^k(u)=\ln x+md+O(L^{3/5})$. The input thus supplies an outer candidate. Dropping the original window restriction in summing these candidates gives an upper bound because their reciprocal weights are nonnegative.

Define
\[
 T_n(E)=3^k\sum_{\mathbf a\ {\rm regular}}2^{-|\mathbf a|}
              \sum_{\substack{M\in E'\\ M\equiv F_k(\mathbf a)\bmod3^k}}\frac1M .
\]
Here $|\mathbf a|$ denotes the sum of its valuations. Each unnormalized candidate weight equals $(1+O(x^{-c}))3^k2^{-s}/M$, uniformly, since $F_k(\mathbf a)\ll3^{n_0}$. The odd harmonic normalizer is $H_y=(\gamma-1)\ln y/2+O(1/y)$. Consequently
\[
 \frac{1-O(x^{-c})}{H_y}\sum_{n\in I^-\cap\mathbb Z}T_n(E)
 \le\Pr(P_xN_y\in E)\le
 \frac{1+O(x^{-c})}{H_y}\sum_{n\in I^+\cap\mathbb Z}T_n(E)+O_A(L^{-A}).
                                                                    \tag{4}
\]
This brackets the probability at the source endpoints instead of paying the absolute boundary error in (5.16).

### Each time contributes the same measure

For $r\bmod3^k$ put $c_n(r)=3^k\sum_{M\in E',\,M\equiv r\bmod 3^k}1/M$. The progression sum over the full interval defining $E'$ has first-term contribution at most $3^k/(x\exp(md-L^{7/10}))\ll1$ and integral contribution at most $2L^{7/10}$. Thus $\|c_n\|_\infty\ll 1+L^{7/10}$ for the enlarged time range. This bound suffices for the arbitrary-power error below.

Under independent geometric valuations, $T_n(E)$ is the expectation of $c_n(F_k(\mathbf a)\bmod3^k)$ restricted to regular words. Removing that restriction costs $O_A(L^{-A})$. By (1.22), the unrestricted residue has the $k$-digit Syracuse offset law. Proposition 1.14, (1.26)–(1.27), gives $\ell^1$ error $O_B(m^{-B})$ upon replacing its distribution within each $3^m$ class by the uniform distribution there with the same total mass. The class masses are those of the $m$-digit offset law by (1.23). Take $B>A+2$ to absorb $\|c_n\|_\infty$. This gives the uniform version of (5.20)–(5.21)
\[
 T_n(E)=Z_x(E)+O_A(L^{-A}),\qquad
 Z_x(E)=\sum_{M\in E'}\frac{3^m}{M}
         \Pr\big(\operatorname{Syrac}(\mathbb Z/3^m\mathbb Z)=M\bmod3^m\big).
\]
Both time counts are $(\gamma-1)\ln y/d+O(L^{4/5})$. Substitution into (4) proves (1) with $Q_x(E)=2Z_x(E)/d$. Each eligible $M$ has a unique label, so $Q_x$ is a positive measure. Set $Q_x(\{\partial\})=0$ and recall the full-word irregularity bound to include nonentry. Its total mass is $1+O(L^{-1/5})$.

### Iteration and physical labels

Let $V\ge H^\gamma$ tend to infinity, let $X\ge V$, and let $D$ be any fixed test of the raw future from the first physical $H$-entry, including a possible miss. Write $p_X,p_V$ for its probabilities at the two odd reciprocal sources. Then
\[
          |p_X-p_V|\le C(\ln V)^{-1/5}p_V+C_A(\ln V)^{-A}.       \tag{5}
\]
Choose $j$ with $V^{\gamma^j}\le X<V^{\gamma^{j+1}}$. At each full step $z\mapsto z^\gamma$ on this grid, apply (1) with cutoff $x=z^{1/\gamma}\ge H$. Apply it once more between the last $z$ and $X$ if needed. First odd passages compose with absorbing cemetery. From above $H$ the physical crossing is a halving, and the first odd $H$-label has a unique dyadic multiple in $(H/2,H]$. That multiple is the physical entry. Thus each two-source comparison uses a single event of intermediate labels. Eliminating its common $Q_x$ term yields relative error $O((\ln x)^{-1/5})$ and additive error $O_A((\ln x)^{-A})$. The logarithms increase geometrically, so the factors multiply to $1+O((\ln V)^{-1/5})$ and the remainders sum to $O_A((\ln V)^{-A})$.

The odd part of an all-integer reciprocal source on $[X,X^\gamma]$ differs from $N_X$ by $O(1/\ln X)$ in total variation. For each initial valuation $i$ the unnormalized weights on odd parts are $2^{-i}/u$ on $[X/2^i,X^\gamma/2^i]$. Shifting the endpoints back changes odd harmonic mass by $O(1+i)$ before multiplying by $2^{-i}$. Sum in $i$ and normalize. The shell lift also covers an initial sequence of halvings that already reaches $H$. This gives an additional $O(1/\ln X)$ in (5) for such sources, in particular $O(1/Y)$ when $Y=\lfloor(\log_2 X)/2\rfloor$. A stopping rule using states *before* passage requires a separate check.

### The sparse-landing exponent

Put $d_0=1-H_2(\log_3 2)$ and fix $0<d'<d_0$. For a uniform source on $[Z,2Z)$ with $Z\ge R$, the elementary count in the [earlier reciprocal-window result, equation (1)](tao-transport-gives-power-savings-on-reciprocal-windows.md#counting-first-passages-from-a-finite-octave) bounds the probability in (2) by
\[
                 O_{d'}\big((1+\ln Z)\ln(2R)(|E|/R+R^{-d'})\big).
\]
It also bounds the odd-source probability up to an absolute factor. A harmonic window starting at $Z\ge R$ has the same bound: cover it by full octaves, extending the last, and divide their weighted counts by the original harmonic mass.

For a requested $\xi$, choose $d'<d_0$ and $\eta>0$ with $\xi+\eta<\min(\lambda,d')$. Put $V=\exp(R^\eta)$. For an odd source with $R\le X\le V$, the octave bound gives $O(R^{-\xi})$ since $\ln X\le R^\eta$. For $X>V$ apply (5) with $H=R$ to the same test, choosing $A\eta>\xi$. For large $R$, $V\ge R^\gamma$. This proves the odd-source estimate even when $R\le X<2R$.

For all-integer sources with $2R\le X<R^2$ use the octave count directly. Otherwise discard $v_2(n)>\tfrac12\log_2 X$, of reciprocal probability $O(X^{-1/2})$. Each remaining odd part starts in $[V_i,X^\gamma/2^i]$, where $V_i=X/2^i\ge\sqrt X\ge R$. This interval is covered by $[V_i,V_i^\gamma]$ and $[V_i^\gamma,V_i^{\gamma^2}]$, because $(\gamma^2-1)\ln V_i\ge(\gamma-1)\ln X$. Each has unnormalized bad odd weight $O(R^{-\xi}\ln X)$. Multiply by $2^{-i}$, sum and divide by the original normalizer. The discarded fraction is $O(R^{-1})$. This proves (2) with the claimed uniformity and avoids spending $1/\ln X$ on moderately sized sources.

## Remarks

Tao’s corrected Proposition 1.11 states an additive two-source comparison with one inverse-logarithmic exponent. Formula (4) retains the event mass when accounting for the time boundary in his proof. The elementary octave bound previously led to the exponent $\theta\min(\lambda,d_0)$, with $\theta=c/(1+c)$ for its additive comparison exponent $c$. The freely chosen additive exponent in (1) removes that loss. The constants here are asymptotic.

Relative first-passage comparisons have precedent. Weaver attributes a common functional to Leen’s Theorem 5.3 and explicitly telescopes such estimates, with relative and arbitrarily high inverse-log absolute errors, for **uniform odd octaves** and stopping-invariant tests against their natural-density limits. Here the source is reciprocal, the relative exponent is $1/5$, and the comparison follows directly from Tao’s published mixing estimates. The other passage results are relevant prior work, and are not premises of this argument. [Leen, Theorem 5.3](https://doi.org/10.5281/zenodo.23046896) · [Weaver, §2, input 4 and equation (3)](https://rstation.ai/problems/collatz/papers/202/v1) · [Earlier first-landing power bounds](../../../sources/weaver-2026-first-landing-power-bounds.md)
