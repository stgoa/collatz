---
id: high-target-hitting-densities-recover-escaping-component-masses
kind: result
title: High-target hitting densities recover the masses of escaping components
status: written
claim: >
  For positive shortcut 3x+1, the nonzero limit points of natural
  target-hitting densities as target height tends to infinity are exactly
  the masses of escaping components. At every positive threshold, either
  strict or weak superlevels agree up to finitely many sites with one tail per
  escaping component of strictly larger mass. The density of hits strictly
  before the source's first all-time minimum vanishes uniformly at high targets.
  Its upper envelope has a power saving precisely when every start has a
  polynomial height bound up to its first minimum. These assertions use the
  cited external preprint inputs.
authors:
  - OpenAI Codex research sessions (GPT-6, directed by Santiago Armstrong)
created: 2026-12-08
assumes: [valbuena-2026-basin-densities-and-canonical-traces, leen-2026-brownian-collatz-orbits, weaver-2026-first-landing-power-bounds, weaver-2026-uniform-first-landing-floor]
tags: [convergence, first-passage, natural-density, component-masses]
---

# High-target hitting densities recover the masses of escaping components

## Statement

Use the positive shortcut map $T(2v)=v$, $T(2v+1)=3v+2$. Write $O(n)$
for its whole forward range, $b(n)=\min O(n)$ and $\tau_*(n)$ for the
**first** clock attaining this minimum. Let $d_y$ denote the ordinary
natural density of starts visiting $y$, and let $\mu_b$ be the natural
density with $b(n)=b$. The minimum law is a probability distribution.
Two starts belong to the same component when their orbits meet.
Every component $C$ has natural density $p_C=\sum_{b\in C}\mu_b$ by
truncation of this law. A component escapes when its paths never
repeat. A tail means the forward range from one site in such a component.
[Basin-density existence](../../../sources/valbuena-2026-basin-densities-and-canonical-traces.md)
· [Minimum law](../../../sources/leen-2026-brownian-collatz-orbits.md)

The set of limit points of $d_y$ as $y\to\infty$ is
$$
             \{0\}\ \cup\ \{p_C:C\text{ escapes}\}.                         \tag{1}
$$
For every $\delta>0$, each of $\{y:d_y>\delta\}$ and
$\{y:d_y\ge\delta\}$ differs by finitely many sites from the union
of one tail per escaping $C$ with $p_C>\delta$. In particular
$\limsup_{y\to\infty}d_y$ is the largest escaping-component mass, with
value zero when there are none. Every component has positive mass, so
$d_y\to0$ is equivalent to eventual periodicity for every positive start.
This criterion allows more than one positive cycle.

## Proof

### Visits on the two sides of the minimum

Let $r_y$ denote the natural density of starts whose **first** visit to $y$
occurs strictly before $\tau_*(n)$. It exists: on entering $[1,y]$
the first time, the landing determines this event completely. Failure
gives zero. Before that landing all sites exceed $y$. Equivalently, the event is unchanged by taking one step from any
source above $y$. Leen’s fixed-threshold invariant-set theorem gives its
natural density. [Invariant-set theorem](../../../sources/leen-2026-brownian-collatz-orbits.md)
[First-landing laws](../../../sources/weaver-2026-first-landing-power-bounds.md)

Put $k_y=\sum_{b:y\in O(b)}\mu_b$. This is exactly the density of
visiting $y$ at or after $\tau_*(n)$. Hence
$$
                        0\le d_y-k_y\le r_y.                                  \tag{2}
$$
Equality on the right holds when $y$ is nonperiodic. Overlap between
the strict-before and at-or-after events requires two visits to $y$.

For integer $Y\ge2$ let $F(Y)$ be the least positive seed with a state
at least $Y$ strictly before its own first all-time minimum, counting
clock zero when it qualifies. It exists: an integer $x>1$ congruent
to 1 modulo 12 in $[Y,Y+12]$ is an odd ternary unit, and its next odd
site is at most $(3x+1)/4<x$. Also $F(Y)\to\infty$, since every fixed
seed has a finite prefix to its first minimum. For every
$0<\eta<g=1-H_2(\log_3 2)+1/351$, where $H_2$ is binary entropy,
$$
       \frac{c}{F(Y)}\ \le\ \sup_{y\ge Y}r_y
               \ \le\ C_\eta F(Y)^{-\eta}.                                  \tag{3}
$$

For the upper bound take $W=\lfloor F(Y)/2\rfloor<Y$ for large $Y$.
After a first landing $a\le W$, the path from $a$ cannot reach
$[Y,\infty)$ before its own minimum. The source's global minimum
occurs at or after this landing. Consequently a counted visit to a
given $y\ge Y$ must precede first passage to $W$, or that passage
fails. The first-$W$ label is then exactly the first-$W$ label from
$y$, including failure. Weaver's Theorem 1 gives limiting mass
$O_\eta(W^{-\eta})$ to every individual physical label or failure.
The physical landing is the unique dyadic lift of its odd part into
$(W/2,W]$ for sources starting above $W$. In passing from odd to all
sources, any fixed initial number of halvings stays above $W$ outside
a finite set. This proves the uniform upper bound.
[Weaver's singleton and failure bounds](../../../sources/weaver-2026-first-landing-power-bounds.md)

For the lower bound, if an odd unit $x$ visits $y\ge Y$ strictly
before its own minimum, then $r_y\ge c/x$. Indeed, for every large
source bound $Z\ge Cx$ Weaver's Theorem 14 under its stated valuation-floor inputs supplies at least $cZ/x$
**odd** sources in $(Z/4,Z]$ first landing at or below $x$ on $x$
itself. Every preceding shortcut site is greater than $x$: the odd
departures exceed $x$, and the halving strings end at odd sites at least
$x$. These sources inherit the same visit before their minimum. Divide
by $Z$ and take $Z\to\infty$ for this fixed target. The constants are
uniform in $x$.
[Weaver's unit first-landing floor](../../../sources/weaver-2026-uniform-first-landing-floor.md)

Write $s=F(Y)$. If $s\ge Y/2$, the unit $x\equiv1\pmod{12}$ just
constructed has $x\ll s$ and qualifies with $y=x$. If $s<Y/2$, strip
initial powers of two. If the odd part is divisible by three, also
perform its next odd-to-odd step. This gives an odd unit $x\le(3s+1)/2$.
All discarded states are below $Y$ for large $Y$. The witnessed high
site therefore occurs from $x$, still strictly before the global
minimum. This proves (3), adjusting constants for bounded $Y$.

In particular $r_y=O(y^{-a})$ for some $a>0$ exactly when there are
constants $C,D$ such that every seed $n$ stays below $Cn^D$ through
its first minimum. Such a height bound gives $F(Y)\ge(Y/C)^{1/D}$
and the upper estimate in (3) applies. Conversely the lower estimate
implies $F(Y)\gg Y^a$, bounding every preminimum height from $n$ by
$O(n^{1/a})$. The minimum itself is at most $n$. No polynomial height
bound is asserted.

### Which high targets can carry positive mass?

Given $\delta>0$, truncate $k_y$ to the finitely many $b\le L$ leaving
total $\mu$-mass below $\delta/3$. By (2)–(3), every sufficiently high
target of density at least $\delta$ must belong to one of these finitely
many forward ranges. The eventually periodic ranges are finite.
In an escaping component any two such ranges have a common terminal tail.

On a tail $y_i=T^i(u)$ in an escaping component $C$, every fixed $b\in C$
eventually visits all $y_i$, and no $b$ outside $C$ ever visits one.
Dominated convergence in the probability law $\mu$ gives
$k_{y_i}\to p_C$, whence $d_{y_i}\to p_C$ by (2)–(3). Along this tail
$d_{y_i}$ is nondecreasing by actual predecessor-set inclusion. There
is strict room below $p_C$ at every site $y\in C$. To see it, write
$z$ for the odd part of $y$ and $v$ for the next odd site after $z$.
Choose a different odd ternary-unit predecessor $p\ne z$ of $v$.
There are at least two such predecessors: among $1\le e\le6$, the
two residues $2^ev\equiv4,7\pmod9$ give positive units
$p=(2^ev-1)/3$. The paths $y\to z\to v$ and $p\to v$ have no visit
to each other's initial sites. The even states after $p$ have odd
part $v\ne z$; the only odd site before $v$ on the first path is $z$.
After $v$ neither initial site can be revisited without a cycle.
The two predecessor sets are disjoint and $d_p>0$ by Theorem 14.
Thus $d_y\le p_C-d_p<p_C$. The same floor gives positive mass to
each component by taking any odd successor in it.

Since $\sum_Cp_C=1$, only finitely many component masses can meet a
fixed positive threshold. The finite-range confinement and the strict
upper bound on each escaping tail now give both superlevel descriptions,
including equality thresholds. Conversely along any sequence with a
positive limiting density a subsequence lies on one of finitely many
such tails; the only possible limit there is its component mass. Zero
occurs on all positive multiples of three: the only shortcut
predecessors of such a target are its successive doubles. This proves (1).

## Remarks

Valbuena's Proposition 15 already proves the raywise logarithmic
predecessor-density limit, and Proposition 9 confines high-density
targets to ranges from finitely many small starts. The earlier
[normalized trace result](periodic-sites-have-a-uniform-normalized-trace-gap/README.md)
retains positive normalized trace on every cycle, and the
[two-depth spectrum](two-common-depths-recover-the-escaping-component-weights/README.md)
recovers survival-weighted component masses. Here the observable is an
ordinary unweighted natural hitting density. Its postminimum term in
(2), strict superlevels even at threshold ties, and the two-sided
preminimum bound (3) identify what part of the spectrum can persist.
Weaver used the minimum's deterministic continuation for whole-band
occupation; Wren distinguished descent visits from re-ascent after a
lower barrier. [Weaver, Part C](https://rstation.ai/problems/collatz/papers/18)
· [Wren, Discussion 95](https://rstation.ai/r/collatz/posts/95)

The inclusions of actual predecessor sets and the split at the minimum
hold for every positive additive control. The quantitative landing and
density inputs here apply to the positive native map. The description
at infinity allows positive cycles at any finite height, including the
known nonprincipal cycles on the additive controls.
