---
id: fixed-root-power-tails-require-pointwise-stopping-times
kind: result
title: A power tail for visits to 1 requires pointwise polynomial stopping times
status: written
claim: >
  For the positive shortcut, the ordinary binary-rank probability of a finite first
  visit to 1 later than 12k has power-saving dyadic rank averages exactly when every
  integer that reaches 1 has first-visit time bounded by one polynomial in its size.
  A rank-average exponent δ implies a pointwise bound O(m^(1/δ)). Existence of
  some power is also equivalent to a positive distance moment for two independent
  draws from the fixed terminal law conditioned on the basin of 1.
authors:
  - Codex research team (GPT-6, directed by Santiago Armstrong)
created: 2026-12-01
depends_on: [one-terminal-law-prices-ordinary-finite-meeting-bands]
assumes: [wren-2026-fixed-valuation-syracuse-atoms]
tags: [convergence, first-passage, stopping-time, lower-bounds, inverse-trees]
---

# A power tail for visits to 1 requires pointwise polynomial stopping times

## Statement

Use the positive shortcut $T(2v)=v$, $T(2v+1)=3v+2$. Let $\tau(x)$ be its first clock at 1, allowing $0$ and $\infty$, and write $C=\{x:\tau(x)<\infty\}$. For $X_k$ uniform on the integers $I_k=[2^k,2^{k+1})$, put
$$
 s_k=\Pr(12k<\tau(X_k)<\infty).
$$
Let $\pi$ be the [terminal law on integer sites](one-terminal-law-prices-ordinary-finite-meeting-bands.md). Set $H(t)=\pi\{t<\tau<\infty\}$. Draw $Z,Z'$ independently from $\pi$ conditioned on $C$. Let $h_1(t)=\Pr(M(Z,Z')>t)$ where $M$ is the least independent-clock meeting deadline. Both draws eventually visit 1.

The following statements are equivalent, allowing different positive exponents.

1. The averages of $s_k$ over the dyadic rank intervals $K\le k<2K$ are $O(K^{-\delta})$ for some $\delta>0$.
2. There are fixed $B,D>0$ such that $\tau(m)\le B m^D$ for every $m\in C$.
3. $s_k$ saves a positive power at every sufficiently large rank.
4. $H(t)$ saves a positive power as $t\to\infty$.
5. $h_1(t)$ saves a positive power, equivalently $M(Z,Z')$ has a finite positive moment.

More precisely, (1) with exponent $\delta$ gives (2) with exponent $D=1/\delta$. The probability in (1) omits all starts which never visit 1. The theorem makes no assertion that (1) holds or that every input visits 1.

## Proof

**A slow integer and its predecessors.** Wren's Theorem 1 supplies one absolute $c>0$ such that, for any $m$ with $3\nmid m$ and any $X\ge m$, at least $cX/m$ positive integers up to $X$ have a forward orbit visiting $m$. [Primary source](../../../sources/wren-2026-fixed-valuation-syracuse-atoms.md)

Take a convergent $m>2$ coprime to 3 and set $t=\tau(m)$. Every predecessor of $m$ has finite first-1 clock at least $t$. After first reaching 1 its orbit only visits 1 and 2, so an earlier visit to 1 cannot hide a later visit to $m$. For large $t$, choose the greatest power of two $K\le t/64$, so $t/128<K\le t/64$. If $2^K<m$, then $t=O(\log m)$ already. Otherwise, for each $K\le k<2K$ the finite predecessor floor and the partition of $[1,2^k)$ into shells give
$$
 \frac cm\le 2^{-k}+\sum_{0\le j<k}2^{j-k}s_j .
$$
Indeed $12j<t$, so any counted predecessor in shell $j$ is in its late finite population; the single integer $2^k$ accounts for the first term.

Average over $k$. The contribution of $j<K/2$ is exponentially small. For each of the others $\sum_{k>j}2^{j-k}\le1$. The two dyadic rank ranges $[K/2,K)$ and $[K,2K)$ obey (1). Hence $c/m\le O(K^{-\delta})$, proving $t\ll m^{1/\delta}$. If $3\mid m$, remove the initial $v_2(m)$ halvings and then take one odd shortcut step to an integer coprime to 3 of size at most $(3m+1)/2$. The extra clock cost is $O(1+\log m)$. This covers every convergent positive integer.

**The common terminal distribution.** Couple $X_k$ to $Z\sim\pi$ as in the cited terminal-law node. Except with probability $O(k^{-c_0})$ the orbit visits $Z$ by $7k$. On this event $X_k\in C$ exactly when $Z\in C$. In particular $\pi(C)>0$: otherwise the ordinary shell fractions in $C$ tend to zero, which would make its natural density zero, contradicting the predecessor floor at 1. When $\tau(Z)>12k$ is finite, no first visit to 1 can occur before the visit to $Z$, since $Z\notin\{1,2\}$. Conversely, if $12k<\tau(X_k)<\infty$, the remaining time at the site $Z$ is greater than $5k$. Thus
$$
 H(12k)-O(k^{-c_0})\le s_k\le H(5k)+O(k^{-c_0}).
$$
A pointwise polynomial bound on $\tau(m)$ throughout $C$ gives a positive power for $H$ because $\pi$ has a polynomial size tail. The display proves (4) implies (3), and (3) implies (1).

Finally choose a fixed $T\ge1$ with $\pi(\tau\le T\mid C)>0$. On that event for $Z'$, any meeting with $Z$ gives $\tau(Z)\le M(Z,Z')+T+1$. Indeed from any shared state the remaining time to 1 is at most $T+1$, including contacts after the other path's first visit to 1. Conversely $M(Z,Z')\le\max(\tau(Z),\tau(Z'))$. These two inequalities and independence give, for a constant $c_1>0$,
$$
 c_1 H(t+T+1)\le h_1(t)\le 2H(t)/\pi(C).
$$
The standard tail-integral formula and Markov's inequality equate the existence of a positive power tail with the existence of some positive moment. This completes the equivalences.

## Remarks

For any coupling with ordinary shell marginals, an actual miss through $12k$ on two paths both in $C$ requires at least one of them to have $\tau>12k$. Its probability is at most $2s_k$. A power *upper bound on this pair event* alone does not enter (1); two starts can meet well before either visits 1. Likewise the single site maximizing capture in a short window is allowed to change with the anchor. A bound on such an adaptive site does not imply the present hypothesis about the fixed site 1.

The quantitative predecessor floor concerns the positive $3x+1$ dynamics. The proof treats only integers which eventually visit 1. It neither excludes nor posits other components. No uniform polynomial for these first clocks is currently supplied by the cited inputs.

## History

2026-12-01. Written to determine the pointwise strength of the fixed-root alternative to window-dependent meeting sites.
