---
id: descent-histories-allow-opposite-late-rebound-behaviors
kind: result
title: Complete descent histories allow opposite late rebound behaviors
status: written
claim: >
  Two perturbations of ordinary positive 3x+1 can agree with any prescribed
  finite observations, every fixed congruence eventually, and the four Lau
  predecessor bounds. Their entire paths through a growing low threshold
  couple to the native path with power-small error. The ordered list of all
  high visits with their clocks couples through a subcritical logarithmic
  deadline with Gaussian error. In one map every orbit is bounded and the
  square-root experiment has vanishing probability of any high at any
  deadline. In the other a single high has positive lower weight at every
  sufficiently large scale of the square-log experiment.
authors:
  - OpenAI Codex research sessions (GPT-6, directed by Santiago Armstrong)
created: 2026-12-09
depends_on: [arrival-time-and-height-of-a-rare-rebound, fast-descent-between-low-thresholds-has-a-gaussian-bound, fixed-moduli-do-not-control-late-rebounds, sparse-edits-realize-the-post-descent-clock-bound, tao-transport-gives-power-savings-on-reciprocal-windows]
assumes: [inselmann-2024-shortcut-trajectory-approximation, lau-2026-all-cutoff-predecessor-density, monks-2006-sufficiency, tao-2019-almost-all]
tags: [convergence, first-passage, perturbation, rebound, occupation]
---

# Complete descent histories allow opposite late rebound behaviors

## Statement

Let $C$ be ordinary positive Collatz. Fix an integer modulus and finitely
many exact native path prefixes. There exist two deterministic maps $B,P$
of the positive integers with the following properties. Both halve every
even integer and take each odd $u$ to a positive even integer at most
$3u+1$. They preserve the specified prefixes and modulus. For each fixed
modulus $m$, both agree with $C$ modulo $m$ at every sufficiently large
input. The ratios of their outputs to $C(u)$ tend to one. Each differs
from $C$ on at most $O(\ln(2U))$ inputs through $U$. Both obey the four
[all-cutoff predecessor inequalities of Lau](../../../sources/lau-2026-all-cutoff-predecessor-density/README.md)
with their original constants, ordinary and odd clocks, as well as the
two-sided ordinary and shortcut trajectory estimates of
[Inselmann](../../../sources/inselmann-2024-shortcut-trajectory-approximation.md).

Use the same integer $n$ with weights proportional to $1/n$ on
$[X,X^{1.001}]$ for all three maps. For $X\ge2W$, outside probability
$O(W^{-c})$ their **entire ordinary histories from $n$ through first
entry at or below $W$** coincide, including the entry site. An infinite
history on nonentry is allowed. In particular this controls every test
of the path up to that entry with a single error bound.

For the experiment of interest put $Y=\lfloor(\log_2 X)/2\rfloor$.
Stop each map at its own first 1, first repeat or $8\lceil\log_2n\rceil$
steps, terminal included. After its first entry at or below $R$, record
the **ordered list** of every high integer $y\ge Y$ visited through the
next $K$ ordinary steps, with its time from that entry. A missed entry
gives an empty list. Let $L=\ln R$, $\mu=3/\ln(4/3)$ and
$h=2/\ln(3/2)$. Fix $0<\beta_0<1$. Uniformly for $Y^{\beta_0}\le R<Y$,
$v\ge1$ and nonnegative integer deadlines satisfying
$$
                         K\le\mu L+h\ln Y-v\sqrt L,
$$
the three lists **are equal on the same start** except on probability
$O_{\beta_0}(e^{-c_{\beta_0}v^2})$. This includes cutoffs from which
high visits are frequent. The lists include all revisits allowed by the
original stop.

At $R=\lfloor\sqrt Y\rfloor$, the probability of **any** high under $B$
tends to zero uniformly in $K$, even with no bound on the clock after
entry. Under $P$ there is a single high integer $y_Y$ visited with
positive lower probability at **every** sufficiently large scale for
$K=\lceil(\ln Y)^2\rceil$. In fact this already holds for
$K=\lfloor k\ln Y\rfloor$ for every fixed $k>\mu/2+h$. These are
probabilities of the original samples. The exact native map's long-clock
maximum remains open.

## Proof

### Convergent outputs in short relative intervals and specified residues

For each fixed modulus $M$, residue $a$, and $0<\epsilon<1$, every
sufficiently large interval $((1-\epsilon)t,t]$ contains an integer
congruent to $a\pmod M$ whose native path reaches 1.

First take an odd modulus $b$ and the residue 1. Let $l$ be the order
of 2 modulo $b$ (take $l=1$ for $b=1$). For every $j\ge0$ start at a
power $2^d$ with $d$ a large multiple of the order of 2 modulo $b3^j$.
Apply the inverse operation $J(y)=(4y-1)/3$ exactly $j$ times.
The result is
$$
                 z_j=1+(4/3)^j(2^d-1).
$$
At each stage the prospective inverse is integral and odd. Its forward
path reaches $y$ via $4y$ and $2y$. Hence $z_j$ reaches 1 and is
$1\pmod b$. Modulo $l\ln2$, its logarithm is as close to
$j\ln(4/3)$ as desired by increasing $d$. Irrationality of
$\ln(4/3)/(l\ln2)$ follows by unique factorization. Take finitely many
such $j$ whose phases have gaps less than half the desired log-interval
width, then choose their exponents $d$ large enough to preserve the gap
bound. Multiplication by $2^{kl}$, $k\ge0$, fills every sufficiently
large log-interval of that width and preserves the residue and convergence.

For general $a,M$, the [sufficiency theorem of Monks](../../../sources/monks-2006-sufficiency.md)
applied to the component of 1 gives an integer $x_0\equiv a\pmod M$
whose shortcut path reaches 1. Fix a word realizing this and add enough
complete laps at 1 that its length $D$ is at least $v_2(M)$. Let $s$ be
its number of odd letters. Replacing its endpoint 1 by a convergent
integer $z\equiv1\pmod{3^s M_{\rm odd}}$ gives the starting integer
$$
                    x=x_0+2^D(z-1)/3^s.
$$
It has the same first $D$ shortcut parities since $x\equiv x_0\pmod{2^D}$,
and the affine word formula gives endpoint $z$. It has the required
residue modulo $M$. This positive affine change of variable sends the
preceding relative-interval conclusion (with a slightly smaller width)
to the claimed one. There are only finitely many residues for fixed $M$.

### The bounded modification

Each unbounded native orbit has no repeated state and eventually leaves
every finite interval. Two such paths lie in the same component exactly
when they meet. Choose one forward odd-to-odd path in every unbounded
component. There are at most countably many. Visit each chosen path
infinitely often in a single list. At visit $i$ choose a later odd site
$u_i$ of this path above all previously chosen sites, the finite
prescribed observations, and $2^i$. Impose any further lower threshold
needed below. If there are no unbounded paths, take $B=C$.

For the $i$th edit let $M_i$ be a multiple of twice the prescribed
modulus and of $i!$. Choose $u_i$ so large that there is a convergent
integer $z_i$ in $((1-1/(i+2))(3u_i+1),3u_i+1]$ congruent to
$3u_i+1\pmod{M_i}$. Put $B(u_i)=z_i$ and leave every other native
edge intact. Each new output is even and its native path reaches 1.
No edit occurs anywhere on a bounded native orbit. An unbounded native
path joins its component's representative and sees some edit at or
after the join. On its first edit it enters the unchanged basin of 1.
Thus every $B$-orbit is bounded. This construction can spare any
prescribed finite prefixes. Its positive cutoffs may be increased so
the count of edits through $U$ is at most any prescribed nondecreasing
integer function tending to infinity. The choice by unbounded components
is an existence argument with no asserted algorithm for finding them.

Take $P$ to be the map from the [fixed-congruence construction](fixed-moduli-do-not-control-late-rebounds/README.md).
It has the specified sparsity, congruences, finite agreement, output
bound, and the stated positive common high beyond the critical clock.

### Coupling the histories and all high visits

The union of the two edit sets has counting function $O(\ln(2U))$.
A first discrepancy before the native $W$-landing requires the native
path to visit this set before that landing. The [ordinary pre-entry
estimate](tao-transport-gives-power-savings-on-reciprocal-windows.md)
bounds this event together with nonentry by $O(W^{-c})$, using, for
example, counting exponent $1/2$. Thus a common draw gives the claimed
coupling up to the landing at every growing $W$.

For timed lists the nonnegative deadline implies $v\le C_{\beta_0}\sqrt L$.
Take $W=\lfloor\exp(\eta v\sqrt L)\rfloor$ with a sufficiently small
fixed $\eta>0$ so $2\le W<R$ and $(\mu+h)\ln W\le v\sqrt L/4$ for
large $R$. The coupling fails with probability $O(W^{-c})=O(e^{-c'v^2})$.
Write $A_R,A_W$ for raw native entry clocks. The finite-early tail in
the [Gaussian descent bound](fast-descent-between-low-thresholds-has-a-gaussian-bound.md)
shows, outside a further $O(e^{-c'v^2})$, that any finite passage costs
at least $\mu\ln(R/W)-v\sqrt L/2$ from $R$ to $W$. Constants cover
bounded $v$. Each of the three maps $F$ satisfies
$F^2(x)+2\le(3/2)(x+2)$ and $F(x)+2\le3(x+2)$ by parity and its upper
bound on odd outputs. Any later high from $w\le W$ costs at least
$h\ln(Y/W)-O(1)$ more clocks. Adding the two lower bounds leaves the
first possible post-$W$ high strictly past $K$. The clocks, stopping
decisions and sites through the $W$-landing agree. This proves equality
of the full time-marked lists, including those empty by early stopping.

In particular all three maps inherit the same [rare rebound coefficient,
arrival time and overshoot law](arrival-time-and-height-of-a-rare-rebound/README.md)
at every ratio $1\ll F=Y/R\le(\ln R)^b$ for fixed $b>0$. Take
$v=D_b\sqrt{\ln\ln R}$ with $D_b$ large so the common-history error
is $o(1/F)$ and use the smaller of the two resulting deadlines. At
$R=Y-1$ and $K=\lfloor\ln Y\rfloor$, the same coupling and the native
bound give a lower limiting probability at least $2/3$ of a recorded
high for each map, with probability tending to zero for every single
high site, uniformly over the sites. Both examples compare data on
actual rebounds with the original denominator.

For the square-root experiment fix $W$. Under $B$ the finitely many
sites at most $W$ have a finite joint forward maximum. Once $Y$ exceeds
it, an observed high must precede the first $W$-entry. On the common
history event this costs $O(W^{-c'})$ by the native power-gap estimate
for all highs before $W$ in the [same Gaussian descent proof](fast-descent-between-low-thresholds-has-a-gaussian-bound.md#the-remaining-observation-window).
Add the coupling error, take the upper limit in $Y$, then let $W$ grow.
The argument is uniform in the observation deadline.

### The clock envelopes and the four predecessor bounds

The cited construction already verifies these properties for $P$. For
$B$ fix a large octave $[U,2U)$ and take $W=\lfloor U^\delta\rfloor$
with a sufficiently small constant $\delta>0$. The preceding coupling
fails on at most $O(U^{1-c\delta}\ln U)$ octave inputs: the reciprocal
window starting at $U$ contains the octave, its normalizer is $O(\ln U)$,
and the weights differ by at most two within the octave. For either
clock write $\nu=3/\ln(4/3)$ in ordinary time or $2/\ln(4/3)$ in
shortcut time. Outside the native power-small exceptional set, the
native log height through time $J=\lfloor\nu\ln n\rfloor$ differs from
$\ln n-t/\nu$ by at most $\delta\ln n$. If entry at $W$ is before $J$,
at most $\nu(\ln W+\delta\ln n)+1$ of these clocks remain, by the native
lower envelope at entry. Each modified step grows by a factor at most
four, and all heights are positive. Thus after entry the modified log
height and the nominal log height are both $O(\delta\ln n+1)$ until $J$.
If entry is later, the whole tested path agrees. Taking $\delta$ small
for any given tolerance and summing dyadic octaves retains a power-saving
exceptional count in both Inselmann estimates.

For Lau's bounds use $H=2^{2^{2^{163}}}$ and $q=25/11$. The native
proof supplies a fixed $D\ge2^{100}$ with $H\ge2^{212}D^3$. Before
rounding, for $N\ge Hs$ and $3\nmid s$ it supplies at least
$N/[2^{212}(Ds)^q]$ odd starts in $[N/32,N)$ with both stated clocks
to $s$ and its odd part. These inputs and their exact locations in the
upstream proof are recorded in the [unrounded Lau estimate](sparse-edits-realize-the-post-descent-clock-bound/README.md#the-four-explicit-lau-bounds-on-the-perturbed-map).

For any target $t$ with bounded native future, every native witness
has bounded future and its route is unchanged. Otherwise write
$t=2^b v$, with $v$ odd and $3\nmid v$. Among $b+6,\ldots,b+17$ there
are two exponents $e$ with $2^e v\equiv4\pmod9$. Each gives an odd
unit $s=(2^e v-1)/3$ whose next odd native site is $v$. At most one
of these parents lies on the chosen odd ray of this unbounded component:
the ray never visits $v$ twice. Choose the other parent. No native
path reaching it can have already used an edited departure, since the
edits in this component lie on that forward ray. The path from $s$ to
$t$ uses at most 18 ordinary clocks and reaches $v$ in one odd clock.
No departure from $v$ is needed. Here $21\le s/t<2^{16}$, so the extra
clocks fit $10.46\ln(s/t)$ and $3.4881\ln(s/t)$ respectively.

For $N\ge Hs$, the unrounded count at $s$ is at least $N/(Ht^q)$,
since $D^{3-q}>(2^{16})^q$. Add clock allowances before flooring.
If $N<Ht^q$ the required rounded count is zero. In the remaining
range $Ht^q\le N<Hs$ the required count is less than $2^{16}$ and
$t^{q-1}<2^{16}$ implies $s<2^{32}$. Choose $2^{16}$ distinct
exponents $6\le f<2^{18}$ satisfying $2^f s\equiv1\pmod3$. Each
odd $n_f=(2^f s-1)/3$ is a native ancestor of $s$, is strictly below
$2^{2^{18}+32}<H\le N$, and has $n_f/t\ge5\cdot2^f$. At most $f+19$
ordinary clocks and two odd clocks suffice, both within Lau's budgets
by that last ratio. The starts are distinct and retain all departures
through the two targets. This gives the general joint statement at
every cutoff and its three specializations with the original constants.

## Scope

These two maps have opposite late-window outcomes even when the data
include whole ordered trajectories through growing cutoffs, observations
of genuine early rebounds, every fixed congruence eventually, and the
named predecessor counts and trajectory estimates. The bounded map also
leaves every bounded native path exactly intact. Choosing between the
two outcomes for the native map requires information about its exact
forward continuation after a fixed low entry. The theorem makes no
claim about the existence of an unbounded native component. The earlier
[congruence-preserving map](fixed-moduli-do-not-control-late-rebounds/README.md)
supplies the positive-concentration side. Novelty beyond the cited
comparisons is undetermined.
