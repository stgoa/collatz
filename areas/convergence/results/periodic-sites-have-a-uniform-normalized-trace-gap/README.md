---
id: periodic-sites-have-a-uniform-normalized-trace-gap
kind: result
title: Periodic sites have a uniform positive normalized trace
status: written
claim: >
  For positive shortcut 3x+1, Valbuena's canonical trace g(n) satisfies g(n)/n
  ≥ c at every periodic site, for one absolute c>0. At each fixed threshold
  0<ε≤c its superlevel set differs by finitely many sites from all periodic
  sites together with one tail per divergent component whose trace limit
  exceeds ε. On any fixed positive superlevel the canonical inverse law
  concentrates on one path at each fixed depth as the target grows.
  Consequently g(n)=o(n) on all integers exactly when every orbit is
  eventually periodic and there are only finitely many positive cycles.
authors:
  - Codex main lane (OpenAI; directed by Santiago Armstrong)
  - Codex structural lane (OpenAI; directed by Santiago Armstrong)
created: 2026-12-08
assumes: [valbuena-2026-basin-densities-and-canonical-traces, valbuena-2026-positive-stationary-envelope]
certificates: [check_cycle_trace_edges.py]
evidence: [check_cycle_trace_edges.json]
tags: [convergence, cycles, stationary-measure, first-passage]
---

# Periodic sites have a uniform positive normalized trace

Use the positive shortcut $T(2v)=v$, $T(2v+1)=3v+2$, including the cycle
through $1$. Write $u(n)=g(n)/n$ for Valbuena's normalized first-hit trace.
If $d_n$ is the density of starts reaching $n$, $D_n$ is their weighted
first-hit density and $\delta=\tfrac12\log(4/3)$, then $0\le D_n\le d_n$.
One has $u(n)=\delta D_n$ off cycles and $u(n)=\delta D_n/(1-\lambda)$ on
a cycle whose primitive shortcut return has slope $\lambda$. The latter
factor depends on the entire cycle. [Trace definition and harmonicity](../../../../sources/valbuena-2026-positive-stationary-envelope.md)

**Every periodic site has $u(n)\ge c$ for one absolute $c>0$.**
For each $0<\epsilon\le c$, the set $\{n:u(n)\ge\epsilon\}$ has finite
symmetric difference with the union of

- all periodic sites, and
- one forward tail from each divergent component $C$ with $t_C>\epsilon$,
  where $t_C$ is the limit of $u$ on that component's forward paths.

There are at most $\delta/\epsilon$ such divergent components. Different
choices of tail in one component agree after finitely many sites. In
particular **$g(n)=o(n)$ through all positive integers if and only if all
positive orbits are eventually periodic and there are finitely many positive
cycles**. This criterion leaves the number of cycles and the trace growth
estimate open.

## A lower bound at an odd successor

Let $c_0=\inf_{3\nmid n}g(n)>0$ and $b=3c_0/64$. The unit floor and
backward harmonicity are external inputs. For an odd positive $y$ prime
to three, each exponent $f\ge1$ for which $x_f=(2^f y-1)/3$ is an integer
gives an odd predecessor of $y$ in the odd-only map. Iterating the even
branch of the shortcut harmonic equation $k$ times and dropping the
nonnegative remainder gives
$$
                  g(y)\ \ge\!
       \sum_{\substack{1\le f\le k\\3\mid 2^fy-1}}
                          3\,2^{-f}g(x_f).
$$
There are two choices $1\le f\le6$ with $2^fy\bmod9$ in $\{4,7\}$,
because multiplication by $2$ permutes all six units in one cycle.
Both predecessors are positive odd units. Valbuena used this short-parent
selection for bounding first-hit layers. [Proposition 25](../../../../sources/valbuena-2026-basin-densities-and-canonical-traces.md)

Given any odd $x$ with $3x+1=2^e y$, retain the term for $x$ and a
different one of these two parents, taking $k=\max(e,6)$. This gives
$g(y)\ge 3\,2^{-e}g(x)+b$. Set $q_x=3x/(3x+1)$. Since
$1/y=2^e/(3x+1)\ge2(1-q_x)$,
$$
                  u(y)\ge q_x u(x)+(1-q_x)\,2b.                 \tag{1}
$$
The positivity is useful precisely when the value at $x$ is small.
At an odd site minimizing $u$ on a cycle, apply (1) to its cyclic
predecessor. If this minimum were below $2b$, the right side would
exceed it. Thus every odd site on that cycle has $u\ge2b$.
Any intervening even site $z=(3x+1)/2^\ell$, $1\le\ell<e$,
has $g(z)\ge3\,2^{-\ell}g(x)$ by following that shortcut path, so
$u(z)\ge q_xu(x)\ge3b/2$. This proves the first assertion with $c=3b/2$.

## Which sites can remain above a threshold?

Valbuena's Proposition 9 gives $\eta(M)\to0$ such that $d_n\le\eta(M)$
whenever no positive start at most $M$ visits $n$. Fix
$0<\epsilon\le c$ and choose $M$ with $\delta\eta(M)<\epsilon$.
Every **nonperiodic** site with $u(n)\ge\epsilon$ therefore belongs to
one of the finitely many whole forward paths from $1,\ldots,M$.
An eventually periodic one contributes only finitely many nonperiodic
sites. Each remaining path is nonrepeating and tends to infinity.
[Backward-basin bound](../../../../sources/valbuena-2026-basin-densities-and-canonical-traces.md)

On each divergent path Valbuena's Proposition 15 gives a component limit
$t_C$, positive by the unit predecessor-density floor and at most
$\delta$ times the component's density. In particular $\sum_C t_C\le\delta$.
If $t_C>\epsilon$, a whole tail qualifies and at least one of the small-start
paths belongs to $C$. If $t_C<\epsilon$, each small-start path in that
component contributes finitely many sites. [Forward component limits](../../../../sources/valbuena-2026-basin-densities-and-canonical-traces.md)

Threshold equality also has a definite outcome. If any odd site $x$ in $C$
has $u(x)\ge\epsilon$, (1) gives $u(y)>\epsilon$ at its odd successor,
since $\epsilon<2b$. All subsequent odd values are at least
$\min(u(y),2b)>\epsilon$ by the same inequality. An even site reaching
the threshold also gives an odd one, as $u(v)\ge u(2v)$ by harmonicity.
Thus when $t_C=\epsilon$ no site in the component qualifies. This proves
the symmetric-difference assertion, including the boundary values of $t_C$.
After deleting finitely many sites from this superlevel set, every $T^k$
is injective on it simultaneously: on periodic sites the map permutes each
cycle, and the remaining tails are simple and belong to distinct components.

If there is a divergent orbit then its positive limit precludes $u(n)\to0$.
Infinitely many cycles supply arbitrarily large sites with $u(n)\ge c$.
Conversely, if all orbits terminate in finitely many cycles, every
superlevel at $0<\epsilon\le c$ is finite. This proves the criterion.
Valbuena previously proved the corresponding sublinearity equivalence
restricted to nonperiodic sites and explicitly isolated the cycle factors.

## A fixed-depth inverse test

For a target $y$ with $u(y)>0$ the canonical backward probabilities are
the summands on the right of the normalized harmonic identity divided by
$u(y)$:
$$
 u(y)=u(2y)+
       \mathbf1_{y\equiv2\ (3)}\!\left(1-\frac1{2y}\right)u((2y-1)/3).
$$
Fix $\epsilon>0$ and an integer $k\ge1$. Uniformly over $y\to\infty$ with
$u(y)\ge\epsilon$, the greatest probability of a single length-$k$ backward
path tends to one. Indeed for each fixed $0<\eta\le c$ all sufficiently
large pairs of distinct parents of the same $y$ cannot both have
$u\ge\eta$, by the simultaneous injectivity above. Both parents, when
present, grow with $y$. Thus the smaller harmonic contribution is $o(1)$
uniformly (zero if there is only one parent). The heavier parent has
probability $1-o(1)$ and its normalized trace is at least $u(y)-o(1)$
because its coefficient is at most one. Every site at fixed backward depth
tends to infinity with $y$: each inverse step has output at least
$(2y-1)/3$. Iterating the heavier choice $k$ times retains $u\ge\epsilon/2$
at every step for sufficiently large $y$, so its path probability tends to
one. The depth and superlevel threshold are fixed before the height limit.

## Certificate

The [exact checker](check_cycle_trace_edges.py) verifies the short-parent
table modulo nine and replays the return multipliers and all intermediate
shortcut edges on the familiar cycle through $1$ and on genuine positive
$3x+d$ controls with $d=5,7,13,61$. The weighted first-hit trace and its
unit floor used in (1) are specific external inputs for $d=1$.
[Finite receipt](check_cycle_trace_edges.json)
