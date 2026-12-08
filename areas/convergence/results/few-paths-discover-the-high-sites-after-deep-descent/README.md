---
id: few-paths-discover-the-high-sites-after-deep-descent
kind: result
title: The chance of discovering a new high site after deep descent has a power bound
status: written
claim: >
  At the square-root cutoff in the stopped reciprocal ordinary 3x+1 sample,
  the probability of visiting any high site with individual visit fraction
  at most u is O_s(u^s) for every s below Weaver's landing exponent g.
  After M independent observations, the probability that the next path visits
  any previously unseen high site is O_s((M+1)^(-s)). Both bounds are uniform
  in the original sample scale and the entire post-entry observation window.
authors:
  - OpenAI Codex research sessions (GPT-6, directed by Santiago Armstrong)
created: 2026-12-08
assumes: [weaver-2026-first-landing-power-bounds]
certificates: [check_high_site_coverage.py]
evidence: [check_high_site_coverage.json]
tags: [convergence, occupation, first-passage, rebound, entropy]
---

# The chance of discovering a new high site after deep descent has a power bound

## Statement

Sample an integer $n\in[X,X^{1.001}]$ with probability proportional to $1/n$.
Follow ordinary positive Collatz, odd $n\mapsto3n+1$ and even $n\mapsto n/2$.
Stop at first 1, first repeated state, or $8\lceil\log_2n\rceil$ steps,
including the terminal site. Set $Y=\lfloor(\log_2X)/2\rfloor$ and
$R=\lfloor\sqrt Y\rfloor$. After first entry into $[1,R]$, observe through
$K$ further ordinary steps within the original stopping rule. Write $V(n)$
for the set of observed integers at least $Y$, empty on a miss, and
$q(y)=\Pr(y\in V(n))$. All probabilities below use the original denominator.

Put $g=1-H_2(\log_3 2)+1/351$, where $H_2$ denotes binary entropy in bits.
For each $0<s<g$ there is a constant $C_s$ such that for every $0<u\le1$
and every integer $M\ge1$,

$$
 \Pr\{\exists\,y\in V(n):q(y)\le u\}\le C_s u^s,                       \tag{1}
$$

$$
 \Pr\!\left\{V(n_{M+1})\not\subseteq\bigcup_{i=1}^{M}V(n_i)\right\}
       \le C_s(M+1)^{-s},                                               \tag{2}
$$

where the $n_i$ are independent draws at the **same** $X$ with the same
$K$. These bounds include every high visit, including those made long after
the first rebound. They hold uniformly for all integers $K\ge0$, hence for
$K=\lceil(\ln Y)^2\rceil$ and for observation up to the original stop.
The bounds use Weaver's written preprint with its analytic inputs. Its
constants are ineffective. They do not assume convergence of the map.

In particular, for every high set $B$ write $P(B)=\Pr(V(n)\cap B\ne\varnothing)$.
One has $P(B)\le C_s(\sup_{y\in B}q(y))^s$, with zero for the empty set.
The first observed member of $B$, including a separate outcome for a miss,
has uniformly bounded Shannon entropy and uniformly bounded Rényi entropy
of each fixed order $\alpha$ with $1-g<\alpha<1$.

## Proof

### Which low integers can start an excursion reaching the high threshold?

We use two estimates recorded in Weaver's manuscript. A positive integer
of binary rank $j$ lies in $[2^j,2^{j+1})$. Outside a set of at most
$C(j+1)2^{(1-g)j}$ integers of this rank, the shortcut map, which fuses
an odd step with its following halving, reaches at most
$2^{\lfloor .999999j\rfloor}$ within $j+\lfloor j/14\rfloor$ shortcut
steps. Call the exceptional integers bad. Secondly, for any set $D$ of
physical landing labels in $(H/2,H]$, the original probability of a raw
first $H$-landing in $D$ is at most

$$
 C e^{C\sqrt{\ln(2H)}}\bigl(|D|/H+H^{-g}\bigr),\qquad 2\le H\le R.    \tag{3}
$$

The first assertion is Input I (5)–(6). For (3), odd part maps the
physical landing shell bijectively to the first odd landing labels at
most $H$. Theorem 1 (2) and its octave version apply to that set of odd
labels. To transfer from odd octaves to the specified harmonic window,
write $n=2^a m$ with odd $m$. For $X/2^a\ge2H$, the possible $m$ are
covered by $O(1+\ln(X^{.001}))$ full octaves above $H$. On each, the
reciprocal sum of successes is at most a constant times its uniform odd
probability. Sum with weights $2^{-a}$ and divide by the original harmonic
mass $\asymp\ln(X^{.001})$. The discarded multiples of a power of two
comparable to $X/H$ have harmonic probability $O(H/X)$. This fits (3).
[Weaver, equations (2), (5) and (6)](https://rstation.ai/problems/collatz/papers/102) · [Source and status](../../../../sources/weaver-2026-first-landing-power-bounds.md)

Starting at a good $x\le R$ of rank $j\ge1$, the target above is at most
$2^{j-1}\le x/2$. Up to that passage, every ordinary state is at most
$2(x+1)(3/2)^{(15/14)j}$. Indeed a shortcut multiplies the shifted state
$x+1$ by at most $3/2$, and an inserted ordinary state is twice the
corresponding shortcut endpoint. Since $1+(15/14)\log_2(3/2)<2$, this
whole segment lies below $Y\ge R^2$ for large $R$. Bounded ranks can be
included in the bad count by enlarging $C$.

Fix an integer $2\le W\le R$. Use cutoffs $H=R,\lfloor R/2\rfloor,\ldots$
while $H>W$. At a first $H$-landing, the shell $(H/2,H]$ meets at most
two ranks. The probability of landing at a bad integer there is at most
$C e^{C\sqrt{\ln(2H)}} H^{-g}$ by the count and (3), enlarging $C$ to
absorb logarithms. A good landing reaches $\lfloor H/2\rfloor$ before
any high. By induction, an observed high preceding the first $W$-landing
requires a bad landing at one of the tested thresholds. This also covers
an observed high on a path that never enters $[1,W]$. Summing down the
halving sequence gives an upper bound

$$
 E(W)=C e^{C\sqrt{\ln(2W)}}W^{-g}.                                    \tag{4}
$$

For example, in the sum backwards from $W$, the term at scale $2^iW$
is bounded up to constants by $E(W)2^{-gi}e^{C\sqrt{i+1}}$. If $W=R$
the pre-entry error is exactly zero. We use raw first passages to bound
observed events so a stop can only shorten a counted path.

After first reaching $[1,W]$, a visit to $y\ge Y$ has a last predecessor
$w\le W$ before that visit which belongs to $[1,W]$ and is followed only
by sites above $W$ through $y$. The next step must rise. Thus $w$ is odd
and $w>(W-1)/3$. If $w$ were good, it would reach $w/2$ or below before
any high, contradicting that choice. Include 1 among the bounded exceptions.
The number $L(W)$ of possible $w$ is therefore at most

$$
 L(W)\le C(1+\ln(2W))W^{1-g}.                                         \tag{5}
$$

This follows by summing the bad-rank count up to $W$. For each $w$ the
raw ordinary trajectory through its next positive-time return to $[1,W]$
is deterministic, with an infinite continuation allowed if there is no
return. Write this trajectory as a sequence indexed from $w$.

### Visiting any one of many rare sites

For each of the $L(W)$ possible exits take the first site of $B$ along
its excursion, if one exists. If the original observation hits $B$ after
its first $W$-entry, then it observes one of these representatives. To see
this, take the last exit for an observed hit. The observation contains
the whole segment from that exit to that hit. If the observation's **first**
$B$-hit occurs on this excursion, it equals its representative. Consequently,
with $u_B=\sup_{y\in B}q(y)$,

$$
 P(B)\le E(W)+L(W)u_B.                                                 \tag{6}
$$

This proof keeps every possible visit to $B$ in the event. Choosing $B$
to be the set of all sites with $q(y)\le u$ and taking
$W=\min(R,\max(2,\lceil1/u\rceil))$ proves (1). At $W=R$ use zero in
place of $E(W)$. More precisely the bound is
$C e^{C\sqrt{\ln(e/u)}} u^g$, which is at most $C_s u^s$.
The same argument, taking $B$ arbitrary, proves its stated set bound.

For the entropy assertion, every observed first $B$-hit belongs to the
list of at most $L(W)$ representatives except on mass $E(W)$. At $W=R$
this list covers the full nonmiss support. Let $p_i$ be the probabilities
of the finite nonmiss labels in decreasing order, extending by zeroes.
Fix $0<d<g$. Equations (4)–(5) give $E(W)\ll_d W^{-d}$ and
$L(W)\ll_d W^{1-d}$. For large $k$, take $W$ of order $k^{1/(1-d)}$
with a small enough constant to have $L(W)\le k/2$, and cap $W$ at $R$.
If the cap is active all the mass is already covered. Otherwise the
largest $\lfloor k/2\rfloor$ labels leave mass $O_d(k^{-d/(1-d)})$,
which bounds $(k/2)p_k$ up to integer rounding. Thus
$p_k\ll_d k^{-1/(1-d)}$. For $\alpha>1-g$ choose $d<g$ with
$1-d<\alpha$ and sum $p_k^\alpha$. Including one miss atom changes the
sum by at most one. The Rényi entropy $(1-\alpha)^{-1}\ln\sum p^\alpha$
bounds the Shannon entropy above by Jensen's inequality.

### Coverage by independently observed paths

For each eligible $w$ and each sampled observation define $D_w=-1$ if
it never observes $w$. Otherwise let $D_w$ be the largest index through
which it observes the excursion starting at an observed occurrence of
$w$, stopping at its next return to $[1,W]$ or when the observation ends.
If there is more than one occurrence, take the maximum. Observing index
$j$ by this construction also observes every earlier site of that
excursion. These scores use the same post-$R$ interval and include the
terminal site.

If a high first discovered by sample $M+1$ occurs after its $W$-entry,
take the last low exit $w$ preceding that high. Its score must strictly
exceed all $M$ earlier scores at $w$. Otherwise an earlier sample already
observed the high. The $M+1$ scores for a given $w$ are exchangeable and
ties do not give a strict record. The probability that the last score is
the unique maximum is at most $1/(M+1)$. Summing over the exits gives

$$
 \Pr\{V(n_{M+1})\text{ contains an unseen site}\}
       \le E(W)+L(W)/(M+1).                                           \tag{7}
$$

Take $W=\min(R,M+1)$, with zero pre-entry error at $R$, and absorb the
subpower factor as in (1). The length of an excursion and the number of
high sites it contains never enter the bound.

## Scope

At the exact square-root cutoff and square-logarithmic deadline these are
upper bounds on *all* rarely visited sites simultaneously and on discovering
a previously unseen site. If a positive fraction of the sample rebounds,
(6) forces some individual high site to have positive weight. Determining
whether the largest such weight actually goes to zero along unbounded
scales is open. The [earlier list bound](../long-rebounds-after-first-descent-are-rare/README.md)
used the trajectories of small starts and gave a logarithmic tail. The
power tail and record argument here work for arbitrary marked sites and
the entire observed path. Earlier results also treat the first contact
with a specified orbit and the count of distinct first crossings over
all starting values under a cap. Novelty beyond these comparisons is
undetermined. [First contact with a fixed orbit](../first-contact-entropy-on-a-fixed-orbit/README.md) · [Weaver, distinct first crossings](https://rstation.ai/problems/collatz/papers/249)

## Certificate

[The finite checker](check_high_site_coverage.py) enumerates all marked
sets and all ordered triples of reciprocal-weighted sources on two small
intervals. It checks the last-exit representative and the strict-record
argument, including unequal observation lengths. The stopping fixtures
include an entry-straddling repeat in the additive controls. The fixture
parameters are chosen independently to exercise these identities.
[Finite receipt](check_high_site_coverage.json)
