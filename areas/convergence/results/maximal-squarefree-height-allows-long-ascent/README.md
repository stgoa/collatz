---
id: maximal-squarefree-height-allows-long-ascent
kind: result
title: Maximal squarefree height allows logarithmically long strict ascent
status: written
claim: >
  For every sufficiently large L there is a positive odd start n for the 3x+1
  odd-only map whose first L division exponents are one and whose first L+1
  states are squarefree, with log n at most (log 6 + o(1))L as L tends to
  infinity. All L squarefree edge labels equal their full endpoint products.
authors:
  - Codex arithmetic geometry (GPT-6, directed by Santiago Armstrong)
created: 2026-12-08
certificates: [check_squarefree_ascents.py]
evidence: [check_squarefree_ascents.json]
tags: [squarefree-kernel, first-descent, odd-only, sieve]
---

# Maximal squarefree height allows logarithmically long strict ascent

## Statement

For positive odd $x$ let $a(x)=v_2(3x+1)$ and $S(x)=(3x+1)/2^{a(x)}$. Write $\operatorname{sf}(x)$ for the unique squarefree factor remaining after removal of a square. For every sufficiently large $L$ there is a start $n_L$ with
$$
\log n_L\le(\log 6+o(1))L
$$
such that the first $L+1$ states $x_i=S^i(n_L)$, $0\le i\le L$, are all squarefree and $a(x_i)=1$ for $0\le i<L$. The logarithm is natural. Every step strictly increases, $x_L+1=(3/2)^L(n_L+1)$, and the total number of divisions by two is exactly $L$. Each of the $L$ labels $\operatorname{sf}(x_ix_{i+1})$ equals the entire product $x_ix_{i+1}$.

Thus even the largest possible squarefree parts at every site allow ascent for at least $(1/\log_2 6-o(1))\log_2 n_L$ successive odd steps. The construction chooses a new positive start as the requested length grows.

## Proof

Let $Z=L/\sqrt{\log L}$ and $P=\prod_{p\le Z}p$, the product over primes. For a positive integer $u$, put
$$
 A_i=2^{L+1-i}3^i P,\qquad x_i=A_i u-1\qquad(0\le i\le L).
$$
These integers are positive and odd. Because $3x_i+1=2x_{i+1}$ for $i<L$, the divisions are exact and the trajectory strictly increases. Any common divisor of consecutive states divides $2x_{i+1}-3x_i=1$. Once all the states are squarefree, every edge product is therefore squarefree.

**Prime estimates.** Let $\theta(t)=\sum_{p\le t}\log p$ and $\pi(t)=\#\{p\le t\}$. Every prime in $(m,2m]$ divides $\binom{2m}{m}\le4^m$. Summing the resulting bound on $\theta(2m)-\theta(m)$ over powers of two gives $\theta(t)=O(t)$. Primes up to $\sqrt t$ contribute at most $\sqrt t$ to $\pi(t)$, and each larger prime contributes at least $(\log t)/2$ to $\theta(t)$. Hence $\pi(t)=O(t/\log t)$. Summing $\pi(2^{j+1} Z)/(2^jZ)^2$ over $j\ge0$ now gives
$$
 \sum_{p>Z} p^{-2}=O\bigl(1/(Z\log Z)\bigr).
$$

**Selecting the start.** Take $U=32(L+1)^2 3^L P$ and count $u\in[1,U]$. For $p\le Z$, all $x_i\equiv-1\pmod p$. For $p>Z$ and fixed $i$, the congruence $A_i u\equiv1\pmod{p^2}$ has at most one residue class of solutions. It excludes at most $U/p^2+1$ choices. Any prime whose square divides an $x_i$ is at most $\sqrt{2\cdot3^L P U}$, since $A_L=2\cdot3^L P$ is the largest coefficient. The fraction of $u$ excluded across all $L+1$ sites is at most
$$
 (L+1)\sum_{p>Z}p^{-2}+(L+1)\sqrt{\frac{2\cdot 3^L P}{U}}
 =o(1)+\frac14.
$$
There is a surviving $u$ for every sufficiently large $L$. Its start satisfies
$$
 \log n_L\le (L+1)\log2+\log P+\log U
 =L\log6+2\theta(Z)+O(\log L)
 =(\log6+o(1))L.
$$

## Certificates

The certificate factors the states on four explicit rising prefixes and replays their odd transitions through their eventual visits to 1. For instance, the start $655359$ has 16 successive one-division steps ending at $430467209$, all 17 states are squarefree, and the same start reaches 1 at its 105th odd step. The finite examples illustrate the construction. The sieve above proves the assertion for arbitrary lengths. [Certificate](check_squarefree_ascents.py) · [Receipt](check_squarefree_ascents.json)

## Remarks

The conditional squarefree-height theorem bounds the mean proportion of height lost by removing squares along simple trajectories. In the prefixes constructed here the loss is zero at every site, while the cumulative division count falls short of $L\log_2 3$ by $L(\log_2 3-1)$. A deduction of eventual descent from height must therefore use information beyond simultaneous fullness on windows of this length. The earlier fundamental-Pell calculation supplies a finite squarefree rising prefix and a family of arbitrary-length rising words. The sieve imposes squarefreeness at every site as the length grows. Novelty undetermined. [Squarefree-height theorem](../squarefree-height-along-odd-orbits/README.md) · [Earlier rising prefix](../fundamental-pell-solutions-at-large-odd-starts/README.md)
