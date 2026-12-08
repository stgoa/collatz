---
id: long-rebounds-after-first-descent-are-rare
kind: result
title: A logarithmic window after first descent rarely reaches any high site
status: written
claim: >
  Sample positive integers on [X,X^(1001/1000)] with reciprocal weights for
  ordinary 3x+1. Put Y=floor((log2 X)/2), R=floor(Y^beta), 0<beta<1.
  After the first physical visit to [1,R], the original probability of visiting
  any site at least Y in the next floor(c ln Y) steps is O((ln Y)^(-a)) for
  every fixed 0<c<3 beta/ln(4/3)+2/ln(3/2) and some a>0. This applies with
  the first-one, first-repeat and deadline rules of the high-target test.
  For the log-squared window the same union estimate holds off a computable
  list of O((ln Y)^3) sites, with error O((ln ln Y)^(-a)). For beta=2/3
  actual stopped paths in the sample reach the gate at unbounded scales.
authors:
  - OpenAI Codex research sessions (GPT-6, directed by Santiago Armstrong)
created: 2026-12-08
depends_on: [power-sparse-sets-are-avoided-through-first-descent]
assumes: [tao-2019-almost-all, inselmann-2024-shortcut-trajectory-approximation, lau-2026-all-cutoff-predecessor-density]
certificates: [check_post_descent.py]
evidence: [check_post_descent.json]
tags: [convergence, first-passage, rebound, occupation, ordinary-clock]
---

# A logarithmic window after first descent rarely reaches any high site

## Statement

Use the ordinary map $C(n)=3n+1$ for odd $n$ and $C(n)=n/2$ for even $n$.
Sample an integer $n$ in $[X,X^{1001/1000}]$ with probability proportional
to $1/n$. Here $X$ is an integer tending to infinity. Put
$Y=\lfloor(\log_2 X)/2\rfloor$ and $R=\lfloor Y^\beta\rfloor$, for fixed
$0<\beta<1$. Stop at the earliest visit to 1, first repeat, or ordinary
clock $D(n)=8\lceil\log_2 n\rceil$, including that terminal state.
A start with no observed entry at or below $R$ contributes zero.
After the first such entry, keep clocks from the entry through $K$ further
ordinary steps, truncated at the existing stop. Retain the original
sample denominator. [Original concentration test](../high-target-concentration-tests-convergence/README.md)

Write $E_X(K)$ for a visit to **some** integer at least $Y$ during this
post-entry segment. Let $q_X(y,K)$ count a visit to a particular $y$.
Using natural logarithms, put $\mu=3/\ln(4/3)$ and $b=2/\ln(3/2)$.
For every fixed $0<c<\beta\mu+b$ there exists $a>0$ such that

$$
 \sup_{y\ge Y}q_X(y,\lfloor c\ln Y\rfloor)
 \ \le\ \Pr(E_X(\lfloor c\ln Y\rfloor))
 \ \ll_{\beta,c}(\ln Y)^{-a}.
$$

This holds at every sufficiently large scale. For $R=\lfloor\sqrt Y\rfloor$,
the coefficient $\mu/2+b$ exceeds 10. The proof bounds the union over all
high sites directly.

There is also a bound at $K=\lceil(\ln Y)^2\rceil$. Take
$W=\lfloor\ln Y\rfloor$ and form the computable candidate list

$$
 L_Y= [Y,\infty)\cap
 \{C^j(a):1\le a\le W,\ 0\le j\le K\}.
$$

It has at most $W(K+1)=O((\ln Y)^3)$ elements. The original probability
of **any** post-entry visit in this window to a high site outside $L_Y$
is $O_\beta((\ln\ln Y)^{-a'})$ for some $a'>0$. The list size alone
does not bound the largest visit fraction among its members.

## Proof

**A sampled landing inherits an ordinary trajectory estimate.**
Fix $\epsilon>0$, to be chosen below. Inselmann's Theorem 3.7 supplies
a set $B_\epsilon$ with $|B_\epsilon\cap[1,u]|\ll_\epsilon u^{1-\eta}$
for some $\eta>0$. Every $m$ outside it satisfies

$$
 C^j(m)\le e^{-j/\mu}m^{1+\epsilon}
 \qquad(0\le j\le \lfloor\mu\ln m\rfloor).
$$

This is the ordinary clock, including the even value immediately after an odd
step. [Inselmann, Theorem 3.7 and Definition 2.6](https://arxiv.org/html/2402.03276v3)

Follow the unrestricted source for the purpose of an upper bound. Its first
physical entry $m$ at or below $R$, if attained, is in $(R/2,R]$ since
the crossing is a halving. For large $X$ this entry lies strictly before
any first visit to $[1,\lfloor R/3\rfloor]$. If the latter visit never
occurs, the sparse-set descent estimate includes nonentry in its error.
Apply its reciprocal, ordinary-clock bound to $B_\epsilon$ with cutoff
$\lfloor R/3\rfloor$. The probability that the first $R$-landing belongs
to $B_\epsilon$ is $O_\epsilon((\ln R)^{-a})$ for some $a>0$. This argument
never replaces the distribution of the first landing by a uniform draw.
[Power-sparse sets through first descent](../power-sparse-sets-are-avoided-through-first-descent.md) · [Corrected Tao passage estimates](../../../../sources/tao-2019-almost-all.md)

**The time available to climb again.** Choose $\epsilon$ so that
$\beta(1+\epsilon)<1$. From a good landing all sites through
$j_0=\lfloor\mu\ln m\rfloor$ are at most $R^{1+\epsilon}<Y$.
At clock $j_0$ the value $z$ is at most $e^{1/\mu}m^\epsilon$.
For every positive integer $v$ one has
$C^2(v)+2\le(3/2)(v+2)$, by considering odd $v$ and the two
even classes modulo four. Also $C(v)+2\le3(v+2)$.
Thus for every integer $s\ge0$,

$$
 C^s(z)\le3(z+2)\exp(s/b).
$$

Any post-entry hit of $Y$ or higher needs at least

$$
 j_0+b(\ln Y-\epsilon\ln R)-O(1)
 \ \ge\ [\beta\mu+b-b\epsilon\beta]\ln Y-O(1)
$$

ordinary steps, using $m>R/2$. For the proposed $c$, choose
$\epsilon$ small enough that the last coefficient is strictly larger
than $c$. A hit in the observed window therefore requires a bad first
landing. Stopping early only removes possible visits. The proof uses the
reciprocal part of the sparse-set estimate and the stated ordinary-clock
trajectory theorem. Neither requires universal convergence.

**Locating the possible atoms at the full square-logarithmic horizon.**
Apply the sparse-set estimate to the same $B_\epsilon$, now down to $W$.
Off the exceptional event, every site inspected before first reaching
$W$ is outside $B_\epsilon$. Start at the first $R$-landing and use
Inselmann's estimate there. If the path has still not reached $W$ by
the end of the $\lfloor\mu\ln m\rfloor$-step block, its endpoint
is at most $e^{1/\mu}m^\epsilon<m$ for large $W$ and $\epsilon<1$.
Apply the estimate again from this endpoint. The successive block starts
are decreasing positive integers until an entry at or below $W$.
At every intermediate clock the path is at most $R^{1+\epsilon}<Y$.
After its $W$-entry any remaining clocks in the $K$-window lie on one
of the listed trajectories. This proves the full-window exceptional-list
bound, including the union over all sites outside the list. The procedure
only uses the unstopped continuation for upper bounds.

The list can be shortened by computing only excursions that actually
leave $[1,W]$. For any hit after first entering $[1,W]$, let $u$ be the
last site at or below $W$ before that hit. From $u$ the path attains
the gate within $K$ steps, before any positive-time return to $[1,W]$.
Test this condition directly for each $u\le W$. Every passing $u$ is
odd and satisfies $(W-1)/3<u\le W$, since its very next step exceeds
$W$. For large $W$, a passing $u$ must belong to $B_\epsilon$: otherwise
its ordinary trajectory up to $\lfloor\mu\ln u\rfloor$ stays below
$W^{1+\epsilon}<Y$ and its last value is below $W$. Thus at most
$O(W^{1-\eta})$ starting labels pass. Listing their high sites only up
to $K$ or their first return to $[1,W]$ costs $O(K W^{1-\eta})$ sites,
with the same probability bound outside the list. For the first high
crossing after the $R$-entry each such label contributes only its first
crossing site, an integer in $[Y,3Y+1]$. The pre-$W$ error is unchanged.

**Actual high visits in the allowed range.** Take integer $h\ge3$,
$Y=2^{3h}$, $X=2^{2Y}$, $\beta=2/3$, $R=2^{2h}$ and $m=R-1$.
Choose $n=m2^{2Y-2h+1}$ in $[X,2X)\subseteq[X,X^{1001/1000}]$.
Its initial halvings first enter $[1,R]$ at $m$.
Starting there, the even-clock states until the last indicated odd departure
are $v_i=3^i2^{2h-i}-1$, $0\le i<2h$, with intervening even states
$2v_{i+1}$. At ordinary time $4h-1$ the trajectory has reached
$2(3^{2h}-1)>Y$. The odd states increase strictly. Every earlier
intervening even state has odd part $v_i>m$ and hence differs from the
initial dyadic tail. The final listed state is observed even if it closes
a repeat. These clocks fit the original deadline, and $4h-1<2\ln Y$.
Thus paths from the actual sample can make the climb even in a window of
$\lfloor2\ln Y\rfloor$ steps at arbitrarily large scales. For the specified
square-root cutoff a finite example is $Y=729$, $R=27$: after a dyadically
padded start enters at 27 it first reaches at least 729 at time 34, at 790.

## Certificates

The [integer checker](check_post_descent.py) verifies the two-step bound in
all three parity cases, the exact lift and the first observed high visit in
the displayed family, and the finite square-root example. Its
[receipt](check_post_descent.json) also records first-entry and high-visit
counts for the four additive controls at a common finite scale. The proof of
decay uses the native map.

## Remarks

The estimate gives a post-entry window proportional to $\ln Y$. The proposed
$\lceil(\ln Y)^2\rceil$ window is longer. At the end of the ordinary
trajectory approximation the path is small, but the elementary two-step
bound can grow exponentially in the additional time. The full-window list above localizes this gap: the weights of its individual
members remain uncontrolled. The unrestricted remainder of $D(n)$ is open as well.

There is a specific obstruction to removing the list merely by smoothing the
landing distribution. Fix an odd $b$ prime to three on a hypothetical
unbounded orbit. Write $M_b(t)=\max_{0\le j\le t} C^j(b)$. If for some
$\delta>0$ there are arbitrarily large $t$ with
$\ln M_b(t)\ge(1+\delta)\sqrt t$, then at $K=\lceil(\ln Y)^2\rceil$
the maximum individual visit fraction has **positive upper limit**.
If the growth inequality holds for every sufficiently large $t$, the
maximum has positive lower limit. The former assertion still allows a
subsequence with vanishing maximum. Neither growth hypothesis is established.

To see this, the all-cutoff predecessor theorem and summation by parts
supply a fixed positive fraction $p_b$ of every sufficiently large
reciprocal window reaching $b$ by $10.46\ln(n/b)$ ordinary steps. In
detail, their odd-source prefix count is at least $c_b u-O(1)$ with
$c_b>0$, so their reciprocal weight on $[X,V]$ is at least
$c_b\ln(V/X)-O(1)$, where $V=X^{1001/1000}$. These paths have no repeat
or visit to 1. Fix $W\ge b$ sufficiently large that the probability of
encountering $B_\epsilon$ before first entry at or below $W$, or never
entering, is below $p_b/2$. Here choose also $\epsilon<1/4$. At a block
start $v>W$ as in the list proof, the endpoint after
$\lfloor\mu\ln v\rfloor$ steps is at most $v^{1/2}$ when $W$ is large.
Thus arrival at or below $W$ from the first $R$-landing takes at most
$2\mu\ln R+O(1)$ steps, by summing the geometric sequence of logarithms.
From any of the finitely many resulting labels that lead to $b$ the
remaining first-hit time is bounded by a constant depending on $W,b$.
The original deadline also leaves more than $K$ steps after $b$ for large
$X$, since $8/\ln2>10.46$.

Every member of this positive cohort can therefore follow at least
$K-O_b(\ln R+1)$ subsequent steps from $b$. For an offending $t$ take
$Y=\lfloor\exp((1+\delta/2)\sqrt t)\rfloor$ and $X=2^{2Y}$. There
is room for $t$ steps, and all members record the very same site $M_b(t)$
above the gate. For the all-$t$ assertion use
$t=\lfloor(\ln Y/(1+\delta/2))^2\rfloor$ at each large gate. This
obstruction uses Lau in addition to the two inputs for the upper bounds.
[Replayed predecessor theorem](../../../../sources/lau-2026-all-cutoff-predecessor-density/README.md)

Inselmann quantifies trajectories from typical integer seeds. The transfer
to the first physical landing of the original reciprocal sample and the
subsequent climb budget give the post-entry estimate here. Novelty outside
these comparisons is undetermined.
