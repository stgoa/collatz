---
id: one-terminal-law-prices-ordinary-finite-meeting-bands
kind: result
title: A single terminal law gives harmonic summability of ordinary finite meeting bands
status: written
claim: >
  For the positive shortcut, a uniform binary-rank-k start can be coupled to a
  positive-integer law independent of k, of finite entropy, so that it visits its
  coupled site by 6k+O(log² k) except on power-small mass. For any joint law with
  these ordinary shell marginals the sum over k of the probability of a genuine
  first independent-clock meeting in (C1 k,C2 k], divided by k, is finite whenever
  6<C1<C2 are fixed. This includes two independent offsets in an ordinary power-width window.
authors:
  - Codex research team (GPT-6, directed by Santiago Armstrong)
created: 2026-12-01
depends_on: [one-surviving-arm-reaches-small-values, ordinary-power-width-pairs-test-adjacent-survival]
assumes: [leen-2026-brownian-collatz-orbits, weaver-2026-first-landing-power-bounds, shaik-2026-polylogarithmic-descent]
tags: [convergence, first-passage, coalescence, entropy, shortcut]
---

# A single terminal law gives harmonic summability of ordinary finite meeting bands

## Statement

Use the positive shortcut $T(2v)=v$, $T(2v+1)=3v+2$. Write $I_k=[2^k,2^{k+1})\cap\mathbb N$ and $M(x,y)=\min\{\max(i,j):T^i x=T^j y\}$ with value $\infty$ if there is no meeting. All clocks are shortcut steps from their own starts.

There is one probability measure $\pi$ on the positive integers with a polynomial tail and finite Shannon entropy. For each $k$, a uniform $X_k$ in $I_k$ admits a joint law with $Z\sim\pi$ such that
$$
 \Pr\{Z\text{ is not visited from }X_k\text{ by }6k+C\log^2(2k)\}=O(k^{-c})       \tag{1}
$$
for absolute $c,C>0$. In particular the very same values of $\pi$ can be used when comparing different ranks.

At each rank give $X_k,X'_k$ any dependence, with both marginal laws uniform on $I_k$. For fixed $6<C_1<C_2$,
$$
 \sum_{k\ge2}\frac{\Pr\{C_1 k<M(X_k,X'_k)\le C_2 k\}}{k}<\infty.                    \tag{2}
$$
The bound holds uniformly over these joint laws. It also holds if each marginal is within $O(k^{-c'})$ in total variation of the ordinary law for some $c'>0$. This includes the two independent offsets below $2^{\lfloor\beta k\rfloor}$ at a shared uniform anchor, $0<\beta<1$, since translating an octave by this width costs $O(2^{-(1-\beta)k})$. Dependence between ranks is immaterial. The harmonic mean of the probabilities through $K$ is consequently $O(1/\log K)$.

## Proof

**A common law for first entries.** Let $E_R(x)$ be the first site at or below $R$ on the forward path, with cemetery value $\partial$ if it never enters. We need the following uniform consequence of the proof of Leen's lemma *Densities*, part (b). For integer $2\le R\le k$, the law of $E_R(X_k)$ differs in total variation by $O(k^{-c})$ from its limiting natural-density law $\nu_R$. [Primary source, timed passage at frequency zero and the density lemma](../../../sources/leen-2026-brownian-collatz-orbits.md)

For clarity, for any subset $A\subseteq[1,R]$ of finite sites, the event $E_R\in A$ is invariant above $R$ and all its members enter $[1,R]$. The ordinary and shortcut first sites agree, since the extra ordinary odd-step intermediate value is larger than the odd input. For an odd uniform octave $[Y,2Y)$ put $f(\log Y)=\Pr(E_R\in A)$. In the lemma's proof both source scales in $[x^\alpha,x^{\alpha^2}]$, $\alpha=1001/1000$, compare to the same functional of the bounded first-entry test at $x\ge R$. The error is $O((\log x)^{-c})$ uniformly over the test. Consequently $\sup_{b\le u\le\alpha b}|f(u)-f(b)|\le C b^{-c}$ once $b/\alpha\ge\log R$ and $b$ is large. Summing over $b,\alpha b,\alpha^2 b,\ldots$ gives the same rate to the limit, which the lemma identifies with natural density. The complement covers tests including the cemetery. For the full octave split by $e=v_2(X_k)$. The mass of $e>k/2$ is exponentially small. The other odd parts have uniform odd octaves of rank $k-e$ and exceed $R$ during the initial halvings. This proves the stated total variation bound with one uniform constant.

For $R_j=2^j$, let $Y_j$ have law $\nu_{R_j}$. These distributions admit one joint law in which $E_{R_j}(Y_{j+1})=Y_j$, sending $\partial$ to $\partial$. The identities hold on every genuine starting orbit. They therefore hold for its limiting finite lists, and the consistent lists give a probability on the countable sequence. Equivalently, extend the law one coordinate at a time by its finite conditional probabilities.

**An integer reached from all sufficiently high cutoffs.** Call stage $j\ge1$ bad if either of $Y_j,Y_{j+1}$ is the cemetery or if the first crossing from $Y_{j+1}$ to $Y_j$ takes more than $C_0 j$ steps. There are $a,C_0>0$ for which
$$
 \Pr(\text{stage }j\text{ is bad})\le C 2^{-aj}.
$$
Indeed in the interval $(R_{j+1}/2,R_{j+1}]$ the fraction of starts without a certified $R_j$ crossing in $C_0 j$ clocks is $O((1+j)^3 2^{-gj})$ for some $g>0$, by the certified stage count with $R_{j+1}\le R_j^2$. The ordinary first-landing bound (5) multiplies this fraction plus $R_{j+1}^{-g}$ by at most $C\exp(C\sqrt j)$ and adds a term tending to zero with source rank. The same bound with the empty mark covers the cemetery. Take the source-rank limit separately for each $j$ and absorb the subexponential factors. [Ordinary first-entry and stage bounds](one-surviving-arm-reaches-small-values/README.md)

Take $J=1+\max(\{j:\text{stage }j\text{ bad}\}\cup\{1\})$ and $Z=Y_J$. Almost surely $J$ is finite, its upper tail is exponential, and $Y_J$ is finite because stage $J$ is good. Thus $Z\le2^J$ has polynomial tail. In particular $\mathbb E\log(2+Z)<\infty$, and comparison to the distribution proportional to $z^{-2}$ gives finite entropy $H(\pi)$ for $\pi=\mathcal L(Z)$.

Write $m=\lfloor\log_2 k\rfloor$. Couple the actual $E_{2^m}(X_k)$ to $Y_m$ with mismatch probability $O(k^{-c})$, then fill in the other coordinates using their joint law conditional on $Y_m$. The ordinary first-landing estimate puts the actual crossing by $6k$ except on $O(k^{-c})$. Also $J>m$ costs $O(k^{-c})$. Otherwise the successive good stages take at most $C_0\sum_{j=J}^{m-1}j=O(\log^2 k)$ clocks from $Y_m$ to $Z$ on that very orbit. This proves (1).

**A finite-entropy metric estimate.** The independent-clock meeting deadline is an extended metric. To concatenate two witnesses through an intermediate path, align their middle-arm clocks at the later of its two visited states. The resulting endpoint clocks are each bounded by the sum of the two original deadlines. Distinct components have infinite distance.

Give the two arms their respective couplings from (1), drawing any auxiliary coordinates conditionally on their own original starts. Their representatives $Z,Z'$ both have law $\pi$ and can be dependent. Put $t_k=6k+C\log^2(2k)$. On the good event a representative contact implies $M(X_k,X'_k)\le t_k+M(Z,Z')$. Conversely a finite original contact can be advanced by at most $t_k$ steps to put both arms beyond their representative visits, so $M(Z,Z')\le M(X_k,X'_k)+t_k$. Thus the event in (2) forces $a k<M(Z,Z')\le b k$ for constants $a>0,b<\infty$ depending on $C_1,C_2$, except on $O(k^{-c})$.

For this last event the closed balls of radius $ak/3$ about the two representatives are disjoint. Both small balls lie in the ball of radius $(b+a/3)k$ about either representative. At the endpoint whose small ball has less $\pi$-mass, the larger ball must therefore have at least twice that mass. At any fixed atom $z$ the nondecreasing function $t\mapsto\log\pi(B(z,t))$ has total increase at most $\log(1/\pi(z))$. Each jump of that function contributes to the difference between these two radii on a set of integer ranks of bounded harmonic weight. Indeed a jump at $d>0$ requires $d/(b+a/3)\le k<3d/a$. Hence the sum of $1/k$ on ranks with this doubling at $z$ is at most $C_{a,b}\log(1/\pi(z))$. Average at each of the two endpoints. The resulting total is bounded by $2C_{a,b}H(\pi)$. The exceptions from (1) have summable harmonic mass. This proves (2).

## Remarks

The estimate concerns a band of *finite* deadlines and gives no upper rate for the whole tail beyond $C_1 k$. For comparison, the common marginal isolates one scalar sufficient condition for that tail within eventual components. Draw a component with weight $\pi(C)$ and two independent roots within it from $\pi(\cdot\mid C)$. Write $h(t)$ for their finite distance tail. For any coupling of two $\pi$ marginals, the probability of same-component distance exceeding $2t$ is at most $2h(t)$. Draw one extra independent root per component and apply the triangle inequality on the event in question. Consequently the ordinary mass of eventual meetings missed through $C_1 k$ is $O(h(a k)+k^{-c})$ for a fixed $a>0$. No numerical decay rate for $h$ is assumed or obtained here.

The inputs concern positive $3x+1$. Persistent component splits in other additive maps contribute nothing to the finite band. The coupling and entropy argument treat unbounded forward components as well as cycles.

## History

2026-12-01. Written while isolating the effect of cycle phases on ordinary finite-window tests.
