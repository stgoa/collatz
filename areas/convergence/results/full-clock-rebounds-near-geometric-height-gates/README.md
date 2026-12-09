---
id: full-clock-rebounds-near-geometric-height-gates
kind: result
title: Full-clock rebounds near geometric height gates
status: written
claim: >
  In the original reciprocal ordinary 3x+1 sample, put H_j=2·3^j−2.
  On unbounded blocks [M,2M], outside a power-small fraction of indices
  j, the probability after first R-entry of visiting any of the bands
  [H_l,H_l+floor(H_l/(100Q))], simultaneously for all l=mj+s with m≥1
  and 0≤s≤M^η, tends to zero with a power saving in M. Here Q is a
  rational-approximation denominator specified below, M=floor(Q^((1+ν)/p)),
  H₂(log₃2)<ν<1, 2≤p<1+1/ν, and 0<η<1−pν/(1+ν).
  The clock is ceil((ln H_j)^p), truncated at the original stop, uniformly
  over cutoffs between fixed powers of H_j strictly between zero and one.
  This includes the square-root cutoff. The prescribed unit cutoff
  R=3·2^(j−1)−1 admits a genuine original visit at every large j.
authors:
  - OpenAI Codex research sessions (GPT-6, directed by Santiago Armstrong)
created: 2026-12-09
depends_on: [averaging-high-visits-over-moving-height-gates, completed-rebounds-have-summable-visit-weights, fast-descent-between-low-thresholds-has-a-gaussian-bound]
assumes: [tao-2019-almost-all]
certificates: [check_geometric_bands.py]
evidence: [check_geometric_bands.json]
tags: [convergence, ordinary-clock, rebound, first-passage, diophantine-approximation]
---

# Full-clock rebounds near geometric height gates

## Statement

Let $C$ be ordinary positive $3x+1$, with an odd departure and the
following halving counted as separate steps. At integer gate $Y$, take
any $4^Y\le X<4^{Y+1}$ and give every integer in $[X,X^{1.001}]$
probability proportional to $1/n$. Stop at first 1, first repeated
site or $8\lceil\log_2 n\rceil$ ordinary steps, including the terminal
site. Write $A_R$ for the first raw time at or below $R$. The event
below requires a visit by the stop, between $A_R$ and $A_R+K$ inclusive,
and has weight zero if entry never occurs.

Write $\alpha=\log_3 2$ and $h=H_2(\alpha)$, where
$H_2(x)=-x\log_2 x-(1-x)\log_2(1-x)$. Choose
$$
 h<\nu<1,\qquad 2\le p<1+1/\nu,\qquad
 \delta=1-\frac{p\nu}{1+\nu},\qquad 0<\eta<\delta .
$$
Take any sufficiently large reduced rational approximation
$P/Q$ with $|\alpha-P/Q|\le Q^{-2}$. Put
$M=\lfloor Q^{(1+\nu)/p}\rfloor$, $D=\lfloor M^\eta\rfloor$,
and define
$$
 H_l=2\cdot3^l-2,\qquad
 B_{l,Q}=[H_l,H_l+\lfloor H_l/(100Q)\rfloor]\cap\mathbb N,\qquad
 \mathcal B_{j,Q}=\bigcup_{m\ge1}\ \bigcup_{s=0}^D B_{mj+s,Q}.
$$
For all but $O(M^{1-c_1})$ integer indices $M\le j\le2M$ one has
$$
 \Pr_X\bigl(\text{an observed visit to }\mathcal B_{j,Q}
       \text{ after first }R\text{-entry}\bigr) = O(M^{-c_2})
 \quad \left(Y=H_j,\ K=\lceil(\ln Y)^p\rceil\right).                 \tag{1}
$$
Here $Y^{\beta_-}\le R\le Y^{\beta_+}$ for any fixed
$0<\beta_-<\beta_+<1$. The same good indices work for every such
$X$ and $R$, and $c_1,c_2>0$ may depend on the fixed parameters.
The probability refers to a visit anywhere in the entire union, on the
original sample. In particular it bounds the largest single-site
probability over that union. There are arbitrarily large admissible
denominators $Q$. The exception count applies within the indicated
blocks of indices.

For example, $p=2$ and $\nu=24/25$ give $M=\lfloor Q^{49/50}\rfloor$
and $\delta=1/49$. The entropy inequality follows from
$2^{100}>3^{63}$ and $100^{100}<2^{96}63^{63}37^{37}$, using that
$H_2$ decreases above $1/2$. Take $\eta=1/196$. At the original
$R=\lfloor\sqrt Y\rfloor$ and square-log deadline, even the lowest
band contains $\asymp Y/(\ln Y)^{50/49}$ consecutive integers. At
the alternative cutoff $R_j=3\cdot2^{j-1}-1$, that lowest band
receives positive original weight for every large $j$.

## Proof

### How many bands one path visits

Any locally stopped ordinary path of length at most $T$ visits at most
$$
                         O_\nu(1+Q^\nu+T/Q)                           \tag{2}
$$
distinct bands $B_{l,Q}$ with $l\ge M$. The constant is independent
of the starting value and of the greatest index visited. To prove
this, use the uniform bound $N(u)=O_\nu(u^\nu)$ for the number of
distinct sites at most $u$ on any one positive ordinary orbit.
Summing over dyadic intervals shows that the reciprocals of distinct
sites above $Q$ on that orbit sum to $O_\nu(Q^{\nu-1})$.
[Proof of the orbit count](../completed-rebounds-have-summable-visit-weights.md)

Remove a terminal repeat if it duplicates a local state. Mark the
first visit to each distinct band in chronological order. The bands
are disjoint. At a marked site $x\in B_{l,Q}$ write
$\ln x=\ln2+l\ln3+e_x$. Uniformly for any pair of marks,
$|e_x-e_y|\le 1/(100Q)+O(3^{-M})$, by the definition of $H_l$.
Consider a link from a mark $x$ in band $l$ to the next mark $y$
in band $r$. If its departures comprise $a$ odd steps and $b$
halvings, telescoping logs gives
$$
 b\ln2-(a+l-r)\ln3=E+e_x-e_y,\qquad
 E=\sum_{\text{odd departures }z}\ln(1+1/(3z)).
$$
There are at most $2T/Q$ links with $b\ge Q/2$. There are at most
$N(Q)$ links containing any site at most $Q$, because those sites
are internal to the links and distinct before a repeat. For the
remaining links with $1\le b<Q/2$, coprimality and $b<Q$ give
$$
 \|b\alpha\|\ge \|bP/Q\|-b/Q^2>1/(2Q),
$$
where $\|\cdot\|$ denotes distance to an integer. The log identity
therefore forces $E\ge c/Q$ for an absolute $c>0$ at large $Q$.
The sum of these errors is at most one third of the reciprocal sum
over distinct sites above $Q$, since each departure belongs to only
one link. This accounts for $O_\nu(Q^\nu)$ more links. A link with
$b=0$ consists of one odd departure, ending at an even site. Two
such links cannot be consecutive. Counting them adds at most one
plus the number of positive-$b$ links. This proves (2).

Admissible $Q$ are unbounded. For any $N$ the pigeonhole principle
applied to $0,\alpha,\ldots,N\alpha$ modulo one gives a rational
approximation with some $1\le q\le N$ and error at most $1/(Nq)$.
After reduction the error is at most the inverse square of the
reduced denominator. The reduced denominators must grow along a
subsequence since $\alpha$ is irrational by unique factorisation.

### An exceptional set shared by all the sources

Choose $\theta,\epsilon>0$ with $\theta+\epsilon+\eta<\delta$.
Trace the locally stopped ordinary path from every integer
$1\le w\le W=\lfloor M^\theta\rfloor$ for at most
$T=\lceil100M^p\rceil$ steps. This includes the time $K$ of every
gate in the block, since $\ln H_{2M}\le 3M$ for large $M$ and $p<3$.
Mark an index $j$ bad if one of the traced paths enters
$\mathcal B_{j,Q}$. A traced path grows by at most a factor four per
step, so any band index $l$ reached satisfies $l=O(T+\ln W)=O(M^p)$.
For this $l$, each offset $0\le s\le D$ allows only divisors of $l-s$
as possible $j$. Here $l-s>0$ for large $M$. The number of divisors
is $O_{\epsilon,p}(M^\epsilon)$ uniformly. Indeed, for any
$u>0$ the divisor count of $n$ is $O_u(n^u)$, since
$a+1\le2^a\le q^{au}$ for every sufficiently large prime $q$, and
$\sup_{a\ge0}(a+1)/q^{au}$ is finite for each remaining prime.
Use $u=\epsilon/p$.

Now $Q^\nu+T/Q=O(M^{1-\delta})$. Counting the indices assigned to
each visited band in (2) gives at most
$$
                       O(M^{1-\delta+\theta+\eta+\epsilon})
$$
bad indices for all the paths combined. On every good index the
traced paths avoid the whole union. This provides a finite definition
of the good indices using ordinary integer trajectories.

### Transfer to the original probability

At any eligible cutoff $R$ the original weight of visiting any
integer at least $Y$ after first $R$-entry but strictly before first
$W$-entry is $O(W^{-c})$ for some $c>0$ depending on the power gap.
This includes paths that reach a high and never enter $[1,W]$. The
bound applies without a time limit and therefore also within the
specified clock and original stop. It uses the corrected Tao
transport estimate. [Power-gap bound](../fast-descent-between-low-thresholds-has-a-gaussian-bound.md#the-remaining-observation-window)
· [Treatment of nonentry](../averaging-high-visits-over-moving-height-gates/README.md#a-common-source-for-the-moving-sets)
· [Primary source](../../../../sources/tao-2019-almost-all.md)

If $W$-entry occurs first, any subsequent observed visit is within
$K\le T$ ordinary steps of its landing $w\le W$, since $A_R\le A_W$.
The global stop can only truncate the locally stopped path. A global
repeat of a state from before $w$ can be included as its final
state and is still in that local prefix. On a good index all such
visits to the specified union are impossible. The remaining original
probability is therefore $O(W^{-c})$, proving (1).

### A reachable band

At $R_j=3\cdot2^{j-1}-1\asymp Y^{\log_3 2}$, choose the dyadic
multiple $n=2^aR_j$ in $[X,2X)$, which belongs to the original
sample for large $X$. Its first low landing is exactly $R_j$. The
odd sites before the target are
$$
 u_i=3^{i+1}2^{j-1-i}-1\qquad (0\le i\le j-2).
$$
They increase strictly. Between successive ones the orbit visits
$2u_i$ for $1\le i\le j-2$. These sites have distinct odd parts
strictly greater than $R_j$, so none repeats an incoming dyadic
multiple. The final odd departure from $u_{j-2}$ produces exactly
$H_j$ at ordinary clock $2j-3$ from landing. All earlier post-entry
values are smaller and greater than one. Even a repeat at that final
clock would be observed. The initial $a\le\log_2 n$ steps leave room
under the original deadline, and $2j-3\le K$ for large $j$.

## Certificates

The [checker](check_geometric_bands.py) verifies finite instances of
the exact landing clock, including comparisons against the incoming
dyadic states, and of the rational spacing inequality. It also
exhibits an odd step directly between two bands, the case $b=0$ in
(2). The [receipt](check_geometric_bands.json) records the checks.

## Remarks

The earlier [moving-gate average](../averaging-high-visits-over-moving-height-gates/README.md)
counts overlap while the height $Y$ ranges through every integer in
an octave. Here the prescribed heights $H_j$ are spaced by a factor
approaching three. The separation of logarithms in (2) controls
returns to their bands even after arbitrary intervening departures.
The argument leaves gaps between target bands, including immediately
above the first band. It gives no unrestricted maximum over all
$y\ge Y$ at the square-root cutoff. The exhibited starting value
also uses a larger cutoff. Novelty beyond these comparisons is
undetermined.
