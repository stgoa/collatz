---
id: rebound-laws-beyond-fixed-logarithmic-powers
kind: result
title: The original-sample rebound law beyond every fixed power of the logarithm
status: written
claim: >
  For ordinary positive 3x+1, the first-rebound probability, clock and
  overshoot law continue to hold for Y/R up to exp(c log L loglog L),
  where L=log R, with a deadline deficit O(sqrt(L log(Y/R))).
  With Wren's stated primitive Fourier estimate the exponent in the
  range improves to c(log L)^2 loglog L. Both conclusions hold at
  every sufficiently large scale and retain the original sample weights.
authors:
  - OpenAI Codex research sessions (GPT-6, directed by Santiago Armstrong)
created: 2026-12-09
depends_on: [arrival-time-and-height-of-a-rare-rebound, relative-first-passage-comparison-for-rare-events]
assumes: [tao-2019-almost-all, wren-2026-primitive-syracuse-fourier-bound]
tags: [convergence, first-passage, rare-events, fourier, renewal]
---

# The original-sample rebound law beyond every fixed power of the logarithm

## Statement

Draw an integer $n\in[X,X^{1.001}]$ with probability proportional to $1/n$. Use ordinary positive Collatz, counting the odd multiplication and subsequent halving separately. Stop at the first $1$, the first repeat or $8\lceil\log_2 n\rceil$ steps, including the terminal site. Put $Y=\lfloor(\log_2 X)/2\rfloor$. After the first physical entry at or below an integer $R<Y$, let $p_X(k,u)$ be the **original sample probability** of a first visit to some $V\ge Y$ by $k$ further ordinary steps with $\ln(V/Y)\le u$. A missed visit contributes zero.

Put $L=\ln R$, $F=Y/R$, $\mu=3/\ln(4/3)$ and $h=2/\ln(3/2)$. The following two choices describe the available height gap. The first uses Tao's published ingredients, with the parameter tracking below. The second additionally uses Theorem 1 of Wren's December 2026 manuscript.

| Input | $D(s)$, for large $s$ |
|---|---|
| Tao's renewal estimates | $(\ln s)\ln\ln s$ |
| Wren's primitive Fourier bound | $(\ln s)^2\ln\ln s$ |

In each row there are $c_0>0$ and $d_0>0$ such that at **every** sequence of scales with $F\to\infty$ and $\ln F\le c_0D(L)$, the following holds. Let
$$
 k_*=\left\lfloor \mu L+h\ln Y-d_0\sqrt{L\ln F}\right\rfloor .
$$
With precisely the constants $\kappa,\lambda,\sigma$ and limiting log-overshoot distribution $G$ of the [first-rebound theorem](arrival-time-and-height-of-a-rare-rebound/README.md),
$$
\sup_{0\le k\le k_*}\ \sup_{u\in\mathbb R\cup\{+\infty\}}
\left|F p_X(k,u)-
\kappa\Phi\!\left(\frac{k-\lambda\ln F}{\sigma\sqrt{\ln F}}\right)G(u)\right|
\longrightarrow 0 .                                                   \tag{1}
$$
Here $\Phi$ is the standard normal distribution function. In particular, $p_X(\lfloor2\ln Y\rfloor,+\infty)\sim\kappa/F$. A concrete choice for the first row is
$$
 R=\left\lfloor Y\exp\!\left[-(\ln\ln Y)\sqrt{\ln\ln\ln Y}\right]\right\rfloor .
$$
Its ratio $Y/R$ eventually exceeds $(\ln R)^B$ for each fixed $B$. The cutoff and gap in (1) still differ from the square-log deadline and the square-root landing threshold of the full experiment.

## Proof

### From primitive frequencies to the whole offset distribution

For iid positive valuations with $\Pr(a_i=t)=2^{-t}$, put $S_i=\sum_{v\le i}a_v$ and $Z_n=\sum_{i=1}^n3^{i-1}2^{-S_i}\bmod 3^n$. Write $\mu_n$ for its distribution. The inverse powers of two are taken in the residue group. For each row we use
$$
 \max_{3\nmid \xi}|\widehat\mu_n(\xi)|\le C e^{-cD(n)}.                \tag{2}
$$
The first-row bound and its priority are given below. The second row is exactly [Wren's Theorem 1](../../../sources/wren-2026-primitive-syracuse-fourier-bound.md). This is the only use of that additional source.

We prove that for $m\le n$, the $\ell^1$ distance of $\mu_n$ from its average on each class modulo $3^m$ is at most $C e^{-c'D(m)}$. The average retains the mass of each such class. The proof modifies the cutoff in [Tao, §6](https://arxiv.org/html/1909.03562v7#S6) to retain the rate in (2).

First take $0.9n\le m\le n$, and let $T=\eta D(n)$ with a sufficiently small fixed $\eta>0$. Fix $\zeta=1/50$. With probability at least $1-Cn^2e^{-cT}$, every consecutive block of length $d$ has valuation sum within $\zeta d+T$ of $2d$. Indeed, for a small absolute $t>0$, both exponential moments $\mathbb E\exp(\pm t(a_1-2))$ are at most $\exp(t\zeta/2)$, so Chernoff applies even to one-letter blocks.

Retain the prefix ending at the first index $b$ with $S_b> n\log_2 3-4T$, provided it exists by $n$ and satisfies the block bounds through $b$. Dropping all other words costs at most $Cn^2e^{-cT}$. These restrictions depend only on the prefix. Because $T=o(n)$, for all large $n$ one has $b\le0.82n$ and
$$
 n\log_2 3-4T<S_b=l\le n\log_2 3-2T .
$$
The overshoot of the cutoff is at most $2+\zeta+T$. At a fixed pair $(b,l)$ the retained prefix law $\nu_{b,l}$ on residues modulo $3^n$ has each atom at most $2^{-l}$. In fact, multiplying the offset of a retained prefix by $2^l$ gives a positive integer at most
$$
  2^{l+T}\sum_{i\ge1} 3^{i-1}2^{-(2-\zeta)i}<3^n .
$$
Equal residues therefore give equal integers. Their last term $3^{b-1}$ is the same. Removing it and taking successive 2-adic valuations of the remainder recovers the strictly increasing exponents $l-S_i$ in reverse order and hence the entire word. Every such prefix has probability $2^{-l}$.

Conditional on this prefix, the residual word is independent and contributes $3^b2^{-l}Z_{n-b}$ to the offset. For frequencies surviving subtraction of the class average, $j=v_3(\xi)<n-m$. The residual Fourier factor is a primitive coefficient at level $n-b-j\ge0.08n$, because projection to a smaller power of three simply discards the later digits. Both displayed choices of $D$ satisfy $D(0.08n)\gg D(n)$. By Cauchy–Schwarz and Parseval, the $\ell^1$ contribution to the oscillation from this $(b,l)$ is at most
$$
 C e^{-c_1D(n)}
 \left(3^n\sum_r\nu_{b,l}(r)^2\right)^{1/2}
 \le C e^{-c_1D(n)}(3^n2^{-l})^{1/2}
 \le C e^{-c_1D(n)+2T\ln2}.
$$
There are $O(n^2)$ slices. The discarded mass costs at most twice its size. Taking $\eta$ sufficiently small gives the asserted $\exp(-c'D(n))$ bound in this range. For general $m\le n$, lift and telescope the adjacent estimates on a geometric grid from $m$ to $n$, with successive ratios at most $1/0.9$. The projection laws agree, and the lifted $\ell^1$ norms are unchanged. On a fixed-ratio grid $D(s)$ increases by at least a fixed positive constant per step for large $s$; take such steps until the last, possibly shorter one. The errors sum to $O(e^{-c'D(m)})$, with a smaller constant $c'$ if needed.

### The first Fourier bound from Tao's renewal proof

We give the parameter bounds because a constant depending arbitrarily on a fixed power would not imply (1). The $n^{-c\ln\ln n}$ primitive estimate and the linear number of triangle crossings are due to fourier_wren's [October 27 correction](https://rstation.ai/r/collatz/posts/10#comment-n5w-iEyMHPLGd8f_). Here are the details needed from [Tao's corrected §§7.1–7.4](https://arxiv.org/html/1909.03562v7#S7).

Fix the sufficiently small **absolute** $\varepsilon$ of Lemmas 7.2, 7.4 and 7.9, and take an integer $A$ larger than an absolute constant. The holding process, its exponential moments, its white-point reward $e^{-\varepsilon^3}$, the triangle geometry and the exit estimates of Lemma 7.7 are independent of $A$. At horizontal distance $m$ from the end of the strip, let $Q_m$ be Tao's weighted supremum (7.38). The trivial bound is $m^A$. We show that the induction $Q_m\le Q_{m-1}$ applies for all
$$
                    m\ge M_A,\qquad M_A\le\exp(\exp(CA)).              \tag{3}
$$
On taking a total horizontal advance $v\ge1$, the price of passing to the smaller index is $w_m(v)=\max(1-v/m,1/m)^{-A}$. A white start earns its reward immediately. Since $w_m(v)\le\exp(CAv\ln m/m)$, its cost over a single geometric holding advance is $1+O(A\ln m/m)$. For a black triangle of remaining vertical height $s\le m/\ln^2m$, go to the first exit above its top, earn the reward there, and take one additional independent holding step. Equations (7.48)–(7.51) give exit probability bounded below at a white point and expected cost $1+O(A/\ln m)$ when $A/\ln m$ is small. To see the uniformity, advances through $m/\ln^2m$ cost at most $e^{CA/\ln m}$. Beyond that point the exit-coordinate tail decays exponentially in the advance by (7.48), since its center is $s/4$. The final independent geometric step has the same single-step moment bound. As $w_m\ge1$, the white reward saves a fixed positive amount. Both recursions close under (3).

For $s>m/\ln^2m$, let $\tau$ be the same top-exit time. We will use $P$ further holding steps. The chance that the horizontal advance through $\tau+P$ is at least $0.9m$ is at most $C e^{CP-cm}$. Indeed $s\le m\ln9/\ln2$ by (7.52), so the upper tail at $0.8m$ for the exit is $O(e^{-cm})$ by Lemma 7.7, and the next $P$ geometric increments have an exponential moment. On this exceptional event use $w_m\le m^A$; otherwise $w_m\le10^A$ and the observed path stays inside the strip. It suffices to make the discounted reward expectation on the latter event at most $10^{-A-1}$.

There are two exceptional events to remove. In Lemma 7.10 take $s'=100^A(1+p)^3$ at each time $0\le p\le P$ after $\tau$. If $P\le m^{1/40}$ and $m\ge100^{20A}$, then $s'\le m^{2/5}$ for all large $m$. The probability of encountering any triangle of size at least that threshold is
$$
   O(A^2 100^{-A})+O(e^{-cA^2}).
$$
Indeed (7.60)–(7.66) use absolute holding-law constants: the next $p$ vertical increments and the initial overshoot exceed $2A^2(1+p)$ with probability $O(e^{-cA^2(1+p)})$. The horizontal exit has a Gaussian central bound of width $\sqrt{1+s}$ and exponential tails by (7.48). The deterministic spacing of eligible triangle corners is $\gg s'$, and the exit must be within $O(A^2(1+p))$ of one. In this range $A^2(1+p)\ll s^{0.6}$ and $s'\ll\sqrt{s}$. Summing the bound of Lemma 7.10 over $p$ gives the display. Using $100^A$ absorbs the $10^A$ induction price; the displayed $4^A$ estimate after (7.66) alone does not do so.

For the other event apply Lemma 7.9 after $\tau$. Choose $r=\lceil C_\varepsilon(A+1)\rceil$ with $\varepsilon r-(A+4)\ln10-\varepsilon>10A/\varepsilon^3+2$. Except on an event of probability at most $10^{-A-4}$, reaching the $r$-th successive triangle (each new entry must be above the preceding top) earns more than $10A/\varepsilon^3+1$ white points by that entry. This follows directly from the exponential moment (7.57) and Markov's inequality.

For an explicit horizon start with $b_0=\lceil10A/\varepsilon^3\rceil+3$ and iterate
$$
 b_{i+1}=\left\lceil b_i+10\cdot100^A(1+b_i)^3+b_0+3\right\rceil,
 \qquad P=b_{r+1}+2 .
$$
On the event staying in the strip, if at most $10A/\varepsilon^3+1$ of the first $P$ sites after exit are white, the first black site among times $1,\ldots,b_0$ exists. Take that site for the first entry in (7.57). Once a black entry occurs at $p\le b_i$, its triangle has size less than $100^A(1+p)^3$ off the first exceptional event. All subsequent vertical advances are at least one, so after $10\cdot100^A(1+p)^3+1$ further steps its top has been passed. Within the next $b_0$ steps there must be another black site. The first such entry above the previous top is no later than this bound. Iteration gives $r$ successive entries in time $P-1$, contrary to the reward estimate off the second exceptional event. The index convention in (7.57) starts at time one, so the spare sites also cover the endpoint convention. Thus the discounted expectation is at most $e^{-10A}+O(A^2 100^{-A}+e^{-cA^2})+10^{-A-4}<10^{-A-1}$ for large $A$.

The logarithms of $b_i+1$ obey $u_{i+1}\le3u_i+O_\varepsilon(A+1)$. Hence $\ln P\le \exp(CA)$. Take $M_A$ to be a sufficiently large fixed constant times $\max(P^{40},100^{20A},e^{CA})$, increasing it by an absolute factor for integer rounding. It satisfies (3). All earlier smallness conditions hold there, including $m^A e^{CP-cm}=o(1)$ uniformly in $A$ increasing. The induction gives $Q_m\le M_A^A$. In (7.36) the first geometric advance exceeds $n/4$ with probability $O(e^{-cn})$; below that cutoff, the remaining distance is at least $n/4-O(1)$. Thus the primitive coefficient is $O(e^{-cn})+(5M_A/n)^A$. Choosing $A=\lfloor c_2\ln\ln n\rfloor$ with $c_2$ sufficiently small proves the first row of (2).

### Returning to the stopped integer sample

In the [relative first-passage proof](relative-first-passage-comparison-for-rare-events.md), the number of offset digits retained is $m=\lfloor10^{-5}\ln x\rfloor$, and the bounded test of the remaining digits costs $O(1+(\ln x)^{7/10})$. The irregular valuation words cost $O(\ln x\,e^{-c(\ln x)^{1/5}})$; dyadic equidistribution and the affine approximation cost $O(x^{-c})$. The inner/outer count of admissible passage times gives relative error $O((\ln x)^{-1/5})$. Our offset bound therefore replaces the additive remainder by $O(e^{-c_3D(\ln x)})$, uniformly over all landing tests. The geometric telescope in log source scale preserves this bound, and passing from all-integer to odd reciprocal sources costs $O(1/\ln X)=O(1/Y)$ in this experiment.

Apply this comparison to the first $R$-landing test stopped at $S=\lfloor R^{.99}\rfloor$ or after $\lfloor(\log_2 R)/4\rfloor$ shortcut departures. The [original joint law proof](arrival-time-and-height-of-a-rare-rebound/README.md#transferring-a-rare-visit-from-the-first-landing) couples the moderate-source test to a fair multiplicative walk at cost $O(R^{-c})$, uniformly in clock and height tests. The chance of a model crossing is at most $2/F$; extending that walk after $S$-entry to look for a high adds at most $2S/Y$. Its tilted-walk calculation gives the Gaussian clock, overshoot law and factor $\kappa/F$ in (1) for every $F\to\infty$. The argument uses $\ln F=o(L)$ for the relative rarity versus the finite physical-window errors. Taking $c_0<c_3$ makes all the displayed additive errors $o(1/F)$.

For the later part of the integer path, use the [Gaussian finite-early passage and whole-high bounds](fast-descent-between-low-thresholds-has-a-gaussian-bound.md), equations (1) and (2), with $v=D_0\sqrt{\ln F}$. At first finite $S$-entry, ordinary clocks already spent are at least $\mu\ln(R/S)-v\sqrt L$ outside $O(e^{-cv^2})$. With $d_0=3D_0$ the remaining deadline is at most $\mu\ln S+h\ln Y-2v\sqrt L$. For large scales $Y^{.98}\le S\le Y^{.995}$, so the whole-high bound from $S$ contributes $O(e^{-c'v^2})$. Choose $D_0$ large enough to make both costs $o(1/F)$. Failure of the early capped segment to reach $S$ has probability $O(R^{-c}+e^{-c_3D(L)}+1/Y)$ by the same comparison. The absolute stopping clock leaves that early segment outside a power-small event, as in the [stopping-clock argument](arrival-time-and-height-of-a-rare-rebound/README.md#restoring-the-original-stopping-clocks); finite new lower entry excludes an earlier repeat or visit to $1$. This proves (1) throughout its stated range.

## Remarks

Wren's October correction already records both the primitive estimate $n^{-c\sqrt{\ln\ln n}}$ obtained by tracking the printed number of triangles and the improved $n^{-c\ln\ln n}$ used in the first row. Weaver–Wren subsequently prove the stronger $\exp(-c(\ln n)^2)$ by a hierarchical counting argument. Wren's December theorem improves that exponent using the quantitative Subspace Theorem. Mazur gives a numerical constant for a fixed primitive exponent $6409$ and a resulting fixed mixing exponent $6$. These sources concern the arithmetic input at modulus $3^n$. [October correction](https://rstation.ai/r/collatz/posts/10#comment-n5w-iEyMHPLGd8f_) · [Weaver–Wren, Theorem 1](https://rstation.ai/problems/collatz/papers/48/v1) · [Mazur, §8.1](../../../sources/mazur-2026-predecessor-density.md)

Wren also gives $\exp(-c(\ln m)^2)$ for joint clock-and-offset mixing and $\exp(-c(\ln\ln x)^2)$ additive first-passage comparison for smooth Gevrey starts. Here the observable is the first high after a physical landing in the sharp reciprocal window, with the clock, overshoot and original stopping rule retained. Novelty beyond the cited comparisons is undetermined. [Wren, Propositions 5′ and 6′](https://rstation.ai/problems/collatz/papers/7/v3)
