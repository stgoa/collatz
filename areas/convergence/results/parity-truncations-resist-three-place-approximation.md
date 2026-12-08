---
id: parity-truncations-resist-three-place-approximation
kind: result
title: Parity truncations resist three-place Diophantine approximation
status: written
claim: >
  For a fixed nonrepeating positive odd 3x+1 orbit with odd states x_j,
  encode each single inverse-parity truncation by any fixed nondegenerate
  rational map from the projective line to projective n-space of degree d.
  For any fixed independent local linear forms at the real, binary and
  ternary places, their product on primitive coordinates is bounded below
  by a positive constant times x_j^(d-n) for all sufficiently large j.
  A constant lower bound also holds on symbolic words with a convergent
  real series, and for tuples of finitely many cuts with separated real
  tail sizes and increasing gaps, including square-root log growth.
authors:
  - OpenAI Codex research sessions (GPT-6, directed by Santiago Armstrong)
created: 2026-12-08
tags: [convergence, parity, diophantine-approximation, record-heights]
---

# Parity truncations resist three-place Diophantine approximation

## Statement

Write $x_0=b$ for a positive odd integer and follow the odd-only $3x+1$
map $x_{j+1}=(3x_j+1)/2^{e_j}$, $e_j=v_2(3x_j+1)$. Suppose this one
orbit has no repeated state. Let $D_j=\sum_{i<j}e_i$, $s_j=2^{D_j}/3^j$.
Its signed inverse-parity sum truncated after $j$ odd departures is
$$
 z_j=P_j/Q_j=-\tfrac13\sum_{i<j}s_i,\qquad Q_j=3^j.
$$
A fixed rational projective encoding of degree $d$ consists of linearly
independent homogeneous polynomials $F_0,\ldots,F_n$ over the rationals,
all of degree $d$, with no common projective zero. Here $1\le n\le d$.
Clear their coefficient denominators. Evaluate the forms at $(P_j,Q_j)$
and divide the resulting vector by its coordinate gcd to obtain $V_j$.

At each place $v=\infty,2,3$, fix $n+1$ independent linear forms
$\ell_{vi}$ on the output coordinates over the corresponding local field.
Use $|p|_p=1/p$. For all sufficiently large $j$,
$$
 \prod_{v=\infty,2,3}\prod_{i=0}^n |\ell_{vi}(V_j)|_v
       \ \gg\ x_j^{d-n} A_j^{n(n+1)/2},\qquad
 A_j=\frac{\sum_{i\ge j}s_i}{3s_j}\ge1.                              \tag{1}
$$
The constant depends on the fixed seed, encoding and forms. This is the
product on primitive coordinates. A Subspace Theorem argument would
require this product to fall below a fixed negative power of their
height. A finite initial set of exact incidences with the chosen
hyperplanes is allowed. [Usual small-product hypothesis](../../../sources/schlickewei-1976-p-adic-subspace-theorem.md)

The constant lower bound holds more generally if $D_0=0$,
$D_{j+1}-D_j\ge1$ and $\sum_j s_j<\infty$, without identifying the
infinite symbolic word with any positive integer. The estimates below
follow from the prefix identities and polynomial algebra.

There is also a bound for several cuts of the same word. Fix $m\ge1$
and take $i_1<\cdots<i_m$ along a sequence with $i_1\to\infty$ and each
successive index gap tending to infinity. Write $\rho_i=z_i-L>0$ for the
remaining real tail. If $\rho_{i_{a+1}}/\rho_{i_a}\to0$ for each $a$,
then every fixed independent local basis of forms on the direct coordinates
$[1:z_{i_1}:\cdots:z_{i_m}]$ has three-place product on primitive
coordinates at least a positive constant times $\prod_{a=1}^m A_{i_a}$.
The cuts may depend on the word.

## Proof

### The size of the three errors

The numerator $P_j=-\sum_{i<j}3^{j-1-i}2^{D_i}$ is a unit modulo three
for $j\ge1$, so the displayed denominator is reduced. The odd recurrence
gives $b-z_j=s_j x_j=b\prod_{i<j}(1+1/(3x_i))$.

Here is an elementary proof that $\sum_i1/x_i$ is finite on a
nonrepeating positive orbit. Its shortcut trajectory, which combines an
odd departure with the next halving, is also nonrepeating. In a dyadic
interval $[H,2H)$ with $H=2^k$, the $k$ shortcut parity bits give one
word per residue modulo $2^k$. Lifting a starting residue by $2^i$
changes its $i$-th endpoint by the odd number $3^{s}$ when the prefix
has $s$ odd departures. Hence words with more than $3k/5$ ones account
for $O(H^{H_2(3/5)})$ inputs by the binomial tail, with $H_2$ binary
entropy in bits. The remaining inputs have endpoint at most
$2H\,3^{3k/5}/2^k+(3/2)^k$. The last term bounds the additive
shortcut error by induction. Along one nonrepeating orbit, advancing
$k$ steps is injective. Thus that orbit meets the interval at most
$O(H^\theta)$ times, where
$\theta=\max(H_2(3/5),(3/5)\log_2 3,\log_2(3/2))<1$.
Summing the reciprocals over intervals proves the assertion. An earlier
interval bound for Collatz trajectories also implies this summability.
[García and Tal, equation (6)](https://matwbn.icm.edu.pl/ksiazki/aa/aa90/aa9033.pdf#page=5)

It follows from the product for $b-z_j$ that the real limit
$L=-\sum_i s_i/3$ exists, is negative, and $b-z_j\asymp_b1$.
For a symbolic word use the assumed real convergence and write
$\beta$ for the binary sum of the same series. The first omitted term
has strictly smaller binary valuation than all later terms. On the
native orbit $\beta=b$ by $b-z_j=s_j x_j$ with $x_j$ odd.

In the finite coordinate at the real and binary places and the reciprocal
coordinate at the ternary place, the errors are
$$
 \delta_\infty=|z_j-L|,\qquad
 \delta_2=|z_j-\beta|_2=2^{-D_j},\qquad
 \delta_3=|Q_j/P_j|_3=1/Q_j.
$$
Their exact product satisfies
$$
 Q_j^2\delta_\infty\delta_2\delta_3=A_j
   =\sum_{k\ge0}\frac{2^{D_{j+k}-D_j}}{3^{k+1}}
   \ \ge\ \sum_{k\ge0}\frac{2^k}{3^{k+1}}=1.                         \tag{2}
$$
On the native orbit $Q_j\delta_2=x_j/(b-z_j)\asymp_b x_j$.
The first omitted term gives $Q_j\delta_\infty\ge2^{D_j}/3\gg_b x_j$,
since $D_j\ge j$ and $x_j+1\le(3/2)^j(b+1)$. Also $Q_j\gg_b x_j$.

### Fixed rational changes of coordinates

Put $k=n+1$, $N=n(n+1)/2$ and $f_i(z)=F_i(z,1)$.
Pulling the local linear forms back to the line gives a basis of the
span of the $f_i$ at each place. Let $m_v$ be the sum of its local
orders of vanishing at $L,\beta,\infty$, respectively, using
$u^df_i(1/u)$ at infinity on the source line. A nonzero polynomial
near a fixed root is the power given by its order times a local unit.
The $z_j$ are strictly decreasing in the real field and hence visit
each exact root only finitely often. Evaluation on unnormalized
integer coordinates gives, for large $j$,
$$
      \prod_{v,i}|\ell_{vi}(F(P_j,Q_j))|_v
          \gg Q_j^{kd}\delta_\infty^{m_\infty}
                      \delta_2^{m_2}\delta_3^{m_3}.                  \tag{3}
$$
Here $Q_j$ is a binary unit and $P_j$ a ternary unit. Passing to
primitive coordinates changes this product only by bounded factors.
Indeed the dehomogenized integer forms in either chart have no common
root, so a polynomial Bézout identity gives a nonzero integer in their
ideal in each chart. Homogenizing those identities shows that the gcd
of the evaluations divides a fixed integer for all coprime $P_j,Q_j$.

For the symbolic assertion a degree count suffices. Choose a basis
of the rational polynomial space with increasing degrees
$h_0<\cdots<h_n$ and put $h=\sum_i h_i$. For a basis adapted to the
order of vanishing at any finite point, its increasing orders
$a_0<\cdots<a_n$ satisfy $a_i\le h_i$. Indeed the subspace vanishing
to order at least $a_i$ meets the subspace of degree at most $h_i$
nontrivially by their dimensions. An arbitrary basis has order sum
at most $\sum_i a_i$, by counting the independent elements in each
order filtration. At infinity the adapted orders are $d-h_i$ in reverse
order. Thus $m_\infty,m_2\le h$ and $m_3\le kd-h$. All three errors
tend to zero. Bound (3) below by
$Q_j^h(\delta_\infty\delta_2)^h=A_j^h\ge1$.

For (1) use the distinct native centers $L<0<b$ and infinity.
The Wronskian $W(z)=\det(f_i^{(t)}(z))_{0\le i,t\le n}$ is a nonzero
rational polynomial, as its leading term in a degree-adapted basis has
a nonzero Vandermonde factor. A change of basis multiplies $W$ by a
nonzero constant. At a finite center $c$, every term in its determinant
shows $m_v\le N+\operatorname{ord}_c W$. In the reciprocal chart its
Wronskian is $(-1)^N u^D W(1/u)$ with $D=kd-2N=k(d-n)$, by the
product and chain rules in the derivative determinant. Thus the orders
$r_\infty,r_2,r_3$ of these Wronskians at the three centers sum to at
most $D$, and $m_v\le N+r_v$ at each place. The rational point $b$ has
the same root multiplicity over the binary field as over the reals.
In the degree-adapted basis $\deg W=h-N$, so $r_3=kd-h-N$.
Basepoint freeness gives $h_n=d$. Since $h_i\ge i$,
$r_3\le n(d-n)$.

Factoring the lower bound (3) using these orders gives
$$
  \gg A_j^N Q_j^{D-\sum r_v}\prod_v (Q_j\delta_v)^{r_v}.
$$
The ternary factor $Q_j\delta_3$ equals one. The other two factors and
$Q_j$ are $\gg_b x_j$, giving exponent $D-r_3\ge d-n$, as claimed.
This is the degree calculation for a linear series on the projective line.
[Classical Wronskian and Plücker formulas](https://www.numdam.org/articles/10.24033/asens.1465/)

### Cuts at separated real tail sizes

At the real place use the coordinate functions $1,z_{i_1}-L,\ldots,
z_{i_m}-L$ in order of decreasing absolute size. At the binary place use
$1,z_{i_1}-\beta,\ldots,z_{i_m}-\beta$. At the ternary place the order
is $z_{i_m},\ldots,z_{i_1},1$. In each list the ratio of each successive
absolute size to its predecessor tends to zero. For the finite places
this follows from the exact binary and ternary errors and
$D_{i_{a+1}}-D_{i_a}\ge i_{a+1}-i_a$.

In any fixed linear combination the first term with nonzero coefficient
dominates. For an invertible matrix of forms, the first $t$ columns
have rank $t$. Thus at least $t$ rows start in those columns for each
$t$, and the product of all the forms is bounded below by a constant
times the product of the listed sizes. Multiplying over places gives
$\prod_a (\rho_{i_a}2^{-D_{i_a}}3^{i_a})=\prod_a A_{i_a}$.
Clearing the denominators by $3^{i_m}$ leaves the vector primitive,
since its first coordinate is that power of three and its last is a
ternary unit. This common factor has product of absolute values one
over the three places, preserving the bound.

## Remarks

To test the record scale, fix $c>0$ and take positive successive
differences with $D_j=\lfloor j\log_2 3-c\sqrt j/\ln2\rfloor$ for
all sufficiently large $j$. Such a sequence can start at $D_0=0$
because the prescribed values eventually exceed $j$ and their successive
differences are positive. It gives $s_j\asymp e^{-c\sqrt j}$, so the
real sum converges while its formal forward multiplier is of order
$e^{c\sqrt j}$. The ordinary duration for $j$ odd-to-odd transitions is
$j+D_j$. Each finite word occurs on positive integers by the residue
calculation above. The symbolic assertion treats the whole word without
an integrality assumption on its infinite binary realization.

For those same words $\rho_i\asymp\sqrt i\,e^{-c\sqrt i}$ by integral
comparison. The multiple-cut bound therefore applies at
$i_a=\lfloor\lambda_a j\rfloor$ for any fixed
$0<\lambda_1<\cdots<\lambda_m$. For example, $i_1=j$, $i_2=4j$ samples
formal multipliers of orders $e^{c\sqrt j}$ and $e^{2c\sqrt j}$.
It applies at the same cuts on a hypothetical positive orbit with
$x_i\asymp e^{c\sqrt i}$, since then $s_i\asymp_b1/x_i$.

Two consecutive truncations supply one extra datum $U=2^{D_j}$ via
$P_{j+1}=3P_j-U$. On the primitive triple $(Q_j,P_j,U)$ take coordinate
forms $Q,U$ at each place. Complete the real basis by $P-LQ-\alpha U$
and the other two by $P-bQ+\beta_vU$. Direct substitution now gives
the product $|A_j-\alpha|\,|x_j-\beta_2|_2\,|x_j-\beta_3|_3$.
Applying a classical Subspace Theorem would require algebraic local
coefficients. The identity itself does not assume that $L$ is algebraic.

For instance, the continuation predicting only valuations one uses
$\alpha=1$, $\beta_2=\beta_3=-1$. Write $m=v_2(x_j+1)-1$. Exactly $m$
successive valuations are one, since then $x+1$ is multiplied by $3/2$.
The next valuation is at least two. From
$A_j=(1+2^{e_j}A_{j+1})/3$ one obtains
$A_j-1=(2/3)^m(A_{j+m}-1)$ with $A_{j+m}-1\ge2/3$.
The product is at least $3^{-(m+1+v_3(x_j+1))}\ge
(x_j+1)^{-\log_2 3}$ by divisibility of $x_j+1$. Thus even this
two-truncation choice misses a fixed negative power of its height,
which is $\asymp_b3^j$ since $P_j/Q_j\to L$ and $U/Q_j=s_j\to0$,
on any dates with $\ln x_j=o(j)$, which include growth of order
$e^{c\sqrt j}$.

For the stopped-path question, the missing bound concerns the record
time on a shared positive integer trajectory. These inequalities identify
a Diophantine test that cannot supply it. Other pairs of stopping times,
additional primes and radical bounds require different estimates. The
largest site probability at the square-root cutoff and square-log clock
remains open. Novelty beyond the cited comparisons is undetermined.
[Shared-trajectory clocks](gaussian-clock-bounds-new-high-visits-after-descent/README.md) ·
[Earlier example on the real parity sum](aperiodic-parity-series-with-integer-real-limit/README.md) ·
[López–Stoll parity series](../../../sources/lopez-stoll-2021-real-parity-series.md)
