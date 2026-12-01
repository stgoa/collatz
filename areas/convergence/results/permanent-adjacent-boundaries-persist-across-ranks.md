---
id: permanent-adjacent-boundaries-persist-across-ranks
kind: result
title: A permanent adjacent boundary at one rank forces boundaries throughout lower rank intervals
status: written
claim: >
  For positive shortcut 3x+1, conditional adjacent 12k misses tend to zero
  pointwise if they tend to zero at just one rank per dyadic block. A persistent
  positive fraction forces a positive fraction at every comparably sized lower
  rank. At comparable ranks the quantitative transfer implies that finiteness
  of a sufficiently small positive harmonic moment of permanent separation
  forces every positive input to reach 1. No such moment is established.
authors:
  - Codex research team (GPT-6, directed by Santiago Armstrong)
created: 2026-12-01
depends_on: [horizontal-steps-in-the-one-rank-meeting-graph, both-surviving-arms-reach-small-values, finite-rank-windows-detect-orbit-boundaries]
assumes: [leen-2026-brownian-collatz-orbits]
tags: [convergence, shortcut, coalescence, adjacent-orbits, rank-averaging]
---

# A permanent adjacent boundary at one rank forces boundaries throughout lower rank intervals

For the positive shortcut $T(2u)=u$, $T(2u+1)=3u+2$, choose $n$ uniformly in the integers $I_k=[2^k,2^{k+1})$. Let $M$ be the least inclusive deadline for a common value of $n,n+1$ at independent clocks, or infinity. Put $A_k=\{M>k\}$, $a_k=\Pr(A_k)$, $d_k=\Pr(M=\infty\mid A_k)$ and $r_k=\Pr(M>12k\mid A_k)$. The [individual survivor estimates](both-surviving-arms-reach-small-values/README.md) give $a_k\asymp k^{-1/2}$ and $0\le r_k-d_k=o(1)$. Write $\psi(0)=0$, $\psi(z)=z\sqrt{\log(e+1/z)}$ for $z>0$.

## Statements

For an absolute $B$ and all large $k$,
$$
 d_k\le C\psi\big(\sqrt{k/m}\,d_{m+1}\big)+o_k(1)
 \qquad(B\log_2 k\le m\le k/8),                                          \tag{1}
$$
with one error tending to zero uniformly over these integer $m$. It follows also that $r_k\le C\psi(\sqrt{k/m}\,r_{m+1})+o_k(1)$. On the comparable range $k/64\le m\le k/8$ the permanent bound has a power error:
$$
 d_k\le C\psi(d_{m+1})+C k^{-c}                                         \tag{2}
$$
for absolute $C,c>0$. A positive fixed amount of conditional $12k$ misses on an unbounded sequence of ranks therefore forces a positive floor for permanent disagreement at **every** rank $m+1$ in the comparable interval, for all sufficiently large members of that sequence. Constants in this floor may depend on the size of the original amount.

In particular $r_k\to0$ at all ranks if $r_{j_i}\to0$ on an unbounded sequence with $j_{i+1}/j_i$ bounded. One test per dyadic block suffices with arbitrarily slow decay. For each high $k$ choose the last $j_i\le k/8$; its ratio to $k$ is bounded below. More generally a single choice $m=m(k)$ in (1) with $\sqrt{k/m}\,d_{m+1}\to0$ suffices. Also $r_k\to0$ follows from $\sum f(r_k)/k<\infty$ for any fixed increasing $f$ positive on $(0,1]$: positive spikes would force repeatedly a whole interval $[k/16,k/8]$ of positive values, and infinitely many such intervals can be chosen disjoint. None of these criteria asserts $r_k\to0$ for the actual map.

Let $0<w<1$ be the absolute exponent in the [finite-rank boundary theorem](finite-rank-windows-detect-orbit-boundaries.md). For **every** fixed $0<q<w$,
$$
 \sum_{k\ge1}\frac{d_k^q}{k}<\infty\quad\Longrightarrow\quad
          \text{every positive integer reaches 1}.                          \tag{3}
$$
The same sufficient condition with $r_k$ is a test using finite orbits. In (3) the converse using $d_k$ is immediate because universal convergence gives $d_k=0$. No harmonic bound for the unknown $d_k$ or $r_k$ is supplied. The proof below even permits taking only the minimum in each dyadic rank band. The positive-map observable recording visits to 5 supplies a nonconstant example of the corresponding divergence statement, though both sides of its boundary may converge to 1.

## First-entrance clocks in a diffusive band

Let $t_m(v)$ be the first shortcut time at or below $2^m$, using infinity for nonentry, and $\gamma=(1-\tfrac12\log_2 3)^{-1}$. Uniformly in $H\ge1$, the actual two arms $v=n,n+1$ obey
$$
 \Pr\left(\sup_{m,v}|t_m(v)-\gamma(k-m)|>H\sqrt k\ \middle|\ A_k\right)
       \le C e^{-cH^2}+o_k(1),                                            \tag{4}
$$
where the supremum uses every integer $m$ in (1) simultaneously. To see this first on ordinary starts, use Leen's *Fate–clock invariance principle*. On the integers up to $X$, the centered first-passage function, capped at the time to the orbit minimum, converges in the uniform topology to Brownian motion, jointly with a tight integer minimum. The functional evaluates the threshold $v^{1-s}$ at index $s\in[0,1]$ with center $\mu s\log v$ and scale $\sigma\sqrt{\log v}$, where $\mu\log2=\gamma$. The same limit holds on each dyadic shell by subtracting the two prefix expectations of any bounded continuous test. For $s=1-m\log2/\log v$ the threshold is exactly $2^m$ and the center is $\gamma(k-m)+O(1)$. The cap is immaterial for all thresholds in the range simultaneously except when the orbit minimum exceeds the smallest one, an event of probability tending to zero. The sup norm of Brownian motion has continuous distribution and Gaussian tails by reflection on the two sides. Uniform convergence of its distribution functions gives a single $o_k(1)$ for all $H$. [Leen's shortcut process and external inputs](../../../sources/leen-2026-brownian-collatz-orbits.md)

The translated ordinary octave for $n+1$ costs at most one endpoint. Before clock $k$, either ordinary arm visits $2^{k/8}$ or below with exponentially small probability: the value through any first-$k$ prefix of length $s$ is at least $2^{k-s}3^{o_s}\ge2^{o_k}$ where $o_s$ counts odd inputs, and $o_k$ is binomial on the complete residue period. Thus the entire failure test in (4), with $k$ and its centers fixed, is a single test of the arm's time-$k$ state, up to this exception. The conditional marginal bound from the individual survivor theorem raises each ordinary probability to a fixed positive power. Apply it separately and take the union, absorbing that power into the Gaussian constant. The same reasoning with the Brownian modulus of continuity shows that on all cutoffs $B\log_2 k\le m\le m_{\max}=o(k)$ the range of $t_m(v)+\gamma m$ is $o_{\Pr}(\sqrt k)$ for each surviving arm. Indeed the indices then lie within $o(1)$ of 1, uniformly in the original octave. The actual normalized difference of the two entrance clocks changes by $o_{\Pr}(1)$ across those cutoffs.

For the power error in (2) we need only **one** comparable $m$ at a time. For ordinary starts separate the initial $e$ halvings, discarding $e>C_D\log k$ with mass $O(k^{-D})$. The odd part $v$ is uniform on the odd integers of the octave with lower endpoint $Y=2^{k-e}$. Set $R=2^m$ and let $J_R$ count Syracuse steps to the first odd site $P\le R$. In Leen's appendix theorem *Moderate deviations with clock–landing independence*, use the landing test 1, a fixed exponent $\varepsilon_0=1/2$, and $(\log Y)^{\varepsilon_0}\le\log R\le\log Y/(1001/1000)$. These inequalities hold uniformly in the comparable range. The theorem bounds either finite tail at $H$ standard deviations by $C e^{-cH^2}+O_D(k^{-D})$ for $1\le H\le K\sqrt{\log k}$ and any fixed $K$. Its odd-clock center is $\log(Y/R)/\log(4/3)$; the standard deviation is a constant times $\sqrt{\log(Y/R)}\asymp\sqrt k$. The appendix corollary *Minimum tail* bounds nonentry by $O_D((\log R)^{-D})$. The weights $H_R(1)$ in the theorem are bounded. Taking a larger fixed $K$ makes the probability of $J_R>Ck$ smaller than any prescribed polynomial power. [Leen, appendix on moderate deviations](../../../sources/leen-2026-brownian-collatz-orbits.md)

The first physical shortcut $R$-site $y$ is the largest dyadic lift of $P$ at most $R$, reached during its last halving run. Exactly $J_R$ odd inputs preceded $y$. Their logarithmic correction is $O(J_R/R)$ since their sizes exceed $R$. Therefore
$$
 t_m=e+J_R\log_2 3+\log_2(v/y)+O(J_R/R).
$$
Here $R/2<y\le R$. Substitution of the Syracuse center gives $\gamma(k-m)+O(1+e)$, so this proves the same Gaussian tail with $O_D(k^{-D})$ remainder for the shortcut clock at each such $m$. Transfer to either actual arm by the preceding future test and choose the ordinary remainder exponent larger to pay for its fixed positive power. For fixed $K,D$ this yields $C_{K,D}e^{-cH^2}+O_{K,D}(k^{-D})$, uniformly up to $K\sqrt{\log k}$.

## Transferring a color crossing to a lower rank

Use the [narrow path of centers](horizontal-steps-in-the-one-rank-meeting-graph/README.md) on consecutive integer rows centered at $\gamma(k-m)$, of half-width $H\sqrt k$, intersected with $[k,6k]$. True entrances outside $[k,6k]$ cost $o_k(1)$ by (4), or $O(k^{-D})$ at comparable ranks by using a sufficiently large aperture in the rated bound. If both entrances lie in the window, each actual landing agrees after $\lfloor m/3\rfloor$ steps with its center-path vertex outside $O(m^{-c_0})$ conditional mass. The path has a bounded number of physical horizontal connectors per time row and all its vertical arrows preserve eventual components. Different starting components therefore force some horizontal connector to join different components. Lifting its ends by the same bounded power of two gives a string of adjacent edges in rank $m+1$ where at least one edge crosses. For each fixed time and candidate displacement its native start has conditional probability $O(2^{-m})$ per site under $A_k$. Thus all such connectors cost at most
$$
 C(H\sqrt k+1) a_{m+1}d_{m+1}\le C H\sqrt{k/m}\, d_{m+1}.
$$
This prices permanent disagreement directly, without a distance estimate on the surviving edges. Equation (4) and the uniform $O(m^{-c_0})=o_k(1)$ error give $d_k\le Ce^{-cH^2}+CH\sqrt{k/m}d_{m+1}+o_k(1)$ with uniform remainder. For $z=\sqrt{k/m}d_{m+1}$ small choose $H$ a sufficiently large constant times $\sqrt{\log(e+1/z)}$. At $z=0$ let $H$ tend to infinity. For larger $z$ the trivial bound suffices. This proves (1). For (2) replace $z$ by $\max(d_{m+1},k^{-c_2})$ for fixed small $c_2>0$. The chosen $H$ is at most $K\sqrt{\log k}$ with fixed $K$. The endpoint and other remainders are power-small since $m$ is comparable to $k$; reduce their exponent to absorb $\sqrt{\log k}$. This gives (2).

## Harmonic moments and actual visit-to-5 boundaries

For a binary coloring $h$ constant on each eventual-meeting component, put $Q_k(h)=\Pr(h(n)\ne h(n+1))/a_k$. The same transfer proves (1) and (2) with $d_j$ replaced on both sides by $Q_j(h)$. It is enough that all traversed arrows preserve the mark, including the pre-entrance paths, the equality of each landing and center after $\lfloor m/3\rfloor$ steps, and the dyadic lifts. This also holds at large ranks for $h(v)=\mathbf1_{\{v\text{ ever visits }5\}}$: all such paths stay above 5 for the portion just used, except for later center-path evolution which is unnecessary when transferring a color. Doubling preserves this particular mark. A raw crossing outside $A_k$ then requires an original pre-$k$ visit to 5 and has probability exponentially small by the same binomial estimate. This extra error is absorbed into (2).

Put $b_l(Q)=2^{-l}\sum_{2^l\le k<2^{l+1}}Q_k(h)$ and $v_l=\min_{2^l\le j<2^{l+1}}Q_j(h)$. For each $k$ in band $l$ one can use the same minimizing rank $m+1$ in band $l-4$ in (2), since $k/64\le m\le k/8$ at large ranks. For any fixed $0<q<w$, $\psi(z)^w\le C_q z^q$ on $0\le z\le2$. Hence
$$
 b_l(Q)^w\le C_q v_{l-4}^{q}+C_q2^{-cwl}.
$$
The finite-rank boundary theorem shows that a nonconstant component coloring, and also the actual visit-to-5 coloring, have $\sum_{l=L}^{\lceil D2^L\rceil} b_l(Q)^w\ge c_h>0$ on every sufficiently late such window, for a fixed $D>1$. The sum of $v_{l-4}^q$ on each of these windows is consequently bounded below. In particular $\sum_l v_l^q=\infty$, which also gives $\sum_k Q_k(h)^q/k=\infty$ by the positive harmonic mass of each dyadic band. If the basin of 1 were nonconstant, its $Q_k$ would satisfy $Q_k\le d_k$. This proves (3). Even summability of one chosen $d_j^q$ per dyadic band suffices. For each fixed $A>1/w$, choose $q<w$ with $Aq>1$. Since $\sum_l l^{-Aq}<\infty$, infinitely many entire dyadic rank bands satisfy $v_l\ge l^{-A}$. At every rank $j$ in each such band, the actual number of adjacent color changes is therefore at least $c_A 2^j/[\sqrt j(\log j)^A]$. This applies unconditionally to visits to 5: 5 and 85 enter 8 on different branches, and give distinct marks. The same full-band lower bound would hold for permanently disjoint adjacent pairs if the basin of 1 were nonconstant.

The four odd additive controls $3x+d$ with $d=5,7,13,61$ preserve divisibility by $d$ and have a positive fraction of permanently separated neighbors. The Gaussian passage and conditional synchronization inputs used here are for $d=1$. The one-rank graph and its physical connectors have a [finite replay](horizontal-steps-in-the-one-rank-meeting-graph/check_horizontal_steps.json). The present argument supplies asymptotic bounds relative to the cited analytic inputs. It provides no estimated exponent or numerical value for the unknown harmonic moment. Novelty undetermined.
