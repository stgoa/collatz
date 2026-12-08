---
id: rebound-probability-and-dispersion-at-nearby-scales
kind: result
title: Rebounds after first descent have reciprocal probability and dispersed heights
status: written
claim: >
  In the stopped reciprocal ordinary 3x+1 sample, put F=Y/R at least two
  with log F=o(log log R). Through a growing logarithmic post-entry window,
  the original fraction visiting any high site is of order 1/F. For F
  tending to infinity it is asymptotic to an explicit positive renewal
  constant divided by F. Conditional on a rebound, any set of at most
  Y^(1-delta) high sites receives vanishing visit probability. The first
  high site's conditional entropy is asymptotic to log Y.
authors:
  - OpenAI Codex research sessions (GPT-6, directed by Santiago Armstrong)
created: 2026-12-08
depends_on: [post-descent-clock-concentrates-between-low-thresholds, power-sparse-sets-are-avoided-through-first-descent]
assumes: [tao-2019-almost-all, blackwell-1948-renewal-theorem]
certificates: [check_rebound_dispersion.py]
evidence: [check_rebound_dispersion.json]
tags: [convergence, occupation, first-passage, rebound, renewal]
---

# Rebounds after first descent have reciprocal probability and dispersed heights

## Statement

Sample $n\in[X,X^{1.001}]$ with probability proportional to $1/n$. Follow
ordinary positive Collatz, $C(n)=3n+1$ for odd $n$ and $C(n)=n/2$ for
even $n$, through first 1, first repeat or $8\lceil\log_2 n\rceil$ steps.
Include the terminal site. Set $Y=\lfloor(\log_2 X)/2\rfloor$ and choose
an integer $R\to\infty$ so that $F=Y/R\ge2$ and $\ln F=o(\ln\ln R)$.
Observe from first physical entry at or below $R$ through at most $K$
further ordinary steps. Write $q_X(B,K)$ for the original sample fraction
visiting $B\subseteq[Y,\infty)\cap\mathbb N$ during this segment. Misses
stay in the denominator. Let $P_X(K)=q_X([Y,\infty),K)$.

Put $J=\lfloor(\log_2 R)/4\rfloor$, $L=\ln R$, $\mu=3/\ln(4/3)$ and
$h=2/\ln(3/2)$. Uniformly for integers
\[
       2J\le K\le
       \left\lfloor\mu L+h\ln Y-\sqrt{L\ln L}\right\rfloor,
\]
the following hold:
\[
 \frac{2/3-o(1)}{F}\le P_X(K)\le\frac{2+o(1)}{F}.
 \tag{1}
\]
If $F\to\infty$, there is an absolute constant $\kappa>0$, specified below,
with $F P_X(K)\to\kappa$. For every fixed $0<\delta<1$ there is $a_\delta>0$
such that
\[
 \sup_{|B|\le Y^{1-\delta}} q_X(B,K)
   \ll_\delta(\ln R)^{-a_\delta},\qquad
 \sup_{|B|\le Y^{1-\delta}}\frac{q_X(B,K)}{P_X(K)}\longrightarrow0.
 \tag{2}
\]
In particular, at $R=\lfloor Y/2\rfloor$ at least a third of the original
population rebounds in the limit inferior, while any $Y^{0.99}$ high
integers together receive vanishing weight. At
$R=\lfloor Y/\ln\ln Y\rfloor$ the climb factor itself diverges and the
rebound probability is asymptotic to $\kappa/\ln\ln Y$. Conditional on a
rebound, the Shannon entropy in nats of the **first** high integer divided
by $\ln Y$ tends to one in both examples and throughout the stated range.

## Proof

### Coupling the two short trajectory segments

Use the shortcut map $T$, which combines each odd departure with its
next halving. Its parity word of length $k$ is in bijection with residues
modulo $2^k$. Inductively, on a word through step $i$, adding $2^i$ to
the input adds the odd number $3^{s_i}$ to its image, where $s_i$ counts
the odd departures. The two lifts have opposite next parity.

For the raw path, first compare the physical $R$-landing with that from an
odd harmonic source on $[V,V^\gamma]$, where $\gamma=1.001$ and
$R^\gamma\le V<R^{\gamma^2}$. Their laws including nonentry are within
$O(L^{-a})$ in total variation for some absolute $a>0$. This is the
corrected-Tao grid comparison. The first odd landing determines its unique
physical lift into $(R/2,R]$. Therefore the comparison transfers *any*
test of the raw continuation from the physical landing, including its next
$J$ shortcut steps. Physical first entry coincides with shortcut first
entry since the omitted ordinary sites rise from their odd predecessors.
[Landing comparison](../post-descent-clock-concentrates-between-low-thresholds/README.md) ·
[Tao, corrected Proposition 1.11](https://arxiv.org/html/1909.03562v7#S1.SS3)

Here is a coupling for that moderate source. Take a real $U$ on
$[V,V^\gamma]$ with density proportional to $1/u$. Within each complete
aligned block of length $D=2^{2J}$, pair $U$ with an independent uniform
odd integer from the same block. Dropping the two partial end blocks
and changing the odd harmonic weights to uniform within each complete
block costs $O(D/V)$. The block masses agree to this accuracy as well,
by the same comparison of the largest and smallest reciprocal weights.
Conditionally on $U$, the shortcut parities through $2J$ have first bit
one and all remaining bits independent and fair. Write $s_i$ for the
number of ones through time $i$ and $M_i=3^{s_i}/2^i$.

The difference between $T^i(n)$ and $U M_i$ for $i\le2J$ is at most
$(D+1)(3/2)^{2J}=O(R^{4/5})$. Indeed the initial values differ by at
most $D$, each multiplier is at most $3/2$, and each additive term of
the shortcut map is at most $1/2$. Outside an additional $O(R^{-c})$
probability, for both thresholds $R,Y/2$ the exact path and the
multiplicative path lie on the same side at every tested time. For a
threshold $v$ and fixed $(i,s)$ the exceptional $U$ lie in an interval
of logarithmic length $O(R^{4/5}/v)$. Sum over at most $(2J+1)^2$
pairs and two thresholds, using $Y/2\ge R$. Thus even errors at the true
first crossing are controlled.

With probability $1-O(R^{-c})$ the first landing occurs by $J$. If
$s_J\le .55J$, then $UM_J<R$, since $U\le R^{\gamma^3}$ and
$(1-.55\log_2 3)/4>.03>\gamma^3-1$. The complementary binomial tail
has the claimed bound, also with the forced first bit. Write $z=UM_\tau$
at the first model landing $\tau$. Then $R/2<z\le R$. After $\tau$ the
next $J$ bits are independent fair bits even conditional on the input
height and stopped prefix, on $\tau\le J$. The same binomial estimate
gives a true visit at or below $S=\lfloor R^{.99}\rfloor$ during these
$J$ further departures except with probability $O(R^{-c})$ in the
reference source. For example, on successful coupling the endpoint is
at most $R 3^{.55J}/2^J+O(R^{4/5})<S$ when the fresh odd count is at
most $.55J$.

For a start at or below $R\le Y/2$, the first new ordinary high is
the inserted value twice the first shortcut state crossing $Y/2$ from
below. A rise across that threshold uses an odd step. Equality at the
starting boundary is included in the coupling error above. Consequently
the raw early high probability is, up to $O(L^{-a})$, the fair probability
of reaching multiplicative level $u=Y/(2z)$ in $J$ fresh departures,
averaged over the model landing. These clocks fit in $2J$ ordinary steps.

### The early crossing probability

For fresh fair bits let $M'_i$ be the product of their multipliers
$3/2,1/2$. It is a nonnegative mean-one martingale. Under the law tilted
by $M'_J$ the bits are independent with odd probability $3/4$. For the
first strict crossing $T_u$ of $u\ge1$,
\[
 \Pr(T_u\le J)=u^{-1}\,
 \mathbb E_*\!\left[e^{-O_u}\mathbf1_{\{T_u\le J\}}\right],
 \qquad O_u=\ln M'_{T_u}-\ln u .
\]
This follows by summing prefix probabilities at their first crossing.
Using a strict crossing creates no discrepancy in the continuous-source
coupling. Here $0\le O_u\le\ln(3/2)$. Under the tilt the mean log
increment is $(3/4)\ln3-\ln2>0$, so $\Pr_*(T_u>J)=O(R^{-c})$
uniformly for $F/2\le u<F$ in the stated range, by the binomial tail.
This gives the bounds in (1) for the early segment. The additive
transport error is $o(1/F)$.

For the limiting coefficient use two strict ascending ladder heights,
meaning the value at the first positive time when a walk from zero is
strictly positive. Let $H_+$ be this height for $\ln M'_i$ under the tilted
law, and $H_-$ the corresponding height for $-\ln M'_i$ under the fair
law. Both walks have positive drift. Their ladder increments are independent
copies of these heights, bounded respectively by $\ln(3/2)$ and $\ln2$.
Both are nonarithmetic. For $H_+$ the one-step up and the path down-up-up
give $\ln(3/2)$ and $\ln(9/8)$, whose ratio is irrational by prime
factorization. For $H_-$ one can use $\ln2$ and $\ln(4/3)$ from the
shortcut words even and odd-even.

Define $c_\pm=(1-\mathbb E e^{-H_\pm})/\mathbb E H_\pm$, with expectation
under the corresponding walk. By the renewal theorem the mean of the
exponential of minus the excess over a level tends to $c_\pm$ as that
level grows. For the tilted upward crossing this gives
$\mathbb E_* e^{-O_u}\to c_+$ uniformly for $u\in[F/2,F]$ when
$F\to\infty$. For the initial descent the first bit is forced up.
Starting just after it, the downward ladder must cross the level
$\ln(3U/(2R))$ with subsequent fair bits. This level tends to infinity
uniformly in $U$, since $U\ge R^\gamma$. The multiplicative landing ratio
$z/R$ is the exponential of minus the downward excess. Truncation at $J$
changes its mean by $O(R^{-c})$. Thus
$\mathbb E[(z/R)\mathbf1_{\{\tau\le J\}}]\to c_-$. Substitution of
$u^{-1}=2z/Y$ gives $\kappa=2c_+c_-$ for the early segment.
[Blackwell's interval theorem and excess law](../../../../sources/blackwell-1948-renewal-theorem.md)

### The rest of the original window

Put $W=\lfloor\exp(L^{1/4})\rfloor$. Once $S$ is reached, the first-$S$
to first-$W$ peak is below $S^{1+.005}<Y$ except with probability
$O(L^{-a})$ after reducing $a$. Here we use the two-cutoff peak estimate
on the original sample. It applies to $S,W$ with both thresholds growing.
For the entire $R$-to-$W$ elapsed time its clock bound, with parameter
$\sqrt{\ln L}/(2C_0)$ and the constant $C_0$ from that bound, gives
\[
  A_W-A_R\ge \mu\ln(R/W)-\tfrac12\sqrt{L\ln L}
\]
except with probability $O(L^{-a})$. From any site at most $W$ it takes
at least $h\ln(Y/W)-O(1)$ further ordinary steps to climb to $Y$, since
$C^2(v)+2\le(3/2)(v+2)$ and $C(v)+2\le3(v+2)$.
The total exceeds the largest allowed $K$ because
$(\mu+h)\ln W=o(\sqrt{L\ln L})$. As the initial short segment reaches
$S$ except with the same error, all later new high visits cost $O(L^{-a})$.
Only the corrected-Tao estimates and elementary steps are used in these
comparisons. [Two-cutoff peak and clock bounds](../post-descent-clock-concentrates-between-low-thresholds/README.md)

To retain the early lower bound with the original stops, a prior repeat
cannot precede a later first $R$-entry. A repeat straddling that landing
would put it on a cycle. The probability of a periodic physical landing
is $O(L^{-a})$ by the periodic-site sparsity estimate with cutoff $R/3$.
On a path with its first repeat entirely after entry, all subsequent sites
already appeared after entry, so any raw high first appears by that repeat.
The native cycle at 1 cannot add a high visit after 1. Finally the original
deadline leaves $2J$ steps after $R$-entry except on $O(L^{-a})$, by
the spare-clock argument for the original sample using $\mu<8/\ln2$.
These errors are again $o(1/F)$.
[Periodic landings and original deadline](../post-descent-clock-concentrates-between-low-thresholds/README.md)

For (2), each eligible $B$ has counting function at most $v^{1-\delta}$
through every $v$, since its sites are at least $Y$. The reciprocal
sparse-set estimate uniformly bounds **any** visit to $B$ before first
$W$-entry, or failure of that entry, by $O_\delta(L^{-a_\delta})$.
A visit after that entry is already excluded by the clock argument.
Dividing by (1) proves the conditional claim. For the entropy conclusion
the first high lies between $Y$ and $3Y+1$ since it is reached from a
site below $Y$. Its $\lfloor Y^{1-\delta}\rfloor$ most likely values have
total conditional probability $o(1)$. Every remaining atom has mass at most
$1/\lfloor Y^{1-\delta}\rfloor$, yielding conditional entropy at least
$(1-o(1))(1-\delta)\ln Y$. The support gives the upper bound $\ln(3Y+2)$.
Let $\delta$ decrease to zero.
[Uniform reciprocal bound for sparse sets](../power-sparse-sets-are-avoided-through-first-descent.md)

## Certificates

The [checker](check_rebound_dispersion.py) tests the affine first-entry
intervals, the parity bijection after entry, and the exact fair and tilted
probabilities of finite first-crossing prefixes. An ordinary trajectory
in the [receipt](check_rebound_dispersion.json) first passes 100 at the
intermediate value 142. Its shortcut trajectory first passes 100 at 107.
The limiting probability and the source transport follow from the argument.

## Remarks

Weaver's §4 uses the same tilted upward renewal law from a fresh source
and §8 studies peaks before the orbit minimum. Here the source has already
descended to a physical landing of a much larger reciprocal sample, which
contributes the downward overshoot. The stated probability retains the
absolute deadline and all sources in the denominator. The original
$R=\lfloor\sqrt Y\rfloor$, $K=\lceil(\ln Y)^2\rceil$ lies outside the
proved range. Novelty beyond the cited comparisons is undetermined.
[Weaver, §§3–4 and 8](https://rstation.ai/problems/collatz/papers/215/v1)
