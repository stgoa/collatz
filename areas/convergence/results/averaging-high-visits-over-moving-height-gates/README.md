---
id: averaging-high-visits-over-moving-height-gates
kind: result
title: Averaging high visits over moving height gates
status: written
claim: >
  For the original reciprocal ordinary 3x+1 sample and any cutoff between
  two fixed powers strictly between zero and one of the gate Y, the
  arithmetic mean over Z ≤ Y < 2Z of the stopped square-log visit
  probabilities of moving high sets with overlap multiplicity D is
  O(Z^(-c)+(1+log² Z)D/Z). This gives a power saving for all high sites
  within Y^θ of an integer sharing a divisor at least Y^λ with Y, for
  0 ≤ θ < λ ≤ 1. On V ≤ Y < V², the reciprocal mean of the
  probabilities of a high followed by a return below Y^α before first
  crossing (1+η)Y is O_α(η+(log V)^(-a)) for 0<α<1 and 0<η≤1.
  The high is observed by the full square-log deadline. At any fixed η
  this return probability vanishes in the same mean for sub-square-log
  observation clocks. A native climb into the narrow high band followed by
  a polynomial-depth return occurs at every large gate at R=floor(Y^(5/6)).
authors:
  - OpenAI Codex research sessions (GPT-6, directed by Santiago Armstrong)
created: 2026-12-08
depends_on: [fast-descent-between-low-thresholds-has-a-gaussian-bound, post-descent-clock-concentrates-between-low-thresholds]
assumes: [tao-2019-almost-all]
certificates: [check_gate_fixtures.py]
evidence: [check_gate_fixtures.json]
tags: [convergence, first-passage, ordinary-clock, rebound, averaging]
---

# Averaging high visits over moving height gates

## Statement

Use the ordinary positive Collatz map $C$, taking $x$ to $x/2$ when even
and to $3x+1$ when odd. For each integer $Y$ choose any
$4^Y\le X_Y<4^{Y+1}$. Draw an integer $n\in[X_Y,X_Y^\gamma]$ with
probability proportional to $1/n$, where $\gamma=1.001$.
Stop at the first 1, the first repeated state, or
$8\lceil\log_2 n\rceil$ steps, including the terminal state. Write
$A_H$ for the first raw ordinary time at or below $H$, infinite on
nonentry. At each gate $Y$ choose an integer $R=R_Y$ satisfying
$Y^{\beta_-}\le R\le Y^{\beta_+}$ for fixed $0<\beta_-<\beta_+<1$.
This includes $R=\lfloor\sqrt Y\rfloor$ and $R=\lfloor Y^{5/6}\rfloor$
at all large gates. All bounds are uniform in these source and cutoff
choices, with constants allowed to depend on the two fixed exponents.

**Moving sets.** Let $B_Y\subseteq[Y,\infty)\cap\mathbb N$ and let $q_Y$
be the original probability of any stopped visit to $B_Y$ between
$A_R$ and $A_R+K_Y$, inclusive, zero on nonentry. At the full deadline
$K_Y=\lceil(\ln Y)^2\rceil$, set
$D_Z=\sup_h\#\{Y\in[Z,2Z)\cap\mathbb N:h\in B_Y\}$.
For integer $Z$ sufficiently large and some $c>0$,
$$
 \frac1Z\sum_{Z\le Y<2Z}q_Y
 \ll Z^{-c}+\frac{(1+\ln^2 Z)D_Z}{Z}.                              \tag{1}
$$
There are no restrictions on earlier high visits, later returns or the
sizes of individual sets. For example $B_Y=[Y,Y+Y^\rho]\cap\mathbb N$,
$0\le\rho<1$, has $D_Z\le 1+(2Z)^\rho$. Its mean tends to zero with
a power saving.

The estimate also applies to infinite sets with targets far above $Y$.
Fix $0<\lambda\le1$ and $0\le\theta<\lambda$. Consider **all** high
integers $y$ for which some integer $a$ with $|a|\le Y^\theta$ satisfies
$\gcd(y-a,Y)\ge Y^\lambda$. The mean probability of visiting any of these
integers over $Z\le Y<2Z$ is $O_{\lambda,\theta}(Z^{-c'})$ for some $c'>0$.
At $\lambda=1$ this includes the $Y^\theta$-neighborhoods of *all*
positive multiples of $Y$. Markov's inequality gives a power-saving
upper for the original probability outside a power-small fraction of
gates in each octave. The threshold $\theta<\lambda$ is sharp for a
power saving in the overlap count. At $R=\lfloor Y^{5/6}\rfloor$ and
$\lambda=1$, $\theta=9/10$, there is a genuine visit to this set at
every sufficiently large gate.

**Return before the upper gate.** Fix $0<\alpha<1$ and $0<\eta\le1$.
Write $p_Y$ for the probability of an observed high at least $Y$ by
$A_R+K_Y$ followed by a site at most $Y^\alpha$, with both visits
strictly before the first post-$A_R$ site at least $(1+\eta)Y$.
The upper hitting time may be infinite. One may require the low visit
by the original stop, impose an additional deadline, or allow unlimited
raw continuation after the observed high. The upper below covers all three.
At the full deadline, for integer $V$ sufficiently large and some $a>0$,
$$
 \frac1{\ln V}\sum_{V\le Y<V^2}\frac{p_Y}{Y}
 \ll_\alpha \ln(1+\eta)+(\ln V)^{-a}.                                \tag{2}
$$
Here $\eta$ may depend on $V$. If $\eta$ depends on $Y$, use its supremum
over the band. In particular, a shrinking relative upper gap gives
vanishing probability in reciprocal mean. For fixed $\eta$, the mean
also tends to zero whenever $K_Y=o((\ln Y)^2)$, including clocks growing
faster than $\ln Y$.

## Proof

### A common source for the moving sets

We use two estimates for the native map. First, with the cutoff and
source margins above, the probability of any high $\ge Y$ after $A_R$
but before $A_W$, including high visits when $A_W=\infty$, is
$O(W^{-c})$ for $2\le W<R$. This is the fixed power-gap estimate in the
[proof of the finite residual-clock bound](../fast-descent-between-low-thresholds-has-a-gaussian-bound.md).
It prices raw visits and therefore bounds observed visits. Second, at
$W$ the true physical landing (with a separate nonentry symbol) is within
$O((\ln W)^{-a})$ in total variation of the corresponding landing from
an odd reciprocal source on $[z^\gamma,z^{\gamma^2}]$ for some
$W\le z<W^\gamma$. This follows by telescoping corrected Tao
Proposition 1.11, removing initial powers of two and projecting each
successful odd label to its unique dyadic multiple in $(W/2,W]$.
The argument applies to any test of the forward path from this label.
Only the corrected-Tao portions of the two results are used.
[Physical landing comparison](../post-descent-clock-concentrates-between-low-thresholds/README.md)
· [Corrected primary source](../../../../sources/tao-2019-almost-all.md)

For (1) put $W=\lfloor Z^{\beta_-/2}\rfloor$. The probability of a high
before $A_W$ is $O(Z^{-c'})$. For all other visits it suffices to inspect
at most $1+\max_{[Z,2Z)}K_Y$ raw states from the same first $W$-landing
of $n$, since $A_R\le A_W$. Take an empty list on nonentry. All the
original source laws in the gate octave are dominated by a constant
times the same reciprocal law on $[4^Z,4^{2\gamma Z}]$. Indeed their
intervals are included and their reciprocal normalizers are
$(\gamma-1)\ln X_Y+O(1)\gg Z$, whereas the common normalizer is $O(Z)$.
For each $n$ in that common law, each state in its one list belongs to
at most $D_Z$ of the sets. Sum first over the gates, then integrate over
$n$. This proves (1).

### High targets with a large divisor in common with the gate

From an $R$-landing, each ordinary step multiplies a positive state by at
most four. In the gate octave all observable sites therefore lie below
$E=2Z\,4^{1+\lceil(\ln(2Z))^2\rceil}$. Intersect each target set with
$[1,E]$ before applying (1). This truncation matters for sets of multiples,
since a common multiple of the entire gate octave could otherwise occur
in every set.

Choose $0<\varepsilon<\lambda$ and $0<\sigma<1$ so that
$\theta<(\lambda-\varepsilon)(1-\sigma)$. Fix $A>2/\sigma$ and put
$P=(\ln Z)^A$, $t=1/(2A)$. First remove the gates whose largest
divisor supported on primes at most $P$ exceeds $Z^\varepsilon$.
Counting multiples of such divisors bounds the number of these gates by
$$
 2Z^{1-\varepsilon t}\prod_{p\le P}(1-p^{-1+t})^{-1}
 \le Z^{1-\varepsilon t+o(1)}.
$$
The logarithm of the product is $O_t(\sum_{2\le k\le P} k^{-1+t})
=O_t(\sqrt{\ln Z})$. This exception is counted only once for all shifts.

Fix an observable site $Z\le z\le E$ and a shift $|a|\le(2Z)^\theta$.
Then $n=z-a>0$ at large $Z$ and $\ln n=O((\ln Z)^2)$. At each remaining
qualifying gate, the part of $\gcd(n,Y)$ supported on primes above $P$
is a divisor $d\mid n$ with $d\ge Z^{\lambda-\varepsilon}$. Since
$n$ has at most $\log_2 n$ distinct prime divisors,
$$
 \sum_{\substack{d\mid n\\ p\mid d\,\Rightarrow\,p>P}}d^{-\sigma}
 \le\prod_{\substack{p\mid n\\p>P}}(1-p^{-\sigma})^{-1}
 \le\exp\big(O_\sigma((\ln Z)^2P^{-\sigma})\big)=O(1).
$$
Each such divisor occurs in at most $2Z/d$ gates. Restricting to
$d\ge Z^{\lambda-\varepsilon}$ thus gives
$O(Z^{1-(\lambda-\varepsilon)(1-\sigma)})$ gates for a fixed shift.
Summing over the $O(Z^\theta)$ shifts and adding the removed gates
gives $D_Z=O(Z^{1-c''})$ for some $c''>0$. Apply (1).

At $\theta=\lambda<1$, take integers $3Z^\lambda/2\le d\le7Z^\lambda/4$
and $Z\le Y\le 11Z/10$ with $d\mid Y$. There are $\gg Z$ such pairs,
since each $d=o(Z)$ occurs in $\gg Z/d$ gates. All these $Y$ have
$d\ge Y^\lambda$ and $d/2\le Y^\lambda$, so even the single site $z=2Z$
is within $Y^\lambda$ of a multiple of $d$ for each of them. There are
$\gg Z/(1+\ln Z)^3$ distinct gates by Cauchy–Schwarz. Indeed, with
$\tau$ the divisor count and $\tau_4$ the ordered four-factor count,
$\tau(n)^2\le\tau_4(n)$ prime power by prime power, and
$\sum_{n\le2Z}\tau_4(n)\le2Z(1+\ln(2Z))^3$ by summing the first three
factors. For $\theta=\lambda=1$, take $d=Y$ for every gate. These
overlaps persist as $\theta$ grows. They do not require the site $2Z$
to be visited by an actual path.

### Time spent between first crossings

Put $S=\ln V$ and $W=\lfloor e^{\beta_-S/2}\rfloor$, common to the
whole band in (2). Again discard the $O(W^{-c})$ chance of any high
before $A_W$. All the moderate odd sources in the physical landing
comparison are dominated by a constant times the one odd reciprocal
law on $[W^\gamma,W^{\gamma^3}]$. Each normalizer is
$(\gamma^2-\gamma)\ln z/2+O(1)$ and the common normalizer is
$(\gamma^3-\gamma)\ln W/2+O(1)$. Push this common law through the same
first physical $W$-landing. This gives a single measure $\pi_W$ for
the whole band and an additive $O(S^{-a})$ error for each gate test.
Assign the nonentry symbol an empty continuation.

Fix a finite label $w$ in this measure. For $L>w$, let $H_w(L)$ be the
first raw time from $w$ at height at least $L$. Mark $Y$ for $w$ if
$H_w(Y)\le K_Y$ and this raw path reaches at most $Y^\alpha$ between
$H_w(Y)$ and the first upper crossing $H_w((1+\eta)Y)$, strictly before
the latter. Every remaining observed event requires this mark, even if
its observed high was a later visit. Each step decreases by at most a
factor two. On the way back up, $C^2(x)+2\le(3/2)(x+2)$ and
$C(x)+2\le3(x+2)$ by parity. Thus a completed return followed by the
upper crossing takes at least
$$
 H_w((1+\eta)Y)-H_w(Y)
 \ \ge\ (1-\alpha)\left(\frac1{\ln2}+\frac2{\ln(3/2)}\right)\ln Y-O(1).
                                                                         \tag{3}
$$
Overshooting the upper gate on the first high makes a mark impossible.
If the upper gate is never reached, only the last mark in an increasing
sequence of separated gates can have this property.

For details on rounding, put $b=\ln(1+\eta)+3/V$ and for $s\in[S,2S)$
write $Y(s)=\lfloor e^s\rfloor$. Consecutive points of any lattice
$s=s_0+jb$ in this interval satisfy $Y(s+b)\ge(1+\eta)Y(s)$, since
$e^{s+b}\ge(1+\eta)e^s+3$. Order its marked gates for the fixed $w$.
The time intervals in (3) for all but the last end no later than the
first crossing of the next marked gate. That last first crossing is
by $K_*=\max_{V\le Y<V^2}K_Y$. Therefore the lattice holds at most
$1+O_\alpha(K_*/S)$ marks, uniformly in the label, including for a
bounded or periodic path. Integrating over one lattice period gives
marked $s$-measure at most $b(1+O_\alpha(K_*/S))$. Integrate over
$\pi_W$, then divide by $S$. Replacing the integral by the integer sum
costs $O(1/V)$ since each gate has width $\ln(1+1/Y)=1/Y+O(Y^{-2})$.
Consequently
$$
 \frac1S\sum_{V\le Y<V^2}\frac{p_Y}{Y}
 \ll_\alpha S^{-a}
   +\bigl(\ln(1+\eta)+3/V\bigr)
       \left(\frac1S+\frac{K_*}{S^2}\right).
                                                                         \tag{4}
$$
This gives (2) and the sub-square-log assertion.

### Genuine climbs and returns at every large gate

At $R=\lfloor Y^{5/6}\rfloor$ there is an original start whose first
post-entry high lies in $[Y,Y+Y^{9/10})$ and whose path then falls to
$Y^{2/3}$ or below without reaching $Y+Y^{9/10}$. Both visits occur
within $O(\ln Y)$ ordinary clocks after entry. In particular the
arithmetic target family with $(\lambda,\theta)=(1,9/10)$ and the
return event with $\alpha=2/3$, $\eta=Y^{-1/10}$ each have positive
original probability at every sufficiently large gate.

Set $h=\lfloor(\log_3Y)/2\rfloor$ and
$b=\lceil(3/8)\log_2Y\rceil$. Choose the least positive $u$ such that
$3^hu\equiv1\pmod{2^b}$ and $y=2(3^h u-1)\ge Y$. The odd number $3^h$
is invertible modulo $2^b$. The possible values of $y$ are spaced by
$2^{b+1}3^h=O(Y^{7/8})$. Thus $u\asymp\sqrt Y$ and
$Y\le y<Y+Y^{9/10}$ for large $Y$. The odd seed $m=2^h u-1$ is
$O(Y^{(1+\log_3 2)/2})=o(Y^{5/6})$, since $2^3<3^2$.
Lift $m$ by powers of two into $[X_Y,2X_Y)$, which is within the
original sample. From first physical $R$-entry the extra halvings
to $m$ cost at most $\log_2 R$.

The odd sites in order are $u_i=2^{h-i}3^i u-1$ for $0\le i<h$.
They increase strictly. The intervening ordinary sites are $2u_i$
for $1\le i<h$, with distinct odd parts exceeding $m$. The last
odd departure produces $y$. The preceding peak is at most
$2u_{h-1}=(2/3)(y+2)-2<Y$ for large $Y$.
Since $2^{b+1}\mid y$, the ensuing halvings give a site
$O(Y^{5/8})<Y^{2/3}$. Each site through the first one at or below
$Y^{2/3}$ is divisible by four. At most
$(1/3)\log_2Y+O(1)$ halvings have elapsed and
$b\ge(3/8)\log_2Y$. These sites differ from all earlier ascent sites,
whose 2-adic valuations are zero or one. A collision with any
initial dyadic multiple of $m$ would give $y=2^a m$, $a\ge1$.
Reducing modulo $u$ gives $2^a\equiv2\pmod u$. But
$2^a=y/m=O((3/2)^h)=o(u)$, so $a=1$, impossible since $3^h>2^h$.
The argument also excludes a collision at the peak itself. No repeat
or 1 precedes the low. The original deadline has room for
$\log_2(2X_Y)+O(\ln Y)$ steps, and the post-entry segment fits $K_Y$.
This construction concerns the fixed $5/6$ exponent. It supplies no
claim of a square-root-cutoff witness on unbounded gates.

## Certificates

The [integer checker](check_gate_fixtures.py) verifies the parameter
rounding, high, subsequent low, dyadic prefix, two stopping clocks and
absence of premature repeats. It represents the original input by its
odd part and binary exponent. The [receipt](check_gate_fixtures.json)
contains examples up to $Y=2^{2048}$ and a finite gate where this
construction misses the narrow upper bound. The asymptotic probabilities
follow from the gate averages.

## Remarks

In (2) the upper gate is measured from the original first $R$-entry.
A visit after an earlier upper crossing can fall into several bands on
a single descent. Such visits do not give the disjoint time intervals
used in (3). Estimate (1) does allow those visits. A family of sets
containing the same site on most gates can have $D_Z$ comparable to
$Z$. Neither average bounds the unrestricted maximum over sites at
each square-root gate. The existing [component-mass comparison](../positive-limits-of-square-log-rebounds-are-component-masses/README.md)
concerns that maximum, and the [first-attainable cutoff](../first-attainable-rebound-cutoffs-have-vanishing-weight/README.md)
varies the cutoff at a fixed gate. Novelty beyond the cited comparisons
is undetermined.
