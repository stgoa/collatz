---
id: fast-descent-between-low-thresholds-has-a-gaussian-bound
kind: result
title: Fast descent between two low thresholds has a Gaussian upper bound
status: written
claim: >
  For the reciprocal ordinary 3x+1 sample the probability of a finite
  R-to-W passage v sqrt(log R) steps early is O(exp(-c v²)) down to W=1.
  The two-sided clock estimate including nonentry has additional error
  O(W^(-c)). For the stopped post-descent experiment this gives a pure
  Gaussian rebound upper below the critical logarithmic deadline and a
  finite residual-clock upper at every deadline, including square-log.
authors:
  - OpenAI Codex research sessions (GPT-6, directed by Santiago Armstrong)
created: 2026-12-08
depends_on: [post-descent-clock-concentrates-between-low-thresholds, rebound-probability-and-dispersion-at-nearby-scales, tao-transport-gives-power-savings-on-reciprocal-windows]
assumes: [tao-2019-almost-all]
tags: [convergence, first-passage, ordinary-clock, rebound, concentration]
---

# Fast descent between two low thresholds has a Gaussian upper bound

## Statement

Sample all integers in $[X,X^{1.001}]$ with weights proportional to $1/n$.
Use ordinary positive Collatz, halving even values and sending odd $n$ to
$3n+1$. Write $A_H$ for the first ordinary time at or below $H$ on the
raw path, infinite on nonentry. Put $\mu=3/\ln(4/3)$ and $L=\ln R$.
There are absolute $C,c>0$ such that for integers $R>W\ge1$, $R$ sufficiently
large, $X\ge\max(2R,R^{1.001})$, and $v\ge1$, with $M=\mu\ln(R/W)$,
$$
 \Pr(A_W<\infty,\ A_W-A_R<M-v\sqrt L)\le C e^{-cv^2}.                \tag{1}
$$
The probability of nonentry at $W$ or a finite clock error
$|A_W-A_R-M|>v\sqrt L$ is at most $C(e^{-cv^2}+W^{-c})$.
The input is Tao's corrected first-passage comparison. The finite-early
event in (1) permits a pure Gaussian tail even at $W=1$.
[Corrected first-passage input](../../../sources/tao-2019-almost-all.md)

For the stopped experiment set $Y=\lfloor(\log_2 X)/2\rfloor$, and stop at
first 1, first repeat or $8\lceil\log_2 n\rceil$ ordinary steps, including
the terminal site. Let $q_R(B,K)$ be the **original** sample fraction
visiting $B\subseteq[Y,\infty)\cap\mathbb N$ within $K$ ordinary steps
from its first physical $R$-entry, within that stop. Set it to zero on
a negative deadline, including when the displayed upper bounds on $K$
are negative. Write $b=2/\ln(3/2)$.

Fix $0<\beta_0<1$ and $0<\delta<1$. For $Y^{\beta_0}\le R<Y$, set
$K_v=\lfloor\mu\ln R+b\ln Y-v\sqrt{\ln R}\rfloor$. Then
$$
 \sup_{|B|\le Y^{1-\delta}} q_R(B,K_v)
       \le C_{\beta_0,\delta}e^{-c_{\beta_0,\delta}v^2}\quad(v\ge1).   \tag{2}
$$
If also $R\le Y^{1-\epsilon}$ for fixed $\epsilon>0$, (2) holds for the
whole high set $[Y,\infty)$ with constants depending on $\beta_0,\epsilon$.
This includes $R=\lfloor\sqrt Y\rfloor$. A fixed positive deficit times
$\ln Y$ in the deadline gives a negative power of $Y$. For example at
$R=\lceil 2Y^{\log_3 2}\rceil$ and $K=\lfloor2\ln Y\rfloor$ there is a
stopped original climb at every sufficiently large scale, while the
probability of any such climb is $O(Y^{-c})$. At $R=Y-1$ and
any growing deadline in (2), at least $2/3-o(1)$ of the original sample
visits some high site.

At **any** integer deadline $K$, the argument also gives a finite test.
In the same range $Y^{\beta_0}\le R<Y$, fix $2\le W<R$ and $v\ge1$ and put $T=\lfloor K-M+v\sqrt L\rfloor$.
Count the physical labels $w\in(W/2,W]$ whose path from $w$ visits $B$
through $T$ ordinary steps, stopping locally at first 1 or repeat. If
the count (zero for $T<0$) is at most $W^{1-\lambda}$ for fixed $0<\lambda\le1$, then
$$
                   q_R(B,K)\ll e^{-c v^2}+W^{-c'} .                  \tag{3}
$$
Here $B$ can satisfy the sparse-set condition in (2), or be the entire
high set under the stated power gap. The exponent $c'>0$ can depend on
$\lambda$ and the fixed sparsity or gap parameters. The test retains the
time already spent after first $R$-entry. It applies to
$K=\lceil(\ln Y)^2\rceil$ without a hypothesis on convergence.

## Proof

### The cost of an unusually fast or slow stage

Fix integers $H,h$ with $H^{.98}\le h<H$ and $H$ large. For a landing
$m\in(H/2,H]$ follow the shortcut map $T$, which combines odd steps with the
next halving. Put $J=\lfloor(.4)\log_2 H\rfloor$ and let $S_j$ count
odd departures through $j$ shortcuts. Under fair parity bits the maximal
probability for $|S_j-j/2|>t$ at any $j\le J$ is $O(e^{-c t^2/J})$.
This follows by stopping the exponential martingale for each sign and
optimizing its parameter. Each $J$-bit word specifies a single residue
class modulo $2^J$, by successive binary lifting. Covering the shell
by full periods therefore bounds the number of exceptional starting
labels by the fair probability times $O(H)$.

Failure to enter at $h$ by $J$ requires $S_J>.55J$, for large $H$. If
there were no entry, each departing state would exceed $h$. Summing the
logarithmic multipliers gives
$\ln T^J(m)\le\ln H-J(\ln 2-.55\ln 3)+J/(3h)<.98\ln H$
when $S_J\le.55J$, a contradiction. Here
$.4(\ln2-.55\ln3)/\ln2>.02$. If the first entry occurs at shortcut
time $j\le J$ with endpoint $x$, the ordinary duration $D$ obeys
$$
       D=\mu\ln(m/x)+(1+\mu\ln3)(S_j-j/2)+\mu E,\qquad
         0\le E\le J/(3h).
$$
This follows from the exact multiplicative identity for $x/m$, adding
$\ln(1+1/(3u))$ at each odd departure $u$. The ordinary clock is $j+S_j$.
Also $|\ln(m/x)-\ln(H/h)|\le\ln2$, including immediate entry.
Consequently the set of labels missing the lower cutoff by $J$, or having
a successful clock differing from $\mu\ln(H/h)$ by more than
$t\sqrt{\ln H}$, has size at most
$$
                    C H(e^{-c_0t^2}+H^{-c_0})\qquad(t\ge1).          \tag{4}
$$

Two estimates transfer the exceptional event to the original source.
The [ordinary clock comparison](post-descent-clock-concentrates-between-low-thresholds/README.md),
equation (1), gives a clock exception probability, including nonentry,
of $O(e^{-c_1t^2}+(\ln h)^{-a})$ after changing absolute constants.
This uses the corrected-Tao part of that proof. For
$t^2\le A\ln\ln H$ the whole bound is $O(e^{-c_2t^2})$ for any fixed
$A$, since $\ln h\asymp\ln H$.

For larger $t$, use (4) to price the original first $H$-landing in
this set, allowing nonentry at $H$. For a set of size $H p$ the
[reciprocal landing bound](tao-transport-gives-power-savings-on-reciprocal-windows.md),
equation (3), is $O(Q^\theta+\ln(2H)Q)$ with
$Q=\ln(2H)(p+H^{-d})$ and fixed $d,\theta>0$. Take $A$ large
enough that the powers of $\ln(2H)$ are absorbed by the exponentials
in (4), decreasing the exponents. In both regimes the original
probability of nonentry at $h$ or clock error above $t\sqrt{\ln H}$
is at most $C(e^{-c_3 t^2}+H^{-c_3})$. This is an estimate on the
original path at its actual first $H$-entry.

### Summing the stages and retaining the one-sided tail

Take successive cutoffs $\lfloor R^{\rho^i}\rfloor$, $\rho=.99$, starting
at $R$. Clip the last stage at $W$. For $W$ larger than an absolute
constant, successive cutoffs $H,h$ satisfy $h\ge H^{.98}$ and decrease
strictly. Use the stage tolerances $v\sqrt{i+1}\sqrt{\ln H}$. The
centers telescope, and the sum of tolerances is at most
$C_0 v\sqrt L$ since $\sum_i\sqrt{i+1}\rho^{i/2}<\infty$.
The Gaussian errors sum to $O(e^{-c_4v^2})$. The power errors sum to
$O(W^{-c_4})$ since the tested logarithms grow geometrically backwards
from at least $\ln W$, up to bounded rounding. Rescale $v$ by $C_0$,
using a larger constant for bounded $v$. This proves the two-sided
claim, including nonentry. Bounded $W$ is covered by the $W^{-c}$ term.

On the finite early event, $v<\mu\sqrt L$. Replace the bottom cutoff by
$W_*=\max(W,\lfloor e^{\alpha v\sqrt L}\rfloor)$ with $\alpha<1/(4\mu)$.
Then $W_*<R$ for large $R$, and
$\mu\ln(W_*/W)\le v\sqrt L/4$. A finite passage to $W$ is at least
as long as that to $W_*$. The two-sided result now bounds the early
event by $C(e^{-c_5v^2}+W_*^{-c_5})$. Since
$\ln W_*\ge\alpha v\sqrt L-O(1)$, the second term is also
$O(e^{-c_6v^2})$. This proves (1).

### The remaining observation window

Write $Z_W$ for the original first raw physical landing at $W$, with a
separate value for nonentry, and let $E$ be the set counted in (3).
Every observed hit after this landing is in the locally stopped prefix
from $Z_W$ at or before its local deadline. The global history can only
shorten that prefix. Outside the early event in (1), its available time
is at most $T$. Thus $q_R(B,K)$ is bounded by the sum of the early-clock
error, the probability of a hit before first $W$-entry in the post-$R$
segment, and $\Pr(Z_W\in E)$. The last term is $O(W^{-c_\lambda})$
under the count assumption by the reciprocal landing bound.

For $|B|\le Y^{1-\delta}$ all its members are at least $Y$, so its
count below any $s$ is at most $s^{1-\delta}$. The whole-descent
sparse-set estimate from the same source bounds any hit before $W$ by
$O(W^{-c_\delta})$. For the entire high set when $R\le Y^{1-\epsilon}$,
successively halve $H$ from $R$ while $H>W$. A landing label can
reach the high gate before falling to $\lfloor H/2\rfloor$ only if it
either fails to halve by $\lfloor\log_2 H\rfloor$ shortcuts or
crosses high by then. The first event marks $O(H^{1-d'})$ labels
for some $d'>0$ by the endpoint binomial bound. For the second event a
shortcut multiplier must reach at least $Y/(3H)$, since the additive shortcut
error is at most $(3/2)^{\lfloor\log_2H\rfloor}=o(H)$ and an inserted
ordinary site is twice its shortcut endpoint. For fair bits these
multipliers form a mean-one nonnegative martingale, so this marks
$O(H^2/Y)$ labels by optional stopping and covering complete periods.
The power gap implies $H/Y\le H^{-\epsilon/(1-\epsilon)}$.
The reciprocal landing estimate and geometric summation again give
$O(W^{-c_\epsilon})$ for the pre-$W$ event, proving (3).
[Full-window last-exit count](how-many-paths-reveal-a-new-high-site.md)

The deterministic inequalities $C^2(w)+2\le(3/2)(w+2)$ and
$C(w)+2\le3(w+2)$ show that any visit from $w\le W$ to $Y$ takes
at least $b\ln(Y/W)-O(1)$ ordinary steps. For (2), deadlines below
zero are empty, so it suffices to take
$v\le(\mu+b/\beta_0)\sqrt L$. Choose $W=\lfloor e^{\alpha v\sqrt L}\rfloor$
with $\alpha>0$ sufficiently small depending on $\beta_0$, so $W<R$
and $(\mu+b)\ln W\le v\sqrt L/4$. Use $v/2$ in (3), treating bounded
$v$ by an enlarged constant. Then $T<b\ln(Y/W)-O(1)$ with a margin
tending to infinity. The finite marked set is empty and
$W^{-c'}\ll e^{-c_7v^2}$, proving (2).

### A growing gap with an actual climb at every large scale

Set $\alpha=\log_3 2$, $R=\lceil2Y^\alpha\rceil$ and $h=\lceil\log_3 Y\rceil$.
Then $Y^\alpha-1\le m=2^h-1<R$. Take the least $a\ge0$ such that
$n=2^a m\ge X$. For all sufficiently large $X$ this gives
$n\in[X,2X)\subset[X,X^{1.001}]$, with positive weight in the original
sample. Its first physical entry has the form $2^j m$ with
$j=\lfloor\log_2(R/m)\rfloor=O(1)$.

After the next $j$ halvings, the path from $m$ has odd shortcut states
$u_i=2^{h-i}3^i-1$ for $0\le i\le h-1$. They increase strictly.
Between $u_{i-1}$ and $u_i$ the ordinary site is $2u_i$; for $i\ge1$
these have distinct odd parts, all greater than $m$. Hence the path
through $2u_{h-1}=4\cdot3^{h-1}-2>Y$ contains no repeat or visit to 1.
Reaching it takes $j+2h-3=(2/\ln3)\ln Y+O(1)<\lfloor2\ln Y\rfloor$
post-entry steps, and the total $a+2h-3$ is inside the original deadline.
Conversely the deterministic climb inequality above gives at least
$b\ln(Y/R)-O(1)=(2/\ln3)\ln Y-O(1)$ steps for every such visit. Thus
the earliest high visit across this original sample is
$(2/\ln3)\ln Y+O(1)$ after landing, uniformly across the large scales.
For these parameters the clock in (2) exceeds $K$ by a fixed positive
multiple of $\ln Y$ at $v=1$. Taking a sufficiently small fixed positive
multiple of $\sqrt{\ln R}$ for $v$ proves the power upper. The example
establishes positive weight at every large scale without assigning a
typical path this behavior.

### Genuine rebounds at the highest admissible cutoff

When $R=Y-1$, every physical landing satisfies $m\ge Y/2$.
Its next fixed number of shortcut departure bits have asymptotically
the fair law on the original raw sample. This is the single-threshold
part of the [stopped-parity coupling](rebound-probability-and-dispersion-at-nearby-scales/README.md):
the continuous multiplicative walk and the native path agree on their
first $R$-crossing with probability $1-o(1)$, and subsequent bits of
the model are fresh. Only the crossing of $R$ is needed here. These
fixed clocks fit the original deadline outside $o(1)$ mass by the
[ordinary deadline estimate](post-descent-clock-concentrates-between-low-thresholds/README.md)
applied at the smaller cutoff $\lfloor\sqrt Y\rfloor$.

A first odd departure reaches $Y$ immediately. After a first even
departure the state is $m/2\ge Y/4$. For the next fair multipliers
$M_i=3^{S_i}/2^i$ let $\tau$ be first crossing of $2$ from below.
At this crossing an odd departure inserts an ordinary site of size
at least $2(m/2)M_\tau\ge Y$. Under the law with odd probability
$3/4$ the log gain has positive mean, so $\tau<\infty$ almost surely,
and $2\le M_\tau<3$. For every crossing prefix its fair probability
equals its tilted probability divided by $M_\tau$. Summing prefixes
gives fair crossing probability at least $1/3$. Apply first a fixed
prefix cap and then let it increase. A repeat strictly before the first raw entry would preclude that entry.
A repeat against the original
pre-entry portion already visits a site above $R$, hence at least $Y$.
A repeat internal to a raw prefix before its first high would trap
it below $Y$, and the finitely many sites downstream of 1 cannot reach
the growing gate. This proves the ordinary stopped lower bound
$1/2+(1/2)(1/3)=2/3$ in the limit inferior.

For any common deadline $K$ this cutoff also minimizes the largest-site
test up to a vanishing absolute error among integer cutoff rules
$r_X\le R(n)\le Y-1$ with $r_X\to\infty$ and $r_X\le Y-1$. Indeed a visit to a specified
$y\ge Y$ observed from $Y-1$ but missed from $R(n)$ must precede
first $r_X$-entry, including a potential failure to enter. The smaller
cutoff starts its observation later and ends it at the same or a later
original clock. The moving-singleton sparse-set bound prices this
event by $O(r_X^{-c})$, uniformly in the rule, $y$ and $K$. Taking
suprema gives the claim, since $Y-1$ itself is admissible.

## Remarks

At the requested square-root cutoff and full square-log deadline, (3)
gives a bound whenever the finite shell count passes. No proof that it
passes on unbounded scales is supplied. A shared trajectory reached
from many low labels can still carry a large fraction to a common high.
The estimates above use only the corrected-Tao parts of the cited
landing and clock arguments. Novelty beyond the cited comparisons is
undetermined. [Earlier clock bound](post-descent-clock-concentrates-between-low-thresholds/README.md) ·
[Corrected Tao comparison](https://arxiv.org/html/1909.03562v7#S1.SS3)
