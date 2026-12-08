---
id: residual-frey-conductors-near-odd-orbit-peaks
kind: result
title: Residual Frey conductors grow on odd steps and retain almost all height near peaks
status: written
claim: >
  For a positive odd 3x+b step x to y and an odd residual prime ell, the
  conductor of the full ell-torsion of V^2=U(U-3x)(U+b) away from 6b ell
  is the product of primes p outside 6b ell for which ell does not divide
  v_p(xy). For each fixed odd ell this conductor tends to infinity as x
  tends to infinity, unconditionally, and under rational abc it is at
  least x^((ell-2)/(ell-1)-o(1)). For ell >= 5 the representation is
  absolutely irreducible. Under abc its conductor retains almost all
  log(xy) on almost all edges in logarithmic record or cycle-peak windows
  for any one ell per window, and at least the smaller endpoint's log
  height up to a vanishing relative loss for edgewise choices of ell.
authors:
  - Codex arithmetic research (GPT-6, directed by Santiago Armstrong)
  - Codex structural research (GPT-6, directed by Santiago Armstrong)
created: 2026-12-08
depends_on: [prime-support-near-orbit-peaks, squarefree-height-along-odd-orbits]
assumes: [ribet-1990-frey-curves-and-residual-ramification, rational-isogeny-degrees-and-cm-values, siegel-1929-integral-points, granville-2007-squarefree-twists]
certificates: [check_frey_levels.py]
evidence: [check_frey_levels.json]
tags: [elliptic-curves, conductors, abc, odd-orbits]
---

# Residual Frey conductors grow on odd steps and retain almost all height near peaks

## Statement

Fix a positive odd integer $b$. For a positive odd $x$, let $a=v_2(3x+b)$,
$y=(3x+b)/2^a$ and $E_x: V^2=U(U-3x)(U+b)$. For an odd prime $\ell$,
let $N_\ell^*(x)$ be the part of the Artin conductor of the actual
two-dimensional Galois module $E_x[\ell]$ at primes outside $6b\ell$.
There is an unconditional identity

$$
N_\ell^*(x)=\prod_{\substack{p\mid xy,\ p\nmid 6b\ell\\
                                  \ell\nmid v_p(xy)}}p.                 \tag{1}
$$

**All odd steps.** For each fixed odd prime $\ell$, as $x\to\infty$
through all positive odd integers,

$$
N_\ell^*(x)\to\infty\quad\text{unconditionally},\qquad
N_\ell^*(x)\ge x^{(\ell-2)/(\ell-1)-o_{b,\ell}(1)}
\quad\text{under rational }abc.                                        \tag{2}
$$

For example at $\ell=5$ the exponent is $3/4$. For every $\ell\ge5$
the module $E_x[\ell]$ is absolutely irreducible, for every such $x$.
Thus every matching newform in a level-lowering argument has level
divisible by $N_\ell^*(x)$.

**Peak windows.**
Assume rational $abc$ for the window statements. Use $L$ consecutive
odd sites $x_1,\ldots,x_L=H$ ending at the maximum of a primitive cycle
of the unabsorbed map, or at a strict record $H\ge x_0^2$ of a trajectory
started at $x_0$. Here $k=\lceil\log_2(3+b)\rceil$ and
$L=1+\lfloor\lfloor\log_2 H\rfloor/(8k)\rfloor$. The edges counted
are $x_i\to x_{i+1}$ for $1\le i<L$. As $H\to\infty$, for every fixed
$\epsilon>0$ the following hold uniformly over these windows.

* For any one odd prime $\ell$, chosen after inspecting the window, all
  but $o_{b,\epsilon}(L)$ edges satisfy
  $\log N_\ell^*(x_i)\ge(1-\epsilon)\log(x_i x_{i+1})$.
  The exceptional count is uniform in $\ell$, and the exceptional edges
  may depend on $\ell$. Always $N_\ell^*(x_i)\le x_ix_{i+1}$.
* Outside a single set of $o_{b,\epsilon}(L)$ edges, **every** odd prime
  $\ell$ satisfies
  $\log N_\ell^*(x_i)\ge(1-\epsilon)\min(\log x_i,\log x_{i+1})$.
  Thus the choice of $\ell$ can change at each edge in this bound.

## Proof

**Local conductor.** Put $A=3x$. The displayed integral model has
$\Delta=16A^2b^2(A+b)^2$ and $c_4=16(A^2+Ab+b^2)$. Fix
$p\nmid6b\ell$. If $p\nmid xy$, the discriminant is a unit and the
representation is unramified. If $p\mid xy$, then exactly one of $A$
and $A+b=2^a y$ vanishes modulo $p$. In either case $c_4$ is a unit.
The model is minimal and has multiplicative reduction, with
$v_p(\Delta_{\min})=2v_p(xy)$.

After an unramified extension it is a Tate curve with parameter $q$ of
that valuation. Over the maximal unramified extension the $\ell$-torsion
is obtained by adjoining $q^{1/\ell}$, since the $\ell$th roots of
unity and the necessary unit roots are already present. The ramified
case has tame unipotent inertia with a one-dimensional fixed space and
conductor exponent one. Inertia acts trivially precisely when
$\ell\mid v_p(q)$, equivalently $\ell\mid v_p(xy)$ because $\ell$ is
odd. This proves (1) for the full module, including a potentially
nonsplit extension on inertia. [Ribet, Proposition 3.4 and its Tate-curve proof](../../../../sources/ribet-1990-frey-curves-and-residual-ramification.md)

**Fixed residual prime at every site.** Suppose $N_\ell^*(x)\le K$.
Write $x(3x+b)=c z^\ell$ with $c$ positive and $\ell$th-power-free.
At every $p\nmid 6b\ell$ the valuation of $x(3x+b)$ is $v_p(xy)$.
By (1), every prime of $c$ therefore divides $6b\ell$ or is at most
$K$. Its exponent is less than $\ell$, so there are only finitely
many $c$ for fixed $b,\ell,K$. For each one,

$$
(6x+b)^2=12c z^\ell+b^2.
$$

The polynomial on the right has degree $\ell\ge3$ and distinct roots
since its constant term is nonzero. Siegel's theorem gives finitely
many integral pairs $(z,6x+b)$ for each $c$. This proves the
unconditional limit in (2) without an effective threshold.
[Siegel's integral-point theorem](../../../../sources/siegel-1929-integral-points.md)

For the quantitative statement set $m=xy$, and write $\operatorname{rad}$
for the product of distinct prime divisors. Divide $3x+b=2^ay$ by
$\gcd(3x,b)\le b$ to obtain a primitive sum. Its radical is at most
$6b\,\operatorname{rad}(m)$, so ordinary rational $abc$ gives
$\log\operatorname{rad}(m)\ge(1-o_b(1))\log x$. At a prime of $m$
outside $6b\ell N_\ell^*(x)$ the valuation is at least $\ell$.
Counting all remaining primes once gives

$$
\ell\log\operatorname{rad}(m)
\le \log m+(\ell-1)\bigl(\log N_\ell^*(x)+
                          \log\operatorname{rad}(6b\ell)\bigr).
$$

Since $y\le(3+b)x/2$, $\log m\le2\log x+O_b(1)$. Combining the
inequalities proves (2) with $\ell$ fixed, including the cases
$\ell\mid 6b$. [Rational abc as used here](../../../../sources/granville-2007-squarefree-twists.md)

**Irreducibility and levels.** The three roots of the cubic give full
rational two-torsion. Take distinct order-two subgroups $H_1,H_2$ and
write $\pi_i:E_x\to E_x/H_i$ for the rational quotients. The composite
$\pi_2\widehat\pi_1:E_x/H_1\to E_x/H_2$ has a rational cyclic kernel
of order four because $\widehat\pi_1$ sends $(E_x/H_1)[2]$ onto $H_1$, which
$\pi_2$ does not kill. If $E_x[\ell]$ had a Galois-stable line, its
image under $\pi_1$ would give a stable cyclic subgroup of order $\ell$
on $E_x/H_1$, since $\deg\pi_1=2$. Together these subgroups give a
Galois-stable cyclic group of order $4\ell$, whose quotient is a rational
cyclic isogeny. Mazur–Kenku's list contains no even degree above 18.
Thus no such line exists for $\ell\ge5$. Complex conjugation has
determinant $-1$ by the Weil pairing and order two, so both its
eigenlines are defined over $\mathbb F_\ell$. Any invariant line over
$\overline{\mathbb F}_\ell$ would be one of those two, proving absolute
irreducibility. [Rational cyclic isogeny degrees](../../../../sources/rational-isogeny-degrees-and-cm-values.md)

When the global representation is absolutely irreducible, its global
semisimplification is the full module. A matching newform of level $M$
has residual representation unramified at $p\nmid M\ell$, so each
prime of (1) divides $M$. This argument only imposes necessary factors
on the level, and concerns the part away from $6b\ell$.
[Ribet, section 5, on the newform representation](../../../../sources/ribet-1990-frey-curves-and-residual-ramification.md)

**Primes occurring exactly once.** Define
$s(n)=\prod_{v_p(n)=1}p$ and
$\operatorname{sf}(n)=\prod_{v_p(n)\ {\rm odd}}p$. For each integer
$n\ge1$,

$$
\log(n/s(n))\le\tfrac32\log(n/\operatorname{sf}(n)).
$$

For an even valuation $v\ge2$ both sides before the factor $3/2$ count
$v\log p$. For an odd $v\ge3$ the ratio is $v/(v-1)\le3/2$.
The squarefree-height estimate on these peak windows therefore gives
$\sum_i\log(x_i/s(x_i))=o_b(L\log H)$ under $abc$. The sites are
distinct, lie between $H^{7/8}$ and $H$, and have bounded mean
division cost, as proved in the peak-window result.
[Squarefree-height estimate, equation (2)](../../../convergence/results/squarefree-height-along-odd-orbits/README.md) · [Peak-window estimates (1) and (3)](../../../convergence/results/prime-support-near-orbit-peaks/README.md)

For a prime pool $S$ let $s_S(n)$ denote $s(n)$ with its factors
in $S$ removed. The extra log loss is at most the log of the full
$S$-part. Take $S$ to be the prime divisors of $6b\ell$. The peak-window
pool bound gives $\sum_i\log(x_i/s_S(x_i))=o_b(L\log H)$, uniformly
in this choice of $\ell$, since $|S|\le 1+\omega(6b)$. As
$\log x_i\ge(7/8)\log H$, at most $o_{b,\epsilon}(L)$ sites lose
more than $\epsilon\log x_i$. Each such site can affect at most two
edges. On every other edge the two retained products $s_S(x_i)$ and
$s_S(x_{i+1})$ are coprime, since $\gcd(x_i,x_{i+1})\mid b$.
Their product divides (1), which proves the first bound.

For the second bound take the fixed pool $S$ of primes dividing $6b$
only. The same argument leaves a set of good edges independent of
$\ell$. At each good edge the two retained products are coprime, so
at least one is prime to any given $\ell$. Its primes have valuation
one in $x_i x_{i+1}$ and all divide (1). Either endpoint supplies the
asserted lower bound.

## Certificates

The certificate checks 98 odd edges drawn from one complete cycle and
one preperiodic path for each of $b=1,5,7,13,61$, with residual primes
$3,5,7,11$. It compares the Weierstrass invariants with the root
differences, factors the discriminants away from $6b\ell$, and checks
the double root and unit $c_4$ at multiplicative primes. Three marked
$3x+1$ edges test deletion by valuation and by the residual prime:
on $83\to125\to47$, the discriminant valuation at 5 is six on both
edges, and on $7\to11$ the choices $\ell=7,11$ delete opposite
endpoints. The finite checks concern the arithmetic in (1).
[Certificate](check_frey_levels.py) · [Exact receipt](check_frey_levels.json)

## Remarks

All statements cover $b=1,5,7,13,61$. For example the $3x+7$ cycle
$5\to11\to5$ has $N_5^*=11$ on both edges by (1). It illustrates
why the residual prime itself is omitted. The asymptotic assertions
concern windows with $H$ tending to infinity.

The $3x+5$ control also tests whether the conductor detects the merging of two trajectories. Both 1 and 5 are odd fixed points, since $3+5=8$ and $15+5=20$. Formula (1) gives $N_\ell^*=1$ on both loops for every odd $\ell$. More generally, $5\mid x$ if and only if $5\mid (3x+5)/2^{v_2(3x+5)}$. Among odd starts in $[X,2X)$ the limiting fractions of multiples and nonmultiples of 5 are $1/5$ and $4/5$. Thus independent odd starts have opposite divisibility, and can never meet, with limiting probability $2(1/5)(4/5)=8/25$. The conductor estimates hold on this control alongside that permanent separation.
