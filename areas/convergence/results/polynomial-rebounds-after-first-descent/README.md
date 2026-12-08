---
id: polynomial-rebounds-after-first-descent
kind: result
title: The probability and first-high entropy of fast polynomial rebounds after descent
status: written
claim: >
  For the stopped reciprocal ordinary 3x+1 sample, take a polynomial climb
  Y/R=R^(epsilon+o(1)) and a logarithmic post-entry clock specified by p.
  Under two written first-landing estimates the rebound probability has exact
  power exponent epsilon I(p), and the conditional first high has Shannon
  entropy (1-epsilon I(p)+o(1)) log R. Any smaller power of high sites
  attracts vanishing conditional weight even when all visits count.
authors:
  - OpenAI Codex research sessions (GPT-6, directed by Santiago Armstrong)
created: 2026-12-08
assumes: [weaver-2026-first-landing-power-bounds, weaver-2026-uniform-first-landing-floor]
certificates: [check_fast_rebound.py]
evidence: [check_fast_rebound.json]
tags: [convergence, first-passage, rebound, entropy, occupation]
---

# The probability and first-high entropy of fast polynomial rebounds after descent

## Statement

Use the ordinary positive Collatz map, odd $n\mapsto3n+1$ and even
$n\mapsto n/2$. Sample all integers in $[X,X^{1.001}]$ with weight
proportional to $1/n$. Stop at first 1, first repeat or $8\lceil\log_2 n\rceil$
ordinary steps, and include the terminal site. Put $Y=\lfloor(\log_2 X)/2\rfloor$,
$R=\lfloor Y^{1/(1+\epsilon)}\rfloor$, $F=Y/R$. Count a visit only from
first physical entry into $[1,R]$ through $K$ further ordinary steps
within that stopping rule. Write $q_X(B)$ for the fraction of the original
sample visiting $B\subseteq[Y,\infty)\cap\mathbb N$ in that segment and
$P_X=q_X([Y,\infty))$. Let $Z$ be the first high integer conditional on
such a visit. All logarithms below are natural unless their base is shown.

Choose $3/4\le p<1$. Define

$$
 v=p\ln3-\ln2,\quad D=p\ln(2p)+(1-p)\ln(2(1-p)),\quad I=D/v,
 \quad \kappa=(1+p)/v.
$$

Let $g=1-H_2(\log_3 2)+1/351$ from Weaver's landing upper bound, with
$H_2$ binary entropy in bits. Take fixed $\epsilon>0$ with
$\epsilon I<g$ and $\epsilon\kappa\ln2<1$. For $K=\lfloor\kappa\ln F\rfloor$,
as $X\to\infty$ through all scales,

$$
 P_X=R^{-\epsilon I+o(1)},\qquad
 \frac{H(Z)}{\ln R}\longrightarrow 1-\epsilon I.                 \tag{1}
$$

For every $0<\delta<1-\epsilon I$ there is $c_\delta>0$ such that

$$
 \sup_{|B|\le R^{1-\epsilon I-\delta}}
      \frac{q_X(B)}{P_X}=O(R^{-c_\delta}).                         \tag{2}
$$

The same statements hold at $p=3/4$ for any larger $K$ satisfying
$K\ln2\le(1-\xi)\ln R$ with fixed $\xi>0$. Here $D=v$, so the price
of a rebound is $F^{-1+o(1)}$. For example, take $\epsilon=1/40$ and
$p=3/4$. A path must climb by a factor $R^{1/40+o(1)}$. The original
fraction that does so is $R^{-1/40+o(1)}$, and even the $R^{0.97}$ most
visited high integers together capture a vanishing fraction of those paths.
The two strict parameter inequalities in this example follow by substituting
$p=3/4$ in the displayed formulas ($g>1/40$ and $\kappa\ln2<40$).

## Proof

### Transport from the original sample to possible landing labels

The raw first physical landing $m$ from above $R$ lies in $(R/2,R]$.
Its odd part is the first odd-only landing at or below $R$, and odd part
is a bijection from this shell to odd integers at most $R$. For every
subset $E$ of the shell, the original probability of a stopped landing
in $E$ is at most

$$
 R^{o(1)}\bigl(|E|/R+R^{-g}\bigr).                                \tag{3}
$$

Indeed Weaver's Theorem 1, (2) and its octave version, bound the raw odd
landing probability by $C\exp(C\sqrt{\ln R})(|E|/R+R^{-g})$ uniformly
on odd octaves with lower endpoint at least $R$. To pass to the stated
sample write $n=2^e u$ with $u$ odd. When $X/2^e\ge2R$, cover the
interval for $u$ by $O(1+\ln(X^{.001}))$ octaves starting at or above
$R$. In each, the reciprocal sum of successful $u$ is bounded by a
constant times the octave probability. Multiply by $2^{-e}$, sum in $e$
and divide by the sample's harmonic mass $\asymp\ln(X^{.001})$.
The discarded starts are multiples of a power of two comparable to $X/R$,
with harmonic probability $O(R/X)$. The initial halvings in the retained
part stay above $R$. Stopping can only reduce the upper bound.
[Weaver's landing-set upper bound](../../../../sources/weaver-2026-first-landing-power-bounds.md)

### Upper estimate for rebound labels

Fuse an odd step with its following halving to obtain the shortcut map
$T$. For a word of $t$ shortcut departures let $s_i$ count the odd ones
before date $i$, $M_i=3^{s_i}/2^i$ and $d=t+s_t$. The actual endpoint
$x_t$ and the inverse offset $A_t$ satisfy

$$
 x_t=M_t(m+A_t),\qquad A_t=\sum_{0\le i<t,\ i\text{ odd departure}}\frac1{3M_i}.
$$

The additive error $x_t-mM_t$ is at most $(3/2)^t-1$ by induction.
Every ordinary site visited by time $K$ is $x_t$ or the inserted $2x_t$
with $t\le K+1$ and $d\le K+1$. Our time restriction implies
$2^{K+1}=o(R)$, so a high visit requires $M_t\ge F/3$ for large $R$.
Parity words of fixed length are in bijection with residue classes modulo
$2^t$. This follows by lifting each input residue by $2^i$, which changes
its date-$i$ image by the odd integer $3^{s_i}$. Cover the shell by
complete residue periods of length $2^{K+1}$, extending its endpoints.
Thus a word event of fair-bit probability $w$ has at most $O(Rw)$
possible landings. This one-sided count also applies when $w$ is very small.

Use independent bits of bias $p$ for counting. On a word of length $t$
the ratio of fair to biased probabilities is

$$
  \exp(-a\ln M_t+b d),\qquad
  a=\frac{\ln(p/(2(1-p)^2))}{\ln6},\qquad b=-a\ln2-\ln(2(1-p)).
$$

Here $a>0$, $b(3/4)=0$ and $b'(p)=v/[p(1-p)\ln6]>0$. The identity
$av-b(1+p)=D$ follows by averaging the one-bit log likelihood.
On a candidate high word the ratio is therefore $O(F^{-I})$. When
$p=3/4$, $b=0$, so this holds for the longer stated clocks as well.
Summing over $t\le K+1$, at most $R F^{-I+o(1)}$ labels can rebound.
Equation (3) bounds $P_X$ above by $R^{-\epsilon I+o(1)}$.

### A matching family that survives the original stopping rule

Fix $p'$ strictly between $p$ and one, and write $v'=p'\ln3-\ln2$.
Set $t=\lceil(\ln F+\ln2)/v'\rceil$, $s=\lceil p't\rceil$. Then
$3^s/2^t\ge2F$. The function $(1+u)/(u\ln3-\ln2)$ decreases strictly,
so $t+s\le K$ for large $R$. At least $\binom ts/t$ words of this
grade have *all* nonempty partial gains $M_i>1$. In each rotation class,
start after a minimum of the partial log sums through date $t-1$.
The total gain is positive and no two partial sums agree, since a
nonempty block cannot have $3^a=2^b$ for $b>0$. Such words start odd.
For each word there are $\gg R/2^t$ odd inputs $m\in[3R/4,R]$ coprime
to three, by complete periods modulo $3\cdot 2^t$. The residue sets are
disjoint, and $2^t=o(R)$. Every such $m$ has a raw path staying strictly
above $m$ after departure through an endpoint at least $2Fm>Y$.

Here is why each chosen label contributes $\gg1/R$ of the *original*
sample even in the presence of a hypothetical cycle. Select $e\in[4,9]$
with $2^e m\equiv4\pmod9$, possible since 2 generates the units mod 9.
The two distinct odd parents $(2^e m-1)/3$ and $(2^{e+6}m-1)/3$ are
units modulo three, both above $R$ and $O(R)$. At most one is periodic,
since a periodic odd vertex has a unique periodic odd predecessor. Choose
a nonperiodic parent $r$. Weaver's Theorem 14 (40)–(41) gives $\gg V/r$
odd sources in every full window $(V/4,V]\subseteq[X,X^{1.001}]$ with
first odd landing below or at $r$ equal to $r$. All earlier physical sites
exceed $r$, and they are nonperiodic because their orbit reaches $r$.
The ordinary clock to $r$ is $3\ln(V/r)/\ln(4/3)+O(1+\sqrt{\ln(V/r)})$.
Since $3/\ln(4/3)<8/\ln2$ and $V\le4n$, this leaves room for the
bounded path to $m$ and the next $K=O(\ln R)$ steps. From $r$ the path
halves through multiples of $m$ to its first physical $R$-landing at $m$.
[Weaver's clocked first-landing floor](../../../../sources/weaver-2026-uniform-first-landing-floor.md)

A repeat before the promised high cannot use the prefix through $r$,
whose vertices are nonperiodic. A repeat hitting the dyadic chain after
$r$ would force a return to $m$ through sites of height $O(R)<Y$, while
the positive-gain prefix stays strictly above $m$ up to its high. A repeat
local to the new segment would trap the trajectory among already visited
sites below $Y$. First 1 is also impossible on this prefix. The sources
selected for distinct $m$ are disjoint by uniqueness of the first physical
landing. Sum their reciprocal weights using $1/n\ge1/V$ in disjoint
factor-four windows. There are $\asymp\ln(X^{.001})$ full windows and
the original normalizing mass is of the same order. This proves the
claimed $\gg1/R$ per label. Stirling's formula for the word count gives
$P_X\ge F^{-D(p'\Vert1/2)/v'+o(1)}$, with $D(u\Vert1/2)$ defined by
the displayed formula for $D$ at $p=u$. Let $p'\downarrow p$ to match
the exponent in (1).

### How much weight can visit a prescribed set of high integers?

Fix $\lambda>0$. Under the $p$-biased bits, $1/M_i$ is a nonnegative
supermartingale since $(2/3)p+2(1-p)\le1$. Its probability of ever
exceeding $R^\lambda$ is at most $R^{-\lambda}$. At any date $t$ with
a candidate high, the likelihood ratio above is $O(F^{-I})$. The fair
probability of such a date preceded by $\min_{i\le t}M_i<R^{-\lambda}$
is therefore $O(KF^{-I}R^{-\lambda})$ after summing over dates. This
prices a dip among the very paths that climb.

With no such dip, $0\le A_t\le (K+1)R^\lambda$. For a specified site
$y$, a pair $(t,s_t)$ and either endpoint $x_t=y$ or $y/2$, every
possible $m=x_t/M_t-A_t$ lies in an interval of this length. Taking all
pairs and all $y\in B$, the fraction of shell labels charged this way is
$O((K+1)^3|B|R^{\lambda-1})$. The complete-period count for the dip and
(3) for the union give

$$
 q_X(B)\le R^{o(1)}\left(|B|R^{\lambda-1}+F^{-I}R^{-\lambda}+R^{-g}\right).
$$

Choose $\lambda=\delta/2$ and divide by the lower bound in (1). Both
$\delta$ and $g-\epsilon I$ are positive, which proves (2). The support
of $Z$ has cardinality at most $R^{1-\epsilon I+o(1)}$ by the total
landing-label upper count and determinism of the first high. For the
reverse entropy inequality, take the most probable $\lfloor R^{1-\epsilon I-\delta}\rfloor$
values. By (2) they carry $o(1)$ conditional mass, and every remaining
atom has probability at most the reciprocal of that list size. Their
entropy contribution is at least $(1-o(1))(1-\epsilon I-\delta)\ln R$.
Let $\delta\downarrow0$.

## Scope and related work

The [nearby-scale rebound law](../rebound-probability-and-dispersion-at-nearby-scales/README.md)
gives a leading constant for much smaller climb factors. Here the cutoff
ratio grows as a fixed power of $R$ and the probability is determined on
the logarithmic scale. The proof requires the two cited landing preprints
with their analytic inputs. It leaves open $R=\lfloor\sqrt Y\rfloor$
and the full square-log window. Its word counts say nothing about the
late common trajectory of paths that have already merged.

Earlier excursion estimates include a tilted crossing clock for fresh cap
sinks and an all-time count of distinct first highs from all starts below
a polynomial cutoff. Those populations give different weights to meeting
paths. Equations (1)–(2) use the stopped, reciprocal source population of
the [finite concentration test](../high-target-concentration-tests-convergence/README.md).
Novelty beyond these comparisons is undetermined. [Capped sink excursions, §4](https://rstation.ai/problems/collatz/papers/215/v1) · [Distinct first ordinary highs, Theorem 1](https://rstation.ai/problems/collatz/papers/249)

## Certificate

[The finite replay](check_fast_rebound.py) checks the shortcut and inserted
ordinary inverse formulas on complete parity periods, verifies the positive
cyclic rotations and counts odd units in three sample landing intervals.
It also reconstructs four first-entry paths with their repeat and deadline
checks. [The receipt](check_fast_rebound.json) records these finite tests.
