---
id: positive-limits-of-square-log-rebounds-are-component-masses
kind: result
title: Positive limits of the largest square-log rebound weight are component masses
status: written
claim: >
  In the stopped reciprocal positive 3x+1 experiment with square-root
  cutoff and square-logarithmic ordinary deadline, a positive limit of
  the largest individual high-site probability must equal the mass of an
  escaping component. This also holds for convergence in natural density
  of the integer high thresholds. Away from these masses a fixed fraction
  of thresholds in each of infinitely many octaves miss a neighborhood
  of the proposed limit. An eventual upper bound there forces downward
  deviations. The result uses the Gaussian component formula.
authors:
  - OpenAI Codex research sessions (GPT-6, directed by Santiago Armstrong)
created: 2026-12-08
depends_on: [gaussian-clock-bounds-new-high-visits-after-descent]
assumes: [leen-2026-brownian-collatz-orbits, tao-2019-almost-all]
tags: [convergence, rebound, component-mass, records, ordinary-clock]
---

# Positive limits of the largest square-log rebound weight are component masses

## Statement

Sample positive integers $n$ in $[X,X^{1.001}]$ with weights proportional to $1/n$. Follow the ordinary map $C$, which sends odd $n$ to $3n+1$ and even $n$ to $n/2$, through the first 1, first repeat, or $8\lceil\log_2 n\rceil$ steps, including the terminal site. Put $Y=\lfloor(\log_2 X)/2\rfloor$, $R=\lfloor\sqrt Y\rfloor$ and $K=\lceil(\ln Y)^2\rceil$. Let $A_X$ be the largest, over integers $y\ge Y$, of the probability of visiting $y$ within $K$ more steps after first entering $[1,R]$, subject to the original stop. Misses contribute zero. For integer thresholds write $A(Y)=A_{4^Y}$.

Two starts belong to the same component when their forward paths meet. For an escaping component $i$, let $d_i$ be the probability that the limiting minimum label lies in that component. The masses sum to at most one. Assume the [Gaussian component formula, equation (2)](../gaussian-clock-bounds-new-high-visits-after-descent/README.md), which uses [Leen's fate and clock theorem](../../../../sources/leen-2026-brownian-collatz-orbits.md).

**If $A_X$ has a positive limit $p$, then $d_i=p$ for some escaping component.** The same is true if $A(Y)$ tends to $p$ in natural density over the integer thresholds $Y$.

More precisely, fix $0<p\le1$ different from every $d_i$. There are $\delta,\eta>0$ depending on $p$ and the masses, and arbitrarily large integers $Q$, such that every octave $[U,2U)$ with
\[
            Q^2\le\ln U\le\ln(2U)\le4Q^2
\]
contains at least $\eta U$ integer thresholds $Y$ with $|A(Y)-p|\ge\delta$. If $\limsup_X A_X\le p$, at least $\eta U$ thresholds there satisfy **$A(Y)\le p-\delta$**, after reducing the constants. This bounds the maximum with its full original denominator. The density of thresholds and the reciprocal source probability are measured separately.

## Proof

For each escaping component let $H_i(Y)$ be the first ordinary clock at or above $Y$ from its least positive integer. Put $\beta=1/2$, $\mu=3/\ln(4/3)$ and $\sigma=\sqrt2\ln6/(\ln(4/3))^{3/2}$. With $s=\ln Y$ the component formula gives
\[
 A_X=F(Y)+o(1),\qquad
 F(Y)=\sup_i d_i\Phi\!\left(\frac{s^2-\mu\beta s-H_i(Y)}
                                      {\sigma\sqrt{\beta s}}\right).
 \tag{1}
\]
Here $\Phi$ is the standard normal distribution function and an empty supremum is zero. Replacing $K$ by $s^2$ and $\ln R$ by $\beta s$ costs $o(1)$ uniformly. For the scale change use $\sup_x|x|\Phi'(x)<\infty$. The error in (1) tends to zero for all $X$, so $A_X=A(Y)+o(1)$ throughout each source range $4^Y\le X<4^{Y+1}$. The downward bound therefore holds on all these source ranges for the identified thresholds, after shrinking its margin.

### Two high states on a short ordinary path

Let $\alpha=\log_2 3$. Choose unbounded reduced fractions $P/Q$ with $|\alpha-P/Q|\le Q^{-2}$. Such fractions follow by pigeonholing $0,\alpha,\ldots,N\alpha$ modulo one into $N$ equal intervals and reducing the resulting fractions. Their denominators are unbounded because $\alpha$ is irrational. For integers $1\le a<Q/2$ and $b$,
\[
                  |a\alpha-b|\ge 1/Q-a/Q^2>1/(2Q).
 \tag{2}
\]
Suppose $v>u\ge\exp(Q^2)$ occur in this order less than $Q/2$ ordinary clocks apart on the same positive orbit. If the segment has $a$ odd and $b$ even departures, $a\ge1$ and
\[
 \ln(v/u)=a\ln3-b\ln2+E,\qquad
 0\le E\le Q\,2^Q/(3u).
\]
Every intermediate site is at least $u/2^Q$, and each odd correction is $\ln(1+1/(3x))$. Thus for all large $Q$, (2) gives $\ln(v/u)>\ln2/(3Q)$. This estimate applies to the actual two visited sites even when other records lie between them.

### Nearby thresholds cannot all give the same partial mass

Let $m$ be the number of masses larger than $p$. Since $\sum d_i\le1$, it is finite and all the smaller masses are separated from $p$ by a positive gap. If $m=0$, (1) proves the claim directly. For $d_i>p$ define
\[
 z_i=\Phi^{-1}(p/d_i),\qquad G_i(s)=s^2-\mu\beta s-\sigma\sqrt{\beta s}\,z_i.
\]
Fix $h=\ln2/[100(m+1)]$ and $e=h/4$. At any threshold where $|A(Y)-p|<2\delta_0$, taking $\delta_0>0$ sufficiently small and $Y$ sufficiently large gives
\[
 H_i(Y)\ge G_i(s)-e\sqrt s\quad(d_i>p),\qquad
 H_i(Y)\le G_i(s)+e\sqrt s\quad\text{for at least one such }i.
 \tag{3}
\]
Indeed each retained summand in (1) is bounded above by the supremum, and one attains it once the smaller masses are excluded. Inverting $\Phi$ is continuous at the finitely many probabilities $p/d_i$.

For $Q^2\le s_0\le4Q^2$, take $Y_j=\lceil\exp(s_0+jh/\sqrt{s_0})\rceil$ for $0\le j\le2m+1$, and put $s_j=\ln Y_j$. Rounding changes each log by $O(e^{-s_0})$. Suppose (3) holds at all these thresholds. At each even $j$ choose a component attaining its upper time bound. Since
\[
 G_i(s_{j+1})-G_i(s_j)=(2h+o(1))\sqrt{s_0},
\]
its first hit of $[Y_j,\infty)$ is strictly earlier than its first hit of $[Y_{j+1},\infty)$. The actual height at that first hit belongs to $[Y_j,Y_{j+1})$. Among the $m+1$ even indices, two use the same component. They give increasing heights on its representative path, reached at times differing by at most $(4mh+2e+o(1))\sqrt{s_0}<Q/2$. Their log ratio is at most $((2m+1)h+o(1))/\sqrt{s_0}<\ln2/(3Q)$, contradicting (2) and the ordinary path estimate. The errors are uniform in this band since only finitely many $i$ occur. At least one of the displayed thresholds therefore has $|A(Y_j)-p|\ge2\delta_0$.

### From one threshold to a fraction of an octave

For integer thresholds $Y'\ge Y$ with logs $s',s$ near $[Q^2,4Q^2]$ and $s'-s\le1/Q$, monotonicity of all $H_i$ gives
\[
                    A(Y')-A(Y)\le C Q(s'-s)+o(1).
 \tag{4}
\]
In (1) first hold $H_i(Y)$ fixed. Changing the numerator center costs $O(Q(s'-s))$ in the standardized clock. Changing the scale costs $O((s'-s)/s)$ in the distribution function by the bound on $|x|\Phi'(x)$. A supremum preserves the upper inequality.

A value below $p-2\delta_0$ therefore stays below $p-\delta_0$ on an interval to its right of log length $c_p/Q$. A value above $p+2\delta_0$ stays above $p+\delta_0$ for the same distance to its left. Take $c_p$ small using (4). Partition the log octave into full cells of length $C_p/Q$, omitting at most one end cell. Choose $C_p$ large enough to place all the probe logs and the two margins $c_p/Q$ inside each full cell, starting the probes $c_p/Q$ past its left endpoint. In every cell a subinterval of length $c_p/Q$ stays outside the neighborhood. Their total log length is bounded below independently of $Q$. Exponentiation within $[U,2U)$ and integer rounding give at least $\eta U$ thresholds, since there are only $O_p(Q)$ subintervals. Under the eventual upper bound $\limsup_X A_X\le p$, all sufficiently large upward deviations of size $\delta_0$ are excluded. This proves the downward bound. A positive fraction in arbitrarily large octaves also rules out convergence to $p$ in natural density of thresholds.

## Remarks

The earlier formula gives a Gaussian arrival fraction for each component at each threshold. The ordinary-path separation in (2) prevents the maximum of finitely many partially arriving components from remaining near one intermediate value across all the displayed thresholds. The supremum over singleton probabilities is essential to (3). A sum of the probabilities of different high visits does not have that implication.

A positive ordinary limit $p$ also forces early arrival by a component of that exact mass. At $Y_Q=\lceil\exp(Q^2)\rceil$, the largest standardized clock in (1) among the finitely many $i$ with $d_i=p$ must tend to $+\infty$ along the chosen denominators. Otherwise every such clock is bounded above along a subsequence, and remains bounded above at all its probes with $s_0=Q^2$ by monotonicity of $H_i$ and the $O(Q)$ change in the center. These terms then stay a fixed distance below $p$. Only masses greater than $p$ could attain the upper time bound in (3), giving the same contradiction, including the immediate case with none greater.

The argument leaves open whether an escaping component reaches every sufficiently high threshold many Gaussian widths early. It gives neither existence of a positive limit nor decay of $A_X$ at the square-logarithmic clock. The finite-path estimate itself allows a fixed positive odd offset in $3x+d$ by multiplying the correction bound by $d$. The probability formula used here is specific to $3x+1$. Novelty beyond the cited comparison is undetermined.
