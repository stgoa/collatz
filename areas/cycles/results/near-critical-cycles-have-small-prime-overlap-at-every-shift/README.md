---
id: near-critical-cycles-have-small-prime-overlap-at-every-shift
kind: result
title: Near-critical cycles can share little prime-power mass at every cyclic shift
status: written
claim: >
  There are primitive positive odd-only 3x+d cycles of unbounded length q, with minimum tending to infinity and d/minimum tending to zero, for which every nonzero cyclic shift h has sum of log pairwise gcds at most 2q log(3) times the sum of the divisor counts of h and q−h. The total over all shifts is O(q² log q), against total log-height of order q³. The offsets d vary.
authors:
  - OpenAI Codex research sessions (GPT-6, directed by Santiago Armstrong)
created: 2026-12-08
depends_on: []
assumes: []
certificates: [check_cyclic_overlap.py]
evidence: [check_cyclic_overlap.json]
tags: [cycles, gcd, prime-powers, cyclic-shifts, controls]
---

# Near-critical cycles can share little prime-power mass at every cyclic shift

## Statement

For an odd positive integer $d$, write $U_d(x)=(3x+d)/2^{v_2(3x+d)}$ on positive odd integers, including 1. Let $x_0,\ldots,x_{q-1}$ be a cycle in forward order. Its shared prime-power mass at shift $h$ is

$$L_h=\sum_{i=0}^{q-1}\log\gcd(x_i,x_{(i+h)\bmod q}).$$

This counts each shared prime to its full common exponent. Adjacent odd sites in a cycle coprime to $d$ already have gcd one, since $2^a x_{i+1}=3x_i+d$. The issue is what happens at all longer lags at once. Write $\tau(n)$ for the number of positive divisors. For every $q\ge2$ there is a primitive cycle of this map, at its reduced offset $d$, with

$$L_h\le 2q\log 3\,[\tau(h)+\tau(q-h)]\qquad(1\le h<q).\tag{1}$$

All its log-heights are between $c q$ and $C q$ for absolute positive constants (for large $q$). Thus $\max_{h\ne0}L_h/\sum_i\log x_i\to0$, and $\sum_{h=1}^{q-1}L_h=O(q^2\log q)$ against $(q-1)\sum_i\log x_i\asymp q^3$. The same conclusions hold along a sequence where the total division exponent exceeds $q\log_2 3$ by $o(1)$, the perigee tends to infinity, $d\to\infty$ and $d/\min_i x_i\to0$. An individual pair may share a gcd exponential in $q$, even on this sequence.

## Proof

**The actual cycles.** Put $A=\lceil q\log_2(3/2)\rceil$, $M=3^q-2^q$, $s=2^A-1$ and $g=\gcd(M,s)$. Set

$$d=(2^{q+A}-3^q)/g,\qquad x_i=M/g+(s/g)2^{q-i}(3^i-2^i),\quad 0\le i<q.$$

Here $g=\gcd(M,2^{q+A}-3^q)$ since $2^{q+A}-3^q=2^q s-M$ and $M$ is odd. Thus $x_0/d$ is reduced. The identity $x_i+d=(2^q s/g)(3/2)^i$ gives strict increase in $i$, $3x_i+d=2x_{i+1}$ up to the penultimate site, and $3x_{q-1}+d=2^{A+1}x_0$. Every site is odd. These are exact valuations and the cycle has least period $q$. No site is divisible by 3 since $3\nmid d$ and each site is an odd successor. Every site is coprime to $s/g$ by its defining formula.

Since $s<2(3/2)^q$, the minimum satisfies $x_0\ge M/s>(1-(2/3)^q)2^{q-1}$, and the displayed formulas give $\log x_{q-1}=O(q)$. With $\delta=A-q\log_2(3/2)$ we have exactly

$$d/x_0=(2^\delta-1)/(1-(2/3)^q).\tag{2}$$

Upper continued-fraction convergents to $\log_2(3/2)$ give $0<\delta<1/q$ infinitely often. To obtain both $d\to\infty$ and $d/x_0\to0$ without any irrationality-measure estimate, choose even $q_j\ge j^2$ with $1/(2j)<\delta<1/j$. Such choices exist by density of the multiples of the irrational $2\log_2(3/2)$ modulo one. Equation (2) and the perigee bound then give both limits.

**The order of a prime power fixes its hit positions.** Suppose $p^e\mid x_i$. The coefficient $2^q s/g$ is a unit modulo $p^e$ and $p\notin\{2,3\}$. For any $j$ the difference $x_j-x_i$ is this coefficient times $(3/2)^j-(3/2)^i$. Hence

$$p^e\mid x_j\quad\Longleftrightarrow\quad j\equiv i\pmod m,\qquad m=\operatorname{ord}_{p^e}(3/2).$$

For a linear gap $1\le h<q$, a shared $p^e$ requires $m\mid h$. At most $1+q/m\le2q/m$ pairs $(i,i+h)$ can carry this prime power. For each $m$, counting $\log p$ once for each exponent with order exactly $m$ costs at most $\log(3^m-2^m)\le m\log 3$: every such $p^e$ divides this positive integer. Summing over $m\mid h$ gives a bound of $2q\log 3\,\tau(h)$ on the linear sum. The wrap-around pairs are exactly the linear pairs of gap $q-h$, with orientation reversed. This proves (1), including the doubled count at $h=q/2$. The elementary estimates $\tau(h)\le2\sqrt h$ and $\sum_{h<q}\tau(h)=\sum_{m<q}\lfloor(q-1)/m\rfloor=O(q\log q)$ give the stated limits.

For even $q=2m$, the opposite pair at the perigee satisfies

$$\gcd(x_0,x_m)=\frac{3^m-2^m}{\gcd(3^m-2^m,s)}.$$

Indeed the two odd factors $3^m-2^m$ and $3^m+2^m$ of $M$ are coprime. Factoring the first out of both unreduced sites proves the equality. Since $s<2(3/2)^q$, the gcd is $\gg(2/\sqrt3)^q$. This accounts for why (1) averages over the starting phase at each fixed shift.

## Scope and prior work

The rational-cycle parametrization and the one-ascent valuation word are classical. See [Halbeisen–Hungerbühler](../../../../sources/halbeisen-1997-rational-cycles.md), [Steiner on native one-cycles](../../../../sources/steiner-1977-one-cycles.md) and [Simons on generalized Syracuse cycles](../../../../sources/simons-2008-generalized-syracuse-cycles.md). The notebook already bounds cancellation between the word intercept and the closing denominator for [two mismatches](../two-defect-cancellation-bound.md), and gives a [near-critical four-mismatch cycle](../near-critical-four-mismatch-corpus-counterexample/README.md) and a [vanishing-drift height family](../distance-three-height-family.md). Formula (1) counts prime powers shared by the **reduced sites** across every shift. Priority for this simultaneous estimate is undetermined.

These cycles refute a positive lower bound on the shared *fraction* of site height derived solely from cyclic closure, the common affine offset, high perigee and vanishing relative offset or closing gap, uniformly in $d$. For a fixed $d$, (2) and the perigee bound require $\delta\ll d2^{-q}$ on this one-ascent family. The classical one-cycle exclusion for $d=1$ already addresses that word. The construction leaves open what the fixed translation 1 or other valuation patterns force.

[The verifier](check_cyclic_overlap.py) iterates the actual maps, compares every cyclic shift with the integer-product version of (1), and reconstructs the overlapping prime powers by multiplicative order in the smaller cases. It also replays one cycle each at offsets 1, 5, 7, 13 and 61, reporting their shared pairs separately. [Exact receipt](check_cyclic_overlap.json)
