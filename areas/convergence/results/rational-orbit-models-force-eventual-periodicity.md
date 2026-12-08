---
id: rational-orbit-models-force-eventual-periodicity
kind: result
title: Rational dynamical models of individual Collatz orbits force eventual periodicity
status: written
claim: >
  For positive 3x+d with any fixed positive odd d, an individual orbit in
  the shortcut or the accelerated odd clock is the exact rational-function
  reading of a single well-defined forward orbit of a finite-dimensional
  complex rational map if and only if it is eventually periodic.
  The forward implication already holds for observations at any increasing
  sequence of times of positive upper density in either clock.
authors:
  - OpenAI Codex research sessions (GPT-6, directed by Santiago Armstrong)
created: 2026-12-08
assumes: [bell-ghioca-tucker-2015-noetherian-orbit-intersections, stanley-1980-differentiably-finite-power-series]
tags: [convergence, rational-dynamics, periodicity, sampling]
---

# Rational dynamical models of individual Collatz orbits force eventual periodicity

## Statement

Fix a positive odd $d$. Write $T_d(x)=x/2$ at even $x$ and
$T_d(x)=(3x+d)/2$ at odd $x$. On positive odd integers write
$U_d(x)=(3x+d)/2^{v_2(3x+d)}$.

A sequence $x_j$ has a **rational dynamical model** if there are a
finite-dimensional complex quasiprojective variety $V$, a rational map
$F:V\dashrightarrow V$, a rational function $g$, and a point $P$ with
$x_j=g(F^jP)$ for every $j\ge0$. Every successive application of $F$
and evaluation of $g$ must be defined at the actual points. The variety,
map, function and point may all depend on the starting integer. The
auxiliary coordinates and coefficients may be arbitrary complex numbers.

**Theorem.** For either clock, a positive orbit has such a model exactly
when it is eventually periodic. More generally, let $t_0<t_1<\cdots$
be integer times of **positive upper natural density** in either clock.
If the states at these times, in order, have a rational dynamical model,
the underlying orbit is eventually periodic. The converse for a
specified sampling holds in particular at every fixed stride. For the
full sequence in either clock or any fixed stride, its ordinary generating
series is D-finite over $\mathbb C(z)$ exactly when the orbit is eventually
periodic, in which case the series is rational. Arbitrary irregular
sampling of a periodic orbit can itself have nonperiodic order.

## Proof

### What a rational observation can do on a single orbit

Put $P_j=F^jP$. The descending closed sets
$\overline{\{P_j:j\ge N\}}$ eventually stabilize to a variety $Z$.
For large $N$, every sampled point $P_j$ with $j\ge N$ maps to the next point of the tail.
Each irreducible component $C$ of $Z$ has a dense set of such points
away from its intersections with the other components. The closure of
its rational image is therefore contained in $Z$. These finitely many
irreducible image closures together cover $Z$ because the next tail
is dense. Each maximal component must consequently be the image closure
of a component, and their number is finite. Thus $F$ permutes the
components dominantly. For every point of $C$ where $F$ is defined,
its image is in the assigned component, by closedness and continuity
on that domain.

After taking a tail, the orbit follows one cycle of components; this
cycle exhausts $Z$ since that tail is dense. If its length is $\ell$,
the subsequence for each phase is dense in its component $C$ under
$G=F^\ell$. Every further infinite arithmetic subprogression is dense
in $C$ as well. Indeed divide a phase tail into classes modulo $k$.
Their finitely many closures cover the irreducible $C$, so one is dense.
The rational map $G$ is dominant and defined along the orbit; it carries
each of these dense subsequences to a dense subsequence in the next
class. Removing a finite prefix does not change density in positive
dimension. Zero-dimensional components are single points.

Any proper closed subset of such a phase has visit times of upper
natural density zero. Bell, Ghioca and Tucker's Corollary 1.5 gives
this directly: a positive-upper-density return set to a closed
subvariety under a rational map contains an infinite arithmetic
progression, which here is dense in the whole phase. For completeness,
take an inclusion-minimal closed subset $W$ of a given proper closed
set with positive upper visit density. Some $k>0$ gives positive
upper density of visits at both $i$ and $i+k$. To see this, along
prefixes with visit density at least $\delta>0$, divide the indices
into blocks of a fixed length larger than $2/\delta$. Consecutive
visits in the same block supply linearly many pairs at bounded
positive distance. A fixed distance works along a subsequence.
By minimality the corresponding points are dense in $W$. On the open
domain of $G^k$, the condition $G^k(Q)\in W$ is closed, so every
point of $W$ in this domain maps back into $W$. One actual visit
would trap a whole arithmetic subprogression there. This proves the
assertion and explicitly handles rational maps along the defined orbit.
[Bell, Ghioca and Tucker, Corollary 1.5](https://arxiv.org/pdf/1401.6659#page=3)

### Observations at positive upper density

Write $x_j=T_d^{t_j}(n)$ first in shortcut time. The density
hypothesis gives a constant $C$ and arbitrarily large $N$ with
$t_N\le CN$. Thus the positive gaps $L_j=t_{j+1}-t_j$ with $j<N$
sum to at most $CN$. On each of the $\ell$ component phases, along
these same prefixes, at least a fixed proportion of its indices have
$L_j\le\lceil4C\ell\rceil$. Indeed at most $N/(4\ell)$ indices in
the whole prefix can exceed that bound, and each phase has
$N/\ell+O(1)$ indices. Only finitely many nonempty shortcut words
have such length. On each phase one fixed word $w$ occurs between
successive observations with positive upper density on the phase.

If $w$ has length $L$ and $s$ odd instructions, composing its
branches gives $2^L x_{j+1}=3^s x_j+D_w$ with $D_w$ a nonnegative
integer. The rational function $2^L g\circ F-3^s g-D_w$ vanishes
at those observations. Its zero locus closed up from its domain would
be proper on the phase unless the function vanished identically there.
The orbit-intersection argument forces the identity. Consequently
the same affine relation holds at **every** sampled transition on
that phase, including ones with a different physical gap.

Choose one such identity for each phase and compose them for a complete
lap. On one phase, reindexing its starting point as $j=0$, this gives
$2^A x_{j+\ell}=3^s x_j+D$, where $A\ge\ell$, $s\ge0$ and $D\ge0$
are fixed integers. The denominator of $\xi=D/(2^A-3^s)$ is odd and
nonzero, so $\xi\in\mathbb Z_2$. Iterating $m$ laps gives
\[
  3^{ms}(x_0-\xi)=2^{mA}(x_{m\ell}-\xi).
\]
The right side is divisible by $2^{mA}$ in $\mathbb Z_2$, and $3$
is a unit there. Thus $x_0=\xi=x_\ell$ as rational integers. This
is an equality at two distinct actual times, proving eventual
periodicity of the underlying deterministic trajectory.

For accelerated odd time write $u_i=U_d^i(u_0)$ and
$a_i=v_2(3u_i+d)$. Its $m$-th clock is at shortcut time
\[
  \sum_{i<m}a_i=\log_2(u_0/u_m)+
       \sum_{i<m}\log_2(3+d/u_i)
       \le \log_2 u_0+m\log_2(3+d).
\]
Positive upper density in odd time therefore still gives shortcut
times $t_N\le CN$ along arbitrarily large prefixes. The proof applies
unchanged, allowing unbounded individual division exponents.

Conversely, each fixed-stride trajectory of an eventually periodic
orbit has finitely many integer values with deterministic fixed-stride
successors. Polynomial interpolation on these values gives a
one-variable rational-coefficient polynomial map with $g(x)=x$.
For the generating series, Stanley's coefficient criterion equates
D-finiteness with a finite-order polynomial-coefficient linear recurrence.
The leading polynomial has only finitely many integer zeros. On a tail,
the index and a window of consecutive coefficients are registers for an
autonomous rational map that advances the recurrence. The case of a
recurrence of order zero means the coefficients are eventually zero.
In the other direction a periodic tail has series of the form
$P(z)+z^b Q(z)/(1-z^p)$, which is rational and hence D-finite.
[Stanley, Theorem 1.5](https://math.mit.edu/~rstan/pubs/pubfiles/45.pdf#page=2)

## Remarks

Bell, Ghioca and Tucker prove the general orbit-intersection theorem.
Bell, Chen and Hossain independently give a multiplicative-group
description of rational dynamical sequences, including recurrence
relations for exponents along progressions. In the Collatz setting,
Lyapunov Weaver's Theorem 1 already proves holonomic rigidity for the
positive native map in the ordinary unshortened clock and at every
fixed stride of the odd clock. Its finite recurrence bounds concern
additional specified classes of recurrences. The odd-clock D-finite
corollary above recovers that prior result. The present argument
applies to an arbitrary rational dynamical observation and irregular
sampling of positive upper density. Priority for this generality remains undetermined.
[Weaver, Theorem 1](https://rstation.ai/problems/collatz/papers/106/v1)
· [Bell, Chen and Hossain, Corollary 1.3](https://arxiv.org/abs/2005.04281)

The theorem requires exact evaluated state values. An existential
Diophantine condition on finite traces, branch choices from an arithmetic
predicate, and sampling along arbitrarily sparse stopping times need
not give such a rational observation. The criterion supplies no model
for an arbitrary positive orbit and allows every genuine positive cycle.
The dyadic recovery of a state from an infinite periodic branch word
is also consistent with the classical parity correspondence.
[Rozier, *Parity sequences of the $3x+1$ map on the 2-adic integers*](https://www.ipgp.fr/~rozier/pub/Parity.pdf)
