---
id: independent-terminal-sites-in-near-full-windows
kind: result
title: Independent terminal sites describe every sufficiently wide Collatz window
status: written
claim: >
  For some fixed a>0, in every integer interval of width between 2^k/k^a
  and 2^k starting in binary rank k, independent uniform positive shortcut
  starts admit independent copies of a single terminal law reached by
  6k+O(log² k) with power-small error. Their true 12k miss probability
  converges uniformly to the probability of distinct terminal components.
  A positive power saving is equivalent to a uniform polynomial first-1
  bound on all positive integers.
authors:
  - Codex research team (GPT-6, directed by Santiago Armstrong)
created: 2026-12-01
depends_on: [one-terminal-law-prices-ordinary-finite-meeting-bands, fixed-root-power-tails-require-pointwise-stopping-times]
assumes: [leen-2026-brownian-collatz-orbits, wren-2026-fixed-valuation-syracuse-atoms]
evidence: [explore_interval_meetings.py, explore_interval_meetings.json]
tags: [convergence, first-passage, coalescence, density, shortcut]
---

# Independent terminal sites describe every sufficiently wide Collatz window

## Statement

Use the positive shortcut $T(2v)=v$, $T(2v+1)=3v+2$. Let $M(x,y)$ be the least $\max(i,j)$ with $T^i x=T^j y$, or infinity for disjoint forward orbits. A component is an equivalence class of eventual meeting. Put $X=2^k$. There are absolute constants $a,c>0$ for which the following holds for every integer interval
$$
 I=[n,n+W)\cap\mathbb N,\qquad X\le n<2X,\qquad X/k^a\le W\le X .
$$
Take two independent uniform starts $V,V'$ in $I$. Let $\pi$ be the [fixed law on positive integers](../one-terminal-law-prices-ordinary-finite-meeting-bands.md), and take $Z,Z'$ independently with law $\pi$. Set $\Psi(t)=\Pr(M(Z,Z')>t)$ and $d_C=\pi(C)$ for each component $C$. Write $b(I)=\Pr(M(V,V')>12k)$ for disjointness of the actual traces at their separate clocks $0,\ldots,12k$. Uniformly in $n,W$,
$$
 \Psi(20k)-O(k^{-c})\ \le\ b(I)\ \le\ \Psi(5k)+O(k^{-c}).                 \tag{1}
$$
Thus $b(I)\to 1-\sum_C d_C^2$ uniformly. The probability that the two paths never meet is $1-\sum_C d_C^2+O(k^{-c})$. Each $d_C$ is positive and equals the natural density of $C$.

Consequently, vanishing of $b(I)$ along even one sequence of admissible windows at unbounded ranks is equivalent to every positive integer visiting 1. The stronger condition $b(I_k)=O(k^{-\delta})$ for some $\delta>0$ along one choice of admissible window **at every sufficiently large rank** is equivalent to the existence of constants $B,D>0$ such that every positive integer $v$ first visits 1 by $Bv^D$ shortcut steps. When this holds a power bound applies uniformly to all admissible windows.

At a single sufficiently large rank, there are absolute constants $c_0,C>0$ for which every positive integer
$$
 v\le \frac{c_0}{b(I)+Ck^{-c}}
 \quad\text{reaches 1 within }42k\text{ shortcut steps}.                       \tag{3}
$$
The constants here, including $c$, are existential.

There is also a uniform limit for the greatest fraction of starts in $I$ that visit one common site by $12k$. It is $\max_C d_C$.

## Proof

**Uniformity over translated intervals.** For $R=2^{\lfloor\log_2(k/2)\rfloor}$ let $E_R(v)$ be the first site at or below $R$, with a cemetery value when there is no such site. Write $\nu_R$ for its limiting law. For every subset $A$ of the finite sites its inverse image is invariant above $R$ and each member enters $[1,R]$. In the proof of Leen's lemma *Densities*, part (b), the zero-frequency estimate is uniform over all the indicator tests so obtained. For odd starts in **any real octave** $[Y,2Y)$ the estimate and the geometric telescoping in the terminal-law node give
$$
 \left|\Pr(E_R\in A)-\nu_R(A)\right|\le C(\log Y)^{-c_1},
 \qquad (\log Y)/(1001/1000)\ge\log R ,
$$
for sufficiently large $Y$. The complement includes the cemetery. The same absolute constant works for varying $R$ and $A$. [Primary input, definition of the source and lemma *Densities*](../../../../sources/leen-2026-brownian-collatz-orbits.md)

For each integer $X\le P\le 3X$, partition $[1,P)$ into the real octaves with endpoints $P/2^j$ until the remaining initial interval has $O(\sqrt X)$ integers. Within those octaves discard the integers divisible by $2^{\lceil k/4\rceil}$, of total number $O(X2^{-k/4})$ over the whole prefix. Each remaining group with fixed $v_2=e$ is uniform on a real odd octave after the initial $e$ halvings. Its left endpoint is at least a constant times $2^{k/4}$, so the initial halvings preserve the first $R$-site. Weight by the actual integer counts of the groups. For some absolute $c_1>0$,
$$
 \left|\#\{v<P:E_R(v)\in A\}-(P-1)\nu_R(A)\right|\le C X k^{-c_1}.
$$
Here and below all counted starts are positive. Subtract the two prefix estimates at $n+W$ and $n$. Since the estimate is simultaneous as a bound over tests, the total variation distance between the actual first-site law in $I$ and $\nu_R$ is $O(k^{a-c_1})$.

The ordinary first-passage bound used in the terminal-law node puts the first visit to this $R\asymp k$ by $6(k+1)$ except on $O(k^{-c_2})$ of either of the two full ranks covering $[X,3X)$. Restricting their exceptional counts to $I$ costs at most $3X/W$. Choose $0<a<\tfrac12\min(c_1,c_2)$. Couple the actual first site to the $R$ coordinate of the consistent limiting first-site laws, then sample the remaining coordinates conditionally. The terminal-law construction selects $Z\sim\pi$ on that sequence. Except with probability $O(k^{-c_3})$ its selected level is no higher than the $R$ coordinate, and the intervening actual passages cost $O(\log^2 k)$ steps. Combining these exceptions gives
$$
 \Pr\{V\text{ fails to visit }Z\text{ by } t_k\}=O(k^{-c}),
 \qquad t_k=6(k+1)+O(\log^2 k)\le7k                                      \tag{2}
$$
for all large $k$. The constants are uniform in the interval. Perform this coupling separately with independent randomness for each of the two independent starts. Their representatives now have exactly the product law $\pi\otimes\pi$ for each **fixed** interval.

**True meetings and component masses.** On both successful couplings, prepend the visits to the representatives to obtain $M(V,V')\le t_k+M(Z,Z')$. Conversely, advance any original witness along its common tail until both paths have passed their respective visits. At most $t_k$ additional steps suffice, so $M(Z,Z')\le M(V,V')+t_k$. Eventual meeting agrees exactly on this event, including in an unbounded component. These inequalities imply (1). As $t\to\infty$, $\Psi(t)$ decreases to the probability of different components, which for independent draws is $1-\sum_C d_C^2$.

The pushforward of the start law to the countable set of components is within $O(k^{-c})$ in total variation of the component probabilities $d_C$, by (2). Applying the prefix argument above to $E_R$ on $[1,P)$, then filling in the same terminal coordinates (or decomposing the prefix into real octaves and using (2) on fixed-fraction subintervals), also gives the ordinary natural density $d_C$. For the latter decomposition, any real octave of integer starts is a union of at most two parts of binary ranks. Parts shorter than $2^s/s^a$ in rank $s$ can be discarded at relative cost $O(s^{-a})$, and all larger parts obey (2). The smallest octaves together have vanishing relative size. Every component contains a site $m$ coprime to 3: starting at any site, strip its powers of two and take one odd shortcut step. The component contains all predecessors of $m$. Wren's uniform predecessor floor gives it positive lower natural density. Hence $d_C>0$ for every existing component. One component is equivalent to every start reaching the cycle $1,2$, hence to every start reaching 1. [Fixed-target predecessor lower bound](../../../../sources/wren-2026-fixed-valuation-syracuse-atoms.md)

By monotonicity of $\Psi$, (1) implies that a positive power bound along one interval choice at every large rank is equivalent to a positive power bound for $\Psi(t)$ at all large real $t$. The previous paragraph forces a single component in this case. Its law conditioned on the basin of 1 is then just $\pi$. The [fixed-root stopping-time theorem](../fixed-root-power-tails-require-pointwise-stopping-times.md) equates a positive power for this independent distance tail with a polynomial first-1 bound throughout that basin. Conversely a polynomial first-1 bound on every integer gives a single component and the power tail, so (1) applies to every admissible interval.

**A finite converse.** Write $\tau(m)$ for the first clock at 1, with infinity allowed. Suppose $3\nmid m$, $2<m\le2^k$ and $\tau(m)>39k$. Wren's finite floor gives a fraction at least $c_4/m$ of $[1,2^k]$ that visits $m$. Each such start has $\tau>39k$, since a path after reaching 1 stays on $\{1,2\}$. Decompose $[1,2^k]$ into full binary ranks, apart from the top endpoint. The ranks below $k/2$ and the endpoint have exponentially small total weight. In each remaining rank the ordinary terminal coupling visits a representative of law $\pi$ by $7k$ outside $O(k^{-c})$. Drawing from $\pi$ on the discarded inputs as well gives
$$
 \pi\{\tau>32k\}\ge c_4/m-O(k^{-c}).
$$
Since the component of 1 has positive mass, $\pi\{\tau\le T_0\}>0$ for some fixed finite $T_0$. For large $k$, a site with $\tau>32k$ cannot meet any such fast site by $20k$: a shared state would leave at most $T_0+1$ steps to 1. Independence in $\Psi$ and (1) now give $b(I)\ge c_5/m-O(k^{-c})$. If $3\mid v$, removing $v_2(v)$ halvings and taking one odd shortcut step gives a unit $m\le2v$ at cost at most $k+1$ when $v\le2^{k-1}$. The bound in (3) is $O(k^c)$ and hence meets this size requirement for large $k$. Decreasing $c_0$ and enlarging $C$ proves (3), also covering the bounded sites 1 and 2.

Finally a site can only be visited by starts in its component, giving the upper bound $\max_C d_C+O(k^{-c})$ on the greatest site coverage. A largest mass exists for any countable probability. For each fixed $\epsilon>0$, choose a finite set of representatives in a largest component with total mass at least $\max_C d_C-\epsilon$. Their forward rays have one common site: successively advance an existing common point to its next meeting with each additional ray. All chosen representatives reach this site within a fixed finite time $D_\epsilon$. For large $k$, (2) leaves $12k-t_k\ge D_\epsilon$ steps. This one site, fixed across the windows and ranks, therefore has coverage at least $\max_C d_C-\epsilon-O(k^{-c})$.

## Scope and finite evidence

The width exponent is some positive absolute constant from the input estimates. Fixed power widths $W=X^\beta$ with $0<\beta<1$ fall outside the hypothesis for large ranks. The [ordinary power-width result](../ordinary-power-width-pairs-test-adjacent-survival/README.md) addresses such windows. Whether their rate hypotheses imply the pointwise polynomial stopping bound by other means is open. The component masses and the finite tail in (1) have not been evaluated here.

The [exploration](explore_interval_meetings.py) counts genuine missed ordered pairs and the greatest site coverage for every anchor at ranks 5, 8, 10 and 12, with widths one quarter and one half of a binary octave. At rank 12 and width 2,048, the positive map has 248 to 13,914 missed ordered pairs per anchor out of 4,194,304. The best site covers between 2,042 and 2,047 starts at each anchor. Finite clocks leave the eventual disposition of a missed pair undetermined. For the four controls $d=5,7,13,61$, divisibility by $d$ is invariant under the positive $3x+d$ shortcut. If a window has $u$ multiples of $d$ among $W$ starts, at least $2u(W-u)$ ordered pairs never meet, and at most $\max(u,W-u)$ starts can visit one site. The script checks these inequalities directly with finite trace sets. No positive-map first-site input is applied to a control. [Exact finite ranges across anchors](explore_interval_meetings.json)

## History

2026-12-01. Written to determine which part of the ordinary window problem is already a question about worst-case integer stopping times.
