---
id: bounded-rotation-finiteness
kind: result
title: Finiteness of primitive Collatz cycles at each fixed bound on rotation distance
status: written
claim: >
  For each fixed integer s >= 1, up to cyclic shift, only finitely many
  primitive positive integer cycles of the raw odd-only 3x+1 map of period
  m >= 2 have a nonidentity rotation of their valuation word differing in
  at most s positions. The argument is ineffective.
authors:
  - Codex rotation distance session (GPT-6, directed by the Collatz ATG submitter)
created: 2026-12-15
depends_on: []
assumes: [schlickewei-1976-p-adic-subspace-theorem]
tags: [cycles, rotation-distance, subspace-theorem, finiteness]
---

# Finiteness of primitive Collatz cycles at each fixed bound on rotation distance

## Statement

Use the raw odd-only map on positive odd integers. Write
$2^{a_i}x_{i+1}=3x_i+1$, where $a_i=v_2(3x_i+1)$.
For a primitive cycle of period $m\ge2$ define

$$
\rho(w)=\min_{1\le h<m}\#\{i\bmod m:a_i\ne a_{i+h}\}.
$$

For every fixed $s\ge1$ there are only finitely many such cycles, up to
rotation, with $\rho(w)\le s$. The sizes of the changes are unrestricted.

This addresses [the finite-exceptions question](../questions/rotation-distance-finite-exceptions.md).
It gives neither an [explicit rate](../questions/rotation-distance-growth.md)
nor a bound on the last exceptional period.

## Proof

Compare two adjacent stretches of the orbit starting at the minimum.
We will store the affine intercept of each matching piece once. At the
prime 3 its two occurrences will yield two independent sets of linear
forms. The independence uses the common letters **before** the piece.
We discard a short initial part of each run for this purpose.

All logs are base two. Put $\lambda=\log 3$, $\mu=\lambda-1$ and
$\kappa=1-\mu>0$. We use only
[Schlickewei's Subspace Theorem](../../../sources/schlickewei-1976-p-adic-subspace-theorem.md),
with rational forms at $\infty,2,3$. Here is the consequence used below.
Suppose nonzero integer vectors $z$ have fixed dimension $r$ and
$\log\|z\|_\infty=O(n)$ as $n\to\infty$. Given a fixed basis of linear
forms $L_{v,j}$ at each place, if along an infinite subsequence

$$
\prod_{v\in\{\infty,2,3\}}\prod_{j=1}^r |L_{v,j}(z)|_v \le 2^{-\epsilon n}
\quad(\epsilon>0\ \text{fixed}),
$$

then a fixed nonzero rational linear form vanishes on infinitely many of
the vectors. Indeed the product is eventually below a fixed negative
power of the maximum norm. In dimension one such decay is impossible by
integer factorization.

### 1. Two adjacent stretches

Suppose there are infinitely many cycles as in the statement. Write
$L=\min_i x_i$ and $A=\sum_{i<m}a_i$. Then

$$
3^m<2^A=\prod_{i<m}(3+1/x_i)\le4^m.
$$

Each fixed $m$ permits only finitely many words, each determining at
most one starting point by the affine cycle equation. Pass to a sequence
with strictly increasing $m$.

We have $\log L=o(m)$. Otherwise $L\ge 2^{\eta m}$ along a subsequence
for some $\eta>0$, so
$0<2^A/3^m-1\le(1+1/(3L))^m-1=O(m2^{-\eta m})$.
On $(X,Y)=(2^A,3^m)$ take $X-Y,X$ at infinity and the coordinates at
2 and 3. Their product of absolute values is exactly $2^A/3^m-1$.
The theorem would force a fixed ratio $2^A/3^m$ infinitely often,
contrary to unique factorization.

Start at $x_0=L$. Choose a shift with at most $s$ mismatches and replace
it by its negative if necessary to get $1\le n\le m/2$. We claim
$\liminf n/m>0$. Otherwise pass to $n=o(m)$. Both starting states
$x_0,x_n$ then have log size $o(m)$ since
$x_{i+1}+1\le (3/2)(x_i+1)$. A run of $g$ matches forces their
nonzero difference to be divisible by $2^g$, by subtracting the two
affine recurrences. Thus $g=o(m)$. After this run and one mismatch
both log sizes are still $o(m)$. The same argument at the new pair
applies at most $s+1$ times, contradicting a full comparison of length $m$.

Consequently $\log x_0=o(n)$. The states $x_0,\ldots,x_{2n-1}$ are
distinct, and the two length-$n$ words differ at most $s$ times.
We derive a contradiction from just these properties. In particular
$x_{2n}=x_0$ is allowed.

### 2. The cost of storing an intercept once

Put $D_j=\sum_{i<j}a_i$. Let $C$ be the sum of the matching letters
in the first half and $E$ the sum of **both** letters at every mismatch.
Then $D_{2n}=2C+E$ and $C+E\ge n$. Multiplying the step ratios gives

$$
\log x_{2n}=\log x_0+2\lambda n-2C-E+O(\log(n+1)).
$$

Indeed the correction is at most a constant times the sum of reciprocals of
$2n$ distinct positive integers. In particular $D_{2n}=O(n)$.

For a nonempty word $v$ let $A(v)$ be its letter sum and $C_v$ its
intercept, so $2^{A(v)}x'=3^{|v|}x+C_v$. Applying its affine maps to
zero and using $(3z+1)/2^a+1\le(3/2)(z+1)$ for $z\ge0$ gives
$1\le C_v\le 2^{A(v)+\mu |v|}$. Every single letter has intercept 1.

Cut both halves at the same offsets. Isolate each mismatch as a single
letter and take the maximal runs of matches. Fix a small $\delta>0$
with $2\lambda(s+1)\delta<\kappa/4$ and set $b_0=\lfloor\delta n\rfloor$.
Split off the first $b_0$ letters of each run, or all of it if shorter.
Call the nonempty remainders *selected*. Their total length $W$ in one
half satisfies

$$
W\ge n-s-(s+1)b_0.
$$

Index the pieces in the first half by $\tau=[a,b)$. Let $B_\tau$ be the
intercept shared with $[n+a,n+b)$. This also works at a mismatch since
both intercepts are 1. The number of pieces is bounded in terms of $s$.
Pass to a subsequence with the same ordered list of piece types. We have

$$
\begin{aligned}
\sum_\tau\log B_\tau &\le C+\mu n,\\
\log x_{2n}+\sum_\tau\log B_\tau
&\le 2\lambda n-C-E+\mu n+o(n)\\
&\le (2\lambda-\kappa)n+o(n).
\end{aligned} \tag{1}
$$

For each piece put $w_\tau=n-b$ and $Z_\tau=3^{w_\tau}B_\tau$.
Include $Z_*=x_{2n}$ of weight $w_*=0$. At every boundary $j$ of
the full partition, expansion from $j$ to $2n$ gives

$$
U_j=2^{D_{2n}} Z_*-
\sum_{[c,e),\,c\ge j}2^{D_c}3^{2n-e}B_{[c,e)}
=2^{D_j}3^{2n-j}x_j. \tag{2}
$$

The sum runs over actual occurrences in both halves. For a first-half
piece the summand is $2^{D_a}3^n Z_\tau$, and for its partner it is
$2^{D_{n+a}}Z_\tau$.

### 3. Fixed forms and a small 3-adic valuation

Use the powers $2^{D_c}$ at all piece boundaries, including $2n$, as a
fixed list of $\ell$ generators. Denote their monomials of nonnegative
total degree at most $d$ by $\mathcal P_d$, including 1. All these
objects are sequences indexed by the examples. We work over $\mathbb Q$
and identify sequences that agree eventually.

Pass once to a diagonal subsequence on which each fixed finite rational
linear combination of the sequences

$$
M,\qquad M3^{kn}Z_i
\quad(M\in\bigcup_d\mathcal P_d,\ k\ge0,\ i=\tau\ \text{or }*)
$$

is either eventually zero or eventually nonzero. There are countably many
tests. For each in turn retain an infinite subsequence with constant
zero/nonzero answer, then take the diagonal. Thus for a basis of any
fixed finite span no nonzero fixed linear relation between its members
can hold at infinitely many indices. This independence concerns
sequences. It makes no assertion of rational independence of integers
at one index.

Write $r_d=\dim\langle\mathcal P_d\rangle$. Since
$1\le r_d\le(d+1)^\ell$ and $r_d$ is nondecreasing,

$$
\limsup_{d\to\infty} r_{d-1}/r_d=1. \tag{3}
$$

Otherwise the dimensions would eventually grow exponentially.

For fixed $d$, every nonzero element $P$ of this span satisfies

$$
v_3(P)=o(n). \tag{4}
$$

Clear its fixed denominator. Take a basis from the monomials, whose
values are powers of 2 with log size $O_d(n)$. At infinity and 2 use
coordinates, so the product at these places is 1. At 3 replace one
coordinate with nonzero coefficient in $P$ by $P$, retaining all the
others. The forms are independent and the remaining coordinates are
3-adic units. If $v_3(P)$ were at least a fixed positive multiple of
$n$ infinitely often, the Subspace Theorem would contradict the basis
property. The fixed denominator changes the valuation by a constant.

Here is where the initial part of each run is used. For a selected
$[a,b)$ put $X=x_a$, $Y=x_{n+a}$. The preceding $b_0$ letters agree. Subtraction along those letters
gives $2^u(X-Y)=3^{b_0}(x_{a-b_0}-x_{n+a-b_0})$, where $u$ is their
letter sum. Hence $3^{b_0}\mid X-Y$. Also $3\nmid X$, by the preceding odd step,
and $X\ne Y$ by distinctness. If $PX+QY=0$ as sequences with $P,Q$
in $\langle\mathcal P_d\rangle$, clear fixed denominators and write
$(P+Q)X=Q(X-Y)$. Then $3^{b_0}\mid P+Q$. By (4), $P+Q=0$ as a
sequence, and hence $P=Q=0$.

### 4. Two independent rows per monomial at each threshold

Fix $d\ge2$. Use the following basic rows, with the indicated lower
bounds on their 3-adic valuations as weights,

$$
M3^{kn}Z_i,\qquad M\in\mathcal P_d,\quad 0\le k\le d,\qquad
\operatorname{wt}=kn+w_i.
$$

Scan in increasing weight, retaining a row when independent of those
already retained. This gives a basis $\mathcal B$ with at most $r_d$
rows for each $(i,k)$. Use its integer values for the coordinate vector.
Order ties consistently. The order is fixed by the layers $k$ and the
piece order.

Take a basis $\mathcal M$ from $\mathcal P_{d-1}$. For every selected
$[a,b)$, every $1\le q\le d-1$ and every $M\in\mathcal M$, add two
candidates

$$
\begin{aligned}
M3^{(q-1)n}U_a &=M2^{D_a}3^{(q+1)n-a}x_a,\\
M3^{qn}U_{n+a} &=M2^{D_{n+a}}3^{(q+1)n-a}x_{n+a}.
\end{aligned} \tag{5}
$$

Both receive weight $(q+1)n-a$. By (2), both expand into basic rows,
as the degree increases by at most one and the layer stays in $[0,d]$.
For each basic row, membership in the span of $\mathcal B$ means a
rational linear combination with coefficients independent of $n$.
Thus (5) gives **fixed rational linear forms** on $\mathcal B$.
All such expressions are valid at every sufficiently late index since
there are only finitely many at fixed $d$.

Scan $\mathcal B$ and (5) together in decreasing weight, keeping
independent rows to obtain a basis $\mathcal C$. Again the order is
fixed by layers and boundary order, with fixed tie breaking.
For a positive integer $t$ count basis rows of weight at least $t$.
The count for $\mathcal C$ is the rank of all candidates at or above
$t$, so is at least the count for $\mathcal B$.

Now fix one selected piece and one $q$. For each integer threshold

$$
(q+1)n-b<t\le(q+1)n-a \tag{6}
$$

the gain in this count is at least $2r_{d-1}$.

* Every row (5) for this piece and $q$ has weight at least $t$.
  In its expansion **every** basic row has weight below $t$.
  Indeed the first summands from the two suffixes have weight
  $(q+1)n-b$, later summands have smaller weight, and the endpoint
  terms have weights $(q-1)n$ and $qn$. By the increasing scan,
  the rows in (5) belong to the span of the part of $\mathcal B$
  below $t$, disjoint from the span of its part at or above $t$.
* These $2r_{d-1}$ rows are independent. A fixed rational relation,
  after cancelling the common power of 3, reads $PX+QY=0$ with
  $P=2^{D_a}\sum_{M\in\mathcal M}c_M M$ and
  $Q=2^{D_{n+a}}\sum_{M\in\mathcal M}e_M M$.
  Both are in $\langle\mathcal P_d\rangle$. Section 3 forces both
  to vanish. Cancelling the powers of 2 and using independence of
  $\mathcal M$ makes every coefficient zero.

For fixed $q$, (6) reverses disjoint pieces within $(qn,(q+1)n]$.
The layers for distinct $q$ are disjoint. Each nonnegative integer
weight contributes once to the count for each positive threshold up to
that weight. Summing over thresholds gives

$$
\sum_{c\in\mathcal C}\operatorname{wt}(c)
-\sum_{b\in\mathcal B}\operatorname{wt}(b)
\ge 2(d-1)r_{d-1}W. \tag{7}
$$

In particular the argument never needs joint independence of the
extra rows from different thresholds.

### 5. The product inequality

Use $\mathcal B$ as coordinates at infinity and 2 and the forms
$\mathcal C$ at 3. For each basic row the factor from $M$ cancels
between infinity and 2. The remaining product is at most 3 to the
power of its weight times $B_\tau$ or $x_{2n}$, respectively. At 3
each form contributes at most 3 to the negative of its weight.
By (1) and (7) the log of the full product is at most

$$
(d+1)r_d\big((2\lambda-\kappa)n+o(n)\big)
-2\lambda(d-1)r_{d-1} W.
$$

By (3) choose a single $d$ with
$2\lambda(1-(d-1)r_{d-1}/((d+1)r_d))<\kappa/4$.
As $W/n\ge1-(s+1)\delta-s/n$, the last display divided by
$(d+1)r_d n$ is at most $-\kappa/2+o(1)$.
The vector of basic coordinates has log maximum norm $O_d(n)$.
The Subspace Theorem now forces a fixed nontrivial rational relation
on infinitely many indices, contrary to the construction of $\mathcal B$.
This proves finiteness.

## Remarks

The proof needs $s$ fixed before taking subsequences and choosing a
dimension. It leaves open whether there are any exceptions and says
nothing about a divergent orbit. Novelty undetermined.

The raw cycles for $3x+d$ with $d=5,7,13,61$ in the
[control fixtures](../../convergence/results/baseline-obligation-transfer-controls/cycle_fixtures.json)
are consistent with this conclusion. Finiteness permits individual
cycles at every fixed parameter. Also (2) uses the $3x+1$ intercepts.
For a varying additive parameter the intercepts would acquire a factor
$d$ and the estimate for the minimum would involve $L/d$. The proof
gives no uniform exclusion across parameters.
