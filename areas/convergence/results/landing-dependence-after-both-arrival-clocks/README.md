---
id: landing-dependence-after-both-arrival-clocks
kind: result
title: Surviving adjacent landings remain dependent after both exact arrival clocks
status: written
claim: >
  Under the full genuine adjacent early-survivor law of the positive shortcut,
  keep the actual pair of first-entrance times at a dyadic cutoff R comparable
  to k^B. Independent resampling of the two sites given both exact times has
  total variation distance tending to one with a power saving for B>1.
  Conditioning each site only on its own clock has the same obstruction for
  B>1/2. Both timed landings recover the common starting mantissa to
  O(log R) bins out of R. After that mantissa is supplied, the remaining
  conditional mutual information is at most O(log log R).
authors:
  - Codex research team (GPT-6, directed by Santiago Armstrong)
created: 2026-12-01
depends_on: [both-surviving-arms-reach-small-values, one-surviving-arm-reaches-small-values, pure-tripling-replacement-for-adjacent-survivors]
certificates: [check_clock_matched_landings.py]
evidence: [check_clock_matched_landings.json, explore_clock_matched_landings.py, explore_clock_matched_landings.json]
tags: [convergence, adjacent-orbits, first-passage, conditioning, entropy]
---

# Surviving adjacent landings remain dependent after both exact arrival clocks

Use the positive shortcut $T(2v)=v$, $T(2v+1)=3v+2$. Draw $n$ uniformly in $I_k=[2^k,2^{k+1})$ on the integers. Throughout, $P$ is this law conditioned on the **entire** event $A_k$ that the two traces from $n,n+1$, each run from clock 0 through $k$, are disjoint. Fix $B>0$. Let $R$ be a dyadic integer between $k^B/2$ and $2k^B$. For each arm let $t_i$ be its first shortcut entrance time into $[1,R]$ and $Y_i$ its site there. If it never enters, assign $t_i=\infty$ and $Y_i=\partial$. Put $C=(t_0,t_1)$. Unmarked logarithms are natural.

Consider two laws on $(C,Y_0,Y_1)$:
$$
 Q_{\rm both}=P(C)P(Y_0\mid C)P(Y_1\mid C),\qquad
 Q_{\rm own}=P(C)P(Y_0\mid t_0)P(Y_1\mid t_1).
$$
Both preserve the entire observed pair of clocks. Each factor is the corresponding true marginal on early survivors.

## Statement

For some $c_B>0$ and a constant depending only on $B$, the total variation distances satisfy
$$
\begin{aligned}
1-d_{\rm TV}(P,Q_{\rm both})&\ll_B k^{-c_B}+
           k\log(2k)\log(2R)/R,\\
1-d_{\rm TV}(P,Q_{\rm own})&\ll_B k^{-c_B}+
           \sqrt{k\log(2k)}\log(2R)/R .
\end{aligned}
$$
These errors save a power of $k$ for $B>1$ and $B>1/2$, respectively. They also apply to future paths recorded starting at the landing sites, since their first coordinates recover those sites.

Let $U=\lfloor (n-2^k)R/2^k\rfloor$, the index of the starting point among $R$ equal parts of its shell. Then
$$
\begin{aligned}
 I(Y_0;Y_1\mid C)&\ge \log R-\log k-O_B(\log\log k),\\
 I(Y_0;Y_1\mid C,U)&\le O_B(\log\log k).
\end{aligned}
$$
The first bound is informative above $R=k^{1+\varepsilon}$. The second identifies the common initial position as the source of the leading information. The conclusions distinguish physical first-entrance sites. They give no lower bound on the information remaining in a coarser label such as the eventual component. At $R=2$ the actual entrance site of a start above 2 is always 2 when finite, and its exact clock already identifies whether it is finite.

## Proof

**How much information an entrance carries.** Outside $P$-mass $O_B(k^{-c_B})$, both arms land at times in one interval $J_k$ of $O_B(\sqrt{k\log k})$ integers around $\gamma k$, with $\gamma=(1-\tfrac12\log_2 3)^{-1}$. This is the [simultaneous ordinary-cutoff conclusion on actual survivors](../both-surviving-arms-reach-small-values/README.md). All good sites belong to $(R/2,R]$.

For a true first entrance from $v=n+i$ at time $t$ with $s$ odd departures, the exact product gives
$$
 \log Y=\log v+s\log3-t\log2+E,\qquad
 E=\sum_{h<t:\ T^h v\ {\rm odd}}\log\big(1+1/(3T^h v)\big).
$$
In the same good event we may require $0\le E\le C_B\log(2R)/R$. Here are the details needed for conditioning. The [ordinary geometric passage argument](../one-surviving-arm-reaches-small-values/README.md) shows that the stages from rank $j$ to $2^{\lfloor4j/5\rfloor}$ all succeed until the first $R$ crossing except on ordinary mass $O(R^{-a})$. A successful stage takes at most $j$ steps. Prior to a complete stage's crossing every input exceeds its target $V$, so its contribution is $O((\log V)/V)$. Successive applicable targets decrease at least geometrically in their logarithms. Summing over the complete stages with targets above $R$ costs $O((\log R)/R)$. If the nominal last target is at most $R$, its source rank is $O(\log R)$; stop at the actual $R$ entrance and use inputs above $R$. Translating the right shell by one changes any ordinary exceptional probability by at most $2^{-k}$.

For the first $k$ steps, $T^j v\ge 2^{k-j}3^{o_j}\ge2^{o_k}$ for $j\le k$, where $o_j$ counts odd departures. The complete $k$-bit parity law and $P_{\rm raw}(A_k)\asymp k^{-1/2}$ thus make a height below $2^{k/4}$ during these steps exponentially unlikely even under $P$. The initial contribution to $E$ is then exponentially small. The remaining sum through the first future $R$ crossing is a test of the actual time-$k$ state. Under the ordinary law a failed future crossing or a residual sum greater than the preceding bound has power-small probability, by the same stages and early-height estimate. The [individual survivor comparison](../both-surviving-arms-reach-small-values/README.md) raises this ordinary bound to an absolute positive power for each arm. These arguments establish the claimed good event at every fixed $B>0$.

Given $(t,Y)$ on the good event, the possible inputs lie in
$$
 [2^tY3^{-s}e^{-C_B\log(2R)/R},\ 2^tY3^{-s}].
$$
At most one odd count $s$ places such an interval in the input octave for large $k$, since the centers have spacing by a factor of 3 and the octave ratio is at most 2. The interval has length $O_B(2^k\log(2R)/R)$. Subtract the appropriate arm offset (0 or 1). Thus each arm returns an interval of $O_B(\log R)$ possible $U$ values containing the actual $U$. Conversely, given a bin $U$ and an exact time $t$, its allowed starting inputs have relative spread $O(1/R)$ and $Y\in(R/2,R]$. Again at most one $s$ contributes, now leaving $O_B(\log R)$ possible integer sites $Y$.

**The shell coordinate under selection.** Write $m=\log_2 R$. Every high bin has $P(U=u)\le C/R$. In fact $A_k$ implies no equal-clock, equal-odd-count meeting by $k-m$. The latter is a cylinder in the low $k-m$ bits: on any fixed parity words the two final affine slopes are identical when the odd counts agree, so their difference is fixed. Under the original shell this cylinder is independent of $U$. Its mass is $O((k-m)^{-1/2})$, while the genuine survivor denominator is comparable to $k^{-1/2}$ and $m=O_B(\log k)$. Both rates are given in the [early survival estimate](../pure-tripling-replacement-for-adjacent-survivors.md). It follows also that $H(U)\ge\log R-O(1)$ under $P$.

Use as a test that the two reported decoding intervals intersect and both clocks belong to $J_k$. Its probability under $P$ is at least $1-O_B(k^{-c_B})$. To bound its probability under either product law, draw a real source conditionally for each resampled arm; the two sources are independent given the chosen clocks. Each arm fails its own good event with probability $O_B(k^{-c_B})$ since its own timed marginal is unchanged. If the test passes and the draws are good, their two underlying $U$ bins differ by at most $D=O_B(\log R)$.

For $Q_{\rm both}$, condition on $C=c$ in the central clock box. At that $c$, two independent bins from $P(U\mid c)$ are within $D$ with probability at most the mass of its $2D+1$ most probable bins. Sum over $c$, charging the corresponding true joint events to the union of these bins under $P$. The union has at most $O_B(k\log k\log R)$ elements. For $Q_{\rm own}$, at any fixed clock pair and first bin use the most probable $2D+1$ bins of $P(U\mid t_1)$ alone. There are only $|J_k|$ such lists. The bin cap proves the two variation bounds.

For entropy, failure probability $e=O_B(k^{-c_B})$ and a list of size $O_B(\log R)$ give $H(U\mid Y_i,t_i)=O_B(\log\log k)$ by splitting on success and charging at most $e\log R$ on failure. The reciprocal list similarly gives $H(Y_i\mid U,C)=O_B(\log\log k)$. Central clock pairs number $O_B(k\log k)$. Collapsing all other clocks to one symbol costs at most an additional $e\log R$ in their information about $U$, even if a tail clock is infinite. Thus $H(U\mid C)\ge\log R-\log k-O_B(\log\log k)$. The chain rule gives
$$
 I(Y_0;Y_1\mid C)\ge H(U\mid C)-H(U\mid Y_0,C)-H(U\mid Y_1,C),
$$
and $I(Y_0;Y_1\mid C,U)\le H(Y_1\mid C,U)$. This proves both claims.

## An integer test on genuine early survivors

The [exploration](explore_clock_matched_landings.py) fixes $R=k^2$ and $G=4\log_2 R$ at three power-of-two ranks. For each site $y$ reached by $6k$ and time $t$, it intersects the integer source octave with the possible inputs satisfying
$$
 1\le 2^t y/(v3^s)\le 1+G/R .
$$
It subtracts one on the right arm and tests the two resulting integer intervals for overlap. An absent entrance fails this test. Its value on these records is insensitive to retaining the actual later clock, since a pair with either clock beyond $6k$ always fails. The finite $G$ is an empirical tolerance; the proof above allows an unspecified constant.

Rejection sampling stops after $N=65{,}536$ actual independent-clock early survivors per rank. Equal states at an equal-clock block end reject immediately. Otherwise, when both paths reach 1 by $12k$, their remaining first-1 depths determine their clock alignment: the deeper path at $k$ must equal the other at $k$ minus their depth difference for a contact to have occurred, provided this latter clock is nonnegative and the two starts have not both already reached 1 by $k$. If a root is unverified by $12k$, the program directly compares the two full traces. No input is removed based on a later landing, convergence status, or clock cell.

| $k$ | Raw draws | Actual strip hits / 65,536 | Unseen entrance by $6k$ | Singleton observations | Lower 95% bound for $d_{\rm TV}(P,Q_{\rm both})$ |
|---:|---:|---:|---:|---:|---:|
| 128 | 141,944 | 63,251 | 2,285 | 27,066 | 0.515 |
| 512 | 195,743 | 65,459 | 77 | 35,542 | 0.431 |
| 1024 | 241,418 | 65,534 | 2 | 34,466 | 0.449 |

The displayed bounds round down and are simultaneous under the model of independent uniform candidates. The [receipt](explore_clock_matched_landings.json) records the deterministic pseudorandom seed and unrounded results. No $12k$ miss appeared among the 65,536 accepted survivors at any of the three ranks. Under the independent sampling model, the probability of zero misses at rank $k$ is $(1-r_k(12))^{65{,}536}$. Inverting this probability at $0.05/3$ and applying a union bound gives a simultaneous one-sided 95% upper confidence bound of $1-(0.05/3)^{1/65{,}536}<0.00006248$ on each of $r_{128}(12),r_{512}(12),r_{1024}(12)$. This confidence statement describes the sampling model; the recorded run used a fixed pseudorandom generator.

For the bound, let $P_S,Q_S$ be the two true probabilities of the same strip. In a clock-pair cell of size $m\ge2$, sum its strip scores over all *distinct* ordered pairs of sampled records and divide by $m-1$. Sum those cell contributions over the sample. Divide by $N$ for a lower statistic $L_N$; first add one per singleton for an upper statistic $U_N$. Given the clock counts, each distinct-index score has the population product-law mean within its cell. Therefore $\mathbb E L_N\le Q_S\le\mathbb E U_N$, since the full empirical cell weights average to the population weights. These bounds account for unobserved cells as well. Adding a record to any cell changes its unnormalized contribution by a value in $[-1,2]$: the former sum's denominator grows, and at most $2m$ new scores enter. This holds at the empty and singleton cases too. Replacing one record therefore changes either statistic by at most $3/N$. With $u=\sqrt{\log(6/0.05)/(2N)}$, bounded differences and the same bound for the actual sample proportion $\hat P_S$ show that $P_S-Q_S\ge \hat P_S-U_N-4u$ at all three ranks with probability at least 0.95.

The [literal certificate](check_clock_matched_landings.py) computes both *population* products by exact rational arithmetic on complete rank-12 survivor sets for the positive shortcut and the four additive controls. At $R=256$ the positive population has 2,620 survivors. The true strip probability is approximately 0.94504, compared with 0.72946 for $Q_{\rm both}$ and 0.34170 for $Q_{\rm own}$. The finite census samples the population products with replacement, including the diagonal. The sample estimator above must use different records to estimate those products. The same certificate compares the accelerated survivor sampler with literal paths at ranks 128, 512 and 1024. [Exact census](check_clock_matched_landings.json)

The control arms can have different permanent components by divisibility by $d$, while still satisfying the finite strip at many entrances. The asymptotic inputs and bounds here concern only positive $3x+1$. Novelty undetermined.
