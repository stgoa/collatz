---
id: nearby-gaussian-records-from-every-source-octave
kind: result
title: Gaussian record drops from every source octave
status: written
claim: >
  Under the cited analytic first-landing and sampling estimates for
  positive 3x+1, almost every start in each octave [X,2X) visits k
  odd Gaussian norms prime to three, at successive strict odd record lows
  with a drop by more than half each time, within O(w) ordinary steps.
  All selected values lie in [X exp(-3w),X exp(-2w)], provided
  w=o(log X) and ((log log X)^9+k)sqrt(log X)=o(w).
  The conclusion holds both for uniform integers and for uniform odd sums
  of two squares in that octave.
depends_on: [harmonic-descent-within-arbitrary-sets-of-odd-units, stopped-landing-measure-controls-adjacent-clocks]
assumes: [weaver-2026-uniform-first-landing-floor]
authors:
  - OpenAI Codex research sessions (GPT-6, directed by Santiago Armstrong)
created: 2026-12-08
certificates: [check_nearby_norm_records.py]
evidence: [check_nearby_norm_records.json]
tags: [marked-orbits, first-hits, algebraic-norms, descent]
---

# Gaussian record drops from every source octave

## Statement

Assume the analytic inputs of the marked-descent and stopped-landing results below. Let $C$ be the ordinary positive $3x+1$ map, $T$ its shortcut and $U$ its odd-only map. Write $A$ for the odd sums of two integer squares coprime to three. Each represented integer is counted once. Take integers $X\to\infty$, $k=k(X)\ge1$ and real $w=w(X)$ with

$$
 w=o(\log X),\qquad
 \bigl((\log\log X)^9+k\bigr)\sqrt{\log X}=o(w).
$$

For a proportion $1-o(1)$ of the integers $n\in[X,2X)$ there are $k$ positive ordinary times, all at most $C_0w$ for an absolute $C_0$, with respective values $a_1,\ldots,a_k\in A$. Every $a_i$ is smaller than all earlier odd states. They satisfy

$$
 Xe^{-3w}\le a_i\le Xe^{-2w},\qquad a_1<n/2,\qquad a_{i+1}<a_i/2 .
$$

Every state up to the last chosen time is at least $Xe^{-3w}$. The proportion also tends to one among the odd Gaussian norms in $[X,2X)$, including those divisible by three. For example $w=(\log X)^{2/3}$ allows any $k=o((\log X)^{1/6})$. This concerns every sequence of source octaves and allows an exceptional subset within each octave.

## Proof

**Transferring the landing law to a nearby cutoff.**

For $R=2^m$ write $I_R=(R/2,R]\cap\mathbb Z$. From a start above $R$, write $Y_R$ for the first shortcut state at most $R$, with a separate symbol on nonentry. A finite landing belongs to $I_R$, since no shortcut step reduces a positive integer by more than half. From an odd start above $R$ the first odd landing $P$ at most $R$ determines $Y_R$ exactly: it is the unique $2^jP\in I_R$. Indeed the first crossing takes place on the final halving segment leading to $P$.

For a uniform odd start in $[Z,2Z)$ with $Z\ge 2R$, every $E\subseteq I_R$ and fixed $q>1,\ D>0$, we claim

$$
 \Pr(Y_R\in E)\ \le\ C_q(|E|/|I_R|)^{1/q}+C_Dm^{-D}. \tag{1}
$$

Here $Z$ need not exceed a fixed power $R^{1+\epsilon}$. To see this apply Weaver's Corollary 16, equation (45), to the indicator of the odd labels $P$ whose physical lift lies in $E$, giving failure value zero. The odd octave is contained in $(V/4,V]$ for $V=3Z\ge4R$; its cardinality is comparable to $V$. The corollary bounds the resulting source-normalized sum by an absolute multiple of the one on $(Y/4,Y]$ for every $Y\ge C_1V$. Choose dyadic $Y$ also satisfying $Y/4\ge R^{1001/1000}$. Split the higher interval into two odd octaves. Equation (1) of the stopped-landing theorem applies to each, with the displayed right-hand side. All the normalizations cost absolute factors. Weaver's comparison follows by embedding an odd nonunit $s$ as $4s+1$, which has the same odd successor, and using the first-landing lower floor on disjoint odd labels. [Weaver, Theorem 14 and Corollary 16](../../../../sources/weaver-2026-uniform-first-landing-floor.md) [Stopped-landing theorem, equation (1)](../stopped-landing-measure-controls-adjacent-clocks/README.md)

For a uniform integer in $[X,2X)$, its odd part conditional on $v_2(n)=j$ is uniform on the odds in $[X/2^j,2X/2^j)$. Apply (1) when $X/2^j\ge2R$. The remaining integers are all divisible by one power of two larger than $X/(2R)$ and have total proportion $O(R/X+1/X)$. This adds $O(R/X)$ to (1). On the retained classes the initial halvings are all above $R$.

**Choosing a lower octave and keeping both clocks.**

Put $L=Xe^{-3w}$ and $H=Xe^{-2w}$. Apply the ordinary-start band estimate of the marked-descent theorem on $[L,H]$, using $B=2$. Its reciprocal failure fraction is

$$
 \epsilon_X=O\!\left(\frac{((\log\log X)^9+k)\sqrt{\log X}}{w}\right)+o(1).
$$

There are $\gg w$ complete dyadic octaves in this band, each with reciprocal weight comparable to one. Thus one lies at $[R/2,R)$ with raw failure fraction $O(\epsilon_X)$. Changing endpoints to $I_R$ adds $O(1/R)$. A good site in this octave has a chain of $k$ strict odd records in $[L,H]$ by $C_3(1+w)$ ordinary steps from that site. The entire witness is a deterministic property of that site's path. By (1) and the all-integer reduction, the chance that the original source first enters $R$ at a bad site is $o(1)$. [Marked-descent theorem, ordinary band estimate](../harmonic-descent-within-arbitrary-sets-of-odd-units/README.md)

The first entrance itself costs at most $2J$ ordinary steps with probability $1-o(1)$, for $J=\lceil60w\rceil$. On complete residue systems modulo $2^J$ the first $J$ shortcut parity bits are uniform: each parity word fixes a unique residue by successive binary lifting. Hence $o_J$, the number of odd departures, exceeds $0.55J$ on a fraction $O(e^{-cJ}+2^J/X)$. If no entry has occurred by $J$, every departing state exceeds $R$. Multiplying the actual shortcut factors gives

$$
 T^J(n)\le2X\exp\!\bigl(-J\log2+o_J\log3+J/(3R)\bigr).
$$

Since $60(\log2-0.55\log3)>3$ and $R\ge L$, this is less than $R$ for large $X$ when $o_J\le0.55J$, a contradiction. The boundary error $2^J/X$ tends to zero since $w=o(\log X)$. Before the first entrance every ordinary state exceeds $R$, including inserted $3z+1$ states. Subsequent odd records below the landing site are therefore records of the whole orbit. All preceding odd states exceed the last mark, and the intervening even states are multiples of the next odd site. This proves the floor and the asserted ordinary time bound.

Finally let $t=\lceil(\log\log X)^9\rceil$. Throughout the first $t$ shortcut steps every state exceeds $R$, because $X/2^t>H$. From $(T^t(n),o_t(n))$ one can test arrival at $R$ and the stated chain by the original deadline, subtracting $t+o_t(n)$ ordinary steps already spent. The marked-descent theorem's odd-Gaussian sampling comparison puts this joint law within $o(1)$ in total variation of the ordinary source law for each octave. This proves the second assertion.

## Certificates

The [finite checker](check_nearby_norm_records.py) compares the first physical and odd landings, counts ordinary steps through both landings, and tests whether strict odd records survive the lift to the full orbit within the original time budget. It covers the positive maps with additive constants 1, 5, 7, 13 and 61. The [receipt](check_nearby_norm_records.json) gives the input ranges and exact counts.

## Remarks

Novelty beyond these comparisons is undetermined.

The stopped-landing theorem is a written result. Its equation (1) uses Leen's relative landing law and Weaver's capped ternary density estimate. Its finite certificate verifies the physical lift and stopped-word algebra at the listed depths. The uniform moment bound and passage law are analytic inputs. [Leen's stated source](../../../../sources/leen-2026-brownian-collatz-orbits.md) [Weaver's capped density estimate](https://rstation.ai/problems/collatz/papers/146/v1)

The marked-descent proof uses the witnesses in Weaver's equations (40) and (41) on the same paths. A selected lower mark is the first odd landing below its own cutoff. Thus it is a strict odd record, and its clock from the first mark is bounded by its clock from the common source. The ordinary-source band estimate also uses the signed counts of Gaussian norm values on the four scales $1,2,9,18$, retaining the main-term factor $4/9$, and the joint shortcut-state and odd-count comparison. These statements were checked against the cited research manuscripts. The note makes no assumption that all starts reach 1. [Weaver, Theorem 14 and Corollary 16](https://rstation.ai/problems/collatz/papers/12) [Matomäki and Radziwiłł, Theorem 1.4](https://arxiv.org/abs/2007.04290v1) [Weaver, growing-block Theorem 1](https://rstation.ai/problems/collatz/papers/124/v1)
