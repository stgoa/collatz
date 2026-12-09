---
id: five-steps-change-the-weight-of-a-first-rebound
kind: result
title: Five extra steps can change the weight of a first rebound
status: written
claim: >
  In the stopped reciprocal ordinary 3x+1 experiment, let k be even,
  R=2^k−1 and H=2·3^k−2. At gate Y=H the largest high-site weight equals
  the exact weight of the dyadic multiples of R from the first attainable
  post-entry time 2k−1 through 2k+3. At 2k+4, for k congruent to 24
  modulo 32, one other high site carries at least a constant times
  (X/R)^(1/6) times this weight by an elementary construction. The
  weight of visiting H itself stays equal to the dyadic weight through
  2k+13 and can jump at 2k+14 on an infinite progression. The written
  clocked first-landing floor gives weight at least c/R after each jump.
authors:
  - OpenAI Codex research sessions (GPT-6, directed by Santiago Armstrong)
created: 2026-12-09
depends_on: [fast-descent-between-low-thresholds-has-a-gaussian-bound, polynomial-rebounds-after-first-descent]
assumes: [tao-2019-almost-all, weaver-2026-uniform-first-landing-floor]
certificates: [check_rebound_jump.py]
evidence: [check_rebound_jump.json]
tags: [convergence, rebound, ordinary-clock, first-passage]
---

# Five extra steps can change the weight of a first rebound

Sample the integers $n\in[X,X^{1.001}]$ with weights proportional to $1/n$.
Use ordinary positive $3x+1$, stopping at 1, the first repeat, or
$8\lceil\log_2 n\rceil$ steps, including the final state.
Set $Y=\lfloor(\log_2 X)/2\rfloor$. After the first physical visit to
$[1,R]$, count up to $T$ further ordinary steps within that stop.
Write $Q(T)$ for the largest original probability of visiting one
integer $y\ge Y$ and $P(T)$ for the probability of visiting any such integer.
Both retain the weight of every original start in the denominator.

For even $k\ge4$ put
$$
 R=2^k-1,\qquad B=2\cdot3^{k-1}-2,\qquad H=2\cdot3^k-2,\qquad T_0=2k-1.
$$
For all sufficiently large such $k$, uniformly in the indicated $X$, let
$$
 Z_X=\sum_{X\le n\le X^{1.001}}\frac1n,\qquad
 D_X=\frac1{Z_X}\sum_{\substack{j\ge0\\ X\le 2^jR\le X^{1.001}}}
                 \frac1{2^jR}.
$$

* At every integer gate $B<Y\le H$, the exact values at $T_0$ are
  $Q(T_0)=P(T_0)=D_X$. The endpoint $B$ is sharp. At $Y=B$ a second
  physical landing reaches the gate by $T_0$.
* At $Y=H$ the first attainable time is $T_0$, and
  $Q(T)=P(T)=D_X$ for every $T_0\le T\le T_0+4$.
* On the infinite progression $k\equiv24\bmod32$, still at $Y=H$,
  one specified integer above $H$ has original weight at least
  $c(X/R)^{1/6}D_X$ at $T_0+5$, for an absolute $c>0$.
  The same lower bound holds at the boundary $Y=B$, by time $T_0$,
  for all sufficiently large even $k$. In this last statement the specified
  integer is $B$. Both inequalities use only elementary counting.
* For the **same individual integer $H$** throughout, its weight equals
  $D_X$ through $T_0+14$ starting at $T_0$. At $T_0+15$ it is at least
  $c(X/R)^{1/6}D_X$ whenever $k\equiv992\bmod1458$. Infinitely many
  even $k$ satisfy both progressions, so the two transitions can occur
  in the same experiment.

The clocked first-landing theorem strengthens each of the three
lower bounds to $c'/R$ under its stated inputs. Since
$D_X\asymp1/(X\ln X)$, the ratio of the two largest-site weights at
the consecutive deadlines $T_0+4,T_0+5$ is then at least a constant
times $X\ln X/R$. Both still tend to zero. More precisely, at these
gates $R\asymp Y^\alpha$ with $\alpha=\log_3 2$. For any fixed
$\epsilon>0$, the existing fast-passage estimate gives $P(T)=O_\epsilon(Y^{-c_\epsilon})$
for nonnegative $T\le(\mu\alpha+h-\epsilon)\ln Y$, where
$\mu=3/\ln(4/3)$ and $h=2/\ln(3/2)$. This includes $T_0+5$ for
sufficiently small fixed $\epsilon$. The upper follows by taking the
clock deficit to be a fixed positive multiple of $\ln Y$ in equation
(2) of the cited result. [Fast-passage upper bound](../fast-descent-between-low-thresholds-has-a-gaussian-bound.md)

For both the maximum-site jump and the fixed-$H$ jump, the ratio across
the decisive single clock is $X^{1+o(1)}$ under the clocked landing
input. The ratio is at most $1/D_X=O(X\ln X)$, and $R$ is a fixed
power of $\ln X$ up to constant factors. Even the elementary floor
rules out any bound by a fixed power of $Y$ on the ratio. The
Gaussian clock estimate controls the *additive* gain when a short
interval is appended to a deadline. These examples measure how much
its gain can exceed the probability accumulated beforehand.
[Additive clock estimate](../gaussian-clock-bounds-new-high-visits-after-descent/README.md)

## The greatest heights from the landing interval

Only a halving can first enter $[1,R]$ from above, so its landing $m$
lies in $(R/2,R]$. Consider a candidate new high created by an odd
departure. Fuse each odd departure with the following halving in the
shortcut map, including a virtual halving immediately after the candidate
if necessary. Let $q$ count odd shortcut departures and $e$ count
even shortcut departures up to that fused endpoint $z$. The ordinary
candidate is $2z$, reached at clock $2q+e-1$.
In the coordinate $v=x+1$ an odd shortcut multiplies $v$ by
$A=3/2$, and an even shortcut sends it to $(v+1)/2$.

If $e=0$, then $2^q\mid m+1$ and the height is
$2A^q(m+1)-2$. In particular $q\le k$, and $q=k$ forces $m=R$.
The trajectory of $R$ attains $H$ at $T_0$. For any $m<R$ the largest
multiple of $2^q$ available for $m+1$ is $2^k-2^q$. Writing $j=k-q$,
the resulting bound is $2\cdot3^{k-j}(2^j-1)-2\le B$. Indeed
$2^j-1\le3^{j-1}$ for $j\ge1$ by induction, with equality for $j=1,2$.
The unit $m=3\cdot2^{k-2}-1$ realizes equality for $j=2$, reaching
$B$ exactly at $2k-5$.

If $e\ge1$, suppress all even shortcuts except the first in the
affine upper estimate. They decrease $v\ge2$, and the affine maps
are increasing. Moving the remaining even shortcut to the beginning
can only increase the endpoint, since $A(v+1)/2\ge(Av+1)/2$.
Thus $2z\le A^q(m+2)-2$. At $T_0$ we have $q\le k-1$, so for
$m<R$ this is at most $A^{k-1}2^k-2=B$. Through $T_0+4$ we
have $q\le k+1$, giving at most $A^{k+1}2^k-2<H$ for $m<R$.
Before $T_0$, a pure rise from $R$ has $q<k$, and even allowing
an even shortcut gives $q\le k-1$ and $A^{k-1}(R+2)-2<H$.
Every first crossing above the landing interval is an odd departure,
so the two estimates cover all possibilities.

For even $k$, $3\mid R$. An ordinary path reaching $R$ has used
only halvings before that visit, since an odd departure creates a
ternary unit and every later state remains a unit. The dyadic multiples
in $D_X$ land first at $R$. On their ascent to $H$ all odd states
after $R$ are strictly larger ternary units, and the even states
before $R$ are divisible by three. The ascent reaches its terminal
record without a repeat or a visit to 1. The initial halvings take at
most $\log_2 n$ clocks, leaving room for $O(k)$ further steps. This
proves the exact weights. The first dyadic lift lies in $[X,2X)$,
and the reciprocal sum from there is geometric, giving
$1/(2XZ_X)\le D_X\le2/(XZ_X)$.

## A unit landing five clocks later

Put $i=k-4\equiv20\bmod32$ and $m=15\cdot2^i-1$. This odd ternary
unit is in $(R/2,R)$. Its first $i$ odd shortcuts lead to
$15\cdot3^i-1$. One even shortcut now gives $v=(15\cdot3^i-1)/2$.
We have $3^{32}\equiv1\bmod128$ and $15\cdot3^{20}\equiv-1\bmod128$
by repeated squaring. Hence $2^6\mid v+1$, so the next six shortcuts
are odd. The last of their ordinary peaks is
$$
 V=(3/2)^6(15\cdot3^i+1)-2,\qquad \frac{V+2}{H+2}>\frac{135}{128}.
$$
It occurs at ordinary time $2(i+6)+1-1=T_0+5$.
The peaks increase on each ascent. The largest on the first is
$30\cdot3^i-2<V$, so $V$ exceeds every earlier value from $m$.
In particular no earlier local repeat can cut off this visit.

## The first later arrival at the very same integer

On the rising path from $R$, write $b_j=3^j2^{k-j}-1$ for its odd sites
at clocks $2j$, $0\le j<k$. Its final odd departure leads from $b_{k-1}$
to $H$ in one ordinary step. Consider a path from $m<R$ to $H$, up to
its first visit there. It cannot reach $b_0=R$ since $3\mid R$.
Take its first meeting with one of the listed odd sites or the endpoint
$H$. The meeting is either at $b_j$ with $1\le j<k$ or at $H$,
in which case put $j=k$. Its predecessor on the Mersenne path in
odd steps is $b=b_{j-1}$. The other path needs an odd departure before
the meeting since the meeting site exceeds $R$. Its last odd site $p$
on that approach differs from $b$ by the choice of first meeting.

For a meeting at $b_j$, the canonical division exponent is one.
Every other positive exponent giving an odd parent of $b_j$ differs
from one by a positive even number, by reduction modulo three.
For a meeting at $H$, the alternatives satisfy $3p+1=2^aH$ with
positive even $a$, since $H\equiv1\bmod3$. In both cases there is
an integer $d\ge1$ such that
$$
 p=4^d b+(4^d-1)/3.
$$
The trip from $p$ to the meeting costs $2d$ more clocks than the
canonical trip from $b$. After the meeting the continuations coincide.

If $d\ge2$, then $p+1\ge16(b+1-2/3)>A^6(b+1)$ for large $k$.
Since $b+1=A^{j-1}(R+1)$, a path from $m\le R$ needs at least
$j-1+7$ complete odd-to-odd transitions to reach the odd site $p$.
Indeed each multiplies the shifted height by at most $A$, and initial
halvings decrease it. These transitions alone cost at least $14$ more
ordinary clocks than the canonical arrival at $b$. The meeting then
costs at least four further clocks. If $d=1$ and $j\ge2$, the odd
site $p=4b+1$ is a multiple of three greater than $R$ and is
unreachable from $m\le R$.

It remains to join at $b_1$ by way of $p=4R+1$. This odd $p$
is $1\bmod3$, so its previous odd site is at least $w=(4p-1)/3$,
with an even division exponent at least two. Here
$w+1>A^4(R+1)$ for all large $k$. At least ten ordinary clocks
are needed to reach that previous odd site, three to reach $p$,
and four more to reach $b_1$. The canonical path reaches $b_1$
in two clocks, giving a delay of at least fifteen.

This delay occurs. Repeated squaring gives
$2^{995}\equiv5\bmod 3^7$, and $2^{1458}\equiv1\bmod3^7$ by Euler's
theorem. Thus $2^{k+3}\equiv5\bmod3^7$ for $k\equiv992\bmod1458$.
For these $k$ define
$$
 m=(2/3)^5(w+1)-1,\qquad w=(4p-1)/3,\qquad p=4R+1.
$$
As $w+1=2(2^{k+3}-5)/3$, this $m$ is an odd integer congruent to
$-1\bmod3$. Its ratio to $R$ tends to $512/729$, in $(1/2,1)$.
Five exponent-one odd steps take $m$ to $w$. The next two exponents
are two and three, leading respectively to $p$ and $b_1$. The path
reaches $b_1$ in seventeen ordinary clocks and visits $H$ at
$T_0+15$. Every odd state after departure is greater than $m$.
The finite approach before $b_1$ has heights $O(R)$ and the
canonical suffix has its strict record at $H$. For example,
$k\equiv18488\bmod23328$ satisfies both witness congruences.

## Counting original starts at a unit landing

Use any of the three explicit unit landings $m$ above and its final
record $V$, $B$ or $H$. Each ordinary state after departure and up to its
record exceeds $m$ on the displayed paths. For the two-part path this
includes $v>m$ for $i\ge20$.
Of the six exponents $4\le a\le9$, two give $2^a m\bmod9\in\{4,7\}$,
since 2 has order six modulo 9. Each odd parent $s=(2^am-1)/3$ is
therefore a ternary unit, larger than $R$ and at most $256R$.
Choose a nonperiodic one. At most one parent can be periodic because
a periodic point has only one predecessor on its cycle in the odd map.

From $s$ grow a binary tree of odd parents, now using the two admissible
exponents in $[2,7]$ at each unit. Each parent is strictly larger than
its child and at most 64 times its child. Distinct words of the same
depth give distinct odd sources, as their forward odd itineraries can
be read back. At depth $d=\lfloor\log_{64}(X/s)\rfloor$, dyadically lift
each of the $2^d$ sources into $[X,2X)$. Their odd parts are distinct.
Every selected path first enters $[1,R]$ at $m$, because the last
halving into $m$ is from $2m>R$ and all preceding odd ancestors exceed $R$.
All states through $s$ are nonperiodic. A first repeat on the remaining
bridge into $m$ or back into that bridge before the strict local
record would force a return to $m$ by halving. The post-entry path
stays above $m$ and its record exceeds every bridge state, which is
$O(R)$. This also excludes a repeat involving an earlier bridge state
at the final clock for large $k$. The time is at most
$\log_2(2X)+8d+10+T_0+15<8\lceil\log_2 n\rceil$ for large $X$.
Each selected start contributes at least $1/(2XZ_X)$. Since
$2^d\gg(X/R)^{1/6}$, the elementary lower bounds follow.

For the stronger estimate, apply Weaver's clocked unit landing floor
to the same nonperiodic $s$ in each full interval $(L/4,L]$ inside
the source window. It supplies $\gg L/s$ odd originals reaching $s$
as their first odd landing at or below $s$, with sufficient time for
the $O(k)$ remaining clocks because $\mu<8/\ln2$. Earlier odd states
exceed $s$, and the bridge and local repeat argument above still apply.
Each disjoint interval thus contributes $\gg1/s$ unnormalized reciprocal
weight. Their number is comparable to $Z_X$, proving the $1/R$ bound.
[Unit landing floor and clock](../../../../sources/weaver-2026-uniform-first-landing-floor.md)
· [Original-source and stopping argument](../polynomial-rebounds-after-first-descent/README.md)

## Scope and finite checks

The [checker](check_rebound_jump.py) replays the small landing intervals,
tests the congruences, and follows unit witnesses in the stated progression.
The [receipt](check_rebound_jump.json) records those finite comparisons.
The inverse-tree argument and the exact early probabilities require
no external density input.

Finite dyadic-only weights at the square-root cutoff also occur at
individual verified path records. The family here gives infinitely many
gates, a sharp four-step interval for the greatest-site weight and a
sharp fourteen-step interval for the weight at the top integer itself.
For $R=\lfloor\sqrt Y\rfloor$ or for the full
$\lceil(\ln Y)^2\rceil$ post-entry deadline, the upper bound proved
here does not price later visits. Novelty beyond the cited comparisons
is undetermined. [Verified path records](../square-log-rebounds-across-verified-path-records/README.md)
