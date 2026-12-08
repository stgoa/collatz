---
id: tao-transport-gives-power-savings-on-reciprocal-windows
kind: result
title: Tao's first-passage comparison gives power savings on reciprocal windows
status: written
claim: >
  Sample positive integers, or only odd ones, with weights 1/n on [X,X^1.001],
  X≥2R≥4. For the native 3x+1 map the probability of nonentry into [1,R] or
  first physical entry in a specified set of at most R^(1−λ) sites is
  O(R^(−ξ)) for every ξ below c/(1+c) times min(λ,1−H₂(log₃2)), where c
  is Tao's total-variation exponent. For any fixed K and 0<a≤1, hitting any
  set of counting function at most K u^(1−a) before entry, or failing to
  enter, has probability O(R^(−ξ)) for every ξ<(a/400)c/(1+c), including
  the intermediate ordinary states. Both bounds are uniform in X and the set.
authors:
  - OpenAI Codex research sessions (GPT-6, directed by Santiago Armstrong)
created: 2026-12-08
assumes: [tao-2019-almost-all]
tags: [convergence, first-passage, sparse-sets, occupation]
---

# Tao's first-passage comparison gives power savings on reciprocal windows

## Statement

Let $T$ be the positive shortcut map, halving even integers and sending odd
$n$ to $(3n+1)/2$. The ordinary clock inserts $3n+1$ before this halving.
Write $Z_R$ for the first ordinary site at most $R$, with a separate mark
$\partial$ for nonentry. From above $R$ the crossing is a halving, hence
$R/2<Z_R\le R$ and it is also the first shortcut crossing. For an odd
source the first odd site at most $R$ is the odd part of $Z_R$. Odd part
maps $(R/2,R]\cap\mathbb N$ bijectively onto the odd integers at most $R$.

Fix $\gamma=1.001$. Draw $n$ from $[X,X^\gamma]$ with weights proportional
to $1/n$, on all integers or on the odd integers. Assume $X\ge2R\ge4$ and
a nonempty sample. Put $d_0=1-H_2(\log_3 2)$, where $H_2$ is binary
entropy in bits, and $\theta=c/(1+c)$ for any positive exponent $c$ in
Tao's corrected Proposition 1.11, equation (1.20).

* For every $0<\lambda\le1$, every $E\subset(R/2,R]\cap\mathbb N$ with
  $|E|\le R^{1-\lambda}$, and every $0<\xi<\theta\min(\lambda,d_0)$,
  \[
       \Pr(Z_R\in E\cup\{\partial\})\ll_{\lambda,\xi}R^{-\xi}.
  \]
  In particular this bounds nonentry by itself.
* If $|A\cap[1,u]|\le K u^{1-a}$ for all $u\ge1$, with fixed $K$ and
  $0<a\le1$, then for every $0<\xi<(a/400)\theta$ the probability of
  nonentry or an ordinary visit to $A$ before entry is
  $O_{K,a,\xi}(R^{-\xi})$. One may include the entry site.

The set may vary with $R,X$ in either assertion.

## Proof

### Counting first passages from a finite octave

For each fixed $0<d<d_0$, an integer chosen uniformly from $[Z,2Z)$,
$Z\ge R$, satisfies
\[
 \Pr(Z_R\in E\cup\{\partial\})
 \ll_d (1+\log Z)\log(2R)(|E|/R+R^{-d}).                         \tag{1}
\]
Restricting the numerator to odd sources costs at most a constant in the
normalized bound.

Choose $\rho<1$ close enough to one that $\rho>\log_2(3/2)$,
$v=\rho\log_3 2>1/2$ and $1-H_2(v)>d$. Use real thresholds starting at
$H_0=2Z$ and replacing $H$ by $H'=\max(R,H^\rho)$ until $R$. A bad
stage input fails to reach $H'$ in $k=\lfloor\log_2 H\rfloor$ shortcuts.
An input already below the next cutoff takes zero steps. With $s$ odd
departures, iteration gives
\[
       T^k(m)\le 3^s m/2^k+(3/2)^k-1.
\]
On failure $T^k(m)>H^\rho$ and $m\le H$, so $s\ge vk-O(1)$.
Each $k$-bit parity word is one residue modulo $2^k$: lifting an
$i$-bit representative by $2^i$ changes its $i$th image by the odd
integer $3^{s_i}$, where $s_i$ counts its first $i$ odd departures, and
flips the next bit. There are $O(1)$ representatives per
word in the stage shell. The binomial tail gives $O_d(H^{1-d})$ bad
inputs, including at the initial shell $[H_0/2,H_0)$.

Through good stages, the first landing $y$ at $H$ occurs at
$t=O_\rho(1+\log Z)$, by geometric summation of the stage lengths.
The loss in the exact affine multiplier satisfies
\[
       y=3^s2^{-t}n e^L,\qquad
       0\le L=\sum_{\substack{i<t\\T^i n\ {\rm odd}}}
          \log(1+1/(3T^i n))\ll_\rho \log(2H)/H.                 \tag{2}
\]
Indeed the contribution from a stage $U\to U'$ is at most
$\log_2 U/(3U')$, since every departure precedes its first crossing.
Summing backward through exact power stages gives the stated bound:
their thresholds grow like $H,H^{1/\rho},H^{1/\rho^2},\ldots$.
At a clipped last stage $U\le H^{1/\rho}$, and the preceding stages
ended at $U\ge H$.

For fixed $t,y$, (2) puts $2^t y/3^s$ between $Z$ and
$2Z\exp(O_\rho(\log(2H)/H))$. Only $O_\rho(1)$ grades $s$ fit.
For each, $n$ lies in an interval of length $O_\rho(Z\log(2H)/H)$.
Since $H\le2Z$, summing in $t$ costs
$O_\rho((1+\log Z)Z\log(2H)/H)$ original sources per endpoint.
Charge each first bad stage at its input, which has a good prefix.
The initial stage costs $O_d(Z^{1-d})$ sources directly. For later
stages the sum of $H^{-d}\log(2H)$ is $O_{d,\rho}(R^{-d}\log(2R))$
by the same reverse power spacing. Through fully good stages only
the $|E|$ final endpoints contribute. This proves (1).

### Balancing the intermediate source scale

Write $N_z$ for the odd reciprocal sample on $[z,z^\gamma]$, and $P_x$
for first odd entry at most $x$. Tao fixes $\gamma=1.001$ in (1.18).
His (1.20) compares the laws $P_x N_{x^\gamma}$ and
$P_x N_{x^{\gamma^2}}$ in total variation with error
$O((\log x)^{-c})$. His convention assigns 1 on a miss. Restoring
$\partial$ costs $O(x^{-c'})$ by (1.19), for some $c'>0$. Whenever
$x\ge R$, applying $P_R$ to both laws retains the bound because
$P_R P_x=P_R$ with an absorbing failure mark. We can then recover the
physical label by the shell bijection. [Tao, corrected Proposition 1.11](../../../sources/tao-2019-almost-all.md)

Set $Q=\log(2R)(|E|/R+R^{-d})$ and choose $M\ge2\log(2R)$. If
$\log X\le\gamma^2M$, take $V=X$ directly. Otherwise descend the grid
$X,X^{1/\gamma},\ldots$ to the last $V$ with $\log V\ge\gamma M$, so
$\log V<\gamma^2M$. Comparing adjacent source windows costs a total
$O(M^{-c})$: the smallest comparison cutoff is $V^{1/\gamma}\ge e^M$
and its logarithm grows geometrically on reversing the grid.
Cover $[V,V^\gamma]$ in full octaves, extending only the last.
Each octave contributes at most a constant times its uniform bad
fraction to the unnormalized reciprocal mass. There are
$O_\gamma(1+\log V)$ octaves against total mass $\asymp_\gamma\log V$
for large $V$. As $\log Z\ll_\gamma M$ on these octaves, (1) gives
$O_d(MQ+M^{-c})$ for the original probability. Taking
$M=\max(2\log(2R),Q^{-1/(1+c)})$ yields the general bound
\[
       \Pr(Z_R\in E\cup\{\partial\})
       \ll_d\min\{1,Q^\theta+\log(2R)Q\}.                         \tag{3}
\]
This argument also works for odd sources with $R\le X<2R$ by (1)
directly. Constants absorb bounded scales.

For all-integer sources with $X<R^2$, apply (1) directly. Otherwise
discard $v_2(n)>(\log_2 X)/2$, of harmonic probability $O(X^{-1/2})$.
At each remaining valuation $e$, the odd parts start at
$V=X/2^e\ge\sqrt X\ge R$, so taking odd part preserves the physical
landing. Their interval lies in $[V,V^{\gamma^2}]$, since
$\gamma^2-1\ge2(\gamma-1)$. Bound the unnormalized mass using the two
full odd windows starting at $V,V^\gamma$ with (3). Their harmonic masses
sum to $O_\gamma(\log X)$. Multiply by $2^{-e}$, sum over $e$ and divide
by the original mass $\asymp_\gamma\log X$. This proves (3) and the
first assertion by choosing $d$ close enough to $d_0$.

### Visits between successive landings

Use cutoffs $H=2^j R$ up to the least one covering $X^\gamma$, and
process their shells $(H/2,H]$ in descending order.
The following local test is the one used in the earlier
[sparse-descent bound](power-sparse-sets-are-avoided-through-first-descent.md).
Enlarge $A$ by the odd $x$ with $3x+1\in A$ to include inserted
ordinary sites. Its counting function stays $O_K(u^{1-a})$. Put
$j=\lfloor(a/8)\log_2 H\rfloor$. Mark a shell input if $T^j n>H/4$
or its first $j+1$ shortcut states visit the enlarged set. By injectivity
on each parity word, the latter test marks at most
\[
     O_K\!\left(\sum_{i\le j}2^i[(H+1)(3/2)^i]^{1-a}\right)
       \ll_{K,a} H^{1-a/2}.
\]
At most $.6j$ odd departures imply $T^j n\le H/4$ for all sufficiently
large $H$. The fair binomial upper tail is at most $e^{-.02j}$, and
the shell's parity law differs from fair bits by $O(2^j/H)$. Thus
$O_{K,a}(H^{1-a/400})$ inputs are marked.

For $H\le X/2$, (3) prices the original first landing in this marked
set by $O(H^{-\xi'})$ for any $\xi'<(a/400)\theta$. Here
$d_0>1/400$, for example by the binomial Chernoff bound and
$\log_3 2>5/8$. For $X/2<H\le2X^\gamma$, count initial sources in
the marked shell directly and count sources above $H$ by (1), covering
$[\max(X,H),X^\gamma]$ with octaves if nonempty. The direct contribution
is $O_{K,a}(H^{-a/400}/\log X)$ and the latter is
$O_{K,a}((\log(2H))^2H^{-a/400})$, since $\log Z\ll\log H$.
Sources below the shell start at a lower stage. A path without a marked
stage reaches the next cutoff and avoids $A$ until then. Summing over
the dyadic $H$ gives the second assertion. A hit at the entry itself
is covered by (3).

## Remarks

**The square-root cutoff and square-log clock.** Use the ordinary stopped
observation of the [high-site discovery result](few-paths-discover-the-high-sites-after-deep-descent/README.md).
The raw source has the above all-integer law, $Y=\lfloor(\log_2 X)/2\rfloor$
and $R=\lfloor\sqrt Y\rfloor$. After its first $R$-landing record all sites
at least $Y$ through $K$ further ordinary steps, stopping at first 1,
first repeat or $8\lceil\log_2 n\rceil$ total steps, with the terminal
site included. Write $V(n)$ for the set recorded and
$q(y)=\Pr(y\in V(n))$, with the original denominator.

For $2\le W\le R$, the probability $E(W)$ of an observed high before
first entry at $W$ is $O_b(W^{-b})$ for any $0<b<d_0\theta$, with
$E(R)=0$. Indeed start the halving grid at $R$ and clip at $W$. At a
shell ceiling $H$ the inputs failing to halve its ceiling within
$\lfloor\log_2 H\rfloor$ shortcuts number at most $H^{1-d_0+o(1)}$,
by the first binomial count with target $H/2$. Before that deadline
every ordinary site is at most $2(H+1)(3/2)^{\lfloor\log_2 H\rfloor}
\ll R^{\log_2 3}<Y$ for large $R$. Apply (3) at each cutoff to the
original first landing and sum. Stopping can only shorten the path.

There are at most $W$ possible last exit sites from $[1,W]$. For a set
of marked high sites, each such exit has a deterministic first marked site
on its excursion. For independent observations, a newly seen high after
a last exit requires the new sample's observed excursion length there to
exceed all earlier scores at that exit. This strict record has probability
at most $1/(M+1)$ among $M+1$ exchangeable scores. Thus the deterministic
bounds (6) and (7) of the linked result give $E(W)+Wu$ for the chance of
visiting any site with $q(y)\le u$, and $E(W)+W/(M+1)$ for the chance
that draw $M+1$ visits any high unseen on the preceding $M$ independent
draws at the same $X,K$. Choose $W$ of order $u^{-1/(1+b)}$ or
$(M+1)^{1/(1+b)}$, respectively, clipped to $[2,R]$. At the upper clip
use $E(R)=0$. The resulting bounds are $O_b(u^{b/(1+b)})$ and
$O_b((M+1)^{-b/(1+b)})$, uniformly in $K$, including
$K=\lceil(\ln Y)^2\rceil$.

**Source comparison.** Weaver's Theorem 1 gives stronger powers and
includes uniform octaves. His proof uses good stages, accumulated affine
loss, endpoint counts and a balance of source scales. Shaik's Section 4
also counts first-passage preimages. The earlier notebook sparse-descent
result gave inverse-logarithmic decay on reciprocal windows from Tao.
The proof above obtains a power on those windows using the corrected
Proposition 1.11 as its sole external first-passage estimate. The
stronger discovery exponents in the linked result use Weaver. Novelty
beyond these comparisons is undetermined. [Weaver, Theorem 1](../../../sources/weaver-2026-first-landing-power-bounds.md) · [Shaik, Section 4](../../../sources/shaik-2026-polylogarithmic-descent.md)
