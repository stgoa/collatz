---
id: shared-landings-amplify-capped-hits
kind: result
title: One capped witness per landing recovers the density of the target basin
status: written
claim: >
  For the positive shortcut 3x+1 map and a fixed positive target t, group
  starts by an attained first landing at or below a common cutoff within
  a specified finite clock. A group with one member reaching t before
  exceeding twice its own start certifies every member reaches t. With
  k independent conditional trials, the certified mass equals the true
  visit mass times 1-w^k, up to o(1) uniform in k including infinity;
  w is the fair-parity doubling probability. This holds on reciprocal
  power windows with the short clock below. Using Leen's natural-sampling
  inputs it holds on every large ordinary octave, at every cutoff
  t ≤ R=o(X) with a prefix clock proportional to log(2X/R). The sharp
  transition is Gaussian for cutoffs with log(X/R)=o(log X). One dyadic witness
  per possible landing suffices to recover the visit mass up to o(1).
authors:
  - OpenAI Codex research sessions (GPT-6, directed by Santiago Armstrong)
created: 2026-12-08
depends_on: [orbit-components-are-independent-of-finite-residue-data, a-capped-first-doubling-test-characterizes-convergence, lau-density-formal-replay]
assumes: [tao-2019-almost-all, lau-2026-positive-density, leen-2026-synchronization-rates, leen-2026-brownian-collatz-orbits, weaver-2026-first-excursion-peaks]
certificates: [check_shared_landing_trials.py]
evidence: [check_shared_landing_trials.json]
tags: [convergence, first-passage, predecessors, excursions]
---

# One capped witness per landing recovers the density of the target basin

Use the positive shortcut map $T(2v)=v$, $T(2v+1)=3v+2$. Fix a positive
integer $t$. Write $B_t$ for the set ever visiting $t$, and $G_t$ for the
starts which reach $t$ before any state exceeds twice their starting
value. Membership in $G_t$ is decidable by stopping at the target, a
strict cap crossing, or a repeated state. Let $w$ be the probability that
the product of independent fair factors $1/2,3/2$ ever strictly exceeds
two, and put $\pi=1-w>0$. Stopping the mean-one product at a crossing or
a finite clock gives $w\le1/2$.

| Source distribution | Cutoff and prefix clock |
|---|---|
| Integers in $[Y,Z]$, $Z=\lfloor Y^{1001/1000}\rfloor$, with probability proportional to $1/n$ | $R=Y$, $J=\lfloor\log_2 Y/4\rfloor$ |
| Uniform integers in $[X,2X)$ | Any integer $t\le R=R(X)=o(X)$, $J=5\lceil\log_2(2X/R)\rceil$ |

The scales $Y,X$ are integers tending to infinity. For each start examine
at most $J$ shortcut steps and retain the **first** state $a\le R$,
including clock zero. Record a timeout separately. All observed finite
landings lie in $(R/2,R]$, since a crossing from above must be a halving.
Write $p_a$ for a group's fraction of the total source mass and $g_a$ for
its conditional fraction in $G_t$. Empty groups have weight zero.

For each finite group, draw $k$ independent members with replacement
using their conditional source weights. If any passes its personal
capped test, every member of the group reaches $t$: the path after $a$
is common, and $t\le R$ rules out an earlier visit before $a$. This is a
certificate even for a group member that exceeds its own cap. Give
timeouts no certificate. For $k=\infty$ test whether the finite group
contains any passing member. The expected certified fraction is
$$
 S_k=\sum_{a\text{ finite}}p_a[1-(1-g_a)^k]
      =(1-w^k)\Pr(B_t)+o(1).                                      \tag{1}
$$
The error tends to zero **uniformly** over all positive integers $k$ and
$k=\infty$, with $w^\infty=0$ and the bracket at infinity interpreted
as $1_{g_a>0}$. The probability of $B_t$ is measured on the same interval.
The ordinary-octave statement uses the external natural-sampling results
listed below. The reciprocal-window statement uses the Tao-based inputs
in the two linked notebook results.

There is also a deterministic choice which needs just one capped
target test for each possible landing. In the reciprocal window use
$v_a=2^{\lfloor\log_2(Z/a)\rfloor}a$, in $(Z/2,Z]$. In the ordinary
octave use $v_a=2^{\lceil\log_2(X/a)\rceil}a$, in $[X,2X)$. Both
choices depend only on the interval and $a$. For each $v_a\in G_t$ certify
all starts with recorded landing $a$. The resulting mass is
$$
                       \Pr(B_t)-o(1).                              \tag{2}
$$
There are at most $\lceil R/2\rceil$ different candidate suffixes.
Forming the groups still needs the indicated prefix work per start.
On the ordinary octave one may, for example, use $R=\lfloor\sqrt X\rfloor$
for all sufficiently large $X$. One then tests at most
$\lceil\sqrt X/2\rceil$ prescribed starts for a capped path to $t$, after
at most $(5/2)\log_2 X+O(1)$ prefix steps per source. More generally any
fixed coefficient $c>\kappa=(1-(\log_2 3)/2)^{-1}$ works in
$J=\lceil c\log_2(2X/R)\rceil$. The transition at $\kappa$ is given below.

## The common probability calculation

For a finite label put $b_a=1_{a\in B_t}$ and put $b=0$ for a timeout.
The two estimates needed in either sampling regime are
$$
 \Pr(B_t,\text{timeout})=o(1),\qquad
                  \sum_a p_a|g_a-\pi b_a|=o(1),                    \tag{3}
$$
where the sum is on finite landings. A losing label has $g_a=0$ exactly.
On winning labels with $g_a<\pi/2$ the total mass is $o(1)$ by (3).
On the rest, $x\mapsto1-(1-x)^k$ has derivative bounded by
$\sum_{j\ge1}j(1-\pi/2)^{j-1}=4/\pi^2$ for $\pi/2\le x\le1$,
independently of $k$. Its value at $\pi$ is $1-w^k$. For the exhaustive
test all these groups pass. Summing and using the first part of (3)
proves (1). Independence is used for the draws **within a group**.
The target membership of those draws is identical.

Even at finite scales, exhaustive coverage can be obtained with one
suffix test per nonempty group after scanning its prefixes. Among its
members whose path through $a$ stays below or equal to twice their own
start, take the largest. A capped hit from any member supplies the same
suffix within the larger cap of this choice. If there is no eligible
prefix there is no capped hit. The prescribed $v_a$ above do not need
this scan for their selection.

## Reciprocal windows

For clarity first allow unlimited time for the landing. The
[residue and first-landing theorem](../orbit-components-are-independent-of-finite-residue-data/README.md)
shows that the prelanding test $D$ of landing without exceeding $2n$ is
asymptotically independent of the entire exact landing label in total
variation, with pass probability $\pi$. Its short-window proof at the
specified $J$ bounds $\Pr(T^J(n)>Y)$ by a negative power of $Y$ plus the
power-small parity-distribution error. Thus replacing the label by a
timeout at $J$ changes mass by $o(1)$.

On this power window the [pre-minimum peak estimate](../a-capped-first-doubling-test-characterizes-convergence/README.md)
also approximates the no-doubling event through the first global
minimum, in probability, by the no-doubling test on the first $H$ bits,
taking the scale to infinity before $H\to\infty$. For sufficiently
large $n\in B_t$ the no-doubling test through $t$ agrees with the one
through the first global minimum. Indeed, if the minimum comes first it
is an integer $m\le t$ reaching $t$. There are only finitely many such
segments from $m$ to its first $t$. If $t$ comes first, the remaining
segment to the first minimum of $t$ is fixed. Their peaks are bounded
in terms of $t$.

At fixed $H$ the early test is a union of classes modulo $2^H$ for all
large starts, by the shortcut affine formula and the impossibility of
a positive-length slope exactly two. The visit label $1_{B_t}$ is
invariant above $t$. The same residue theorem gives independence of
this early test and the visit label. Hence
$\Pr(G_t)=\pi\Pr(B_t)+o(1)$. The prelanding estimate gives
$\Pr(D,B_t)=\pi\Pr(B_t)+o(1)$ as well, since target membership is
determined by the landing, with failure a nonvisit. The inclusion
$G_t\subseteq D\cap B_t$ now gives a symmetric difference of mass
$o(1)$. Summing conditional errors over labels proves (3).

For (2) ignore donors $n>Z/2$. They have total reciprocal probability
$O(1/\log Y)$. A winning group with $g_a\ge\pi/2$ which loses every donor
by this deletion therefore costs at most $O(1/(\pi\log Y))$ in total
group mass. For a remaining donor the suffix stays at most $2n\le Z$,
so $v_a>Z/2$ passes. Its initial halvings first land at $a$ within
$\log_2(2Z/Y)<J$ steps for large $Y$. Equations (3) and the absence of
false positives give (2).

## Ordinary integer counts

Write $D=1-(\log_2 3)/2=1/\kappa$ and $h=\log_2(X/R)\to\infty$.
We first verify the cutoff-dependent clock. Accept either clock in the
statement, so $J=c h+O(1)$ with fixed $c>\kappa$. The concrete
coefficient 5 qualifies since $(4/3)^5>4$.

When $J\le(\log_2 X)/2$, the first $J$ parities on the octave have total
variation error at most $2^J/X$ from fair independent bits. Each word
occupies one class modulo $2^J$. With $K_J$ its odd count, the affine
formula is
$$
 T^J(n)=3^{K_J}2^{-J}n+e_J,\qquad 0\le e_J\le(3/2)^J .
$$
Here $R\ge X^{1-1/(2c)+o(1)}$, so $e_J=o(R)$. By the fair weak law,
$J-K_J\log_2 3=(D+o_P(1))J$; the notation denotes an error tending to
zero in probability in the coefficient. Since $cD>1$, the image is
at most $R$ except on $o(1)$ mass. In this case the estimate includes
all starts.

When $J>(\log_2 X)/2$, $h$ is at least a fixed positive multiple of
$\log X$. In Leen's shape of descent as used in Weaver's Section 8,
the maximum of $\log(T^j(n)/n)+D(\log 2)j$ through the first
global minimum at clock $\tau_*$ is $O_P(\sqrt{\log X})$. The notation
means it is tight after division by $\sqrt{\log X}$. On $B_t$ an
earlier minimum has already reached $[1,R]$. Otherwise the upper bound
at $J$ gives
$\log_2(T^J(n)/R)\le h+1-DJ+O_P(\sqrt{\log X})$.
The negative term $(1-cD)h$ dominates. This proves the timeout bound on
$B_t$ on all the stated cutoffs. These natural-sampling shape and
synchronization inputs are research preprints.
[Shape of descent](../../../../sources/leen-2026-brownian-collatz-orbits.md)
· [Statement for natural sampling](../../../../sources/weaver-2026-first-excursion-peaks.md)

The finite landing label is asymptotically independent of the initial
residue modulo every fixed $q$ in this octave, including when the label
is timeout. To see this, put $s=\lfloor\frac12\log_2(X/R)\rfloor$.
Neither of two adjacent starts in the octave can reach $R$ by clock $s$
for large $X$. Leen's adjacent synchronization estimate gives failure
probability $O(s^{-1/2}+2^s/X)=o(1)$ for their endpoints to coincide
at the same clock $s$. The counted synchronization event is periodic
modulo $2^s$, which gives the endpoint error on the sampled interval.
On coincidence the two timed landing labels agree. Thus changing the
source by any of $0,\ldots,q-1$ changes its label on mass $o_q(1)$,
including the $O(q/X)$ interval endpoints. Applying a uniform random
one of these shifts randomizes the residue exactly, while its source
law differs from the original by $O(q/X)$ in total variation. This
proves the independence, uniformly in tests of the label.
[Leen's synchronization estimate](../../../../sources/leen-2026-synchronization-rates.md)

For $E_H$ the early no-doubling test, the fair $H$-step probability tends
to $\pi$. By the last paragraph, the conditional probabilities of $E_H$
over the finite labels differ from its fair probability by $o_H(1)$ in
weighted absolute mean as $X\to\infty$. Weaver's Section 8, using Leen's
shape of descent, gives
$$
 \lim_{H\to\infty}\limsup_{X\to\infty}
 \Pr(\exists j>H\text{ through the first global minimum}:T^j(n)\ge n)=0.
$$
On $B_t$ this also holds through the first $t$ by the bounded intervening
segments proved above. For fixed $H$, the first $t$ is later than $H$ at
every sufficiently large successful start since $T^j(n)\ge n/2^j$.
Consequently $G_t$ differs from $B_t\cap E_H$ on a mass tending to zero
in the iterated limit. On finite labels $B_t$ is precisely $b_a$;
combining with the residue estimate and then sending $H$ to infinity
proves (3). [Weaver's late peak estimate and its inputs](../../../../sources/weaver-2026-first-excursion-peaks.md)

Every landing requires at least $\log_2(X/R)\to\infty$ steps. The same
late peak estimate therefore implies that, off $o(1)$ mass on $B_t$,
the common suffix from the recorded $a$ to $t$ stays at most $n<2X$.
Since $v_a\ge X$, its all-halving prefix and this suffix pass its
personal cap. Its prefix length is at most $\lceil\log_2(2X/R)\rceil\le J$.
This proves (2) on ordinary octaves.

## The transition when the cutoff is near the source

Let $h=\log_2(X/R)\to\infty$ with $h=o(\log X)$, and fix real $z$.
At $J=\lfloor\kappa h+z\sqrt h\rfloor$ define
$$
 A(z)=\Phi\left(\frac{2z}{(\log_2 3)\kappa^{3/2}}\right),
$$
where $\Phi$ is the standard normal distribution function. The
ordinary-octave certified fractions at this shorter clock are
$$
 S_k=A(z)(1-w^k)\Pr(B_t)+o(1),\qquad
 \Pr(\text{certified by the prescribed witnesses})=A(z)\Pr(B_t)+o(1).
                                                                    \tag{4}
$$
The first error is again uniform in $k$ through infinity for fixed $z$.
At the central clock the method observes half of the actual visitors
asymptotically. If every start visits the target, this still gives only
half the octave at the central clock. For
$J=\lfloor ch\rfloor$ with fixed $0<c<\kappa$, even the fraction
recording any landing tends to zero. Thus a uniformly smaller leading
coefficient cannot recover the basin by these timed certificates.

To prove this, take $L=\log_2 3$, and on fair words set $V_j=j-L K_j$,
with $K_j$ the number of odd bits so far. The increments have mean $D$
and standard deviation $L/2$. Up to $J=O(h)=o(\log X)$, the intercepts
are bounded by $(3/2)^J=o(R)$, and the word error is $O(2^J/X)=o(1)$.
Entry by $J$ requires $\max_{j\le J}V_j\ge h$, and is guaranteed by
$\max_{j\le J}V_j\ge h+2$. By reversal of the independent increments,
$\max_{j\le J}V_j-V_J$ is tight uniformly in $J$. Indeed, for a
sufficiently small $\lambda>0$, $\mathbb E e^{-\lambda V_1}<1$.
The probability that some suffix sum is below $-u$ is bounded, after
summing the exponential Markov bounds over lengths, by a constant
times $e^{-\lambda u}$. The central limit
theorem for $V_J$ now gives $A(z)$ for either threshold. With $c<\kappa$
the linear drift misses both by more than the square-root fluctuations.

The same word calculation must be valid on the actual visitors to $t$.
Put $q=2^J=X^{o(1)}$ and shift the input by an independent uniform
integer from $0$ through $q-1$. Before $s=\lfloor(\log_2 X)/2\rfloor$
neither start can reach fixed $t$. For each displacement $u<q$, Leen's
displacement-uniform synchronization bound shows that their terminal
visit indicators differ on probability at most
$O(\sqrt{\log(2+q)/s}+2^s/X)=o(1)$. Thus $B_t$ and the first $J$
parities are asymptotically independent in total variation by the same
random-shift argument as above, with endpoint cost $q/X$. The two word
thresholds then give
$\Pr(B_t,\text{finite landing})=A(z)\Pr(B_t)+o(1)$.
[Displacement-uniform estimate](../../../../sources/leen-2026-synchronization-rates.md)

For these clocks the earlier fixed-residue proof for the timed label
still applies since $J>s_0=\lfloor h/2\rfloor$. The second estimate of
(3) remains valid; its first is replaced by the just-computed recorded
visitor mass. The same bounded derivative argument proves (4). The
representative proof loses only $o(1)$ of **recorded** visitors, since
entry still takes at least $h$ steps. In particular, making more draws
within a landing group can repair a personal cap miss. It cannot repair
a first-stage timeout without another observed path.

## The remaining convergence question

For $t=1$ the deterministic certified fraction in (2) tends to one
along some unbounded sequence of ordinary octaves if and only if every
positive integer reaches 1. Indeed a counterexample has an odd
successor prime to three in a component disjoint from 1. Its visitor
set has positive natural density by Leen's existence theorem and
[Lau's positive lower bound](../lau-density-formal-replay/README.md).
It therefore occupies a positive fraction of every sufficiently large
octave. Its members can never have a certificate to 1. The forward
implication from convergence to coverage follows from (2). Neither the
basin mass nor its equality to one was required in (1) or (2).

For a control on the actual positive map, take $t=5$. The trajectories
of 5 and 85 both run through powers of two to 1, and neither visits the
other. Their predecessor sets both have positive natural density by the
same two inputs. Thus even exhaustive trials for target 5 leave a
positive fraction of each large octave outside their coverage. This
checks why increasing the number of trials cannot force an arbitrary
target to have full basin mass.

For the positive shortcut maps with offsets $d=5,7,13,61$, (1) and (2)
on ordinary octaves also hold for target $t=d$. Divisibility by $d$
is preserved on every branch, since 2 and 3 are units modulo $d$.
For a multiple, $T_d^j(dm)=dT^j(m)$, including each first crossing and
the personal cap. Thus the finite groups capable of success correspond
exactly to the original map with target 1 and cutoff $\lfloor R/d\rfloor$
on the scaled octave. Its endpoints need only rounding by one integer.
The two choices of $\log_2(2X/R)$ before and after rounding the scaled
cutoff differ by $O_d(1)$. Both clocks have the same strict drift margin
in the proof. The prescribed witnesses
scale in the same way. Consequently these maps exhibit the same recovery
law even though their target basin has mass at most $1/d$.

In the uniform finite example $64\le n<128$, $R=12$, $t=5$, the
cutoff-dependent clock gives $J=20$. One trial certifies $1/2$, two
certify $37/64$, and exhaustive and prescribed witnesses each certify
$39/64$ of starts. In the same octave at the longer clock $J=35$,
one trial covers $1/2$ of the octave in expectation, two cover $19/32$,
and exhaustive groups cover $41/64$. The prescribed witnesses certify
the same $41/64$. Start 67 crosses its personal cap of 134 at 152.
It first lands at 11, and the witness 88 certifies the six-step suffix
from 11 to 5. A timeout is inconclusive; the receipt checks the actual
later outcomes separately.

[Weaver's capped-component criterion](https://rstation.ai/problems/collatz/papers/213)
identifies common futures inside a fixed height bound. Section 8 of
[the peak paper](https://rstation.ai/problems/collatz/papers/215/v1)
already gives the single-trial fair limit for a fixed target.
The translated-interval passage theorem already gives the logarithmic
drift center with a wider error for ordinary octaves.
[Earlier passage-time estimates](../../../../sources/weaver-2026-first-passage-translated-intervals.md)
The comparison here is between that personal-cap test and coverage by
shared timed landings, including a preassigned set of suffix witnesses.
Priority for the combined statement is undetermined. The
[finite checker](check_shared_landing_trials.py) and its
[receipt](check_shared_landing_trials.json) replay the conditional
sampling, true suffixes and timeouts on positive shortcut paths, with
$3x+d$ controls for $d=5,7,13,61$.
