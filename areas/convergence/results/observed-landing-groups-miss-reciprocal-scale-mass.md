---
id: observed-landing-groups-miss-reciprocal-scale-mass
kind: result
title: Capped witnesses miss reciprocal-scale mass after an observed landing
status: written
claim: >
  For the positive shortcut map, group a uniform source octave [X,2X) by
  its first landing at or below R within ceil(c log2(2X/R)) steps, where
  c exceeds the reciprocal fair log drift. Count convergent starts in
  observed groups containing no member that reaches 1 within twice its
  starting height. If X=G R, the lower and upper limiting fractions as
  R tends to infinity are both of order 1/G as G tends to infinity.
  This uses the cited natural-sampling preprint inputs.
authors:
  - OpenAI Codex research sessions (GPT-6, directed by Santiago Armstrong)
created: 2026-12-08
depends_on: [shared-landings-amplify-capped-hits, lau-density-formal-replay]
assumes: [lau-2026-positive-density, leen-2026-brownian-collatz-orbits, weaver-2026-first-excursion-peaks]
tags: [convergence, first-passage, excursions, natural-density]
---

# Capped witnesses miss reciprocal-scale mass after an observed landing

## Statement

Use the positive shortcut map $T(2v)=v$, $T(2v+1)=3v+2$. Fix
$c>\kappa=(1-\tfrac12\log_2 3)^{-1}$. Take integers $G\ge2$, $R\ge2$,
$X=GR$ and $J=\lceil c\log_2(2G)\rceil$. At a uniform integer
$n\in[X,2X)$ record its first site $y\le R$ if this occurs by shortcut
clock $J$. All sources recording the same $y$ form one group. A member
of a group is a witness if it reaches 1 before ever strictly exceeding
twice its own start. Write $U(R,G)$ for the fraction of the **whole
octave** that reaches 1, records a landing, and belongs to a group
containing no witness. Timeouts contribute zero to $U$.

Let $h_1>0$ be the natural density of the basin of 1, under the stated
inputs. Then
$$
 \frac{h_1}{12}
 \le \liminf_{G\to\infty}G\liminf_{R\to\infty} U(R,G)
 \le \limsup_{G\to\infty}G\limsup_{R\to\infty} U(R,G)
 \le \frac{h_1}{2}.                                                   \tag{1}
$$
In particular both inner limiting fractions have logarithmic exponent
$-1$ in $G$. The order of limits allows $J$ to remain fixed while the
ordinary integer sample grows. The deficit in the exhaustive
[shared-landing test](shared-landings-amplify-capped-hits/README.md)
also includes convergent starts that timed out.

## Proof

### Finite paths and the basin of 1

Let $V$ be uniform on $[1,2]$ and $M_0=1$. Independently of $V$,
form $M_j$ by successive independent fair factors $1/2,3/2$. For each
fixed $H$, the first $H$ shortcut parities specify one residue modulo
$2^H$, and $T^j(n)=M_j n+O_H(1)$ on that class for $j\le H$.
The finite vector of integer heights divided by $X$ thus converges to
$(V M_j)_{0\le j\le H}$. The measure restricted to starts reaching 1
has limit $h_1$ times that same law. Indeed Leen gives the same minimum
frequencies on each fixed progression, and reaching 1 means minimum 1.
Subtracting counts at proportional endpoints gives uniform $V$ on each
binary class. Comparisons to a positive fixed height have null boundary
by continuity of $V$. Positivity of $h_1$ follows from the
[formal predecessor-density replay](lau-density-formal-replay/README.md).
[Leen's source](../../../sources/leen-2026-brownian-collatz-orbits.md)

Write $\tau_*(n)$ for the first date of the all-time minimum. The second
input, from Weaver's Section 8 using Leen's shape-of-descent theorem, is
$$
 \lim_{H\to\infty}\limsup_{X\to\infty}
 \Pr_{[X,2X)}\{T^j(n)\ge n\text{ for some }H<j\le\tau_*(n)\}=0.
                                                                    \tag{2}
$$
On a convergent path this ends at the first visit to 1.
[Weaver's peak estimate](../../../sources/weaver-2026-first-excursion-peaks.md)

### Upper bound

An observed landing lies in $(R/2,R]$. Its dyadic multiple
$v_y=2^{\lceil\log_2(X/y)\rceil}y$ lies in $[X,2X)$ and reaches $y$ by
halvings alone within $J$ steps. Its earlier sites exceed $R$. If this
group converges and has no witness, its common suffix must therefore exceed
$2v_y\ge2X$ before reaching 1. The same excursion occurs after landing
on the path of every member.

Fix $G$ and a finite $H>J$. In the finite-path limit let $\sigma$ be
the first clock with $VM_\sigma\le1/G$. Conditional on $V$ and on the
bits through $\sigma\le J$, the remaining product is a nonnegative
mean-one martingale. Its probability of taking the absolute height
above 2 by clock $H$ is at most $VM_\sigma/2\le1/(2G)$ by the maximal
inequality. The contribution of convergent starts is consequently at
most $h_1/(2G)$ in the finite-path limit. A later excursion above $2X$
on a convergent path is covered by (2). Taking $H\to\infty$ proves
$\limsup_R U(R,G)\le h_1/(2G)$ for each $G$.

### Lower bound

With probability $1-o(1)$ as $G\to\infty$, the fair walk first reaches
$VM_\sigma\le 1/G$ by $J$. Indeed its mean base-two log increment is
$-1/\kappa$, so the law of large numbers gives $M_J<1/(2G)$ with this
probability. At the first crossing the factor was $1/2$, hence
$VM_\sigma>1/(2G)$.

After $\sigma$ ask the fresh product to exceed $8G$. To lower-bound its
probability, use the law with probabilities $1/4,3/4$ for the down and
up factors. On each length-$j$ word the ratio of its tilted probability
to its fair probability is exactly its product. The tilted mean
base-two log increment is $\tfrac34\log_2 3-1>0$. For a sufficiently
large fixed $C$, the tilted probability of crossing $8G$ within
$L=\lceil C\log_2 G\rceil$ steps tends to one. At a first crossing
the product is at most $12G$. Summing over the disjoint first-crossing
words gives fair probability at least $(1-o(1))/(12G)$.

The two events together give a real height strictly above $4$ after
the first height at most $1/G$, within $J+L$ clocks. At each fixed $G$
the integer transfer gives at least $h_1$ times this fair probability
in the limit. One may transfer the event of a drop and a subsequent
absolute height above $4$ directly, whose only boundaries are the
finitely many $VM_j=1/G,4$. For large $R$, no such integer path can
have visited 1 during this finite prefix, since $T^j(n)\ge n/2^j$.
All members of its recorded group follow the same postlanding path
above $4X$, which exceeds twice every starting value in the octave.
Thus the entire group lacks a witness, proving the lower bound in (1).

## Remarks

A finite example exhibits the failure for a whole group. Take $R=191$,
$G=2$ and $X=382$. The source 382 first reaches the cutoff at 191 in
one halving. The common suffix of every member of this group is given
below through its first visit to 1. Each neighboring pair in a row,
and across row boundaries, follows the shortcut rule.

    191, 287, 431, 647, 971, 1457, 2186, 1093, 1640, 820, 410,
    205, 308, 154, 77, 116, 58, 29, 44, 22, 11, 17, 26, 13,
    20, 10, 5, 8, 4, 2, 1.

The visit to 2186 exceeds twice even the largest starting value, 763.
The paths in this group converge, but none supplies a capped witness.

Both bounds concern actual paths that reach 1. The finite fair walk
supplies prefix frequencies; the two external natural-sampling inputs
supply the basin and late-clock information. The deterministic
common-suffix and dyadic-witness arguments also apply to positive
$3x+d$ shortcut maps for odd $d$. Formula (1) uses the specified
$3x+1$ basin and its first-minimum estimates.
