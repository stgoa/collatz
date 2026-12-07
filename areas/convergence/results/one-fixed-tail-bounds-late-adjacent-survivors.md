---
id: one-fixed-tail-bounds-late-adjacent-survivors
kind: result
title: One fixed within-component distance tail bounds late adjacent survivors
status: written
claim: >
  For positive shortcut 3x+1, the fraction of early adjacent survivors that
  eventually meet but still miss on their separate clocks through 12k is bounded
  by a positive power of one fixed product-law distance tail at a linear clock,
  plus O(k^-c). The two terminal representatives lie on the original paths by
  6k+O(log² k) outside power-small conditional probability. This comparison does
  not bound permanent separation; the two true component marginals agree exactly.
authors:
  - Codex research team (GPT-6, directed by Santiago Armstrong)
created: 2026-12-01
depends_on: [one-terminal-law-prices-ordinary-finite-meeting-bands, both-surviving-arms-reach-small-values]
tags: [convergence, coalescence, shortcut, first-passage, conditional-probability]
---

# One fixed within-component distance tail bounds late adjacent survivors

## Statement

Use the positive shortcut $T(2v)=v$, $T(2v+1)=3v+2$. Draw $n$ uniformly from the integers in $I_k=[2^k,2^{k+1})$ and consider the starts $v_0=n$, $v_1=n+1$. Write $M(x,y)$ for the least $\max(i,j)$ with $T^i(x)=T^j(y)$, with value $\infty$ if no contact occurs. Its finite-distance classes are the eventual-meeting components. Let $A_k=\{M(v_0,v_1)>k\}$, $r_k=\Pr(M>12k\mid A_k)$ and $d_k=\Pr(M=\infty\mid A_k)$.

Use the one fixed probability $\pi$ on positive integers from the [ordinary terminal-law result](one-terminal-law-prices-ordinary-finite-meeting-bands.md). Draw a component $C$ with probability $\pi(C)$ and independently draw two sites from $\pi(\cdot\mid C)$. Define $h(t)$ to be the probability their finite $M$-distance exceeds $t$. The input to $h$ has no rank or adjacency parameter.

There exist $c,C>0$ and $0<\eta\le1$ such that, for all sufficiently large ranks,
$$
 0\le r_k-d_k
 \le C\,h\big(3k-C\log^2(2k)\big)^\eta+Ck^{-c}.                         \tag{1}
$$
In particular a positive moment of this one fixed product-law distance gives a power bound on the true finite-only term. The power-small exceptional probabilities have finite harmonic sum. The result supplies no numerical upper rate for $h$. Because $h(t)\to0$, (1) also recovers the qualitative finite-versus-permanent comparison.

## Proof

**A random mark read from the time-$k$ state.** Put $R=2^{\lfloor\log_2 k\rfloor}$ and denote the ordinary time-$k$ state of arm $i$ by $s=T^k(v_i)$. From $s$ read its first site at or below $R$ under future shortcut iteration, assigning a cemetery symbol on failure. Its unconditional distribution differs by $O(k^{-c_0})$ in total variation from the limiting first-cut law at $R$ in the cited terminal-law result. Indeed, the full-shell entrance has that bound. The right start changes the shell by one endpoint, and a visit at or before $k$ costs exponentially small mass. For the latter claim, if $o_j$ is the odd count of the start through $j\le k$, then
$$
 T^j(v_i)\ge 2^{k-j}3^{o_j}\ge 2^{o_k}.
$$
A visit would give $o_k\le\log_2 R$. The first $k$ parity bits are uniform over either complete residue system modulo $2^k$.

Couple the observed future-cut site to the limiting cut site by a maximal finite coupling. Conditional on the latter, fill in the other cut coordinates of the stationary construction and return its representative $Z_i$. This is a random rule using only $s$ and auxiliary randomness. Under the *ordinary* marginal of this arm the returned law is exactly $\pi$. The two arms may use different kernels to account for the shifted shell. Except on ordinary probability $O(k^{-c_0})$, this returned site belongs to the actual path from $s$ within $5k+C_0\log^2(2k)$ additional clocks. This is the construction in the terminal-law proof: the original cut is reached by $6k$ and the common sequence of good lower stages takes $O(\log^2(2k))$ steps. A pre-$k$ crossing, a failed coupling or a long stage is included in the error.

For each individual arm, the [two-arm marginal comparison](both-surviving-arms-reach-small-values/README.md) gives
$$
 \Pr(s\in B\mid A_k)\le C_1\Pr(s\in B)^\eta
$$
for every subset $B$, with the unconditional probability taken on that arm's own shell law. If $0\le f(s)\le1$ is the success probability of any randomized test applied to $s$, integrate the comparison for the sublevel complements $\{f>u\}$ and apply concavity. This yields $\mathbb E[f(s)\mid A_k]\le C_1(\mathbb E f(s))^\eta$. Thus each representative has
$$
 \Pr(Z_i\in B\mid A_k)\le C_1\pi(B)^\eta                                  \tag{2}
$$
even for infinite subsets. Applying the same argument to the timing failure, both original arms visit their representatives by $t_k=6k+C_0\log^2(2k)$ outside conditional mass $O(k^{-c_0\eta})$. Their visits use their own clocks. Neither the coupling nor the comparison asserts independence of the actual representatives.

**Comparison within an actual component.** On that good event, if the original pair eventually meets, its representatives are in the same component. If they were at distance at most $12k-t_k$, their meeting would give an original contact by $12k$ on both clocks. Hence a finite miss forces same-component distance greater than $12k-t_k$.

For $x$ in a component $C$ of positive $\pi$-mass put $u_t(x)=\Pr_{Y\sim\pi(\cdot\mid C)}(M(x,Y)>t)$, extending by zero on the other components. Its $\pi$-integral equals $h(t)$. If two representatives are in the same component at distance greater than $2t$, each reference $Y$ in that component must be farther than $t$ from at least one of them. This uses the triangle inequality for independent-clock meetings. Thus the indicator of the pair event is bounded by $u_t(Z_0)+u_t(Z_1)$, almost surely under their conditional joint law. All components of zero $\pi$-mass have total conditional probability zero by countability and (2). Applying the integrated version of (2) to each endpoint yields a bound $2C_1 h(t)^\eta$. Taking $t=(12k-t_k)/2$ proves (1). For a finite $p$th moment, Markov's inequality gives $h(t)=O(t^{-p})$.

## The permanent term

There is an exact finite-shell limitation on one-arm information. The true components of $n$ and $n+1$ have the **same marginal distribution conditional on $A_k$**. To see this, let $F$ be any union of components. Whenever $A_k$ fails, both starts have the same $F$ indicator. Summing their signed difference on $A_k$ over the shell therefore gives its unconditional telescoping sum, namely $\mathbf1_F(2^k)-\mathbf1_F(2^{k+1})=0$. Both endpoints reach 1.

For any common component marginal $w$, a diagonal pairing has disagreement zero and independent pairing has disagreement $1-\sum_C w(C)^2$. When two classes have positive weight these differ despite identical marginal data. These pairings demonstrate the limitation of the marginal information; they are not predictions for actual adjacent orbits. An additional estimate on their joint component labels is needed to price the permanent fraction. A single point already suffices for the finite-only argument when all the representative mass is in a component with a controlled distance to that point.

## History

2026-12-01. Written to transfer a fixed ordinary terminal law to the genuine early-survivor population at its original clock.
