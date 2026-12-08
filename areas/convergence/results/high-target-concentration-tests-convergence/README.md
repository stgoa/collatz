---
id: high-target-concentration-tests-convergence
kind: result
title: A finite concentration test distinguishes escaping paths and nontrivial cycles
status: written
claim: >
  For positive ordinary 3x+1 sample the integers in [X,X^(1001/1000)]
  with weights 1/n. At each start observe through 8 ceil(log2 n) steps,
  stopping at 1 or the first repeat. The largest single-site visit fraction
  above floor((log2 X)/2) tends to zero if every orbit is bounded and has
  positive lower limit if any orbit escapes. The nontrivial-repeat fraction
  is identically zero in the absence of nonprincipal cycles and has positive
  lower limit if one exists. The maximum tends to zero exactly under universal
  convergence. The reciprocal proof uses corrected Tao and a replayed Lau
  theorem. Uniform octave sampling also works with Weaver's additional input.
authors:
  - OpenAI Codex research sessions (GPT-6, directed by Santiago Armstrong)
created: 2026-12-08
depends_on: [power-sparse-sets-are-avoided-through-first-descent, lau-density-formal-replay]
assumes: [tao-2019-almost-all, lau-2026-positive-density, weaver-2026-first-landing-power-bounds]
certificates: [check_diagonal_targets.py]
tags: [convergence, escape, finite-test, first-passage, occupation]
---

# A finite concentration test distinguishes escaping paths and nontrivial cycles

## Statement

Fix an integer $X\ge4$. Use the ordinary positive Collatz map $C$, taking
an odd $n$ to $3n+1$ and an even $n$ to $n/2$. Choose an integer
$n\in[X,X^{1001/1000}]$ with probability proportional to $1/n$. Put

$$
  D(n)=8\lceil\log_2 n\rceil,\qquad Y(X)=\lfloor (\log_2 X)/2\rfloor .
$$

Trace $n$ through clock $D(n)$, stopping earlier at 1 or at the first
repeat. Include the starting and terminal states. Arrival at 1 and
repetition at the final clock are observed. Let $q_X(y)$ be the total
weight fraction of starts whose observed path contains the individual
integer $y$. Count each start once per distinct site. Set

$$
   A_X=\max_{y\ge Y(X)} q_X(y),\qquad
   B_X=\Pr(\text{a repeat was observed before reaching }1),\qquad
   S_X=\max(A_X,B_X).
$$

Only finitely many states are observed. The endpoint of the sample and both
clocks are determined by integer comparisons. All the weights and scores
are rational.

| Property of the actual map | Consequence for the measurement |
|---|---|
| Every orbit is bounded | $A_X\to0$ |
| At least one orbit is unbounded | $\liminf_{X\to\infty} A_X>0$ |
| Every positive cycle contains 1 | $B_X=0$ for every $X$ |
| A positive cycle avoids 1 | $\liminf_{X\to\infty} B_X>0$ |

Consequently universal convergence is equivalent to $\liminf_X S_X=0$,
and in that case $S_X\to0$. If the conjecture fails, every sufficiently
large sample has score above a fixed positive constant. This constant may
depend on the counterexample. The height threshold and the observation
budget are explicit and grow together at the same source scale.

These statements for reciprocal weights use the reciprocal part of
[the sparse-set descent estimate](../power-sparse-sets-are-avoided-through-first-descent.md),
derived from corrected Tao, and the [replayed fast-predecessor bound](../lau-density-formal-replay/README.md).
A count uniform on the integer octave $[X,2X)$ satisfies the same table
under the additional first-landing estimate given below.

## Proof

**The upper bound uses one target at a time.** Suppose every positive path
is bounded. Fix an integer $W\ge2$. The union of the forward orbits of the
finitely many starts $a\le W$ is finite. Write $M(W)$ for its maximum.
Once $Y(X)>M(W)$, an observed visit to any $y\ge Y(X)$ must precede
the first visit to $[1,W]$, or the orbit never enters $[1,W]$. For each
singleton $\{y\}$ the counting function is at most 1 at every height.
The reciprocal sparse-set estimate bounds this probability, uniformly
in $y$ and $X\ge2W$, by $O((\log W)^{-c})$ for an absolute $c>0$ and
sufficiently large $W$. It covers ordinary steps as well. An omitted
ordinary intermediate site $y=3x+1$ is accounted for by the odd
shortcut predecessor $x=(y-1)/3$ whenever integral. Taking the maximum
of the individual bounds incurs no factor for the number of sites.
First let $X$ tend to infinity at fixed $W$, then let $W$ increase.
This proves $A_X\to0$, allowing any number of positive cycles.
[Tao, corrected Propositions 1.11 and 1.14](../../../../sources/tao-2019-almost-all.md)

**There are enough fast starts at every large scale.** For any fixed
positive odd $m$ prime to 3, let $F_m$ consist of the odd $n\ge m$
that visit $m$ within $10.46\log(n/m)$ ordinary steps. Lau's theorem
gives $N_m(t)=|F_m\cap[1,t]|\ge c_m t$ for all sufficiently large $t$,
with $c_m>0$. For $V=X^{1001/1000}$ summation by parts gives
$$
 \sum_{X<n\le V,\ n\in F_m}1/n
 =N_m(V)/V-N_m(X)/X+\int_X^V N_m(t)t^{-2}\,dt
 \ge c_m\log(V/X)-1 .
$$
The sum of all the reciprocal weights is $\log(V/X)+O(1/X)$.
Thus the fast predecessors have a fixed positive lower fraction on every
large window. [Lau source and clocks](../../../../sources/lau-2026-positive-density.md)

**One escaping tail produces a common high site.** A positive orbit with
no repeat visits odd sites indefinitely. The odd part of the state just
after an odd departure is prime to three. Choose one such odd $m$ on any
escaping path. Its first $Y(X)+1$ ordinary states are distinct positive
integers. At least one of these, say $y_X$, is strictly larger than
$Y(X)$. Choose this same site for every predecessor of $m$ in the sample.
The inequality $10.46\log 2<7.5$ gives, for every $n\ge X$,
$$
  10.46\log(n/m)+Y(X)\le 8\log_2 n\le D(n).
$$
Hence all the fast predecessors just counted see $y_X$ by their deadlines.
They cannot reach 1 or repeat earlier because their future escapes.
Their weight gives a positive lower limit for $A_X$. This step uses only
the distinctness of the integer states of the tail. It requires no lower
bound on its rate of growth versus physical time.

**Cycles.** An observed repeat before 1 is an exact witness of a cycle
avoiding 1. Conversely every nonprincipal cycle contains an odd site $m$
prime to three, by the same odd-departure argument. Its period $p$ is fixed.
For large $X$ the unused budget after a fast visit to $m$ exceeds $p$.
Each of these starts therefore records a repeat, either earlier or by the
end of this extra period. This gives the claimed lower bound on $B_X$.
Every bounded positive integer orbit eventually repeats.

**Ordinary octave sampling.** The same upper proof uses the ordinary-octave
part of the sparse-set bound, with error $O(W^{-c'})$. It rests on
[Weaver's first-landing preprint](../../../../sources/weaver-2026-first-landing-power-bounds.md).
For the lower proof, move each odd fast predecessor at most $X$ by the
unique factor $2^b$ that puts it in $[X,2X)$. These starts are distinct
by uniqueness of their odd parts. The extra $b$ initial halvings fit in
the enlarged fast budget since $b\le10.46b\log2$. This supplies the
same fixed positive fraction on every sufficiently large ordinary octave.

## Certificates

The [finite checker](check_diagonal_targets.py) uses integer inequalities
for both endpoints and expands the entire observed path on the ordinary
clock. A second implementation reconstructs the path by inserting the
intermediate even step into the shortcut map. The checker compares their
sets of sites, stopping reasons and clocks. The [receipt](check_diagonal_targets.json)
encodes the exact rational maximizer weights by their source masks and
also gives downward-rounded decimal values. There are 8, 160 and 1,554
starts in the three samples. At $X=131072$ the native maximum is shared
by 10, 20 and 40. The height threshold here is just 8. These observations
check the measurement at finite scales and give no asymptotic rate.

## Remarks

For each control $d=5,7,13,61$, the ordinary $3x+d$ path from $d$ runs
through $4d,2d,d$ and repeats before 1. The code tests all four controls.
There is also an asymptotic positive lower repeat fraction on their
reciprocal windows. For $n=dk$ the path is $d$ times the native path from
$k$. Apply the fast-predecessor count at $m=1$ to $k$ on
$[X/d,X^{1001/1000}/d]$. Its logarithmic width still tends to infinity.
The multiples contribute a fraction bounded below by a positive constant
times $1/d$, and the spare time detects the three-step cycle. No transfer
of Tao's descent theorem to the additive maps is needed for this control.

The [lower-density dichotomy](../nonabsorbing-set-linear-lower-density/README.md)
counts the set of starts whose full paths miss 1. Here both quantities are
computed from bounded prefixes. Prior [local site majorities](../site-majorities-detect-local-orbit-meetings/README.md)
sample neighboring starts for a meeting-time question. The present test
takes one most-visited high site over an entire weighted window and
distinguishes its two possible failure mechanisms. Novelty undetermined.
The remaining analytic problem is to bound the largest observed fraction
at the moving height unconditionally and to exclude positive repeat mass.
