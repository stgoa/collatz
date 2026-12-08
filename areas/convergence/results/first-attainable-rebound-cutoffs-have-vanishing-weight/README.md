---
id: first-attainable-rebound-cutoffs-have-vanishing-weight
kind: result
title: A rebound is rare at the first cutoff where one is possible
status: written
claim: >
  For the ordinary stopped reciprocal 3x+1 sample, take the smallest cutoff s
  admitting a climb to Y within the smaller of the square-log deadline and
  2 ceil(log base 3/2 of Y) plus s. At every large gate the probability of
  any such climb is positive and O(s^(-c)), and s grows at least as fast as
  a positive constant times log log Y. The deadline exceeds the critical
  logarithmic clock by a diverging number of fluctuation widths. A finite
  test gives the full bound at the fixed square-root cutoff on the scales
  where it passes. At that cutoff the probability remains power-small for
  a logarithmic interval beyond the earliest attainable climb, clipped at
  the original square-log deadline.
authors:
  - OpenAI Codex research sessions (GPT-6, directed by Santiago Armstrong)
created: 2026-12-08
depends_on: [fast-descent-between-low-thresholds-has-a-gaussian-bound]
assumes: [tao-2019-almost-all]
certificates: [check_first_attainable.py]
evidence: [check_first_attainable.json]
tags: [convergence, rebound, first-passage, cutoff, ordinary-clock]
---

# A rebound is rare at the first cutoff where one is possible

## Statement

Sample all positive integers $n\in[X,X^{1.001}]$ with weights proportional
to $1/n$. Follow ordinary $3x+1$ through the first 1, first repeat or
$8\lceil\log_2 n\rceil$ steps, including the terminal site. Put
$Y=\lfloor(\log_2 X)/2\rfloor$ and $k=\lceil(\ln Y)^2\rceil$. Let
$P_r(t)$ be the fraction of the **original** sample visiting some integer
at least $Y$ within $t$ further ordinary steps from its first physical
entry at or below $r$, subject to the original stops. Set
$$
 h=\frac{2}{\ln(3/2)},\qquad \mu=\frac{3}{\ln(4/3)},\qquad
 H=2\lceil\log_{3/2}Y\rceil,\qquad K_r=\min(k,H+r).
$$

At each sufficiently large $Y$, take the **least** integer $1\le s<Y$
for which $P_s(K_s)>0$. The choice uses only the existence of one witness.
Both $s$ and $K_s$ can be computed from $Y$ by testing finite paths from
small integers, independently of the source weights. For absolute $C,c>0$,
at every sufficiently large scale
$$
 0<P_s(K_s)\le C s^{-c},\qquad
 \left(\frac{3}{\ln(\log_2 3)}-o(1)\right)\ln\ln Y
       \le s\le\lceil2Y^{\log_3 2}\rceil.                            \tag{1}
$$
Thus the whole high range, hence any one site in it, has original sample
weight $O((\ln\ln Y)^{-c})$. At this same cutoff,
$(K_s-h\ln Y-\mu\ln s)/\sqrt{\ln s}\to+\infty$.
The [earlier fast-transit upper, equation (2)](../fast-descent-between-low-thresholds-has-a-gaussian-bound.md)
covers deadlines below that logarithmic clock.

There is also a test at the prescribed cutoff $R_0=\lfloor\sqrt Y\rfloor$.
If $s>R_0$, then $P_{R_0}(k)=0$. If $s\le R_0$, fix $0<\gamma<\mu$. Then
$$
 T=\min\big(k,\ K_s+\lfloor\gamma\ln(R_0/s)\rfloor\big),
 \qquad P_{R_0}(T)\le C_\gamma s^{-c_\gamma}.                       \tag{2}
$$
In particular, every scale with $K_s=k$ satisfies the original full-clock
upper. Whether $T=k$ or $s>R_0$ on an unbounded sequence remains open.

At the prescribed cutoff there is a second bound expressed directly in
ordinary clocks. If any sampled path rebounds by $k$, let $\tau$ be the
earliest such post-$R_0$ clock over the whole sample. It can be computed
by the same finite landing test. Write $L=\ln R_0$ and
$\ell=\mu-1/\ln 2>0$. Then
$$
 P_{R_0}\big(\min(k,\lfloor\tau+\ell L-v\sqrt L\rfloor)\big)
       \le C e^{-c v^2},\qquad 1\le v\le\ell\sqrt L.                 \tag{3}
$$
For example, at $v=\ell\sqrt L/2$ the original probability is
power-small in $R_0$ through the full deadline or through
$\lfloor\ell L/2\rfloor$ additional steps beyond the earliest rebound,
whichever comes first. The earliest high is included. On a gate
where none of the sampled paths rebounds by $k$, the full-window
probability is zero.

## Proof

### Testing for one witness

For $r<Y$ a first physical landing from the source lies in $(r/2,r]$, since
only a halving enters from above. Conversely, suppose a local path from
$m$ in this interval first reaches $[Y,\infty)$ by time $K_r$, with the
local 1 and repeat stops. Double $m$ until reaching the least multiple
$n=2^a m\ge X$. Then $n\in[X,2X)\subset[X,X^{1.001}]$ for large $X$.
Its first $r$-landing is $m$. If the continuation met an earlier dyadic
multiple of $m$ strictly before its first high, it would return to $m$
by halving without seeing any high, closing a cycle. This contradicts
the later first high. A first high that itself repeats an earlier site
is included. The whole clock is at most $\log_2(2X)+k$, less than the
absolute deadline for large $X$. The local and original existence tests
therefore agree. The same lift of any $w\le r$ costs at most $\log_2 r$
extra halvings from its physical landing to $w$.

The Mersenne witness at $r=\lceil2Y^{\log_3 2}\rceil$ in the
[fast-transit result](../fast-descent-between-low-thresholds-has-a-gaussian-bound.md)
reaches high in at most $2\ln Y$ further steps at all large gates, within
$K_r$. This proves existence and the upper bound on $s$. To compute $s$,
stop each possible $m$ at its first high, 1, repeat or time $k$. Test
whether some $r/2<m\le r$ reaches high by $K_r$ and take the first
qualifying $r$. No monotonicity of feasibility is needed.

### The cutoff grows even on a fast escaping orbit

Write $A=3/2$ and $\lambda=\log_2 3$. Suppose $b\le r<Y$ reaches a
first high at ordinary time $t$. Strip its initial halvings. The last
departure to that high is from an odd $x$ with $x+1\ge (Y+2)/3$.
Among the $j$ completed odd-to-odd transitions before this departure,
let $d$ have division exponent $v_2(3u+1)\ge2$. Each of the other
transitions multiplies $u+1$ by $A$ exactly. Each exceptional transition
weakly decreases $u+1$, since $(3u+1)/4+1\le u+1$ for $u\ge1$.
Consequently, with $B=b+1$ and $V=(Y+2)/3$,
$$
 j\ge \log_A(V/B)+d,\qquad t\ge 2j+d+1.
$$
A consecutive run of exponent-one transitions from $u$ has length
at most $\log_2(u+1)$, since $2^\ell$ divides $u+1$ for a run of
length $\ell$. Such a run multiplies $\ln(u+1)$ by at most
$1+\log_2 A=\lambda$. There are at most $d+1$ runs, giving
$\ln V\le\lambda^{d+1}\ln B$. Inserting this in the ordinary clock gives
$$
 t\ge h\ln(V/B)+\frac{3}{\ln\lambda}
              \ln\!\left(\frac{\ln V}{\ln B}\right)-2.
$$
Use a witness with $b\le s$ and $t\le H+s$. Along any subsequence with
$s/\ln\ln Y$ bounded, $\ln(s+1)$ and $\lvert\ln\ln(s+1)\rvert$ are
$o(\ln\ln Y)$. Rearranging gives the lower bound for $s$ in (1).
On a subsequence with the ratio tending to infinity the lower bound
holds directly. Finally $H=h\ln Y+O(1)$, $s/\ln s\to\infty$ and
$\ln s=O(\ln Y)$. Both $H+s$ and $k$ therefore exceed
$h\ln Y+\mu\ln s$ by $\omega(\sqrt{\ln s})$.

### Comparing an ordinary arrival with a dyadic witness

Let $W=\lfloor\sqrt s\rfloor$ and $S=\lfloor Y^{4/5}\rfloor$. For all
large gates $W<s\le S$ and $R_0\le S$. The probability of any high
after first $S$-entry but before first $W$-entry, allowing failure to
enter $W$, is $O(W^{-c})$ by the fixed power-gap pre-entry bound in
the proof of [fast transit, equation (3)](../fast-descent-between-low-thresholds-has-a-gaussian-bound.md).
The same upper applies from $s$ or $R_0$ wherever the respective cutoff
is at least $W$, by inclusion of the observed events.

Write $A_v$ for the raw first time at or below $v$. The finite early
passage estimate, equation (1) of the same source, gives
$$
 \Pr(A_W<\infty,\ A_W-A_s\le 3\ln s)=O(s^{-c}).
$$
Its center $\mu\ln(s/W)$ is at least $(\mu/2)\ln s$, and $\mu/2>3$,
so the time deficit here is a fixed positive multiple of $\ln s$.
Outside these two exceptional events, a high by $K_s$ can only occur
after hitting $w\le W$ with more than $3\ln s$ clocks already spent.
From $w$ the first subsequent high would take at most $K_s-3\ln s$
further steps. Lift $w$ into the original sample at the smaller cutoff
$s-1$. The extra time after that landing is at most $\log_2(s-1)$.
Since $K_{s-1}\ge K_s-1$ and $3\ln s-\log_2(s-1)>1$ for large $s$,
this would be a witness at $s-1$. Minimality excludes it. This proves (1).

For (2), eventually $R_0>k$ and $K_{R_0}=k$, giving the zero case
when $R_0<s$. Otherwise the same comparison works when the $R_0$-to-$W$
passage exceeds $3\ln s+\gamma\ln(R_0/s)$. The deficit from its
center is at least
$$
 (\mu-\gamma)\ln(R_0/s)+(\mu/2-3)\ln s
    \ge\min(\mu-\gamma,\mu/2-3)\ln R_0.
$$
The early-passage exception is $O(R_0^{-c})$. The extra clocks in $T$
are spent before the visit to $w$. The smaller-cutoff witness would
again fit $K_{s-1}$, proving (2) with the original denominator.

For (3) put $R=R_0$ and choose $W=\lfloor\exp(\alpha v\sqrt L)\rfloor$
with $0<\alpha<1/(4\ell)$. Then $W<R$. Outside an event of probability
$O(W^{-c})$, every observed first high follows first $W$-entry. Its
physical landing $w$ satisfies $W/2<w\le W$. If the high is seen at
clock $t$, lifting from $w$ at the **same** cutoff $R$ gives a climb in
at most $t-(A_W-A_R)+\log_2(R/W)+1$ clocks. The bound is at least
$\tau$: if it exceeds $k$ use $\tau\le k$, and otherwise the lift is
an actual witness. Thus $t\le\tau+\ell L-v\sqrt L$ implies
$$
 A_W-A_R\le\mu\ln(R/W)-
                  \big(v\sqrt L-\ell\ln W-1\big).
$$
The deficit is at least $v\sqrt L/2$ for all large $R$. The finite-early
bound at $v/2$ costs $O(e^{-c v^2})$, enlarging the constant when
$v<2$. Also $W^{-c}=O(e^{-c'v^2})$ since $v\le\ell\sqrt L$. This
proves (3) on the original stopped event.

### What failure to reach the full clock would require

If $K_s<k$, then $s<k$ and any witnessing $m\in(s/2,s]$ must reach
$Y$ before its first descent below $m$, for all large gates. To see this,
suppose that after the first odd departure and strictly before the high
it visits a $z<s$ at time $t$ from $m$. An ordinary step is at least a
halving, and any odd departure multiplies by at least 3 instead. Hence
$z\ge6m\,2^{-t}$. Doubling $z$ into the $(s-1)$-shell takes
$a=\lfloor\log_2((s-1)/z)\rfloor$ halvings to undo. Since $s-1<2m$,
$t-a>\log_2 3>1$. The lifted suffix would reach high by $K_{s-1}$,
a contradiction.

Write $m=2^v u$ with $u$ odd. If $v>0$, the state $(3u+1)/2$ after
the first odd departure is below $s$ for large $s$. These steps all
precede the high since $s<k\ll Y$. This proves $v=0$. Likewise
the next odd state must be $(3m+1)/2\ge s$, since a second halving
would already put it below $s$. In particular $m\equiv3\bmod4$.
All remaining sites before the high are at least $s\ge m$.

It follows that infinitely many gates with $K_s<k$ would give infinitely
many distinct such $m$ reaching $Z=\lceil\exp(\sqrt{m-1})\rceil$ before
their first descent below $m$, within
$$
          \tfrac32 m+h\sqrt m+O(1)
$$
ordinary steps. Indeed, $m\le s<k$ gives $Z\le Y$, while the first
crossing of $Z$ has height at most $3Z+1$. From there the deterministic
inequalities $C^2(x)+2\le(3/2)(x+2)$ and $C(x)+2\le3(x+2)$ require
at least $h\ln(Y/Z)-O(1)$ more steps to reach $Y$, where $C$ denotes
the ordinary map. Subtract from $K_s=H+s$ and use $s\le(3m+1)/2$.
Distinctness along an unbounded sequence follows from $m>s/2\to\infty$.
This reduces a sufficient next step for the original full-clock upper
to an estimate on finite excursions *before first descent*.

## Certificates

The [checker](check_first_attainable.py) computes the first attainable
cutoff at five gates, checks infeasibility at every smaller cutoff,
and replays the witnesses from dyadic multiples in the original source
interval. A $3x+7$ example checks the convention that a site repeated
from the original history is an included terminal site. The
[receipt](check_first_attainable.json) records finite paths. The
probability estimate in (1) uses the written argument and the corrected
[Tao first-passage comparison](../../../../sources/tao-2019-almost-all.md).

## Scope

The cutoff is chosen separately at each gate using a fastest feasible
climb. The estimate covers every path that reaches any high in that
window. It assumes no convergence of positive trajectories. Novelty
beyond the cited comparison is undetermined.
