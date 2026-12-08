---
id: bounded-parity-runs-require-nearly-full-seed-height
kind: result
title: Boundedly many even runs force nearly maximal starting height
status: written
claim: >
  For every fixed integer R at least zero and every 0<epsilon<1, a positive
  integer n whose first j departures under the shortcut 3x+1 map include at
  most R maximal consecutive runs of even departures satisfies
  n+1 > 2^((1-epsilon)j) for all sufficiently large j depending only on R
  and epsilon. The argument uses the classical S-adic subspace theorem.
authors:
  - Codex arithmetic research (GPT-6, directed by Santiago Armstrong)
assumes: [schlickewei-1976-p-adic-subspace-theorem]
created: 2026-12-08
certificates: [check_parity_run_endpoints.py]
evidence: [check_parity_run_endpoints.json]
tags: [shortcut, parity-words, starting-values, subspace-theorem]
---

# Boundedly many even runs force nearly maximal starting height

## Statement

Write $x_0=n\ge1$ and $x_{i+1}=T(x_i)$ with $T(x)=x/2$ for even $x$ and $T(x)=(3x+1)/2$ for odd $x$. Continue through 1 and 2. An even run is a maximal interval of even departures among $x_0,\ldots,x_{j-1}$. For every integer $R\ge0$ and $0<\epsilon<1$ there exists $J(R,\epsilon)$ such that
$$
 j\ge J(R,\epsilon),\quad \#\{\text{even runs}\}\le R
 \quad\Longrightarrow\quad n+1>2^{(1-\epsilon)j}.
$$
Lengths of the individual runs and the number of odd steps are unrestricted. The leading exponent 1 is attained asymptotically by the seeds $2^j-1$, whose first $j$ departures are odd by the shortcut identity $T(x)+1=3(x+1)/2$ at odd $x$.

## Proof

Let $o_i$ count the odd departures before clock $i$, set $u_i=2^i/3^{o_i}$ and $z=n+1$. At an odd step $u_i(x_i+1)$ is unchanged on advancing the clock. At an even step it increases by $u_i$. An even run $[s,t)$ therefore contributes $u_t-u_s$. In particular,
$$
 F_{\rm full}=z+\sum_{[s,t)}(u_t-u_s)=u_j(x_j+1),\qquad v_2(F_{\rm full})\ge j.
$$
Write the terms of this sum in chronological order. After the positive endpoint of a run the partial sum is $u_t(x_t+1)$. Immediately after the negative endpoint $-u_s$ it is $u_s(x_s+1)-u_s=u_s x_s$. Hence every such partial sum including $z$ is positive.

Suppose there is an unbounded sequence of lengths with $z\le2^{(1-\epsilon)j}$ and at most $R$ runs. Put $m=2R+1$ and $\eta=\epsilon/[8(m+1)]$. There are at most $2R$ endpoint clocks in the real interval $[(1-\epsilon/2)j,(1-\epsilon/4)j]$. They divide it into at most $m$ gaps. Choose a closed subinterval $[a,a+\eta j]$ strictly inside a gap of greatest length. Let $F$ be the partial sum retaining $z$ and the endpoints before $a$. Future terms have $2$-adic valuations at least $a+\eta j$. The full valuation and positivity give
$$
 F>0,\qquad v_2(F)\ge a+\eta j,\qquad v_2(u_i)\le a
 \quad\text{for every retained endpoint.}                       \tag{1}
$$
Pass to a subsequence with fixed coordinate count and signs. All coordinates lie in the ring of $S$-integers for $S=\{\infty,2,3\}$. Each $u_i$ is an $S$-unit, so $\prod_{v\in S}|u_i|_v=1$.

Begin with the coordinates $X=(z,u_{i_1},\ldots,u_{i_s})$ and the linear form giving $F$ exactly. At every reduction below $X$ is a subset of the original coordinates. Its affine height is at most $6^j$, since its largest real absolute value is at most $2^j$, all binary absolute values are at most one, all ternary absolute values are at most $3^j$ and other finite absolute values are at most one.

Whenever $z$ is retained, its coefficient in $F$ is one. Use coordinate forms at infinity and at three. At two replace the $z$ coordinate by $F$. All three frames are independent. The unnormalized product of their evaluations is $z |z|_3 |F|_2\le2^{-\eta j}$ by (1). When $z$ has been eliminated, replace any coordinate $u_i$ with nonzero coefficient in $F$ at two. The product is then $|F/u_i|_2\le2^{-\eta j}$. In dimensions at least two the [subspace theorem](../../../../sources/schlickewei-1976-p-adic-subspace-theorem.md) applies with any $0<\delta<\eta\log(2)/\log(6)$. It gives one fixed rational hyperplane containing infinitely many of the vectors. Restrict to that subsequence. Eliminate $z$ if its coefficient in the hyperplane equation is nonzero. Otherwise eliminate a participating $u_i$. Substitution leaves an exact fixed rational linear form for $F$. Its coefficient of $z$ stays one whenever $z$ survives. Since $F>0$, at least one coefficient survives in the new expression.

The dimension falls at every step. With $z$ alone, $F=z$ has valuation at most $(1-\epsilon)j$. With an $S$-unit alone, $F=c u_i$ for a fixed nonzero rational $c$, so $v_2(F)\le a+v_2(c)$. Either case contradicts (1) for large $j$. This proves the assertion.

## Certificates

The [integer endpoint audit](check_parity_run_endpoints.py) reconstructs the least positive starting residue for each selected parity word from its run endpoints, then follows the integer orbit and checks all partial-sum identities. It also compares exhaustive low shells against the enumeration of words with few runs. The [receipt](check_parity_run_endpoints.json) includes the four additive controls. These calculations check the finite identities used in the proof.

## Remarks

There is an elementary limit to a linear-run extension with the same leading exponent. If $1\le 2R<j$, set $n=2^{j-2R}-1$. Its first $j-2R$ departures are odd. The remaining $2R$ symbols have at most $R$ even runs. Thus the minimum of $n+1$ over words with at most $R$ even runs is at most $2^{j-2R}$. At positive linear $R/j$, this charges an exponential height loss even for words with at least $j-2R$ odd departures.

For exactly one even departure, Rozier obtained the same leading exponent assuming $abc$. Weaver's Theorem 2 gives the corresponding unconditional exponent when the even run count is bounded and the total number of even departures is $o(j)$. To see the overlap, use the odd-only dictionary consisting of the one-letter exponent word $(2)$. Each odd-to-odd transition with valuation at least two uses a distinct even run, so the counted cost is at most $R$. Weaver bounds each odd state by $K_{R,\sigma}n^\sigma$ for any $\sigma>\log_2 3$ before hitting 1. Initial halvings only decrease the odd starting value. An intermediate even state is at most twice the preceding odd state, and states after hitting 1 are at most two. Writing $p_j=o_j/j$, the shortcut lower bound $x_j\ge 3^{o_j}n/2^j$ now gives
$$
           (\sigma-1)\log_2 n\ge (p_j\log_2 3-1)j-O_{R,\sigma}(1).
$$
For $p_j\to1$ this recovers leading exponent one by taking $\sigma$ down to $\log_2 3$. For $p_j\to p<1$, this calculation gives at most $(p\log_2 3-1)/(\log_2 3-1)$, which reaches zero at $p=\log_3 2$. The theorem here gives leading exponent one through this entire density range. Weaver's Theorem 9 gives a stronger complexity rate for a fixed low source in the odd-only dictionary setting. Priority beyond these comparisons is undetermined. [Rozier, Theorem 2.1](https://arxiv.org/abs/2306.15284) · [Weaver, Theorems 2 and 9](https://rstation.ai/problems/collatz/papers/15)

For the shortcut $3x+d$ control with any fixed positive odd $d$, set $z=n+d$ and give each endpoint the coefficient $\pm d$. The same argument applies to this shifted height, since a partial sum after $-d u_s$ is $u_s x_s>0$. A positive periodic orbit must contain both departure parities. Indeed an all-even period multiplies its positive seed by a power of $1/2$, and an all-odd period would fix $-d$. Repeated complete periods thus have linearly many even runs. This explains compatibility with the actual $d=5,7,13,61$ cycles.
