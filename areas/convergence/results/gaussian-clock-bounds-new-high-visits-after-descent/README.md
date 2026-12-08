---
id: gaussian-clock-bounds-new-high-visits-after-descent
kind: result
title: A Gaussian clock bounds new high visits after descent
status: written
claim: >
  For the stopped reciprocal ordinary Collatz sample, adding o(sqrt(log R))
  steps to the post-entry deadline gains o(1) first visits, uniformly over
  high target sets and deadlines through the square-logarithmic window.
  At the critical logarithmic clock the maximum site weight is at most half
  the largest escaping-component mass plus o(1). Uniform Gaussian formulas
  express the full-window maximum and union probability in terms of the
  first high visits on one native path per escaping component. These
  conclusions use Leen's ordinary fate-clock invariance principle.
authors:
  - OpenAI Codex research sessions (GPT-6, directed by Santiago Armstrong)
created: 2026-12-08
depends_on: [post-descent-clock-concentrates-between-low-thresholds]
assumes: [leen-2026-brownian-collatz-orbits, tao-2019-almost-all]
certificates: [check_minimum_split.py]
evidence: [check_minimum_split.json]
tags: [convergence, occupation, ordinary-clock, first-passage, rebound]
---

# A Gaussian clock bounds new high visits after descent

## Statement

Sample $n\in[X,X^{1.001}]$ with weights proportional to $1/n$. Follow ordinary
positive $3x+1$ until 1, the first repeat or $8\lceil\log_2 n\rceil$ steps,
including the final site. Set $Y=\lfloor(\log_2 X)/2\rfloor$ and
$R=\lfloor Y^\beta\rfloor$ for fixed $0<\beta<1$. From first physical
entry at or below $R$, allow at most $K$ further ordinary steps.
Let $q_X(B,K)$ be the fraction of the **original** sample visiting
$B\subseteq[Y,\infty)\cap\mathbb N$ in that observation. A miss counts zero.
Write $A_X(K)=\sup_{y\ge Y}q_X(\{y\},K)$.

Two starts belong to the same component if their forward paths ever meet.
In each component $\mathcal C$ with unbounded paths, let $a_{\mathcal C}$
be its least integer and $H_{\mathcal C}(B)$ the first ordinary time
from $a_{\mathcal C}$ to $B$, infinite on a miss. Put
$H_{\mathcal C}(Y)=H_{\mathcal C}([Y,\infty))$.
Let $d_{\mathcal C}$ be the probability that the minimum label in Leen's
limiting law belongs to $\mathcal C$. Set
$D_{\rm esc}=\sum_{\mathcal C}d_{\mathcal C}$ and
$d_*=\sup_{\mathcal C}d_{\mathcal C}$, taking an empty supremum as zero.
Put $L=\ln R$, $d=\ln(4/3)$, $\mu=3/d$, $\sigma=\sqrt2\ln(6)/d^{3/2}$
and $h=2/\ln(3/2)$. Write $\Phi$ for the standard normal distribution
function, with $\Phi(-\infty)=0$.

Assume the [ordinary-clock functional limit theorem of Leen](../../../../sources/leen-2026-brownian-collatz-orbits.md).
For every fixed $C>0$, uniformly in $B$ and integers $0\le K\le C(\ln Y)^2$,
\[
 q_X(B,K)=\sum_{\mathcal C}d_{\mathcal C}
 \Phi\!\left(\frac{K-\mu L-H_{\mathcal C}(B)}{\sigma\sqrt L}\right)+o(1).
 \tag{1}
\]
For the largest site this becomes
\[
 A_X(K)=\sup_{\mathcal C}d_{\mathcal C}
 \Phi\!\left(\frac{K-\mu L-H_{\mathcal C}(Y)}{\sigma\sqrt L}\right)+o(1).
 \tag{2}
\]
All sums and suprema here range over unbounded components. In particular
the probability of **any** high visit uses a sum at the same first-high
times where the largest site uses a supremum.

Two uniform upper bounds follow. For all integers $K,u\ge0$, put
$G_L(u)=2\Phi(u/(2\sigma\sqrt L))-1$. Then
\[
 \begin{aligned}
 q_X(B,K+u)-q_X(B,K)&\le D_{\rm esc}\,G_L(u)+o(1),\\
 A_X(K+u)-A_X(K)&\le d_*\,G_L(u)+o(1).
 \end{aligned} \tag{3}
\]
Thus adding $o(\sqrt{\ln R})$ steps gains a vanishing fraction even around
$K=\lceil(\ln Y)^2\rceil$. The increment counts sources whose **first**
post-entry visit to the chosen set is in the added clocks.

For fixed real $t$ and $K_t=\lfloor\mu L+h\ln Y+t\sigma\sqrt L\rfloor$,
\[
 \limsup_{X\to\infty}A_X(K_t)\le d_*\,\Phi(t),\qquad
 \limsup_{X\to\infty}q_X([Y,\infty),K_t)\le D_{\rm esc}\,\Phi(t).
 \tag{4}
\]
At the central clock the factor is $1/2$.

## Proof

### The remaining time from a physical low landing to the minimum

On a raw path write $m$ for its attained minimum and $D_R$ for the ordinary
duration from first $R$-entry to the first time at $m$. Use a failure label
on nonentry. The minimum is attained on every positive integer path, even
when its later values are unbounded. On entry, both $m$ and $D_R$ are
determined by the physical landing, because all earlier values exceeded $R$.

Put $\gamma=1.001$. The corrected-Tao landing comparison transports the
original physical landing in total variation, with error $o(1)$, to that
of an odd harmonic source on $[z^\gamma,z^{\gamma^2}]$ for a
$z\in[R,R^\gamma)$. The odd landing determines the physical landing as
its unique dyadic multiple in $(R/2,R]$. The same comparison proves that
the odd part of an all-integer harmonic source on $[V,V^\gamma]$ differs
in total variation by $O(1/\ln V)$ from the odd harmonic source there.
For $V=z^\gamma$, the probability that this odd part lies below $R$ is
therefore $o(1)$. Otherwise removing the initial halvings preserves
$(D_R,m)$. It suffices to study the all-integer moderate harmonic source.
[Physical landing comparison and odd-part estimate](../post-descent-clock-concentrates-between-low-thresholds/README.md)

Take first a uniform integer $n\le U$ with
$\ln U/\ln R\to\alpha\in[\gamma,\gamma^3]$. Then
$\ln n/\ln R\to\alpha$ in probability. Leen's ordinary functional theorem
gives jointly the standardized passage process $Z_n(s)$ and $m$ tending
to a standard Brownian motion $\mathcal B(s)$ independent of a discrete
minimum $M$ of law $(p_b)$. Its passage clock at $s<1$ is first entry
at or below $n^{1-s}$ capped at first attainment of the minimum. At
$s=1$ it is the first time at the minimum. Tightness of $m$ makes
$m>R$ negligible. With $s_n=1-\ln R/\ln n$, the exact clock identity
on $n>R\ge m$ is
\[
 \frac{D_R-\mu L}{\sigma\sqrt L}
 =\sqrt{\frac{\ln n}{L}}\,[Z_n(1)-Z_n(s_n)].
\]
The limit on the right is
$\sqrt\alpha[\mathcal B(1)-\mathcal B(1-1/\alpha)]$.
Its distribution is standard normal for every $\alpha$ and independent of
$M$. Evaluation at the moving $s_n$ is valid since the theorem uses the
uniform topology and the limiting paths are continuous.
[Leen, fate–clock theorem and ordinary-clock remark](https://zenodo.org/api/records/23252395/files/collatz-brownian-motion.tex/content)

For any bounded continuous joint test the uniform-prefix limit is uniform
over $U\in[z^\gamma,z^{\gamma^2}]$, by the preceding argument along
convergent subsequences of $\ln U/\ln R$. Partial summation transfers
this limit to reciprocal weights on that interval. Indeed the integral
of the prefix average against $dU/U$, divided by the log interval length,
has the same limit, and the two endpoint terms are bounded before division.
This proves for the original sample
\[
       ((D_R-\mu L)/(\sigma\sqrt L),m)\ \Longrightarrow\ (Z,M),
       \qquad Z\sim N(0,1),\quad Z\ \text{independent of }M . \tag{5}
\]
Nonentry has probability $o(1)$. No rate for (5) is used.

### Stopping rules and the first high visit

The probability of any high visit from $R$-entry up to the first minimum
tends to zero. Fix $W$. Outside $O_\beta((\ln W)^{-a})$ both landings
occur and the whole $R$-to-$W$ segment stays below $Y$, by the native
pre-$W$ peak estimate (choose $\theta>0$ with $\beta(1+\theta)<1$).
From each of the finitely many physical labels $w\le W$ the path to its
own first minimum is finite. Their joint finite maximum is below $Y$ for
all sufficiently large $X$. This is also the source minimum, since
everything before $W$-entry was greater than $W$. Now let $W$ grow.
The same clock estimate leaves at least $C(\ln Y)^2$ ordinary steps of
the original deadline after $R$-entry with probability $1-o(1)$
for any fixed $C$. Its proof uses $\mu<8/\ln2$ and $(\ln Y)^2=o(\ln X)$.
[Pre-landing peak and original deadline estimates](../post-descent-clock-concentrates-between-low-thresholds/README.md)

For any fixed finite collection of minimum labels $b$ with bounded
future, their entire future ranges form one finite set. They contribute
no post-minimum high visit once $Y$ exceeds this set. For a label $b$
with unbounded future, the whole source path has distinct states and never
visits 1. Starting at the minimum therefore preserves the original repeat
and 1 stops on these paths. Write $t_b(B)$ for the first time at $B$
from $b$ if its future is unbounded, infinite otherwise. Up to the
preceding errors, on a fixed finite list of labels the sampled event is
exactly $D_R+t_m(B)\le K$. This comparison holds for all high target sets
on the same good event.

For each fixed $b$, (5) gives convergence of the joint cumulative
distribution at $m=b$, uniformly in the real time cutoff, to $p_b\Phi$.
Uniformity follows from continuity and monotonicity, or by a finite
grid and the two tails. Truncate $m$ to a finite set with omitted limiting
mass at most $\epsilon$, sum these uniform errors, and then let $\epsilon$
decrease to zero. This gives (1) first with a sum over labels and terms
$p_b\Phi((K-\mu L-t_b(B))/(\sigma\sqrt L))$. There is one uniform
$o(1)$ for the whole family of tests.

### One first-high clock per unbounded component

For each retained unbounded label $b$, its path and that of its component
representative meet at some fixed site after fixed times from each.
For $Y$ above the finitely many prefix heights, a hit of $B$ must be
on their common tail. Both hitting times are infinite together or differ
by the fixed difference of their times to the meeting. The normal
distribution function is Lipschitz, so replacing $t_b(B)$ by
$H_{\mathcal C}(B)$ costs $o(1)$ on this finite list, uniformly in $B$.
The omitted labels still cost at most $\epsilon$ in the limiting sum.
This proves (1). For a singleton, at most one component can reach it.
Within that component the largest summand over all $y\ge Y$ occurs
at the first site reaching the gate on its representative path.
Taking suprema with the uniform additive error gives (2).

A normal density assigns its largest mass of a prescribed interval length
to the interval centered at zero. This gives (3) directly in the range of
(1), using the supremum of termwise increments for the second line. For
arbitrary deadlines first omit the absolute source deadline, retaining the
1 and repeat stops. The proof of (1) then works uniformly at every $K$,
since the only use of the upper bound on $K$ was to pay for that deadline.
A source whose first visit occurs in the added clocks of the original
experiment also makes its first visit in those same clocks of the uncapped
experiment. This inclusion gives the same upper bound for the increments
with the original stop, including the largest-site increment by taking
the supremum of the individual-site increments. For (4), the deterministic
ordinary inequalities $C^2(x)+2\le(3/2)(x+2)$ and $C(x)+2\le3(x+2)$
imply $H_{\mathcal C}(Y)\ge h\ln Y-O_{a_{\mathcal C}}(1)$. On any finite
collection of representative paths the constants are fixed. The other
components can be chosen to have total weight arbitrarily small. Substituting
in (1) and (2) gives (4).

## Certificates

The [checker](check_minimum_split.py) replays finite ordinary paths and
compares the original stopped first hits with counts split at the minimum,
including the earlier segment and original history. The [receipt](check_minimum_split.json)
includes a native pre-minimum high visit and a $3x+7$ cycle where restarting
with an empty history changes the answer. The limiting Gaussian input
comes from the cited preprint.

## Remarks

At the square-logarithmic deadline, (3) controls the extra fraction gained
at the endpoint. The quantity accumulated over the whole interval still
depends on the native clocks $H_{\mathcal C}(Y)$ in (2). No estimate here
forces those clocks to exceed $(\ln Y)^2-\mu\ln R$ on a common unbounded
sequence of scales. The earlier clock bound using corrected Tao alone gives
a quantitative vanishing estimate a diverging multiple of $\sqrt{\ln R}$
below the critical clock. The present limiting profile uses an additional
preprint and gives no effective error at an individual gate.
[Earlier ordinary-clock bound](../post-descent-clock-concentrates-between-low-thresholds/README.md)
The notebook also identifies component masses using all-time predecessor
densities. The Gaussian factor here records which part of a component can
arrive by a moving deadline measured from first descent.
[All-time high-target densities](../high-target-hitting-densities-recover-escaping-component-masses.md)
Novelty beyond the cited comparisons is undetermined.
