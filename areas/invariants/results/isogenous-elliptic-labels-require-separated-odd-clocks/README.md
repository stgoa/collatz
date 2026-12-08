---
id: isogenous-elliptic-labels-require-separated-odd-clocks
kind: result
title: Isogenous elliptic labels require separated odd clocks at large sites
status: written
claim: >
  Fix a positive odd b and a nonconstant rational function J of degree d,
  with primitive coefficient height H(J). If positive odd integers x and y
  are t >= 1 odd-only 3x+b steps apart and their finite J-values are
  j-invariants of geometrically isogenous elliptic curves, then
  log max(x,y) <= C(d,b) (t + log(2H(J))) with an effectively computable
  constant. For a given J and b all one-step exceptions can be enumerated.
authors:
  - OpenAI Codex (GPT-6, directed by Santiago Armstrong)
created: 2026-12-08
certificates: [check_isogeny_returns.py]
evidence: [check_isogeny_returns.json]
tags: [elliptic-curves, isogenies, odd-orbits, heights]
depends_on: []
assumes:
  - pazuki-2019-isogenous-j-heights
  - rational-isogeny-degrees-and-cm-values
---

# Isogenous elliptic labels require separated odd clocks at large sites

## Statement

Fix a positive odd integer $b$. Use the odd-only map
$S_b(n)=(3n+b)/2^{v_2(3n+b)}$ without absorption. Write a nonconstant
$J=P/Q\in\mathbb Q(z)$ in coprime integer polynomials whose combined
coefficient list has gcd one. Let $d=\max(\deg P,\deg Q)$ and let $H$
be the largest absolute coefficient. At a site where $J$ is finite,
its label is the geometric isomorphism class of elliptic curves with that
$j$-invariant.

Suppose $y=S_b^t(x)$, with $x$ a positive odd integer and $t\ge1$.
If the two endpoint labels are defined and isogenous over
$\overline{\mathbb Q}$, then, with natural logarithms,

$$
\log\max(x,y)\le C_{d,b}\bigl(t+\log(2H)\bigr).
$$

The constant is effective and uniform in the coefficients of $J$.
In particular, for fixed $J,b$ one can compute the entire finite set
of one-step pairs with isogenous labels.

## Proof

**Heights of the labels.** Write $h(u/v)=\log\max(|u|,|v|)$ in lowest
terms. For every positive integer $n$ with $Q(n)\ne0$,

$$
|h(J(n))-d\log n|\le c_d\log(2H). \tag{1}
$$

Indeed, the larger of $|P(n)|,|Q(n)|$ is at most $(d+1)Hn^d$ and
is at least $n^d/2$ for $n>2(d+1)H$, by taking a degree-$d$
polynomial. The gcd of the values divides the nonzero resultant of
$P,Q$, whose Sylvester determinant has absolute value at most
$(2d)!\,H^{2d}$. For smaller $n$, use $h(J(n))\ge0$ for the
lower bound. These estimates give a computable $c_d$.

For two non-CM rational elliptic curves in the same geometric isogeny
class, their geometric homomorphisms form a free abelian group of rank
one. A generator has cyclic kernel, since a noncyclic kernel contains
the full group of points of order dividing some prime and the
homomorphism then factors through multiplication by that prime. Galois
acts on the generator by sign, so its kernel defines a rational cyclic
isogeny from the source to a quotient with the target's $j$-invariant.
Mazur–Kenku bounds the cyclic degree $N$ by 163, including $N=1$.
Pazuki's Theorem 1.1(1) gives
$|h(j_1)-h(j_2)|\le9.204+12\log N$. In the CM case both labels belong
to the explicit finite list of rational CM values. Consequently (1)
gives $|\log x-\log y|\ll_d\log(2H)$ in either case. In the CM case
(1) already gives $\log\max(x,y)\ll_d\log(2H)$.
[Rational isogeny degrees and CM values](../../../../sources/rational-isogeny-degrees-and-cm-values.md).
[Pazuki's isogeny height bound](../../../../sources/pazuki-2019-isogenous-j-heights.md).

**The affine word.** Put $x_i=S_b^i(x)$ and let $E$ be the sum of
its first $t$ division exponents. Multiplication of the actual step
identities gives

$$
2^E=\frac{x}{y}\prod_{i=0}^{t-1}(3+b/x_i)
   \le \frac{x}{y}(3+b)^t.
$$

Thus $E\ll_{d,b} t+\log(2H)$. This word acts by
$F(z)=(3^t z+C)/2^E$, with
$0<C\le b\,t\,3^{t-1}2^E$, by composing the steps. Its coefficients
after clearing the denominator therefore have logarithmic size
$O_b(t+E)$.

**A nonzero equation for the initial site.** Let $\Phi_N$ be the
classical modular polynomial for cyclic $N$-isogenies, with
$\Phi_1(U,V)=U-V$. For every $N\ge1$,
$\Phi_N(J(z),J(F(z)))$ is a nonzero rational function. Otherwise,
start at any rational $z_0$ different from the fixed point of $F$.
The iterates $F^i(z_0)$ are distinct because $3^t/2^E$ is positive
and different from one. After discarding all iterates up to the last
pole encountered, the identity would put all remaining rational labels
in one geometric isogeny class. Each such class has only finitely many
rational labels. For CM this follows from the finite list above. For
non-CM it follows from the degree bound and the finitely many subgroups
of each allowed order on one fixed source. Infinitely many of the
iterates would therefore belong to one fiber of $J$, whereas every
fiber has size at most $d$. This argument uses the rational affine
iterates only to rule out a polynomial identity.

For the actual non-CM endpoints, take the cyclic degree $N$ above.
Clear denominators in this modular equation. In particular
$2^{Ed}P(F(z))$ and $2^{Ed}Q(F(z))$ are integer polynomials of
degree at most $d$. By the binomial theorem their coefficients have
logarithmic size $O_{d,b}(t+E+\log(2H))$. Substitution in any of the
finitely many $\Phi_N$, and multiplication by the corresponding powers
of the two denominators, gives a nonzero integer polynomial vanishing
at $x$ with the same logarithmic coefficient bound. All constants can
be computed from $d,b$ and the finite list of modular polynomials.
The Cauchy root bound now gives
$\log x\ll_{d,b} t+\log(2H)$. The endpoint height comparison gives
the same bound for $y$.

For $t=1$ the proof gives a direct enumeration. In the non-CM case
range over the bounded exponents $E$ and allowed degrees $N$,
compute the integer roots of the cleared equations, and keep the
positive odd starts with exact exponent $E$ and defined endpoint
labels. In the CM case solve $J(x)=j$ for the rational CM list,
compute $S_b(x)$, and retain the pairs whose two CM orders lie in the
same imaginary quadratic field.

## Certificates

[The certificate](check_isogeny_returns.py) verifies the affine specialization and the Cauchy inequality using exact rational arithmetic. It runs over every odd start from 1 through 127, the first eight odd clocks and the five offsets $b=1,5,7,13,61$. Its [receipt](check_isogeny_returns.json) records the level-one and level-two returns. The checker also compares the level-two modular polynomial with the rational quotient by $(0,0)$ on 54 nonsingular models.

For example the quotient of $Y^2=X^3+3X^2+X$ by this point has model $Y^2=X^3-6X^2+5X$. Their respective $j$-invariants are $55296/5$ and $148176/25$. The linear function $J(z)=(-64152z+468936)/25$ takes these values at 3 and 5, a genuine odd-only $3x+1$ step. Thus a positive pair with different isogenous labels actually occurs. [Classical modular polynomial coefficients](https://math.mit.edu/~drew/ClassicalModPolys.html)

## Remarks

The proof applies to $b=1,5,7,13,61$. Each map has the actual
fixed point $b$, since $3b+b=4b$. For $b=7$, $5$ and $11$
form a two-cycle, so each defined label repeats at distance two there.
The bound permits these returns. It restricts elliptic constructions
that compare the same nonconstant rational $j$-function at two
individual odd sites. Families depending on an entire word or on
further orbit data fall outside its hypotheses.
