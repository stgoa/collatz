---
id: high-visits-followed-by-a-low-return
kind: result
title: High visits followed by a low return in the full square-log window
status: written
claim: >
  In the original stopped reciprocal ordinary 3x+1 experiment at R=floor(sqrt Y)
  and the full square-log clock, the probability of seeing any high whose raw
  path returns to [1,W(Y)] for an explicitly computable cutoff in a prescribed
  finite time is O(W(Y)^(-c)), where W(Y) tends to infinity. At R=Y-1 at least
  2/3-o(1) of starts see a high and return within the same observation, yet
  every set of at most Y^(1-delta) returning highs has vanishing visit weight.
authors:
  - OpenAI Codex research sessions (GPT-6, directed by Santiago Armstrong)
created: 2026-12-08
depends_on: [fast-descent-between-low-thresholds-has-a-gaussian-bound, tao-transport-gives-power-savings-on-reciprocal-windows]
assumes: [tao-2019-almost-all]
certificates: [check_returning_highs.py]
evidence: [check_returning_highs.json]
tags: [convergence, rebound, first-passage, occupation, ordinary-clock]
---

# High visits followed by a low return in the full square-log window

## Statement

Use the ordinary positive Collatz map $C$, with $C(n)=3n+1$ on odd inputs
and $C(n)=n/2$ on even ones. Sample all integers $n\in[X,X^{1.001}]$ with
weights proportional to $1/n$. Stop at the first 1, first repeated state
or $8\lceil\log_2 n\rceil$ ordinary steps, including the terminal site.
Set $Y=\lfloor(\log_2 X)/2\rfloor$ and $K=\lceil(\ln Y)^2\rceil$.
Record sites at least $Y$ in the first $K$ steps from first entry into
$[1,R]$, within the original stop. Write $q_R(B)$ for the probability of
recording a member of $B$ with the original denominator. Nonentry gives
an empty record.

Let $J=\lceil\log_2(2Y)\rceil^2$ and fix a positive integer future
horizon $F=F(Y)$, for example $F=J\ge K$. The algorithm takes $F$ as
an integer input. A high integer is called returning at cutoff $W$ if its own raw path reaches $[1,W]$ within $F$
further ordinary steps. This is a property of the integer. The high visit
must be observed, and its subsequent return may occur after the original
deadline. Write
$$
    D(Y,W,F)=\{y\ge Y:\min_{1\le j\le F} C^j(y)\le W\}.
$$

There is a finite prescription below for $W=W(Y,F)$ with
$1\le W\le\lfloor\log_2 Y\rfloor$ and $W\to\infty$ at every sequence
$Y\to\infty$, even if $F$ varies arbitrarily.

1. For **$R=\lfloor\sqrt Y\rfloor$**, the full window satisfies
   $$
               q_R(D(Y,W,F))\le C W^{-c}.                          \tag{1}
   $$
   Thus the total original mass visiting *any* of these high sites tends
   to zero. In the coupling that uses the same source, the complete
   ordered list of recorded high visits agrees with the list obtained by
   deleting all returning highs outside an event of this probability.
   In particular, their laws have total variation distance at most
   $C W^{-c}$. If the unrestricted largest single-site weight exceeds
   that bound, its maximizers all stay above $W$ for the next $F$ steps.
   The bound also holds if $R$ is any integer
   with $Y^{\beta_0}\le R\le Y^{1-\epsilon}$ for fixed
   $\beta_0,\epsilon>0$, with constants depending on the exponents.
2. For **every $W<R<Y$** and each fixed $0<\delta<1$,
   $$
      \sup_{|B|\le Y^{1-\delta}}q_R\big(B\cap D(Y,W,F)\big)
                        \le C_\delta W^{-c_\delta}.                 \tag{2}
   $$
   At $R=Y-1$ and $F\ge K$, at least $2/3-o(1)$ of the original sample
   records a high and **subsequently visits $[1,W]$ within the same
   stopped observation**. In particular (2) disperses a positive
   fraction of the sample over the possible returning high sites at this
   cutoff.

The bound in (1) leaves the common-site probability of highs staying
above $W$ for the next $F$ steps open. There is no convergence assumption
on their paths. The first-passage input for (1) and (2) is
[Tao's corrected comparison](../../../../sources/tao-2019-almost-all.md).

## Proof

### A finite test whose cutoff grows

Set $U=\lfloor\log_2 Y\rfloor$. For every dyadic integer $w\le U$,
start each $a\in[1,w]$ and examine its raw path until its first
positive-time return to $[1,w]$ or $J+F$ steps, whichever comes first.
Reject $w$ if some such excursion returns in time and attains height
at least $Y$ before that return. Choose the largest passing $w$.
For $Y>4$, $w=1$ passes since the raw cycle through 1 has peak 4.
The number of ordinary iterations is at most $2U(J+F)$, by geometric
summation over the tested cutoffs. With $F=J$ this is $O((\ln Y)^3)$
iterations. This count does not charge a constant bit cost for large
integers.

For fixed $w$, each seed $a\le w$ has at most one first-return excursion.
If it returns, the segment has finite length and a finite peak. Define
$E(w)$ to be the greatest of $w$ and these finitely many peaks, omitting
nonreturning seeds. Once $Y>E(w)$ the test passes for this $w$ and
**every finite horizon**. Every fixed dyadic $w$ is eventually available
and passes. This proves the claimed growth of $W$. Its computation uses
only the finite tests. The proof provides no rate for $W$ in terms of $Y$.

### Where a returning high must occur

Suppose a returning high is observed after a first $W$-landing. Take the
last site at or below $W$ before this high and the first site at or below
$W$ after it, on the raw continuation. They delimit a first positive-time
return excursion for one of the tested seeds. The first $W$-landing was
at or after first $R$-entry, so there were at most $K$ clocks from that
landing to the observed high. Its next return is within $F$ more. The
excursion has length at most $K+F\le J+F$ and peak at least $Y$,
contradicting passage of the test. Thus **every observed returning high
precedes first $W$-entry**. The argument also proves that when raw
$W$-entry never occurs there is no returning high.

At the square-root cutoff the probability of *any* observed high before
first $W$-entry is $O(W^{-c})$, uniformly in the deadline. The same
estimate holds throughout the stated fixed power gap. It prices the
exceptional physical landing labels at successive halved cutoffs on
the original path. This proves (1). For (2), the set of at most
$Y^{1-\delta}$ high sites has counting function at most $s^{1-\delta}$
below any $s\ge1$. The original whole-descent sparse-set estimate applied
at $W$ therefore prices a hit before entry by $O_\delta(W^{-c_\delta})$
for every $R$. No estimate is multiplied by the number of sites after
this application. [Power-gap pre-entry bound](../fast-descent-between-low-thresholds-has-a-gaussian-bound.md) · [Whole-descent sparse-set bound](../tao-transport-gives-power-savings-on-reciprocal-windows.md)

### Actual returns inside the observed window

At $R=Y-1$ the first physical landing $m$ is at least $Y/2$.
The fixed-prefix argument in the [near-cutoff lower bound](../fast-descent-between-low-thresholds-has-a-gaussian-bound.md)
shows that for every $\eta>0$ some fixed number $t_\eta$ of ordinary
steps suffices to see a high after entry with lower limiting probability
at least $2/3-\eta$. For large $Y$ none of these prefixes can already
have reached $W$: the path can decrease by at most a factor of two per
ordinary step and $W\le U$.

The two-sided clock bound in the same result, with
$v=\sqrt{\ln R}$, gives raw first passage from $R$ to $W$ in
$O(\ln Y)$ more steps outside probability
$O(e^{-c\ln R}+W^{-c})=o(1)$, including nonentry. This is within $K$.
The [original deadline estimate](../post-descent-clock-concentrates-between-low-thresholds/README.md)
leaves $K$ steps after first entry at $\lfloor\sqrt Y\rfloor$ outside
$o(1)$; first $R$-entry occurs no later. A raw first $W$-landing cannot
have a repeat earlier, since an earlier repeat would keep the orbit
on an already visited cycle above $W$. A visit to 1 already enters
$[1,W]$. Therefore the later low is genuinely observed. Let $\eta$ tend
to zero to obtain the lower bound. It counts whole original sources and
keeps the same full observation and high threshold as (1).

## Infinite future

For each fixed $w$, once $Y>E(w)$ the same last-return argument has no
time restriction at all. In the square-root experiment the probability
of seeing *any* high that will ever subsequently enter $[1,w]$ is then
$O(w^{-c})$. Equivalently, for each fixed $v$ the probability of a
recorded high that will ever visit $[1,v]$ tends to zero: apply the
bound at any fixed $w\ge v$, send $Y$ to infinity, then send $w$ to
infinity. The union over all eventually periodic high sites also has
vanishing probability. Indeed for fixed $w$ the bounded orbits of
the finitely many seeds at most $w$ have a finite joint peak, ignoring
seeds with unbounded future. Above that peak any observed eventually
periodic high precedes first $w$-entry. Apply the same pre-entry bound.
These infinite-time conclusions have no asserted computable modulus.

Finiteness of the set of sites between two visits to a fixed low
interval was used for a different sampling problem in the
[adjacent-source meeting bound](../first-uncounted-meetings-track-the-later-entrance/README.md).
The preceding argument gives a finite test for returning high sites at
the moving post-descent gate. The [component formula](../gaussian-clock-bounds-new-high-visits-after-descent/README.md)
also removes bounded components asymptotically with an additional
fate-clock input. Novelty beyond these comparisons is undetermined.

## Certificates

The [integer checker](check_returning_highs.py) tests the raw excursion
criterion and the inclusion before first low entry at finite parameters,
with the original stop on the observed visit and raw continuation for
the later return. Its [receipt](check_returning_highs.json) records the
finite checks. The limiting probability bounds follow from the proof.
