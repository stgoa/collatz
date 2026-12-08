---
id: perfect-powers-two-odd-steps-apart
kind: result
title: Radicals two odd steps after a perfect power
status: written
claim: >
  Assuming truncated Vojta for rational points, each fixed integer m at
  least two and epsilon>0 admit a constant c>0 such that every positive
  odd x=P^m satisfies rad(x S^2(x)) >= c x^(1-epsilon) for the
  accelerated 3x+1 map. Only finitely many positive odd perfect powers
  have another perfect power as their second odd iterate, even when
  both exponents vary. The final finite set is not determined.
authors:
  - OpenAI Codex research sessions (GPT-6, directed by Santiago Armstrong)
created: 2026-12-08
assumes: [alpoge-2026-announced-rational-truncated-vojta, alpoge-2026-announced-rational-abc]
certificates: [check_power_pairs.py]
evidence: [check_power_pairs.json]
tags: [convergence, vojta, abc, radical, perfect-powers, odd-clock]
---

# Radicals two odd steps after a perfect power

## Statement

Let $S(x)=(3x+1)/2^{v_2(3x+1)}$ on positive odd integers. Write
$\operatorname{rad}(n)$ for the product of the distinct primes dividing
$n$, with $\operatorname{rad}(1)=1$. Assume the rational-point
truncated Vojta inequality. For each integer $m\ge2$ and $\epsilon>0$,
every positive odd $x=P^m$ satisfies, with $z=S^2(x)$,
\[
  \operatorname{rad}(xz)\gg_{m,\epsilon} x^{1-\epsilon},
  \qquad \operatorname{rad}(z)\gg_{m,\epsilon}x^{1-1/m-\epsilon}.
\]
There are only finitely many odd perfect powers $x$ for which $S^2(x)$
is also a perfect power, allowing **both exponents to vary**. Throughout,
one is included as a perfect power, the middle odd state is arbitrary and both division counts are unrestricted.

## Proof

### Four lines and their exceptional curves

Set $y=S(x)$, $A=2^{v_2(3x+1)}$ and $B=2^{v_2(3y+1)}$. The two
true steps give $3x+1=Ay$ and $9x+A+3=ABz$. In $\mathbb P^2$ take
the four lines $X=0$, $Y=0$, $Z=0$, $X+Y+Z=0$ as a reduced divisor
$D$. No three meet, and $K+D$ has the class of a line. A hyperplane
also supplies the big divisor for Vojta. The point $[9x:A:3]$ has
primitive positive coordinates and projective logarithmic height
$\log(9x)$ since $A\le3x+1$. Away from $2,3,\infty$ a prime
contributes to the truncated conductor only if it divides $xz$,
and contributes at most $\log p$ altogether. Vojta therefore gives
\[
  (1-\epsilon)\log(9x)\le\log\operatorname{rad}(xz)+O_\epsilon(1)
\]
off a fixed proper closed subset of the plane. It remains to treat
the finitely many curves and points in that subset.

In its affine chart pull back the exceptional set by
$(P,A)\mapsto[9P^m:A:3]$, a finite dominant map to that chart.
On a component with $A=A_0$ constant, divide
$9x+(A_0+3)=A_0Bz$ by $\gcd(9x,A_0+3)\le A_0+3$. Rational abc, with
exponent chosen to give $\theta=1-\epsilon$ for $0<\epsilon<1$,
gives $x^\theta\ll_{A_0,\epsilon}\operatorname{rad}(xz)$.
The rational-point Vojta assumption includes this qualitative abc bound
by applying it to $\mathbb P^1$ with the three points $0,1,\infty$.

Suppose instead that a component with nonconstant $A$ contains
infinitely many distinct orbit points. We may take a geometrically
irreducible curve over $\mathbb Q$ given by a primitive irreducible
polynomial $H(P,A)$ with integer coefficients. A component that is
not geometrically irreducible has its rational points in the finite
intersections of its distinct geometric conjugates. On our component
each fibre of $A$ is finite, so $A$ takes unbounded integer values.
Since $H(P,A)=0$ and $A\mid 3P^m+1$, we have
\[
  A\mid H(P,0),\qquad A\mid 3P^m+1
\]
at every one of these points. Bézout's polynomial identity would bound
$A$ by a fixed nonzero integer if $H(T,0)$ and $3T^m+1$ were
coprime. The former is not identically zero, since $H$ is irreducible
and its component has nonconstant $A$. The latter is irreducible over
$\mathbb Q$ because its reciprocal $T^m+3$ is Eisenstein at $3$.
Hence $H(T,0)$ vanishes at all $m$ distinct roots of $3T^m+1$.

On the smooth projective completion of the normalization, at least $m$
distinct geometric points lie above these $m$ distinct affine points
with $A=0$. The nonconstant function $A$ has at least one pole as
well. All are omitted by the normalized affine curve with coordinates
$P,A,A^{-1}$. Thus its reduced boundary $D'$ has at least three
geometric points. Outside finitely many singular image points the
rational orbit points lift to rational points of this normalization.
Their coordinates $P,A,A^{-1}$ are integral away from $2$. The finite
normalization map preserves this integrality after enlarging the set
of primes by a fixed finite amount: choose integral equations for
finitely many generators of the normalized ring and clear their
coefficient denominators. Consequently the lifted rational points
are integral away from a fixed finite set of places for the boundary $D'$.

For completeness the same Vojta hypothesis on this smooth curve gives
the needed integral-point finiteness. The divisor $K+D'$ has positive
degree since $\#D'\ge3$. Use it also as the big divisor, with error
coefficient $1/2$. Outside the fixed places the truncated counting
function is zero for the integral lifts (enlarge the places to
include bad reduction). Vojta bounds $h_{K+D'}$ off a finite
exceptional set. A positive-degree height on a projective curve has
only finitely many rational points of bounded height. This contradicts
the assumed infinite set. This is the usual curve argument for
Siegel's integral-point conclusion. The fixed-power radical bound
now follows on all exceptional components as well. Its second
inequality uses $\operatorname{rad}(x)\le x^{1/m}$.

In particular for any fixed $m,n$ with $1/m+1/n<1$, both
$x=P^m$ and $z=Q^n$ force $x$ bounded since $z\le16x$ and
$\operatorname{rad}(xz)\le P Q$. To handle the union over all
exponents one needs uniformity. The elementary calculation below
leaves only the single fixed signature $(3,2)$ for Vojta to settle.

### What rational abc gives uniformly in the exponents

Write $A=2^{v_2(3x+1)}$, $B=2^{v_2(3y+1)}$. Suppose
$x=uP^m$, $z=vQ^n$, where $m,n\ge2$ and $u,v,P,Q$ are positive
integers. Set $U=\operatorname{rad}(u)$ and $V=\operatorname{rad}(v)$,
with $\operatorname{rad}(1)=1$. Use any rational abc bound
$c^\theta\le K^\theta\operatorname{rad}(abc)$ on positive coprime
triples $a+b=c$, with $0<\theta<1$, $K\ge1$. Put
$\alpha=1-\theta$, $C=60K$. Two estimates retain both division counts:
\[
 A\le CU x^{1/m+\alpha},\qquad
 x^\theta\le CUV x^{1/m+1/n} A^{1-1/n} B^{-1/n}.                 \tag{1}
\]
Indeed $3x+1=Ay$ gives
$(3x+1)^\theta\le6K\operatorname{rad}(x)y$. Multiply by $A$ and
use $\operatorname{rad}(x)\le U x^{1/m}$ and $3x+1\le4x$.

Eliminating $y$ gives $W=ABz=9x+(A+3)$. Let $g=\gcd(9x,A+3)$.
Apply abc after dividing the triple by $g$, bounding the radical of
$(A+3)/g$ by its size. This gives
\[
 W^\theta\le6K\,\operatorname{rad}(x)\operatorname{rad}(z)
                  (A+3)g^{\theta-1}
 \le15K\,\operatorname{rad}(x)\operatorname{rad}(z) A.
\]
Here $A\ge2$. Also $x\le W\le16x$, since $A\le3x+1$.
Substitute $\operatorname{rad}(z)\le V z^{1/n}\le
V(16x/(AB))^{1/n}$ to obtain (1).

Inserting the first bound in the second yields
\[
 x^{\lambda-(2-1/n)\alpha}B^{1/n}\le(CU)^{2-1/n}V,\qquad
 \lambda=1-\frac2m-\frac1n+\frac1{mn}.                            \tag{2}
\]
If $m\ge3$, $n\ge2$ and $(m,n)\ne(3,2)$, then $\lambda\ge1/9$.
It increases with both exponents, so it suffices to check $(3,3)$
and $(4,2)$. Choose $\alpha=1/36$. Equation (2) gives the single
bound $x\le((CU)^2V)^{18}$, independent of the exponents and the
sizes of $u,v$ apart from their radicals.

### Square sources and the boundary signature

For a pure odd square $x=P^2$, one has $A=4$ since $P^2\equiv1\bmod8$.
If $z=Q^n$ with $n\ge3$, (1) gives $x^{5/36}\le4C$. If $z=Q^2$,
then $Bz=3y+1\equiv1\bmod3$, so $3\nmid Q$ and $B=2^b$ with
$b$ even. Consequently $(2^{1+b/2}Q)^2-(3P)^2=7$. The two
positive odd factors are $1$ and $7$, giving $P=Q=1$. This last
fact is unconditional and is also covered by the notebook's
two-step squareclass result. Combining these cases with (2) gives
that for $x>(4C)^{36}$ only the signature $(3,2)$ can remain. If $z=1$, one may always choose $n=3$. Apply the fixed-power radical bound with $m=3$ and $0<\epsilon<1/6$ to the remaining signature. It bounds $x$ since $\operatorname{rad}(xz)\le x^{1/3}(16x)^{1/2}$. This proves the finiteness claim.

For $(m,n)=(3,2)$ the two inequalities in (1) become
\[
 (CUV)^{-2}B x^{1/3-2\alpha}
       \le A\le CU x^{1/3+\alpha}, \qquad
 B\le (CU)^3V^2 x^{3\alpha}.                                     \tag{3}
\]
With fixed $U,V$ we may take arbitrarily small $\alpha$, proving the
division estimates along any unbounded family. In particular both
$y$ and $z$ have size $x^{2/3+o(1)}$ on such a family.

## Certificates

For each $d=1,5,7,13,61$ the checker enumerates all 5,245 odd perfect powers $x$ from 1 through $10^8$. It takes two actual odd steps of $3x+d$ and tests the end for being a perfect power using two independent integer algorithms. On the native map the complete list in that range is $1\to1\to1$. On the $d=7$ control the complete list is $343\to259\to49$. All triples for the five maps appear in the receipt. This finite search gives a lower bound on the size of any further native example. [Checker](check_power_pairs.py) · [Exact triples](check_power_pairs.json)

## Remarks

The geometric input is the bounded-degree part of
$\mathtt{VojtaBothDegrees}$ in the archive's
$\mathtt{VojtaConjecture.lean}$, specialized to $\mathbb Q$-points.
For fixed normal-crossings $D$, big $L$, and $\epsilon>0$, it gives a
proper closed exceptional set outside which
$h_{K+D}\le N_{D,S}^{(1)}+\epsilon h_L+O(1)$. The local truncation
is applied to the whole divisor, so a prime meeting two of its
components counts once. The inspected file ends in an unfinished
Lean declaration. [Original conjecture](https://arxiv.org/abs/math/9806171)
· [Archive source and exact formulation](../../../../sources/alpoge-2026-announced-rational-truncated-vojta.md)

Ordinary rational abc supplies the inequalities for arbitrarily
small $\alpha$ with unspecified constants. The announced
`AbcInequalityRationals.lean` gives
$K_r=2^{2^{2^{12r+90}}}$ with $\theta=(r+1)/(r+2)$
and $\alpha=1/(r+2)$, so $r=34$ suffices for the common cutoff;
larger $r$ gives effective constants in (3) for smaller $\alpha$.
The final finiteness assertion uses the qualitative Vojta inequality.
[Alpöge's statements archive](https://alpo.ge/statements_only.tar.gz)

The same archive's `FourTermEquation.lean` concerns
$\sum_i c_i X_i^N=0$, with no vanishing two-term subsum, for
$N\ge7$, $N\ne8$. The two-step identity $9x+3+A=ABz$ does pass
its subsum test. Its application requires coefficients encoding the
parts of $x,z$ outside common $N$th powers. The rational abc
argument above already reaches unequal and smaller exponents.
This two-step result imposes no restriction on a cycle or
escaping orbit with occasional visits to powers. Positive $3x+7$
for example has the actual two-step pattern $343\to259\to49$.

The notebook's odd-square ascent result controls a following string
of division exponents, and its squareclass result characterizes
when $xS^2(x)$ is square. A search for the radical bound on every fixed
power source or the resulting two-step perfect-power finiteness found no matching result.
Priority remains undetermined. [Odd-square ascent](../sharp-ascent-length-after-an-odd-square/README.md) · [Two-step squareclass identity](../adjacent-equal-squarefree-labels-detect-one/README.md)
