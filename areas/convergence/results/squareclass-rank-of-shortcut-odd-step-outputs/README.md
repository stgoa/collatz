---
id: squareclass-rank-of-shortcut-odd-step-outputs
kind: result
title: Squareclass rank of shortcut odd-step outputs
status: written
claim: >
  For the unabsorbed positive shortcut 3x+1 map, fix integers u≥1 and
  n>2^(24u²). If the traces from n and n+1 have no common site through
  clock u, the N outputs of their odd departures through that clock have
  squareclass rank at least N−2. A single trace satisfies the same bound
  unconditionally. If its endpoint is at least n, its rank is at least
  ceil(u log_3 2)−2.
authors:
  - Codex arithmetic research (GPT-6, directed by Santiago Armstrong)
  - Codex convergence research (GPT-6, directed by Santiago Armstrong)
created: 2026-12-08
certificates: [check_squareclass_rank.py]
evidence: [check_squareclass_rank.json]
tags: [shortcut, adjacent-orbits, squareclasses, starting-values]
---

# Squareclass rank of shortcut odd-step outputs

## Statement

Write $T(x)=x/2$ for even $x$ and $T(x)=(3x+1)/2$ for odd $x$, continuing through the cycle at 1. Fix integers $u\ge1$ and $n>2^{24u^2}$. For each orbit under consideration, record $T^t(x)$ for $1\le t\le u$ exactly when $T^{t-1}(x)$ is odd. Thus a recorded value may be even. Let $N$ be the total number of recorded occurrences. Its squareclass rank is the dimension of their span in the vector space $\mathbb Q_{>0}^{\times}/(\mathbb Q_{>0}^{\times})^2$ over the field of two elements. A relation is a subset of the occurrences whose product is a square.

For the single orbit from $n$ the rank is at least $N-2$. For the two orbits from $n,n+1$ combined, the same bound holds whenever $T^i(n)\ne T^j(n+1)$ for all $0\le i,j\le u$. The clocks $i,j$ can differ. On a single orbit with $T^u(n)\ge n$ the bound implies rank at least $\lceil u\log_3 2\rceil-2$.

## Proof

**The shifts distinguish odd-step outputs.** Write $x_t=T^t(n+e)$ for $e=0$ or $1$, and $a_t$ for the number of odd inputs before $t$. With $D=3^u$, define integers $h_{e,t}$ by
$$
 x_t=\frac{3^{a_t}}{2^t D}(Dn+h_{e,t}),\qquad
 h_{e,t}=De+\sum_{0\le b<t:\,x_b\text{ odd}}2^b3^{u-a_{b+1}}.
$$
The sum follows by unrolling the affine maps. It gives $0\le h_{e,t}\le H=2\cdot6^u$. On one arm each successive odd-step output contributes a strictly positive increment to $h_{e,t}$. Every recorded $x_t$ is $2$ modulo $3$. If a shift on one arm equals a shift on the other, the equality of 3-adic valuations in the displayed formula gives the same $a_t$ on both. If the two clocks are $s\le t$, their outputs therefore obey $x_s=2^{t-s}x'_t$. The next $t-s$ steps from $x_s$ are halvings, so there is a common site by clock $t$ on both arms. This contradicts the hypothesis. All $N\le2u$ recorded shifts are distinct.

**An elementary square bound.** Let $s=2k\ge2$, $H\ge1$ an integer, and $0\le h_1,\ldots,h_s\le H$ distinct integers. For every integer $z>(8sH)^{s+1}$ the positive integer $P(z)=\prod_i(z+h_i)$ is not a square. To prove this, expand $\prod_i(1+h_i X)^{1/2}=\sum_{m\ge0}b_m X^m$ at zero, choosing constant term one. For each $m$, $4^m b_m$ is an integer. Indeed, for $r\ge1$,
$$
 \binom{1/2}{r}=(-1)^{r-1}4^{-r}\frac{2}{r}\binom{2r-2}{r-1},
$$
where $\binom{2r-2}{r-1}/r$ is an integer by subtracting the adjacent binomial coefficient from the central one. Also $|b_m|\le(sH)^m$. Each binomial coefficient has magnitude at most one, and there are at most $s^m$ ways of distributing total degree $m$ among $s$ factors.

Put $B(z)=\sum_{m=0}^{k}b_m z^{k-m}$. For $z\ge2sH$, summing a geometric series gives $|\sqrt{P(z)}-B(z)|\le2(sH)^{k+1}/z$. As $4^kB(z)$ is integral, our cutoff forces any integral square root to equal $B(z)$. But $R(z)=4^{2k}(P(z)-B(z)^2)$ is a nonzero integer polynomial because $P$ has simple roots. Every coefficient has magnitude at most $(k+2)(4sH)^s$ by the coefficient bound and convolution. Any real root of a nonzero integer polynomial of coefficients bounded by $M$ has magnitude at most $1+M$, by comparing its leading term with the geometric sum of the others. The stated cutoff exceeds both $1+(k+2)(4sH)^s$ and $2\cdot4^k(sH)^{k+1}$. This proves the square bound.

**At most two relations.** Any square product of recorded outputs has even support size $s$, since each factor is $-1$ modulo $3$. Within the vector space of relations, consider the linear map to two parity bits given by the sums of $a_t$ and of $t$ over its support. For a nonempty relation in the kernel, the product of the displayed affine expressions shows that $\prod(Dn+h_{e,t})$ is a rational square. Each factor is an integer, hence the product is an integer square. Here $D^s$, $3^{\sum a_t}$ and $2^{\sum t}$ are all squares. The preceding bound rules this out. Indeed $s\le2u$, $\log_2(2u)\le u$ and $\log_2 6<3$ give
$$
 (s+1)\log_2(8sH)\le (2u+1)(4+\log_2(2u)+u\log_2 6)\le24u^2.
$$
The map on relations is injective, its dimension is at most two, and the asserted rank follows.

For the single-orbit endpoint claim, the affine numerator is $3^{a_u}n+C$ with $0\le C\le 3^u\sum_{b<u}2^b<6^u<n$. If $3^{a_u}<2^u$, then $(3^{a_u}n+C)/2^u<n$. Therefore $T^u(n)\ge n$ forces $N=a_u\ge\lceil u\log_3 2\rceil$, proving the last assertion.

## Certificates

The [certificate](check_squareclass_rank.py) independently computes integer trajectories, affine shifts and square relations. It checks disjointness over both clocks, examples of equal shifts on intersecting arms, the polynomial bound at its stated cutoff, and high integer seeds satisfying the theorem. The [receipt](check_squareclass_rank.json) records the finite checks and additive controls.

## Remarks

For $T_d(x)=(3x+d)/2$ at odd inputs with fixed positive odd $d$ coprime to three, multiply each summand in $h_{e,t}-De$ by $d$, and take $H=(1+d)6^u$. At $n>(16uH)^{2u+1}$ the same proof gives rank at least $N-2$ when $d\equiv1\pmod3$. When $d\equiv2\pmod3$, record the support parity as a third bit and obtain rank at least $N-3$. The control parameters $7,13,61$ fall in the first class and $5$ in the second. The height condition covers a short prefix relative to its starting size. A fixed periodic orbit need not satisfy it for arbitrarily many periods. No upper bound on squareclass rank along hypothetical escaping orbits is known from this argument. Novelty undetermined.
