---
id: width-of-a-high-interval-controls-its-rebound-probability
kind: result
title: The width of a high interval controls its rebound probability
status: written
claim: >
  In the original stopped reciprocal ordinary 3x+1 experiment, for
  floor(sqrt Y)≤R<Y the probability of visiting [y,y+d] after R-entry
  and before first entry below or at floor(R^.99) is between constant
  multiples of R d/y² up to additive O((ln R)^(-a)), uniformly for
  y≥Y and 0≤d≤y/3. The same bounds hold through the logarithmic deadlines
  in (1). At R=floor(Y/F), F>1 fixed, or R=Y−1, the maximum over y has an
  explicit leading constant for d/Y tending to zero more slowly than the
  error. At the full square-log deadline (2) prices the additional visits
  by an observation at the original square-root cutoff. On the selected
  gates of the geometric-band theorem at least two thirds in the limit
  inferior of the original sample at R=Y−1 rebound while avoiding its
  entire union of bands throughout the full window.
authors:
  - OpenAI Codex research sessions (GPT-6, directed by Santiago Armstrong)
created: 2026-12-09
depends_on: [fast-descent-between-low-thresholds-has-a-gaussian-bound, full-clock-rebounds-near-geometric-height-gates, post-descent-clock-concentrates-between-low-thresholds, rebound-probability-and-dispersion-at-nearby-scales]
assumes: [tao-2019-almost-all]
certificates: [check_rebound_intervals.py]
evidence: [check_rebound_intervals.json]
tags: [convergence, ordinary-clock, first-passage, rebound, renewal]
---

# The width of a high interval controls its rebound probability

## Statement

Draw an integer $n$ from $[X,X^{1.001}]$ with weight proportional to
$1/n$. Use ordinary positive $3x+1$, counting the odd departure and
the following halving separately. Stop at first 1, first repeated
site or $8\lceil\log_2 n\rceil$ ordinary steps, including the terminal
site. Put $Y=\lfloor(\log_2 X)/2\rfloor$, $R_0=\lfloor\sqrt Y\rfloor$,
$R_0\le R<Y$, and $S=\lfloor R^{.99}\rfloor$. Write $A_r$ for first
raw entry at or below $r$, infinite on nonentry. Let $q_R(B,K)$ be
the probability in the original sample of any observed visit to $B$
from $A_R$ through $A_R+K$. Give a miss or negative deadline weight
zero. Write $q_R^{\rm early}(B)$ for the corresponding event from
$A_R$ until strictly before $A_S$, within the original stop.

Set $L=\ln R$, $J=\lfloor(\log_2 R)/4\rfloor$,
$\mu=3/\ln(4/3)$ and $h=2/\ln(3/2)$. For $I=[y,y+d]$, $y\ge Y$,
$0\le d\le y/3$, there are absolute $a,c,C>0$ such that
$$
 c\,\frac{Rd}{y^2}-O(L^{-a})\le q(I)\le
 C\,\frac{Rd}{y^2}+O(L^{-a}).                                      \tag{1}
$$
Here $q$ can be $q_R^{\rm early}$ or $q_R(\cdot,K)$ for any
$2J\le K\le\lfloor\mu L+h\ln Y-\sqrt{L\ln L}\rfloor$. The constants
are uniform in the interval, the cutoff, and the eligible source $X$.
At length zero this gives a uniform upper for every individual high
integer. The lower estimate gives information when its main term
exceeds the additive error.

At the full $K=\lceil(\ln Y)^2\rceil$, or at any nonnegative $K$,
let $B$ be covered by finitely or countably many intervals
$[y_i,y_i+d_i]$ with $y_i\ge Y$ and $0\le d_i\le y_i/3$. For $v\ge1$
and $K'=\lfloor K-\mu\ln(R/R_0)+v\sqrt L\rfloor$,
$$
 q_R(B,K)\le q_{R_0}(B,K')
   +C\sum_i\frac{R(d_i+R^{4/5})}{y_i^2}
   +O(L^{-a}+e^{-cv^2}).                                            \tag{2}
$$
One source error prices the entire collection. In particular, on the
good indices of the [geometric height-gate theorem](../full-clock-rebounds-near-geometric-height-gates/README.md),
take $Y=H_j$, $R=Y-1$, and its union $\mathcal B_{j,Q}$. The full-window
probability of visiting the union is $O((\ln Y)^{-a'})$ for some $a'>0$
at its square-log parameters. Meanwhile at least $2/3-o(1)$ of the
original sample visits **some** high and avoids that whole union in
the same window. This last assertion concerns all high sites taken
together.

There is a sharp constant in (1). Fix $F>1$ and set $R=\lfloor Y/F\rfloor$,
or take $F=1$ and $R=Y-1$. Let $Z_i$ be a walk started at zero with
independent fair increments $\ln(3/2)$ and $-\ln2$, and let
$M=\sup_{i\ge0}Z_i$, $\lambda=\tfrac12\ln(4/3)$. Write
$$
 g_F(z)=\frac{\Pr(M>\ln(Fz))+\tfrac12\Pr(M>\ln(Fz/3))}
                  {\lambda z},\qquad z\ge1 .
$$
For widths $d$ with $u=d/Y\to0$ and $L^{-a}=o(u)$, either choice of
$q$ in (1) satisfies
$$
                  \sup_{y\ge Y}q([y,y+d])=(g_F(1)+o(1))u .          \tag{3}
$$
The interval starting at $Y$ attains the leading term. Strict tails
in $g_F$ specify its right limit even at an atom of $M$.
For example, the certified coefficients are
$8.437679783980\le g_1(1)\le8.437679783981$ and
$6.447181077614\le g_2(1)\le6.447181077615$.

## Proof

### The landing and the walk above the next low cutoff

The [two-segment coupling](../rebound-probability-and-dispersion-at-nearby-scales/README.md#coupling-the-two-short-trajectory-segments)
first transports the physical $R$-landing to that of a moderate odd
reciprocal source with error $O(L^{-a})$ in total variation. It
couples that source to a continuous log-uniform $U$ on $[V,V^\gamma]$,
where $\gamma=1.001$ and $R^\gamma\le V<R^{\gamma^2}$. In the
comparison experiment $U$ is independent of the shortcut bits through
$2J$. The first bit is odd and the others are fair. This follows by
coupling on complete aligned blocks of length $2^{2J}$, whose odd
residues give every parity word with odd first bit. The endpoint
blocks and within-block harmonic variation cost $O(2^{2J}/V)$.

With $M_i=3^{\#\text{odd bits through }i}/2^i$, each true shortcut
site differs from $UM_i$ by $O(R^{4/5})$. At an odd departure compare
the extra ordinary site with $2UM_{i+1}$, at the same error scale.
Except with probability $O(R^{-c})$, both paths agree on which side
of each threshold $R,S$ they occupy at all these clocks. For a fixed
time and odd count, the exceptional $U$ lie in a log interval of
length $O(R^{4/5}/S)$ at either crossing. There are $O(J^2)$ pairs.
The first landing is by $J$, and $S$ is reached within $J$ further
shortcut steps, with the same error by the binomial estimate in the
coupling. This comparison only tests $R$ and $S$ and works throughout
$R_0\le R<Y$. The underlying external input is the
[corrected Tao first-passage estimate](../../../../sources/tao-2019-almost-all.md).

After the forced odd bit, the first descent to $R$ is a downward
crossing of a level uniform in a log interval of length
$(\gamma-1)\ln V\asymp L$ by an independent fair walk. Let $H$ be
the positive drop to its first strict descending record from zero.
It lies in $(0,\ln2]$. These record drops are independent copies of
$H$, since the walk has negative drift. The excess below the uniform
level is within $O(1/L)$ in total variation of a variable $E$ with
density
$$
 f_E(t)=\Pr(H>t)/\mathbb EH,\qquad 0\le t\le\ln2.
$$
Indeed, partition the positive axis into successive intervals between
records. In averaging over the uniform level interval, include the
whole record intervals whose left endpoints lie in it. The two edge
changes have total length at most $2\ln2$. For any measurable set
$A$, the expected contribution of one included interval, conditional
on its left endpoint, is $\mathbb E|A\cap[0,H]|$. For the whole space
the same calculation gives $\mathbb EH$ times the expected number
of included intervals, which equals the averaging length up to
$2\ln2$. This proves the uniform total-variation estimate. An
immediate downward step has probability $1/2$ and gives $H=\ln2$,
so $1/(2\mathbb EH)\le f_E(t)\le1/\mathbb EH$ for $0<t<\ln2$.

The fresh walk $Z_i$ after landing is independent of $E$. In units
of $R$, its ordinary sites are $e^{Z_i-E}$ and, whenever the next
bit is odd, the inserted $3e^{Z_i-E}$. One can use its entire
infinite future for probability tests at heights at least $Y$.
After first model entry at $S$, the probability of ever regaining
$Y/3$ at a shortcut site is at most $3S/Y$, by the nonnegative
mean-one multiplicative martingale. The same bound with an absolute
factor holds when a tested boundary is lowered by $O(R^{4/5})$.
By the preceding comparison the model reaches $S$ by $J$ fresh steps
outside $O(R^{-c})$. This justifies discarding the infinite tail
when estimating the error of a hit event.

These early steps take at most $2J$ ordinary clocks from entry.
The original deadline leaves this much room except with probability
$O(L^{-a})$, and a periodic physical landing costs $O(L^{-a})$.
A repeat straddling first $R$-entry would make the landing periodic.
If both copies are after entry, any later interval hit has a copy by
the first repeat. For a hit before first $S$-entry that copy is also
before $S$-entry. A prior 1 would already have reached $S$.
This argument covers an interval hit after an earlier high in a
different interval. [Spare time and periodic landings](../post-descent-clock-concentrates-between-low-thresholds/README.md#a-weighted-comparison-at-the-full-square-logarithmic-deadline)

### How a high interval is reached

Put $s=\ln(y/R)\ge0$ and $\Delta=\ln(1+d/y)\le\ln(4/3)$.
Conditional on the walk, an individual shortcut height falls in
the interval only for a set of $E$ of length at most $\Delta$, and
only if $Z_i\ge s$. Its expected number of such eligible times is
$O(e^{-s})$. Indeed the chance of first reaching $s$ is at most
$e^{-s}$. At passage the overshoot is at most $\ln(3/2)$.
For any fixed $0<p<1$, $\rho=\mathbb Ee^{pZ_1}<1$ by strict
concavity. At the $k$th step after passage, the probability of being
at least $s$ is at most $(3/2)^p\rho^k$. For the inserted sites
use $s-\ln3$ in the same argument, starting at time zero if this is
negative. Summing and using the upper density of $E$ gives a model
hit upper $C e^{-s}\Delta$.

For a lower, stop the fresh walk when it first reaches $s+\Delta$.
Changing the odd probability to $3/4$ weights every prefix by
$e^{Z_i}$ and gives positive drift since $3^3>2^4$. The crossing
occurs almost surely under this law. Summing over the disjoint
crossing prefixes gives a fair crossing probability at least
$(2/3)e^{-s-\Delta}$. Conditional on this crossing, the interval
of $E$ making the crossing site lie in $[y,y+d]$ has length
$\Delta$ and is contained in $[0,\Delta+\ln(3/2)]\subseteq[0,\ln2]$.
The lower density of $E$ gives $c e^{-s}\Delta$. Since
$e^{-s}\Delta\asymp Rd/y^2$, the two model estimates have the
scale in (1).

To compare a whole interval with the true integer trajectory, widen
or shrink both endpoints by the coupling error $O(R^{4/5})$. A
model hit in either boundary strip costs $O(R^{1+4/5}/y^2)$ by
the upper just proved, also valid for $s$ bounded slightly below
zero. Empty shrunken intervals obey the same estimate. For an
interval cover use the widened intervals and sum the model uppers
before restoring the single total-variation error. In particular
$$
 q_R^{\rm early}(B)\le
 C\sum_i R(d_i+R^{4/5})/y_i^2+O(L^{-a}).
$$
This proves (1) for the early segment and gives the uniform
$O(L^{-a})$ comparison with the model hit probability for one interval.

### The original deadlines

For the logarithmic deadlines of (1) put $W=\lfloor\exp(L^{1/4})\rfloor$.
From $S$ until $W$ the chance of any high is $O(W^{-c})$ because
$S\le Y^{.99}$. The fixed power-gap estimate includes high visits on
nonentry at $W$. Except on $O(L^{-a})$ of the original sample, finite
$R$-to-$W$ passage takes at least
$\mu\ln(R/W)-\tfrac12\sqrt{L\ln L}$ steps. From $w\le W$, the
two-step inequality $C^2(w)+2\le(3/2)(w+2)$ requires at least
$h\ln(Y/W)-O(1)$ further ordinary clocks to reach $Y$. The sum
exceeds the stated $K$ since $(\mu+h)\ln W=o(\sqrt{L\ln L})$.
Together with the early comparison this proves (1) for $q_R$.
[Power gap and finite early-transit tail](../fast-descent-between-low-thresholds-has-a-gaussian-bound.md)

For (2) charge all visits before $A_S$ by the interval-cover bound.
If $S>R_0$, a high between $A_S$ and $A_{R_0}$ costs $O(R_0^{-c})$
by the same power gap. If $S\le R_0$, the early comparison already
covers every visit before $A_{R_0}$. On finite $R_0$-entry the
lower transit tail from $R$ to $R_0$ costs $O(e^{-cv^2})$;
otherwise all visits were counted in the pre-entry bounds. The
remaining original time from $R_0$ is at most $K'$. This proves (2),
including the case $R=R_0$ by direct time inclusion.

At a good geometric index take $v=\sqrt{\ln L}$, $R=Y-1$, and
$K=\lceil(\ln Y)^2\rceil$. Then $K'\le K$ for large $Y$. Even if
we cover the prescribed union by *every* band with index $l\ge j$,
the interval-cover sum is $O(Q^{-1}+Y^{-1/5})$ by the geometric
growth of $H_l$. Apply the previous full-clock estimate at $R_0$ to
the actual prescribed union. Finally the original full-clock
probability of any rebound at $Y-1$ is at least $2/3-o(1)$ by the
[near-gate rebound lower bound](../fast-descent-between-low-thresholds-has-a-gaussian-bound.md).
Subtract the union upper once.

### Sharp concentration for shrinking intervals

Here is the expected density of ordinary sites in the model. Write
$\tau=\inf\{i>0:Z_i<0\}$ and
$V(A)=\mathbb E\sum_{i<\tau}\mathbf1_{Z_i\in A}$.
We have $\Pr(\tau>i)\le\rho^i$ and
$\mathbb EH=\lambda\mathbb E\tau$ by summing the mean of each
increment on the event that it is taken. Decomposing the walk at
successive strict descending records gives its occupation measure
as the convolution of $V$ with the renewal measure of the negative
record drops. Convolving the latter with the law of $-E$ gives
Lebesgue measure on $(-\infty,0]$ divided by $\mathbb EH$.
Indeed the successive positive record intervals partition
$[0,\infty)$, so summing their probabilities of covering any point
gives one, exactly the convolution with the tail of $H$.

Reversing the increments of a finite prefix shows that $V$ also
counts the expected strict ascending records, including time zero.
No nonempty increment sum is zero, by unique factorisation. At
each ascending record the chance that it is the last is the same
number, by independent future increments. A last record exists
almost surely by negative drift. Summing over the records shows
this chance is $1/V(\mathbb R)=1/\mathbb E\tau$, and
$V/\mathbb E\tau$ is the law of $M$. Consequently the shortcut
occupation density on log heights in units of $R$ is
$\Pr(M>s)/\lambda$, choosing its right-continuous version. Add
the inserted sites shifted by $\ln3$ with weight $1/2$, since
the next bit is independent. After scaling heights by $Y$ this
is $g_{Y/R}(z)$ on $z\ge1$. This calculation concerns the
comparison walk; the original estimates use probabilities of a hit.

The density $g_F$ decreases, so the probability of hitting any
interval of length $u$ in $[1,\infty)$ is at most $u g_F(1)$ in
the model with fixed $F$. At $[1,1+u]$ the expected count divided
by $u$ tends to $g_F(1)$. To compare with the hit probability,
condition on the fresh bits. Only finitely many model sites can land
in $[1,2]$ as $E$ varies in $[0,\ln2]$. The expected number of
candidates is finite by the crossing and geometric-tail bound above.
Their unshifted log heights are distinct: equality would give
$2^{i-i'}=3^k$, hence $i=i'$, and the possible insertion at that
clock differs by $\ln3$. For sufficiently small $u$ the intervals
of $E$ for distinct candidates are therefore disjoint on each
fixed path. The conditional excess of expected count over hit
probability, divided by $u$, is bounded by a constant times the
candidate count since $f_E$ is bounded. Dominated convergence makes
the unconditional excess $o(u)$. Replacing $Y/R$ by its fixed
limit $F$ for the stated rounded cutoffs shifts log endpoints by
$O_F(1/Y)$ and changes the hit probability by $O_F(1/Y)$ using
the boundary-strip upper. The uniform $O(L^{-a})$ comparison
then proves (3).

## Certificates

The [checker](check_rebound_intervals.py) verifies the fair and
tilted weights of finite first-crossing prefixes, the maximal
overshoot, downward record drops, and the insertion of ordinary
odd outputs into a shortcut path. For the coefficients in (3), it
counts the fair prefixes surviving 768 steps without strictly
exceeding multiplier 1 or 2. From a survivor at multiplier $m$,
future crossing of level $b$ costs at most $m/b$ by the martingale
bound. Adding these residual upper probabilities to the observed
crossings gives rational enclosures for both infinite-horizon tails.
Finally $\lambda=\operatorname{atanh}(1/7)$ is enclosed by its
positive series and a geometric remainder. The
[receipt](check_rebound_intervals.json) records the outward-rounded
coefficients and finite controls.

## Remarks

The [earlier dispersion bound](../rebound-probability-and-dispersion-at-nearby-scales/README.md)
controls sets of at most $Y^{1-\delta}$ individual sites for fixed
$\delta>0$. An interval of width $Y/\ln\ln Y$ already exceeds all
those cardinalities at large $Y$. Formula (3) gives its largest visit
probability to leading order. The [previous singleton comparison](../fast-descent-between-low-thresholds-has-a-gaussian-bound.md#genuine-rebounds-at-the-highest-admissible-cutoff)
transfers individual targets between cutoffs at the same deadline.
Here (2) transfers an interval cover at once and retains the time
spent reaching the lower cutoff. At the square-root cutoff the
unrestricted full-clock maximum remains open. Even the positive
fraction avoiding the geometric bands at the larger cutoff could
be spread over many different high integers. Novelty beyond the
cited comparisons is undetermined.
