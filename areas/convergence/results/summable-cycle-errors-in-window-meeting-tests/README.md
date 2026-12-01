---
id: summable-cycle-errors-in-window-meeting-tests
kind: result
title: Cycle phases have finite harmonic cost in ordinary one-site meeting tests
status: written
claim: >
  In ordinary positive shortcut 3x+1 power-width windows, the mean deficit of
  the best single site by 12k is at most the square root of the two-path miss
  probability plus an error with finite sum weighted by 1/k. This error accounts
  for any cycle periods and uses the true site sets. Genuine pair misses with both
  arms already on the same cycle also have finite harmonic sum at bounded period
  divided by rank, or for arbitrary periods with any positive power of the inverse ratio.
authors:
  - Codex research team (GPT-6, directed by Santiago Armstrong)
created: 2026-12-01
depends_on: [site-majorities-detect-local-orbit-meetings, one-terminal-law-prices-ordinary-finite-meeting-bands]
certificates: [check_cycle_arcs.py]
evidence: [check_cycle_arcs.json]
tags: [convergence, coalescence, shortcut, first-passage, cycles]
---

# Cycle phases have finite harmonic cost in ordinary one-site meeting tests

## Statement

For the positive shortcut $T(2v)=v$, $T(2v+1)=3v+2$, fix $0<\beta<1$. Draw an anchor $n$ uniformly in $I_k=[2^k,2^{k+1})$ on the integers. Each of two starts is sampled independently and uniformly from $[n,n+2^{\lfloor\beta k\rfloor})$ given $n$. Both physical traces run from clock zero through $L=12k$, inclusive. Each arm has its own observation clock. Write $b_k$ for the probability that the traces are disjoint, and $a_k$ for the mean proportion of a window missing its most visited site.

For a single trace assign cost zero if it saw no cycle, or if it visited every vertex of its eventual cycle. Otherwise its visited cycle vertices form a proper arc on that cycle. If the period is $\ell$, put $c(S)=(|\text{arc}|-1)/\ell$. Then for $c_k=\mathbb E c(S)$,
$$
 b_k/2\le a_k\le \sqrt{b_k}+c_k,\qquad \sum_{k\ge2}c_k/k<\infty.          \tag{1}
$$
Thus the positive part of $a_k-\sqrt{b_k}$ has harmonic mean $O(1/\log K)$ through rank $K$. The graph argument also supplies a directly observable error by charging only cycles fully witnessed in the union of the finite paths of the window.

Let $D_k$ mean that the two traces are disjoint but both entered the **same** directed cycle by $12k$. For each fixed $s>0$,
$$
 \sum_{k\ge2}\frac{1}{k}\,\mathbb E\big[\mathbf1_{D_k}\min(1,k/\ell)^s\big]<\infty.       \tag{2}
$$
Here $\ell$ is that common cycle's period on $D_k$ and the integrand is zero elsewhere. In particular the unweighted probability of $D_k$ with $\ell\le Ck$ has finite harmonic sum for every fixed $C$. These are genuine finite misses. Later meetings of two arms in a transient tree need other estimates.

## Proof

**One site after cutting cycles.** In the finite union of the paths in a window, each undirected component has at most one simple cycle. A cycle of length two contributes only a single undirected edge. In each component with a simple cycle choose a cycle edge uniformly and cut it. Discard each trace whose *proper* arc traverses the chosen edge. Its chance of removal is its number of arc edges divided by the period. Any full-cycle trace still has a connected vertex set in the cut forest, since the remaining cycle vertices form a path. The other retained traces also remain connected. A true cycle not fully witnessed by the union requires no cut. Deterministic cuts therefore exist whose total discarded mass is at most the window mean of $c(S)$.

If $N$ retained trees have maximum single-site overlap $t$, at least $(N-t)(N-t+1)$ ordered pairs are disjoint. In fact order trees by decreasing depth of their root-nearest vertex, rooting each component arbitrarily; later neighbors all contain that vertex. There are at most $\min(t-1,N-i)$ later neighbors of the $i$th subtree. Summing and doubling the missing pairs proves the bound. This also covers $N=0$ separately. Use the *original* window size $W$ as denominator. The original disjoint-pair count is at least $(N-t)^2$, so the optimal missed fraction is at most $(W-N)/W+\sqrt{b(n)}$, where $b(n)$ is the two-path miss at that anchor. Averaging and Jensen's inequality give the upper bound in (1). Two paths visiting the best site meet, which gives the lower bound. [Forest and majority-site bounds](../site-majorities-detect-local-orbit-meetings/README.md)

**Paying for proper arcs at all ranks.** The [common terminal law](../one-terminal-law-prices-ordinary-finite-meeting-bands.md) supplies a fixed positive-integer marginal $\pi$. Couple an ordinary start to $Z\sim\pi$ so that $Z$ is on its actual trajectory by $6k+O(\log^2 k)\le7k$ outside $O(k^{-c})$ mass. Translating the source shell by a power-width offset adds an exponentially small error. These exceptions have finite harmonic sum.

For a fixed $z$ reaching a cycle write $d(z)$ for the first cycle clock from $z$ and $\ell(z)$ for its period. For $s>0$ set
$$
 g_{k,s}(z)=
 \mathbf1_{\ell(z)<3k}\mathbf1_{2k\le d(z)\le12k}
 +\mathbf1_{\ell(z)\ge3k}\min(1,12k/\ell(z))^s,
$$
with zero assigned on components without cycles. For every $z$, $\sum_{k\ge2}g_{k,s}(z)/k\le C_s$. The first indicator restricts $k$ to one bounded-ratio interval determined by $d(z)$. For the second use $k\le\ell/3$ and sum $12^s\ell^{-s} k^{s-1}$ up to that point. The bounds are uniform over all finite values of $d,\ell$, including $d=0$.

If $c(S)>0$ and $\ell<3k$, its true first entrance into the cycle is later than $12k-\ell>9k$ and by $12k$. On the successful coupling $Z$ was therefore visited before this entrance, giving $2k\le d(Z)\le12k$. At $\ell\ge3k$ the number of cycle edges traversed is at most $12k$. Thus $c(S)\le g_{k,1}(Z)$ on the successful coupling. Sum in $k$ and integrate against the same $\pi$ to obtain (1).

For (2), if both paths entered their common cycle and still missed, neither path visited its whole cycle. A proper arc of only one vertex is allowed here. Take the first arm's representative. The same clock inequality applies when $\ell<3k$ and the required large-period weight is at most the second term of $g_{k,s}$. This proves (2) by the same summation.

## Certificates

The [finite certificate](check_cycle_arcs.py) checks both local single-site bounds in every window of ranks 6 and 8 at $\beta=1/2$ for the positive shortcut and each of the four additive controls. It explicitly closes the individual cycles and classifies all pairs of finite traces. For the $3x+5$ control on $1\to4\to2\to1$, a one-step trace from a uniform cycle site has cost $1/3$, every pair intersects, and the best site misses one of the three starts. This attains the additive correction in the local forest estimate. [Exact receipt](check_cycle_arcs.json)

## Remarks

The proof of the harmonic sums uses only the fixed marginal and power-small coupling exception of the stationary-law node. It imports that result with its named positive-map hypotheses. No upper bound on an unknown cycle length or on the time taken by an individual low start to enter a cycle is used. The harmonic bounds do not give a pointwise power rate for $b_k$.

## History

2026-12-01. Written to isolate cyclic effects at the original full observation clocks.
