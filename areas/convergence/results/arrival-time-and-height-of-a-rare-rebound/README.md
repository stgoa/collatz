---
id: arrival-time-and-height-of-a-rare-rebound
kind: result
title: Arrival time and height of a rare rebound after first descent
status: written
claim: >
  In the stopped reciprocal ordinary 3x+1 sample, let F=Y/R tend to
  infinity with F≤(ln R)^B for any fixed B. At every large scale the
  probability of any post-entry high by a near-critical logarithmic
  deadline is asymptotic to a positive constant divided by F. Its first
  ordinary high has an explicit overshoot law independent in the limit
  of its centered Gaussian arrival clock. The approximation is uniform
  in earlier deadlines and height tests on the original sample.
authors:
  - OpenAI Codex research sessions (GPT-6, directed by Santiago Armstrong)
created: 2026-12-09
depends_on: [fast-descent-between-low-thresholds-has-a-gaussian-bound, post-descent-clock-concentrates-between-low-thresholds, rebound-probability-and-dispersion-at-nearby-scales, relative-first-passage-comparison-for-rare-events]
assumes: [tao-2019-almost-all, blackwell-1948-renewal-theorem]
certificates: [check_rebound_constants.py]
evidence: [check_rebound_constants.json]
tags: [convergence, ordinary-clock, first-passage, rebound, renewal]
---

# Arrival time and height of a rare rebound after first descent

## Statement

Follow positive ordinary Collatz, sending odd $n$ to $3n+1$ and
halving even $n$. An integer $n\in[X,X^{1.001}]$ has probability
proportional to $1/n$. Stop at the first 1, the first repeat or
$8\lceil\log_2 n\rceil$ steps, with the terminal site included.
Set $Y=\lfloor(\log_2 X)/2\rfloor$. Write $A_R$ for first entry at or
below the integer $R<Y$. Count from this entry, assigning zero weight
to a missed event. Let $T,V$ be the time and site of the **first**
observed visit to $[Y,\infty)$ after entry. Write
$$
 p_X(k,u)=\Pr(T\le k,\ \ln(V/Y)\le u).
$$
The probability uses the original sample. Taking $u=+\infty$ counts a
visit to any high integer.

Put $L=\ln R$, $F=Y/R$, $\mu=3/\ln(4/3)$ and $h=2/\ln(3/2)$.
Suppose $F\to\infty$ and $F\le L^B$ for a fixed $B>0$. There is
a constant $D_B>0$ such that for
$$
 k_*=\lfloor\mu L+h\ln Y-D_B\sqrt{L\ln L}\rfloor
$$
one has at **every** scale tending to infinity in the indicated range
$$
 \sup_{0\le k\le k_*}\ \sup_{u\in\mathbb R\cup\{+\infty\}}
 \left| Fp_X(k,u)-\kappa\Phi\!\left(
       \frac{k-\lambda\ln F}{\sigma\sqrt{\ln F}}\right)G(u)\right|\to0.
                                                                    \tag{1}
$$
Here $k$ is integral and $\Phi$ is the standard normal distribution
function. The ordinary-clock constants are
$$
 d_*=(3/4)\ln3-\ln2,\qquad \lambda=\frac{7}{4d_*},\qquad
 \sigma^2=\frac{3(1-\lambda\ln3)^2}{16d_*}.
$$
For the height constants take the log walk started at zero with
independent steps $\ln(3/2)$ and $-\ln2$. Under the fair law let
$D_-$ be the positive drop at first strict descent below zero. Under
the law with up-step probability $3/4$ let $D_+$ be the height at
first strict ascent above zero. Write $\mathbb E_*$ for expectation
under the latter law. Set
$$
 c_-=\frac{1-\mathbb E e^{-D_-}}{\mathbb E D_-},\qquad
 c_+=\frac{1-\mathbb E_*e^{-D_+}}{\mathbb E_*D_+},\qquad
 \kappa=2c_+c_->0,\qquad
 G(u)=\frac{\int_0^{\max(0,u)}e^{-v}\Pr_*(D_+>v)\,dv}
              {1-\mathbb E_*e^{-D_+}}.
$$
In particular $G(+\infty)=1$. The limiting log overshoot belongs to
$[0,\ln(3/2)]$.

For example, take $R=\lfloor Y/(\ln Y)^{10}\rfloor$ and
$k=\lfloor2\ln Y\rfloor$ (any fixed $B>10$ works). The original
probability of a rebound is asymptotic to $\kappa/(\ln Y)^{10}$.
Conditional on this event, the Gaussian clock is centered at
$\lambda\ln F$, and the first high divided by $Y$ lies between one
and $3/2$ in the limiting distribution. More generally, at every
fixed $0<C<\mu+h$ and $k=\lfloor C\ln Y\rfloor$, any set of at most
$Y^{1-\epsilon}$ high sites, for fixed $\epsilon>0$, receives original
visit probability $O(Y^{-c_{C,\epsilon}})$. This follows from the
[sparse-set clock bound](../fast-descent-between-low-thresholds-has-a-gaussian-bound.md)
at a fixed logarithmic deficit. Dividing by $\Pr(T\le k)\sim\kappa/F$
gives a vanishing fraction even of the paths making the climb.

## Proof

### Transferring a rare visit from the first landing

Put $S=\lfloor R^{.99}\rfloor$ and $J=\lfloor(\log_2 R)/4\rfloor$.
Use first the segment from first $R$-entry until first $S$-entry,
capped at $J$ shortcut departures. A shortcut combines an odd
departure with its following halving. Retain both sites for the
observations. These raw tests depend only on the physical $R$-landing,
with a separate mark for nonentry.

Let $p^{\rm mod}$ be the probability of such a test under the odd
harmonic source on $[R^\gamma,R^{\gamma^2}]$, $\gamma=1.001$. The
[relative passage estimate](../relative-first-passage-comparison-for-rare-events.md)
gives the original raw probability as
$$
          p^{\rm mod}(1+O(L^{-1/5}))+O_A(L^{-A})+O(1/\ln X)          \tag{2}
$$
for every fixed $A>0$, uniformly over these tests. The last term, for
removing the initial powers of two, is $O(1/Y)$.

For the moderate source use the [short path coupling](../rebound-probability-and-dispersion-at-nearby-scales/README.md#coupling-the-two-short-trajectory-segments).
Couple a log-uniform real initial height to a uniform odd residue in
the same binary block of length $2^{2J}$. The continuous height is
independent of the shortcut bits through $2J$ steps, with the first
bit odd and the others fair. Endpoint blocks and the variation of
reciprocal weights cost $O(2^{2J}/R^\gamma)$. The multiplicative
trajectory differs from the integer one by $O(R^{4/5})$ in absolute
height through these steps, also at the inserted ordinary sites.
The two paths simultaneously agree on the tested sides of $R,S,Y$ and
$Ye^u$ outside $O(R^{-c})$ probability, uniformly in finite $u\ge0$.
At each time and odd count the boundary strip for the log initial
height has length $O(R^{4/5}/S)$, and there are only $O(J^2)$
pairs. For $u<0$ the event is empty, and $u=+\infty$ needs no upper
boundary. First $R$-entry occurs by $J$, and first $S$-entry within
$J$ more shortcuts, outside $O(R^{-c})$ on the moderate source by the
binomial estimate in the coupling proof.

At the first model $R$-entry the landing $z\in(R/2,R]$ has independent
fresh bits ahead. Extending the model beyond its first $S$-entry can
add a first high only if its shortcut state reaches $Y/2$. The fair
multiplicative walk is a nonnegative mean-one martingale. Starting
at or below $S$, its chance of that crossing is at most $2S/Y$.
Starting at $z$, its total probability of any first high is at most
$2z/Y\le2/F$. Consequently (2) differs from its unrestricted
continuous clock-and-height test by $o(1/F)$: use $A>B+1$,
$F\le L^B$ and $FS/Y=S/R\to0$.

### Restoring the original stopping clocks

A later first $S$-entry rules out an earlier repeat or visit to 1
for large $S$. Failure to reach $S$ in the capped segment after an
$R$-landing costs $O_A(L^{-A})$ by (2) and the moderate-source
binomial estimate. The original absolute deadline leaves the first
$2J$ ordinary clocks after entry except on a power-small event.
Indeed the initial parity bound in the [ordinary deadline proof](../post-descent-clock-concentrates-between-low-thresholds/README.md#a-weighted-comparison-at-the-full-square-logarithmic-deadline)
bounds the time from $n$ to $X^{.99}$ by
$\mu\ln(n/X^{.99})+O(1+\varepsilon\ln X)$, outside $O_\varepsilon(X^{-c})$,
for arbitrarily small fixed $\varepsilon>0$. From $X^{.99}$ to $R$
use the two-sided [Gaussian passage bound](../fast-descent-between-low-thresholds-has-a-gaussian-bound.md)
with deviation parameter $(\ln X)^{1/4}$. The clock error is
$O((\ln X)^{3/4})$ outside $O(e^{-c\sqrt{\ln X}}+R^{-c})$.
Use $\mu<8/\ln2$ and $2J=o(\ln X)$.

For a first high after $S$-entry preserve the clock already spent
from $R$. On finite passage it is at least
$\mu\ln(R/S)-v\sqrt L$ outside $O(e^{-cv^2})$ by the finite-early
tail of the Gaussian bound. At $k\le\mu L+h\ln Y-3v\sqrt L$ there
remain at most $\mu\ln S+h\ln Y-2v\sqrt L$ clocks from $S$.
Apply the whole-high-set estimate in its equation (2) from $S$,
which lies between $Y^{.98}$ and $Y^{.995}$ at large scales.
Rounding is absorbed by the spare $v\sqrt L$. The resulting upper
on any additional first high is $O(e^{-c'v^2})$. Take
$v=(D_B/3)\sqrt{\ln L}$ with $D_B$ large enough that this is
$o(L^{-B})$. This proves the comparison throughout (1).

### The joint time and overshoot at a high

On the fresh fair path put $B_i=1$ for an up-step, $V_i=B_i\ln3-\ln2$
for the shortcut log increment and $U_i=1+B_i$ for the ordinary clock
cost. The exponential tilt weights a prefix by $\exp(\sum_i V_i)$ and
gives up-step probability $3/4$. From $z$, first reaching the physical
high costs one clock less than completing the halving at the first
shortcut crossing of $s=\ln(Y/(2z))=\ln F+O(1)$ above $z$ in log
coordinates. All earlier shortcut and inserted sites stay below $Y$.
The upward crossing inserts twice the shortcut endpoint. Equality has
probability zero under the continuous initial source.

Let $\tau_s$ be the crossing index, $O_s=\sum_{i\le\tau_s}V_i-s$ its
overshoot, and $T_s=\sum_{i\le\tau_s}U_i$ the ordinary clock through
the halving. The first high has log overshoot $O_s$ above $Y$. Summing
the probabilities of disjoint first-crossing prefixes gives the fair
probability from $z$ as
$$
      (2z/Y)\,\mathbb E_*[e^{-O_s}{\bf1}_{T_s-1\le k,\ O_s\le u}].     \tag{3}
$$

Under the tilt the mean log increment is $d_*>0$ and mean clock cost
is $7/4$. Thus $\tau_s/s\to1/d_*$ and $O_s\le\ln(3/2)$. The centered
increments $U_i-\lambda V_i$ have variance $(3/16)(1-\lambda\ln3)^2$.
Their sum through $\tau_s$, divided by $\sqrt s$, has the same
limiting normal law as their sum through $\lfloor s/d_*\rfloor$.
First restrict the index difference to at most $\varepsilon s$,
then apply the variance maximal inequality to the centered increments
on both sides of the fixed index and send $\varepsilon$ to zero.
The binomial central limit theorem gives variance $\sigma^2$ for
this normalization. The extra term $\lambda O_s$ in $T_s-\lambda s$
is bounded.

Under the tilt, successive upward ladder increments are independent
copies of $D_+$. The possible heights $\ln(3/2)$ and $\ln(9/8)$ have
irrational ratio. The [nonarithmetic renewal excess law](../../../../sources/blackwell-1948-renewal-theorem.md)
gives limiting overshoot density $\Pr_*(D_+>v)/\mathbb E_*D_+$.
For independence of time, stop first at $s-s^{1/3}$. The remaining
log distance is $s^{1/3}+O(1)$. The extra ordinary clock is
$O_P(s^{1/3})$ by positive drift, uniformly over that remaining
distance. Conditional on the stopped prefix, the expectation of
$e^{-O_s}{\bf1}_{O_s\le u}$ tends to $c_+G(u)$ by the same renewal
theorem. Sandwich the earlier standardized clock test by shifts of
size $\varepsilon$ and then shrink $\varepsilon$. This yields joint
convergence of the weighted distribution functions. The limiting
marginals are continuous and tight, so a finite grid followed by
shrinking its mesh gives convergence uniformly in the two thresholds.
Replacing $s$ by $\ln F$ and $T_s$ by $T_s-1$ changes the standardized
clock by $o_P(1)$.

The initial log distance down from the moderate source tends
uniformly to infinity, even after its forced first odd bit.
The fair descending ladder drop has possible heights $\ln 2$ and
$\ln(4/3)$ of irrational ratio. Its renewal excess therefore gives
$\mathbb E(z/R)\to c_-$, as in the [single-gate argument](../rebound-probability-and-dispersion-at-nearby-scales/README.md#the-early-crossing-probability).
Average (3) over the first landing to obtain (1).

## Certificates

The [integer and rational calculation](check_rebound_constants.py) bounds
$1.258554303200\le\kappa\le1.258554303201$,
$13.377973879922\le\lambda\le13.377973879923$ and
$16.398676058604\le\sigma\le16.398676058605$.
It counts the first strict ladder crossings through 1,024 shortcut steps
by elapsed time and number of up-steps. On an ascending crossing,
multiplying the tilted prefix weight by the exponential of minus the
height recovers its fair weight. At a descending crossing the converse
holds with the positive drop. The uncrossed probability under each law
with drift toward its boundary is below $10^{-15}$ at this horizon.
The one-step bound on the overshoot encloses the remaining contribution
to each expectation. The [receipt](check_rebound_constants.json) gives
outward-rounded intervals. The limiting probability and clock in (1)
follow from the argument above.

## Scope

The earlier single-gate estimate gave the terminal constant for
$\ln F=o(\ln\ln R)$. Formula (1) includes every fixed power of
$\ln R$ and resolves the joint law of the first high's time and
size under the original stopping rules. Weaver's work on capped
trees treats related tilted crossings and Gaussian clocks from
different source populations and credits earlier work on excursions
above running minima. [Weaver, §§3–5 and discussion of prior work](https://rstation.ai/problems/collatz/papers/215/v1)

At $R=\lfloor\sqrt Y\rfloor$ and $k=\lceil(\ln Y)^2\rceil$, both
the factor $F$ and the deadline exceed the range in (1). A common
high reached much later from a small integer remains possible.
Novelty beyond the cited comparisons is undetermined.
