---
id: post-descent-clock-concentrates-between-low-thresholds
kind: result
title: The ordinary clock between two low Collatz landings concentrates
status: written
claim: >
  In the reciprocal ordinary 3x+1 experiment the first-R to first-W
  time differs from mu log(R/W) by at most C u sqrt(log R), outside
  probability O(exp(-c u^2)+(log W)^(-a)), for X>=R^1.001, R>W
  sufficiently large and u>=1. Here mu=3/log(4/3). This yields a
  vanishing rebound bound up to a diverging multiple of sqrt(log R)
  below the critical logarithmic clock and a finite weighted bracket
  for every target set at the square-logarithmic deadline.
authors:
  - OpenAI Codex research sessions (GPT-6, directed by Santiago Armstrong)
created: 2026-12-08
depends_on: [power-sparse-sets-are-avoided-through-first-descent]
assumes: [tao-2019-almost-all]
certificates: [check_transit.py]
evidence: [check_transit.json]
tags: [convergence, first-passage, ordinary-clock, rebound]
---

# The ordinary clock between two low Collatz landings concentrates

## Statement

Sample positive integers $n$ from $[X,X^\gamma]$ with weights proportional to
$1/n$, where $\gamma=1.001$. Write $C$ for the ordinary positive Collatz map,
$C(n)=3n+1$ at odd $n$ and $C(n)=n/2$ at even $n$.
Let $A_H$ be the first ordinary clock with $C^{A_H}(n)\le H$ on the unrestricted
trajectory, taking $A_H=\infty$ on nonentry. All logarithms below are natural
unless a base is displayed. Put $\mu=3/\ln(4/3)$ and $b=2/\ln(3/2)$.

One may take $C_0=200000$ in the clock width below. There are absolute
positive constants $c,a$. For every sufficiently large
$W<R$, $X\ge R^\gamma$ and $u\ge1$, both landings occur and

$$
 |A_W-A_R-\mu\ln(R/W)|\le C_0 u\sqrt{\ln R}
 \tag{1}
$$

outside probability $O(e^{-cu^2}+(\ln W)^{-a})$. For every fixed $\theta>0$,
failure to make the two landings or a visit above $R^{1+\theta}$ between them
has probability $O_\theta((\ln W)^{-a})$, after decreasing $a$ if necessary.

For the [stopped experiment](../high-target-concentration-tests-convergence/README.md),
put $Y=\lfloor(\log_2 X)/2\rfloor$ and $R=\lfloor Y^\beta\rfloor$ with
$0<\beta<1$. Observe the original trajectory through its first 1, first
repeat, or $D(n)=8\lceil\log_2 n\rceil$, including the terminal state.
Only the segment beginning at its first $R$-landing and lasting at most $K$
further ordinary steps counts. A path stopping before landing contributes
zero. Let $q_X(B,K)$ be the original weight fraction visiting any member
of $B\subseteq[Y,\infty)\cap\mathbb N$ in this segment.

For $L=\ln R$ and $v\ge1$, the early-rebound bound is

$$
 q_X\big([Y,\infty),\lfloor\mu\ln R+b\ln Y-v\sqrt L\rfloor\big)
 \ll_\beta e^{-c_\beta v^2}+L^{-a'}
 \tag{2}
$$

with $a'>0$, taking a negative window as empty. In particular any
$v=v(Y)\to\infty$ gives vanishing probability. At a clock
$\lfloor(\beta\mu+b)\ln Y-\sqrt{\ln Y\,\ln\ln Y}\rfloor$ the bound is a
negative power of $\ln Y$. This gives a rate approaching the coefficient
of the [fixed-coefficient upper bound](../long-rebounds-after-first-descent-are-rare/README.md).
The genuine paths constructed there for $\beta=2/3$ reach the gate within
$2\ln Y$ steps at unbounded scales, inside this last window.

At $K=\lceil(\ln Y)^2\rceil$ there is also a computable two-sided bound
for each $q_X(B,K)$ given membership in $B$ on the finite list of
observed sites. It uses only paths from an odd reciprocal sample
with starts at most $W^{\gamma^3}$, for instance with $W=\lfloor\ln Y\rfloor$.
Its two observation times differ by $O(u\sqrt L+1)$ ordinary steps.
The additive probability error is the one in (1). The construction and
the precise stopping conventions are given below.

## Proof

### Comparing the physical landing with a smaller source

Write $N_x$ for an odd integer drawn with reciprocal weights on $[x,x^\gamma]$
and $P_H$ for first passage to an odd site at most $H$ under the odd-to-odd map.
Use a separate symbol on failure. Let $z$ be the last element at least $H$
of $z_i=X^{\gamma^{-i}}$, $i\ge1$, where $X\ge H^\gamma$.
Then $H\le z<H^\gamma$. The law of $P_H(N_X)$ is within
$O((\ln H)^{-a})$ in total variation of $P_H(N_{z^\gamma})$.

Indeed the comparison is exact at $z_1$ with reference source $N_X$.
At two consecutive grid scales Tao compares the images from the two larger
odd source windows at error $O((\ln z_i)^{-a})$. His separate power bound
on nonentry lets us distinguish failure from landing at 1. Lower passage
maps compose, including failure. Total variation decreases under each map,
and the sum of the errors through $z$ is bounded by a geometric series
times $(\ln z)^{-a}$. Project once more from $z$ to $H$.
[Tao, corrected Proposition 1.11, equations (1.18)–(1.20)](https://arxiv.org/html/1909.03562v7#S1.SS3)

The odd part of the original all-integer source is within $O(1/\ln X)$
in total variation of $N_X$. At initial valuation $s$ the unnormalized
odd weights are $2^{-s}/m$ on $[X/2^s,X^\gamma/2^s]$. The odd harmonic
weight of its symmetric difference with $[X,X^\gamma]$ is $O(1+s)$,
by summing over the two multiplicative end intervals (truncate at 1 if
needed). Sum against $2^{-s}$ and normalize by a total comparable to
$\ln X$. This proves the claim for arbitrary tests of the odd part.

From any start above $H$, a successful first odd landing uniquely
determines the first physical landing. It is the unique dyadic multiple
of that odd site in $(H/2,H]$. The first physical crossing is a halving
and all intervening halvings end at that odd site. This also covers a
crossing on the initial even chain. Thus any test of the entire path
starting at the physical landing, including failure, can be compared with
the same test from $N_{z^\gamma}$. Its starts are in $[H^\gamma,H^{\gamma^3}]$.

### One descent over a small change of scale

Put $r=.99$, fix $H^r\le h\le H$ and use the smaller source just described.
Write $T$ for the shortcut map, taking an odd $n$ to $(3n+1)/2$. Observe
$J=\lfloor .4\log_2 H\rfloor$ shortcut departures. If $S_i$ counts odd
departures in the first $i$ steps, write $B_i=S_i-i/2$. The first $J$
parities give a bijection from residues modulo $2^J$ to binary words.
Indeed, for each fixed prefix of length $i$, shifting the initial integer
by $2^i$ changes the endpoint by $3^{S_i}$, an odd number, so the two
lifts have opposite next parity. On odd inputs the first bit is one.
For every union of the resulting odd classes the prefix count differs
from its periodic mean by $O(2^J)$. Partial summation on the reference
interval starting at $z^\gamma$ gives total-variation error
$O(2^J/(z^\gamma\ln z))$ from the fair remaining bits. The exponential
maximal inequality for fair bits consequently gives
$\Pr(\max_{i\le J}|B_i|>1+t)\ll e^{-c t^2/J}+H^{-c}$.
For example, exponentiating the centered partial sums gives a positive
supermartingale after division by $(\cosh(s/2))^i$. Stopping at the first
threshold, using $\cosh(s/2)\le e^{s^2/8}$, then optimizing $s$ gives
the stated bound for both signs.

Both entrances occur by $J$ except with probability $O(H^{-c})$.
Otherwise all shortcut departures before $J$ exceed $h$, and if
$S_J\le .55J$, their exact affine ratios give
$\ln T^J(m)\le\gamma^3\ln H-J(\ln2-.55\ln3)+J/(3h)<.99\ln H$.
Here $.4(\ln2-.55\ln3)/\ln2>.05>\gamma^3-.99$. The other case has
exponentially small binomial probability in $J$.

Let $i,j$ be the two first shortcut clocks, $d=B_j-B_i$ and
$\lambda=\ln2-(\ln3)/2$. Each odd departure from $x$ contributes
$\ln(1+1/(3x))$ beyond its multiplicative part. The combined correction
$E$ between the entrances lies in $[0,J/(3h)]$. The ordinary clock adds
one extra step for each odd shortcut departure. Consequently

$$
 \ln(T^i m/T^j m)=\lambda(j-i)-d\ln3-E,\qquad
 A_h-A_H=\mu\ln(T^i m/T^j m)+(1+\mu\ln3)d+\mu E .
$$

The log ratio of the two physical landings differs from $\ln(H/h)$ by at
most $\ln2$. Taking $t=u\sqrt{\ln H}$ proves (1) on this single segment
with error $O(e^{-cu^2}+(\ln H)^{-a})$ after transport to the original
source. Also the largest intermediate ordinary site is at most
$2H\exp(2\ln3\max_{k\le J}|B_k|+J/(3h))$. The factor two includes
the even value omitted at an odd departure. Taking $t$ a sufficiently small
fixed multiple of $\theta\ln H$ gives the separate peak estimate on
this segment with error $O_\theta(H^{-c_\theta}+(\ln H)^{-a})$.

### Summing the clocks and applying the climb bound

Use $H_i=R^{r^i}$, stopping at $W$ and shortening the last segment
to end exactly at $W$. At segment $i$ use $u_i=u\sqrt{i+1}$. The
segment estimates all concern the original source. A union bound uses
$\sum_i e^{-c u_i^2}\ll e^{-c' u^2}$ and
$\sum_i(\ln H_i)^{-a}\ll(\ln W)^{-a}$. The clock centers telescope and
$\sum_i u_i\sqrt{\ln H_i}\le u\sqrt L\sum_{i\ge0}\sqrt{i+1}\,r^{i/2}$.
For sufficiently large $W$ the one-segment clock error on the good event
is at most $70u_i\sqrt{\ln H_i}$, by the preceding identity with
$\mu<11$, $1+\mu\ln3<14$, $\mu\ln2<8$ and $\mu J/(3h)<1$.
Cauchy–Schwarz bounds the displayed series by $(1-\sqrt r)^{-3/2}$.
Since $\sqrt{.99}<.995$, its product with 70 is below 200000.
This proves (1). The per-segment peak estimate, summed separately, gives
the stated bound for exceeding $R^{1+\theta}$.

For (2) choose $W=\exp(L^{1/4})$ and $\theta>0$ with
$\beta(1+\theta)<1$. On the good event the path stays below $Y$ until
its first $W$-landing. Each pair of ordinary steps satisfies
$C^2(x)+2\le(3/2)(x+2)$, by the three cases of odd $x$, $4\mid x$,
and $x\equiv2\pmod4$. Also $C(x)+2\le3(x+2)$. From a site at most $W$
a climb to $Y$ therefore needs at least $b\ln(Y/W)-O(1)$ steps.
In total a high visit requires at least
$\mu\ln R+b\ln Y-C_0u\sqrt L-(\mu+b)\ln W-O(1)$.
Choose $u=v/(2C_0)$ for large enough $v$ and absorb bounded $v$ into the
implied constant. An earlier stopping rule only shortens this path.

### A weighted comparison at the full square-logarithmic deadline

Fix any growing integer $W<R$ and $u\ge1$. For the quantitative work
estimate below one can take $W=\lfloor\ln\ln Y\rfloor$. Put
$M=\mu\ln(R/W)$ and define
$h_- =\lfloor K-M-C_0u\sqrt L\rfloor$,
$h_+ =\lceil K-M+C_0u\sqrt L\rceil$.
Use the preceding grid at cutoff $W$ with the original $X$, giving
$z\in[W,W^\gamma)$. Enumerate the odd $m$ in $[z^\gamma,z^{\gamma^2}]$
with weights $1/m$ and their full normalizing sum. Follow each for at
most $\lfloor.4\log_2 W\rfloor$ shortcut steps to its first
physical $W$-landing. Assign a miss the empty record. From the landing
keep the ordinary sites through the first 1, the first local repeat or
$h$ further steps, including the terminal site. Let $F_W(B,h)$ be
the resulting mass visiting $B$, and put it equal to zero for $h<0$.
The weight depends on $X$ through its grid point $z$.

For $K=\lceil(\ln Y)^2\rceil$, uniformly in all high target sets $B$,

$$
 F_W(B,h_-)-E\ \le\ q_X(B,K)\ \le\ F_W(B,h_+)+E,\qquad
 E\ll_\beta e^{-c u^2}+(\ln W)^{-a_1}.
 \tag{3}
$$

In particular the upper bound for the largest site weight uses
$\max_{y\ge Y}F_W(\{y\},h_+)$ and **one** additive error. No factor
for the number of sites is needed. A choice such as
$u=\sqrt{\ln\ln R}$ makes the error tend to zero with a clock
uncertainty $O(\sqrt{\ln R\,\ln\ln R})$. With this choice and the
displayed small $W$, evaluating the underlying paths costs
$O((\ln Y)^2(\ln\ln Y)^{\gamma^3})$ trajectory steps. This counts
iterations only. The exact grid comparisons, integer sizes, reciprocal
normalizations and indexing of distinct high sites have additional costs.

Here are the stopping details. By (1) and the pre-$W$ peak bound,
up to the stated error the transit consumes between
$M-C_0u\sqrt L$ and $M+C_0u\sqrt L$ clocks and has no high visit.
The original horizon therefore leaves between $h_-$ and $h_+$ clocks
after the landing, subject to the other stopping rules. The landing
comparison at $W$ estimates the two suffix tests. Truncating the smaller
source at $\lfloor.4\log_2 W\rfloor$ loses $O(W^{-c})$ by the same
binomial bound as above with upper cutoff $W$. The upper inequality already
follows because any stop along the original path can only remove sites.

For the lower inequality the global deadline leaves $K$ steps after the
first $R$-landing except with probability $O((\ln R)^{-a_1})$.
For completeness apply the clock argument first from the original
$n\in[X,X^\gamma]$ down to $X^{.99}$. The raw harmonic source on this
interval has the same parity-period estimate at $J=\lfloor.4\log_2X\rfloor$
with no first parity fixed. With error $O(X^{-c_\eta})$ all centered
prefix counts have absolute value at most $\eta\ln X$, for any fixed
$\eta>0$. Intersect with the event of reaching $X^{.99}$ by $J$,
which has the same bound as in the smaller source proof. The clock identity,
now starting at $n$, makes this first duration
$\mu\ln(n/X^{.99})+O(1+\eta\ln X)$. From $X^{.99}$ to $R$ use (1) with
$u=(\ln X)^{1/4}$, which adds error $O((\ln X)^{3/4})$ to the centered
clock. The requirement $X\ge(X^{.99})^\gamma$ holds.
As $\mu<8/\ln2$ and $K=o(\ln X)$, a sufficiently small fixed $\eta$
gives the promised spare time.

A repeat preceding the $W$-landing prevents a subsequent first visit
there. A repeat straddling it places the landing itself on a periodic
orbit. These periodic landings cost $O((\ln W)^{-a_1})$.
To verify this last estimate, periodic shortcut sites are power-sparse.
In $[V,2V)$ examine $j=\lfloor.1\log_2 V\rfloor$ parities. The number
with more than $.58j$ odd departures is $O(V^{1-\delta})$ for some
$\delta>0$, by the residue bijection and a binomial tail. The other
endpoints are at most $2V3^{.58j}/2^j+(3/2)^j=O(V^{1-\delta'})$
by the affine formula. The iterate is injective on the union of periodic
points, since each such point has a unique predecessor on its cycle.
Thus the periodic inputs in the octave also have a power saving.
The ordinary periodic points add at most the images $3x+1$ of periodic
odd shortcut inputs and retain this property after summing the octaves.
A physical $W$-landing is above $W/2$ and occurs strictly before passage
at $W/3$, or the latter passage fails altogether. The reciprocal
[sparse-set estimate](../power-sparse-sets-are-avoided-through-first-descent.md)
therefore bounds its periodic probability. Only the corrected-Tao part of
that result is used. Encountering 1 terminates both suffix observations
at the same site. This proves the lower inequality without assuming that
the transit clock and the landing value are independent.

## Certificates

The [checker](check_transit.py) tests the parity-word bijection, the
conversion from shortcut clocks to ordinary clocks, dyadic reconstruction
of physical landings, and inclusive stopping and observation rules. A
separate small example checks the two weighted suffix tests against the
original paths for every observed high singleton and their union, keeping
all prefix misses in the denominator. The
[receipt](check_transit.json) separates the finite comparisons from its
illustrations of the clock center. The tail bounds follow from the proof.

## Scope

Leen studies joint clock and landing laws, including Gaussian passage
estimates in other sampling regimes. Equations (1) and (2) use Tao’s
corrected stabilization of the landing label. The lower half of (3)
also uses his fine-scale mixing estimate, Proposition 1.14, through the
reciprocal sparse-set result. The geometric
summation yields an exponential upper tail in the squared deviation
parameter, with an additive transport error. It does not identify a
limiting clock distribution. [Related clock and landing literature](../../../../sources/leen-2026-brownian-collatz-orbits.md)

Equation (2) bounds the entire high-site event at every sufficiently
large scale. At the square-logarithmic horizon (3) gives a weighted
upper bound computable from small native starts. Its unknown constants
do not give a certified numerical error at a specified gate. Decay of
the largest weight in that smaller sample, including contributions of
any fast escape from a fixed seed, remains open. Novelty outside the
comparisons above is undetermined.
