---
id: high-mergers-select-one-incoming-branch
kind: result
title: At high mergers one incoming branch carries the visits
status: written
claim: >
  In the ordinary stopped reciprocal 3x+1 sample, select at each merger
  the incoming edge taken by the least positive seed that first reaches the
  merger in 1 through K+1 steps. For growing R below the high gate Y and
  the full square-log clock K, the original probability of observing any
  high parent on an unselected edge tends to zero exactly when Y/R tends
  to infinity. This includes visits at the terminal site. At cutoffs at
  least a sufficiently large constant times Y^(log base 3 of 2), explicit
  pairs of low ascents merge high at every large gate and give a lower
  bound of order (R/Y)^(log(2)/log(3/2)) for that union probability.
authors:
  - OpenAI Codex research sessions (GPT-6, directed by Santiago Armstrong)
created: 2026-12-09
depends_on: [rebound-probability-and-dispersion-at-nearby-scales, fast-descent-between-low-thresholds-has-a-gaussian-bound, how-many-paths-reveal-a-new-high-site]
assumes: [tao-2019-almost-all, weaver-2026-uniform-first-landing-floor]
certificates: [check_merger_arms.py]
evidence: [check_merger_arms.json]
tags: [convergence, rebound, coalescence, first-passage, ordinary-clock]
---

# At high mergers one incoming branch carries the visits

## Statement

Sample integers $n\in[X,X^{1.001}]$ with probability proportional to
$1/n$. Follow the ordinary positive Collatz map $C$ (halve at even sites,
triple and add one at odd sites) through first 1, first repeat or
$8\lceil\log_2 n\rceil$ steps, including the terminal site. Put
$Y=\lfloor(\log_2 X)/2\rfloor$, $K=\lceil(\ln Y)^2\rceil$, $1\le R<Y$
and $F=Y/R$. Observe from the first physical entry at or below $R$ for
up to $K$ further ordinary steps within the stop. Misses keep their
weight in the denominator.

For each $z>4$ choose the **least** positive integer $s\ne z$ whose
first visit to $z$ on the raw map occurs in at most $K+1$ steps. Call
the site immediately before this visit $p_K(z)$. The seed $2z$ always
qualifies, so this rule uses a finite test independent of the sampled
paths and their weights. At a merger $z\equiv4\bmod6$, it chooses between
the two parents $2z$ and $(z-1)/3$. At every other $z$ it chooses the
only parent.

Let $P(X,R)$ be the original probability of observing **any** $u\ge Y$
with $u\ne p_K(C(u))$. Only the parent $u$ must be observed. Its
successor can lie beyond the deadline or the original stop.
Along any sequence with $R\to\infty$, $Y\to\infty$,
$$
                         P(X,R)\to0\quad\Longleftrightarrow\quad F\to\infty .
                                                                         \tag{1}
$$
In particular, at $R=\lfloor\sqrt Y\rfloor$ the full-window union of all
these high parents has vanishing weight, including on paths with unknown
future. The set of parents has positive density in a fixed multiple of
the gate: each $z\equiv4\bmod6$ in $[3Y+1,6Y]$ has two parents in
$[Y,12Y]$ and contributes one distinct unselected parent.

There are absolute positive constants $c,c_0$ such that at every large
gate with $1\le F\le c_0Y^{1-\log_3 2}$,
$$
                P(X,R)\ \ge\ c F^{-\ln2/\ln(3/2)}.                      \tag{2}
$$
This uses a pair of genuine ascents to each of many distinct high
mergers. At $R=\lfloor Y/\ln\ln Y\rfloor$, for instance, (1) and (2)
bound this same full-window probability above by $o(1)$ and below by
a constant times $(\ln\ln Y)^{-\ln2/\ln(3/2)}$ at every large gate.
The upper uses corrected Tao transport. The quantitative lower uses
Weaver's clocked landing floor with its written inputs.

## Proof

### How many branches can be reached after a low landing

Put $S=\lfloor R^{0.99}\rfloor$. For $1\le W\le S$, the probability of
any observed high before first entry at or below $W$, including failure
to enter there, is at most
$$
                   C/F+C(\ln R)^{-a}+CW^{-b}                            \tag{3}
$$
for some absolute $C,a,b>0$. For $F<2$ enlarge $C$. For $F\ge2$, the
early coupling in the [nearby-gate proof](../rebound-probability-and-dispersion-at-nearby-scales/README.md#coupling-the-two-short-trajectory-segments)
compares the first $R$-landing and its next
$J=\lfloor(\log_2 R)/4\rfloor$ shortcut steps to fresh fair
multipliers, with error $O((\ln R)^{-a})$. That proof reaches $S$ by
$J$ except on the same error. An ordinary high before $S$ then requires
the model product to cross $Y/(2x)$, where $x\le R$ is the model landing.
The threshold comparison in that argument is uniform for $Y/2\ge R$.
The product is a nonnegative mean-one martingale, so its crossing
probability is at most $2/F$. Only this early upper estimate is used.
From $S$ to $W$, the power gap $S\le Y^{0.99}$ gives the remaining
$O(W^{-b})$ by the [pre-entry estimate in the proof of (3)](../fast-descent-between-low-thresholds-has-a-gaussian-bound.md).
One may start the latter test at $\lfloor Y^{0.995}\rfloor$ and use the
inclusion of the shorter raw descent. [Corrected transport input](../../../../sources/tao-2019-almost-all.md)

From each of $1,\ldots,W$ take the first $K+1$ raw steps and form the
union of their directed edges. Mark any vertex with two distinct incoming
edges in this graph, and every vertex on a directed cycle of the graph.
If an observed unselected $u$ occurs after first $W$-entry at $w$, then
$z=C(u)\ge Y/2$ is marked. Indeed $w$ reaches $u$ within $K$ steps.
If it visited $z$ earlier, continuing the observed path by the single
edge $u\to z$ exhibits a cycle through $z$. Otherwise $w$ first reaches
$z$ via $u$ within $K+1$ steps. For $z>W$, the least qualifying seed
is then at most $w$. It reaches $z$ through $p_K(z)\ne u$. Both
incoming edges occur in the graph. This proof includes the case in which
the outgoing edge from $u$ was never observed by the original source.

For fixed $W$, even the union of the **entire** $W$ forward paths has
only finitely many marked vertices. Bounded paths have finite ranges.
An unbounded path has no repeats. Adding one to the preceding union can
add a second incoming edge only where it first joins that union, after
which its continuation is already present. Thus every sufficiently
large gate has no marked vertex at height at least $Y/2$ for this $W$.
There is a finite version. Let $W_*$ be the largest $W\le S$ for which
the $K+1$ step graph has no such marked vertex. For large $Y$, $W=1$
qualifies, and for each fixed $W$ the preceding argument eventually
gives $W_*\ge W$. In particular
$$
                 P(X,R)\le C/F+C(\ln R)^{-a}+C W_*^{-b}.                \tag{4}
$$
This proves the upper direction of (1) with a test computable at each
gate. It gives no explicit growth rate for $W_*$ as a function of $Y$.

### Two low ascents to each common high

Write $D=3/2$, $\rho=\ln3/\ln D$ and $\ell=\lceil\log_D(16F)\rceil$.
Choose $t$ in the residue class modulo 48 determined by
$$
      t\equiv0\pmod3,\qquad A=3^{\ell-1}t\equiv3\pmod{16},
      \qquad p=(A-1)/2\in[Y,2Y].
$$
The interval for $t$ has length $2Y/3^{\ell-1}\asymp Y/F^\rho$.
For $F\le c_0Y^{1/\rho}$ take $c_0$ small enough that the interval
contains at least two complete periods. This gives $\gg Y/F^\rho$
choices, including uniformly at the stated endpoint.
Here $1/\rho=1-\log_3 2$.

The odd integers $m_1=2^\ell t-1$ and $m_2=2^{\ell-1}t-1$ are both
$2\bmod3$. Also $m_1+1=3(2p+1)/D^\ell$, so $m_2<m_1<R$ and both
are comparable to $R$, uniformly. Take $z=3p+1=(3A-1)/2$. The first
arm enters $z$ from $2z$ and the second from $p$. To verify this,
start with $2^j t-1$ for $j=\ell$ or $\ell-1$. Its successive shortcut
states through step $j$ are $2^{j-i}3^it-1$, $0\le i\le j$. All
departures in this list are odd, and the last state is even. Under the
ordinary clock, the first arm therefore ends in $4z,2z,z$ and the
second ends in $4p,2p,p,z$. Both parents are at least $Y$.

The rising odd states increase strictly. Before the last shortcut, each
inserted even site is twice a distinct rising odd successor. The second
arm's additional odd site $p$ cannot be one of those rising odds:
all rising odds are $-1\bmod3$, whereas $p=1\bmod3$. The assumption
$A\equiv3\bmod16$ gives $v_2(z)=2$; $2z$ and $4z$ have still higher
valuations, and $z\ne4p$ for $p>1$. These facts also exclude early
repetitions among the displayed even sites. Thus each arm reaches $z$
for the first time by its indicated parent. If the arms met earlier,
their first incoming edges at $z$ would agree by determinism.

For $i=1,2$, let $M_i$ be the unique dyadic multiple of $m_i$ in
$(R/2,R]$. All these physical landing labels are distinct: their odd
parts recover the $m_i$, and $v_2(m_i+1)$ recovers which of $\ell$
and $\ell-1$ was used and hence $t$. The additional halvings from
$M_i$ to $m_i$ cost $O(1)$ steps since $m_i\asymp R$. The two observed
parents and their common successor fit within $2\ell+O(1)$ ordinary steps
after entry. This is less than $K$ for all large gates.

Even without a density estimate, each arm occurs in the original sample.
Lift its odd seed by successive doublings to the first integer at least
$X$, which lies in $[X,2X)\subset[X,X^{1.001}]$. On halving, the first
$R$-entry is $M_i$. All later sites through $z$ after leaving $m_i$ have
odd part different from $m_i$, as the preceding formulas show. The
added prefix therefore causes no early repeat. The total clock is at
most $\log_2(2X)+O(\ln Y)$, within the original deadline.

### Original source mass on both arms

Each selected physical unit label $M=M_i$ has an original cohort of
mass $\gg1/R$ observing its indicated parent and the merger. We give the
incoming construction also for bounded $F$, where earlier dyadic sites
could themselves be high. Choose $4\le e\le9$ with $2^eM=4\bmod9$.
The two odd units $(2^eM-1)/3$ and $(2^{e+6}M-1)/3$ are above $R$,
are $O(R)$, and have the same next odd site $m_i$. At most one can be
periodic, since on an odd cycle a vertex has only one periodic predecessor.
Take a nonperiodic one, $r$. The [clocked landing construction](../how-many-paths-reveal-a-new-high-site.md)
gives an original cohort of weight $\gg1/r\gg1/R$ first entering at or
below $r$ at $r$, with room under the absolute deadline for the remaining
$O(\ln Y)$ steps. In detail, its factor-four source intervals supply
$\gg Q/r$ starts in $(Q/4,Q]$ by the ordinary clock bound
$3\ln(Q/r)/\ln(4/3)+O(\sqrt{\ln Q}+1)$; summing reciprocal weights over
complete intervals in $[X,X^{1.001}]$ gives the normalized floor.
The margin follows from $3/\ln(4/3)<8/\ln2$.
[Weaver, Theorem 14, equations (40)–(41)](../../../../sources/weaver-2026-uniform-first-landing-floor.md)

The route from $r$ first enters at or below $R$ at $M$. A return to
the incoming source path up to and including $r$ would make $r$ periodic.
All further incoming sites down to $m_i$ are dyadic multiples of $m_i$.
After leaving $m_i$, the rising part has strictly larger odd parts, as
do the terminal chains: their odd parts $p$ and $z/4$ exceed $m_i$
by $D^\ell\ge16F$ and the formulas above. There is no premature stop,
even for a bounded ratio $F$. The cohorts for different labels are
disjoint by their first physical $R$-entry.

For each $z$ at least one of the two different parents is unselected.
Summing the corresponding disjoint cohorts gives
$P(X,R)\gg (Y/F^\rho)/R=F^{-(\rho-1)}$, which is (2).
If $F$ fails to tend to infinity, take a bounded-$F$ subsequence and
apply (2) there. This proves the other direction of (1).

## Certificates

The [finite checker](check_merger_arms.py) replays two-arm examples and
the first-arrival selection rule. Its [receipt](check_merger_arms.json)
includes an example at $Y=8192$ where both parents, $59048$ and $9841$,
exceed the gate and meet at $29524$. The limiting upper and the
source-mass floor use the written arguments above.

## Scope

Even at a merger where **both** parents are coprime to three, their
original visit probabilities need not be comparable. In the range of
(2), take the largest site $V$ observed among all sources. The two-arm
construction gives $V\ge4z>3Y+1$. On its first observed occurrence its
predecessor must be the odd $v=(V-1)/3$: an arrival from $2V$ would
contradict maximality. An earlier odd departure after $R$-entry was
needed to reach $v>R$, so $v$ and $2V$ are both units modulo three.
One is observed and the other has zero observed weight.

There is a quantitative version when also $F\to\infty$. Take $V$ to
be the largest site seen from a unit first $R$-landing. It still exceeds
$3Y+1$. The [complete unit-landing cohort](../how-many-paths-reveal-a-new-high-site.md)
gives the odd parent original visit probability $\gg1/R$. The even
parent $2V$ can only be observed by sources whose landing $m$ is
divisible by three. All such sources are dyadic multiples of $m$, as
every odd departure makes a unit. For each $m$ their unnormalized
reciprocal weights sum to at most $2/X$, and the full normalizer is
of order $\ln X$. Thus the other parent has probability
$O(R/(X\ln X))$. This separates the two individual weights without
giving a positive lower limit for the larger one.

Deleting the unselected incoming edges leaves at most one incoming and
one outgoing edge per vertex. At a growing height gap the probability
that any observed high parent uses a deleted edge tends to zero. Many
paths may already have joined below the gate and follow the same retained
edges all the way up. The unrestricted maximum over high sites at the
square-root cutoff and full square-log clock still depends on that case.
The two-arm construction reaches its stated polynomial cutoff range;
it supplies no pair of square-root climbs at arbitrarily large heights.
Novelty beyond the cited work is undetermined.
