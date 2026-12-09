---
id: fast-converging-paths-make-polynomial-rebounds
kind: result
title: Fast-converging paths make polynomial rebounds at every large gate
status: written
claim: >
  At every sufficiently large Y and each fixed beta sufficiently close to
  one, at least order R/Y of the original reciprocal source mass rises
  from its first R-landing to Y and reaches 1 within a fixed logarithmic
  clock, where R=floor(Y^beta). Even across the entire square-log
  observation, a set of at most Y^(1-delta) high sites catches a
  power-small fraction of these paths for beta sufficiently close to
  one depending on delta. In the same populations the probability of any
  high after first square-root entry is power-small. The construction uses written inverse-tree
  counts with their stated mixing inputs.
authors:
  - OpenAI Codex research sessions (GPT-6, directed by Santiago Armstrong)
created: 2026-12-09
depends_on: [fast-descent-between-low-thresholds-has-a-gaussian-bound, polynomial-rebounds-after-first-descent]
assumes: [freelan-lab-2026-predecessor-density-growth, weaver-2026-uniform-first-landing-floor, tao-2019-almost-all, weaver-2026-first-landing-power-bounds]
tags: [convergence, first-passage, predecessors, excursions]
---

# Fast-converging paths make polynomial rebounds at every large gate

Use the ordinary positive map `C` with odd step $3x+1$ and even step $x/2$. Choose an integer in $[X,X^{1.001}]$ with probability proportional to $1/n$, and stop at the first 1, first repeated state, or $8\lceil\log_2 n\rceil$ steps, including the endpoint. Put $Y=\lfloor(\log_2 X)/2\rfloor$, $R=\lfloor Y^\beta\rfloor$, $F=Y/R$ and $K=\lceil(\ln Y)^2\rceil$. The observation starts at the first ordinary site at most $R$. A nonentry or an earlier stop counts as a miss. Define
$$
v=\ln3-\tfrac43\ln2>0,\qquad \kappa=\tfrac7{3v},\qquad
\mu=\tfrac3{\ln(4/3)},\qquad h=\tfrac2{\ln(3/2)},\qquad L=\mu+h/2.
$$

Let $E$ be the event that the observation visits some site at least $Y$ within $(\kappa+1)\ln F$ steps and subsequently reaches 1 within $L\ln Y$ steps **in total** from first $R$-entry. For every fixed $\beta<1$ sufficiently close to one and every large gate,
$$
                        \Pr(E)\gg R/Y.                                      \tag{1}
$$
In fact $\gg R^2/Y$ distinct odd first-landing labels in $(R/2,R]$, all prime to three, have such continuations. Each selected path rises to an odd site at least $Y$ without falling below its landing label. The full return deadline satisfies $L<\mu\beta+h$.

For every fixed $0<\xi<1$, taking $\beta$ sufficiently close to one depending on $\xi$ gives some $c_\xi>0$ such that
$$
 \sup_{\substack{B\subseteq[Y,\infty)\cap\mathbb N\\ |B|\le Y^{1-\xi}}}
 \Pr(\text{any visit to }B\text{ in the full }K\text{ observation}\mid E)
       \ll_\xi Y^{-c_\xi}.                                                 \tag{2}
$$
The same (1) and (2) hold for the larger event that the path makes any rebound and reaches 1 by $L\ln Y$, with no separate early cutoff for its first high. Its denominator is at least $\Pr(E)$, and the same sparse-set numerator bound applies.

There is also a conclusion at the original cutoff $R_0=\lfloor\sqrt Y\rfloor$. For either of those two populations, the conditional probability of **any** visit to $[Y,\infty)$ in the full square-log window from first $R_0$-entry is $O(Y^{-c})$ when $\beta$ is sufficiently close to one. Thus the guaranteed polynomial rebounds in (1) are predominantly observed before the deeper entry, even allowing a second climb after that entry.

The lower bound uses Freelan Lab's stated fixed-total input and Weaver's clocked first-landing theorem. The input to (2) is the corrected-Tao fast-passage bound. The earlier polynomial-rebound estimate, with its additional first-landing upper input, also gives $\Pr(E)=F^{-1+o(1)}$. This last equality specifies the power exponent. It does not assert an asymptotic constant.

## A collection of distinct rising paths

On odd sites write $U(x)=(3x+1)/2^{v_2(3x+1)}$. For an ordered word of positive division exponents $e_1,\ldots,e_l$ put $D_i=e_1+\cdots+e_i$, $\Gamma_i=3^i/2^{D_i}$ and $\Gamma_0=1$. Prescribing the word on an initial odd integer $x$ gives the affine endpoint $y$ with
$$
             y/\Gamma_l=x+B_w,\qquad
             B_w=\tfrac13\sum_{i=0}^{l-1}\Gamma_i^{-1}.                   \tag{3}
$$
Consider words stopped on their first crossing $\Gamma_l\ge G=2F$. Retain only those with $\Gamma_i\ge1$ for all $i<l$ and $l\le(1+u)\ln G/v$, where $u>0$ is a sufficiently small fixed constant. These words are prefix-free and $G\le\Gamma_l<3G/2$. Their total weight satisfies
$$
                       \sum_w 2^{-D_l}\gg 1/G.                            \tag{4}
$$
To see this, give the independent exponents the law $\Pr_*(e=j)=3\,4^{-j}$. The mean exponent is $4/3$, so the increments $\ln3-e\ln2$ have positive mean $v$. Their partial sums tend to infinity almost surely and have a finite all-time minimum. Force a fixed number of initial $e=1$ to build enough positive height that the independent future stays above zero with positive probability. By the strong law, the first crossing of $\ln G$ falls within the stated length with probability tending to one. The probability of each stopped word in this law is exactly $\Gamma_l2^{-D_l}$, giving (4). This probability calculation counts words. Each word used below is realized by actual positive integers.

Write $D=D_l$, $\Gamma=\Gamma_l$. At the crossing, $D=(l\ln3-\ln\Gamma)/\ln2$. At $u=0$ the resulting upper coefficient for $l+D$ as a function of $\ln G$ is $(1+\log_2 3)/v-1/\ln2=\kappa$. Choose $u>0$ with this coefficient still below $\kappa+1$ after replacing $1/v$ by $(1+u)/v$. Since $F\to\infty$, $l+D\le(\kappa+1)\ln F$ for all large gates. Also $B_w\le l/3$, and (3) at each intermediate odd site puts it at least at $x$. Every intervening even site is at least the following odd site.

## Filling each word with ancestors of 1

Use Input 3.3, equation (3.4), of the [fixed-total sampling source](../../../sources/freelan-lab-2026-predecessor-density-growth.md). Denote its constants by $F_0,\delta_0,c_0>0$. Choose a fixed nonperiodic odd unit $b>10(F_0+1)$ reaching 1, for instance $(4^j-1)/3$ with large $j\equiv1\pmod3$. Its first odd successor is 1. A reverse word of length $N$, total division count $d$, multiplier $3^N/2^d$ and offset $B$ in the source's inverse orientation produces the ancestor
$$
                             y=2^d(b-B)/3^N .
$$
If $|d-2N|\le\sqrt N$ and $m\le\delta_0N$, then for any residue $a\bmod3^m$ the source supplies at least $c_0 2^d/(3^{N+m}\sqrt N)$ such words with $B\le F_0$ and $y\equiv a\pmod{3^m}$. Indeed the required residue for $B$ modulo $3^{N+m}$ is $b-3^N2^{-d}a$, which is a unit. Integral reverse prefixes are odd, and positivity follows successively by reversing a positive odd endpoint with an integral predecessor. Thus all the counted words give genuine ancestors with exactly their prescribed exponents.

Fix a rising word $w$. An odd $y$ lies at its forward endpoint with an odd unit start $x\equiv2\pmod3$ whenever $y$ lies in one specified class modulo $3^{l+1}$. In fact, clearing (3) gives $2^D y=3^l x+C_w$ with $C_w$ an odd integer. The condition is $2^D y\equiv C_w+2\cdot3^l\pmod{3^{l+1}}$. Reversing one exponent at a time gives odd integral predecessors: reduction modulo three enforces the last division, and division by three leaves the analogous congruence for the remaining word. Positivity will also follow from $x>R/2$ and (3).

Put $V=\Gamma R$, $N_0=\ln(V/b)/\ln(4/3)$ and, for integer $|N-N_0|\le c\sqrt{N_0}$, set
$$
 u_N=\log_2(V/b)+N\log_2 3,\qquad d=\lfloor u_N\rfloor .
$$
Choose $c>0$ small so $|d-2N|\le\sqrt N$ for large $N_0$. Keep $N$ for which $\{u_N\}\le1/3$. There are $\gg\sqrt{N_0}$ such integers uniformly in the initial phase: the translates of $(0,1/3)$ by nonnegative multiples of the irrational $\log_2 3$ cover the circle, hence a finite subcollection covers it. Every block of a fixed length therefore supplies a retained $N$. For these $N$,
$$
 2^{-1/3}V\le b2^d/3^N\le V,\qquad
 N=(\ln Y)/\ln(4/3)+O(\sqrt{\ln Y}).
$$
We have $V\in[2Y,3Y)$, and $m=l+1\le\delta_0 N$ whenever $(1+u)(1-\beta)\ln(4/3)<\delta_0v$ and $Y$ is large. Each sampled $y$ in the required class lies between $(1-F_0/b)2^{-1/3}V$ and $V$. In particular $y\ge Y$. Equation (3) gives $R/2<x\le R$, since $l=O(\ln Y)$ and $(1-F_0/b)2^{-1/3}>1/2$.

At fixed $w,N$ different words give different $y$ by uniqueness of the odd itinerary. The different $N$ give disjoint $y$ because $b$ is nonperiodic, so an orbit cannot reach it at two different odd times. Summing the sampling floor over the retained $N$ gives $\gg V/3^l=R2^{-D}$ different $x$ for this $w$. Distinct rising words cannot reuse an $x$ because the first multiplier crossing determines its unique word. Equation (4) now gives $\gg R/G\gg R^2/Y$ distinct odd unit labels.

The return from $y$ to $b$ takes $N+d=\mu\ln Y+O(\sqrt{\ln Y})$ ordinary steps. The remaining trip to 1 has fixed length. Choose $\beta$ close enough to one that $(\kappa+1)(1-\beta)<h/2$ and $\mu(1-\beta)<h/2$. Then the entire route from $x$ reaches 1 before $L\ln Y$, and $L<\mu\beta+h$ as claimed.

## Original source weights and dispersion

For each selected $x$ apply [Weaver's Theorem 14, equations (40)–(41)](../../../sources/weaver-2026-uniform-first-landing-floor.md) in a source interval $(Q/4,Q]$. It gives $\gg Q/R$ odd sources whose first odd landing below or at $R$ is $x$. Since $x>R/2$, the final halving chain reaches $x$ as its first physical landing as well. Their arrival takes $\mu\ln(Q/R)+\log_2(R/x)+O(\sqrt{\ln Q}+1)$ ordinary steps. The labels give disjoint sources. Disjoint complete factor-four intervals in $[X,X^{1.001}]$ cover all except a bounded reciprocal mass at the endpoints. Each contributes $\gg (R^2/Y)/R$ *unnormalized* reciprocal mass of successes, while its full reciprocal mass is bounded. After normalization this gives (1) with the original denominator. Because $\mu<8/\ln2$, the arrival leaves room for $L\ln Y=O(\ln\ln X)$ steps under the absolute deadline. Eventual arrival at 1 prevents a prior repeat or an earlier stop at 1 before the selected landing.

For (2) keep $\beta$ in a fixed interval near one with $\mu\beta+h-L\ge h/4$. Equation (2) of the [fast-descent bound](fast-descent-between-low-thresholds-has-a-gaussian-bound.md) gives, uniformly in this interval and in sets of size at most $Y^{1-\xi}$, an original probability $O_\xi(Y^{-a_\xi})$ of a visit by $L\ln Y$, for some $a_\xi>0$. This follows by using a clock deficit that is a fixed positive multiple of $\ln Y$, hence a positive multiple of $\sqrt{\ln Y}$ in standardized units. On $E$, every observed visit is by $L\ln Y$ because the observation stops at 1. Divide by (1) and restrict $1-\beta<a_\xi/2$ to obtain (2).

For the square-root conclusion let $A_s$ be the first raw entry at or below $s$. On either population, $A_{R_0}$ is finite before or at the observed arrival at 1. The finite-early bound (1) in the same source shows that, outside an original probability $O(Y^{-c_1})$,
$$
 A_{R_0}-A_R\ge\mu\ln(R/R_0)-(h/8)\ln Y .
$$
The remaining time to 1 on these paths is at most $\mu\ln R_0+h\ln Y-(h/8)\ln Y+O(1)$, using $\mu\beta+h-L\ge h/4$. At $R_0$ the power-gap case of (2) in the same source bounds the original probability of **any** high within this remaining time by $O(Y^{-c_2})$. Both exponents are uniform for $\beta$ in the indicated interval near one. Dividing the two errors by (1) gives the claim once $1-\beta<\min(c_1,c_2)/2$.

For the optional upper exponent, apply the [polynomial-rebound estimate](polynomial-rebounds-after-first-descent/README.md) at tilt $p=3/4$ and $\epsilon=(1-\beta)/\beta$. Its critical ordinary-clock coefficient is $\kappa$, since its shortcut drift is $3v/4$. Its larger-clock clause applies to $(\kappa+1)\ln F$ once $\beta$ is sufficiently close to one. The probability of an early high of any eventual fate is then $F^{-1+o(1)}$, which bounds $\Pr(E)$ from above. The additional first-landing upper input is used only here. The construction imposes a certified return and reaches a power gap at every large gate. It leaves the full-clock probability of high visits on paths whose subsequent fate is unknown open.
