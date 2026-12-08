---
id: how-many-paths-reveal-a-new-high-site
kind: result
title: How many independent paths reveal a new high site after descent
status: written
claim: >
  For the stopped reciprocal ordinary 3x+1 sample, after first R-entry
  with Y/R growing, the chance of discovering any new high site after M
  previous paths is at most exp(-cM/R) plus an exponentially decaying
  contribution from landings divisible by three. At a fixed small polynomial
  gap and the full square-log clock this chance is R^(-epsilon+o(1)) for
  every sample size R^a with epsilon/d0 <= a < 1. Both estimates use
  written first-landing inputs and retain the original denominator.
authors:
  - OpenAI Codex research sessions (GPT-6, directed by Santiago Armstrong)
created: 2026-12-08
depends_on: [few-paths-discover-the-high-sites-after-deep-descent, polynomial-rebounds-after-first-descent]
assumes: [weaver-2026-uniform-first-landing-floor, weaver-2026-first-landing-power-bounds]
tags: [convergence, occupation, first-passage, sampling]
---

# How many independent paths reveal a new high site after descent

## Statement

Sample integers in $[X,X^{1.001}]$ independently with weights proportional to
$1/n$. An ordinary positive Collatz path triples an odd value and adds one,
or halves an even value. Stop at first 1, first repeat or $8\lceil\log_2 n\rceil$
steps, including the terminal value. Let $V(n)$ contain all sites at least
$Y=\lfloor(\log_2 X)/2\rfloor$ seen from first entry into $[1,R]$ through
$K=\lceil(\ln Y)^2\rceil$ more ordinary steps within the original stop.
Nonentry gives the empty set. For $M\ge1$ define

$$
 D_M=\Pr\!\left(V(n_{M+1})\not\subseteq\bigcup_{i=1}^M V(n_i)\right).
$$

For integers $R\to\infty$ with $Y/R\to\infty$, there are absolute $c,C>0$
such that, for sufficiently large $X$ and all $M$,
$$
 D_M\le e^{-cM/R}
       +C\frac{R}{X\ln X}\exp\!\left(-\frac{cM}{X\ln X}\right).       \tag{1}
$$
This includes $R=\lfloor\sqrt Y\rfloor$. In that case the first term can
also be multiplied by $C_s(M+1)^{-s}$, decreasing $c$ if necessary,
for any fixed $s<g$ with $s>0$, where $g=d_0+1/351$ and
$d_0=1-H_2(\log_3 2)$, with $H_2$ binary entropy in bits.

At a polynomial gap take $0<\epsilon<d_0$ and
$R=\lfloor Y^{1/(1+\epsilon)}\rfloor$. For every fixed
$\epsilon/d_0\le a<1$, the full window satisfies
$$
                 D_{\lfloor R^a\rfloor}=R^{-\epsilon+o(1)}.           \tag{2}
$$
Equation (2) counts newly observed sites anywhere on the path. A new
site can be seen even if its path has previously shared a high site with
another sample. The input on first landings is from two written preprints.
[Uniform clocked lower bound](../../../sources/weaver-2026-uniform-first-landing-floor.md) ·
[Landing-set upper bound](../../../sources/weaver-2026-first-landing-power-bounds.md)

## Proof

### Samples that see every attainable high from a given landing

A physical landing from above $R$ is an integer $m\in(R/2,R]$. Let $S_m$
be the set of highs in its own first $K$ steps, stopping at 1 or a local
repeat. An original path entering at $m$ observes a subset of $S_m$.

For every $m$ coprime to three there is an original cohort of probability
at least $c/R$ which observes the entire $S_m$. Choose $4\le e\le9$
with $2^e m=4\bmod9$. The odd integers $(2^e m-1)/3$ and
$(2^{e+6}m-1)/3$ are units modulo three, exceed $R$, and are $O(R)$.
They have the same next odd state, the odd part of $m$. At most one can
be periodic since a periodic odd site has a unique periodic odd parent.
Choose a nonperiodic one, $r$. Apply Weaver's Theorem 14, (40) and (41),
at cutoff $r$ with target $r$ on disjoint factor-four windows
$(U/4,U]\subseteq[X,X^{1.001}]$. Each provides $\gg U/r$ odd sources
arriving at $r$ with all previous physical states above $r$, in time
$3\ln(U/r)/\ln(4/3)+O(1+\sqrt{\ln(U/r)})$ on the ordinary clock.
Multiplying by $1/U$ and summing the windows gives the claimed normalized
weight. Since $3/\ln(4/3)<8/\ln2$, the deadline leaves room for the
bounded number of steps from $r$ to $m$ and all $K=o(\ln X)$ later steps.
The route from $r$ takes one odd step and then halves to $m$, its first
physical $R$-landing. This extends the cohort construction for fast
rebounds to arbitrary finite high sets.
[Fast polynomial rebounds, proof](polynomial-rebounds-after-first-descent/README.md)

A return from $m$ to a state of the incoming path through $r$ would make
$r$ periodic. A return to the remaining incoming halving chain would
carry the path back to $m$ through sites of size $O(R)<Y$, all below the
high threshold. From that intersection until the local repeat at $m$
there can be no additional high. Hence the original repeat guard preserves
every site in $S_m$, including when $m$ is periodic.

If $3\mid m$, all possible original sources entering there have the form
$n=2^j m$. An odd departure leads to a unit modulo three, and every
later state stays a unit. Before the first odd departure all steps halve,
so these paths also reproduce $S_m$ in full, including the repeat guard.
There is a dyadic lift in $[X,2X)$ and the weights of all such lifts form a
geometric sum. The original probability of this cohort lies between
$c/(X\ln X)$ and $C/(X\ln X)$. Its total over these landings is
$O(R/(X\ln X))$. In particular, all highs whose individual probabilities
are strictly below $c/R$, taken together, are seen with probability
$O(R/(X\ln X))$.

Condition on the last sampled path. Prior draws have chance at least
$c/R$ each to see its entire high set if its landing is a unit. The
corresponding chance for a nonunit landing is at least $c/(X\ln X)$.
Independence of the original draws proves (1). At the square-root cutoff,
on a unit landing the last path must both discover a site against the
first $\lfloor M/2\rfloor$ samples and miss its complete cohort in the
remaining samples. Conditional on the path these tests are independent.
Apply the full-window discovery bound to the first group and the cohort
bound to the other group. The nonunit contribution retains its bound
in (1). [Power bound for independent observations](few-paths-discover-the-high-sites-after-deep-descent/README.md)

### How often discovery continues below one observation per landing

For $2\le H\le R$ follow each integer $1\le x\le H$ through
$j=\lfloor\log_2H\rfloor$ shortcut steps, including each inserted
ordinary site. Mark $x$ if it visits a site at least $Y$ in this segment
before its next positive-time entry at or below $\lfloor H/2\rfloor$.
Also mark $x$ if there is no such entry by the end of the segment.
The number of marked integers is
$$
                   O(H^2/Y+H^{1-d_0}).                               \tag{3}
$$
To see this, write $M_i=3^{s_i}/2^i$ where $s_i$ is the number of odd
departures in $i$ shortcut steps. Each shortcut endpoint differs from
$xM_i$ by a nonnegative amount at most $(3/2)^i-1$ by induction. An
inserted ordinary site is twice its shortcut endpoint. Since
$(3/2)^j=o(H)$, reaching $Y$ requires $\max_{i\le j}M_i\ge Y/(3H)$ for
large $H$. On fair independent parity bits $M_i$ is a mean-one
martingale, whence the probability is at most $3H/Y$ by the stopped
first-crossing inequality. Every length-$j$ bit word specifies one
residue modulo $2^j$ and $[1,H]$ is covered by two full periods. Failure
to reach the half threshold implies $M_j\ge1/3$ for large $H$. This
requires $s_j\ge j\log_3 2-O(1)$. The binomial upper tail, bounded by
a constant times its first term since $\log_3 2>1/2$, costs
$O(2^{-d_0j})$. Enlarging constants for bounded $H$ proves (3).

For $2\le W\le R$, consider successive first landings at $H=R,\lfloor
R/2\rfloor,\ldots$ while $H>W$. A high preceding first $W$-entry requires
some marked first landing by (3). The original landing probability
of a shell subset $E$ is at most
$C e^{C\sqrt{\ln(2H)}}(|E|/H+H^{-g})$. Summing the increasing and
decreasing powers separately along the halving sequence bounds this event by
$$
 E(W)=C e^{C\sqrt{\ln(2R)}}R/Y+
       C e^{C\sqrt{\ln(2W)}} W^{-d_0}.                              \tag{4}
$$
At $W=R$ its probability is zero. After $W$-entry, take the last site
$w\le W$ before any specified high. If $w$ were unmarked at $W$, it would
return below $W$ before that high. Thus at most $L(W)=O(W^2/Y+W^{1-d_0})$
last exits are possible. For a fixed exit the portions of its excursion
seen by the different samples are prefixes of the same path. A discovery
on that excursion requires a strict record prefix length by the last
sample, whose chance is at most $1/(M+1)$ even with ties or missing exits.
These arguments include the original stop in the observed prefixes.
[Landing, last-exit and record estimates](few-paths-discover-the-high-sites-after-deep-descent/README.md)

Set $W=\min(R,\max(2,M+1))$ and use $D_M\le E(W)+L(W)/(M+1)$.
For every $1\le M\le R$ at the stated polynomial gap this gives, uniformly,
$$
 D_M\ll e^{C\sqrt{\ln(2R)}}R^{-\epsilon}
         +e^{C\sqrt{\ln(2M)}} M^{-d_0}.                             \tag{5}
$$
This proves the upper exponent in (2). It also bounds the expected number
of sites seen in the first $M$ draws. A path discovering anything adds at
most $K+1$ sites. Sum (5), allowing $K+1$ for the first draw. For every
fixed $0<a<1$ and $M=\lfloor R^a\rfloor$, the expected union size is at most
$$
     R^{\max(a-\epsilon,\,a(1-d_0))+o(1)}.
$$
Both exponents are strictly below $1-\epsilon$. Choose a fixed
$\delta>0$ smaller than this gap. Markov's inequality makes the observed
union size at most $R^{1-\epsilon-\delta}$ with probability $1-o(1)$.

Independently, the next draw makes a fast polynomial rebound with
probability $R^{-\epsilon+o(1)}$. For $p=3/4$ equation (2) of the
fast-rebound theorem gives vanishing conditional probability of visiting
any prescribed set of at most $R^{1-\epsilon-\delta}$ sites during that
shorter observation. Its hypotheses hold since $\epsilon<d_0<g$ and
$d_0(1+3/4)\ln2/((3/4)\ln3-\ln2)<1$ by direct substitution. Its
$O(\ln R)$-step observation is contained in the present window. Conditional
on each preceding union of the bounded size, almost every such fast rebound
therefore discovers a new high. Averaging proves the matching lower
exponent for every $a<1$ with $a>0$.
[Fast rebound probability and dispersion](polynomial-rebounds-after-first-descent/README.md)

## Remarks

A site visited by a large fraction of the original sample will be discovered
early. The probability of finding additional sites in (1) or (2) places
no vanishing upper bound on that fraction. The largest single-site
probability at the square-root cutoff and full clock remains open.
Novelty beyond the cited comparisons is undetermined.
