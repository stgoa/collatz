---
id: last-exit-delays-visits-to-each-high-site
kind: result
title: A last exit delays visits to each high site
status: written
claim: >
  In the ordinary stopped reciprocal 3x+1 sample, let R grow below
  Y^(1-epsilon) and observe up to the original square-log clock K after first
  R-entry. If tau_R(y) is the earliest feasible arrival at y in that experiment,
  the original probability of visiting any y at least Y by its own clock
  tau_R(y)+(mu+h) log R-v sqrt(log R) is O(exp(-c v²)), for
  1 <= v <= (mu+h) sqrt(log R). One exception controls all sites and all
  auxiliary last-exit cutoffs. This bounds the full-window weight of late
  sites even on paths that continue beyond observation.
authors:
  - OpenAI Codex research sessions (GPT-6, directed by Santiago Armstrong)
created: 2026-12-08
depends_on: [fast-descent-between-low-thresholds-has-a-gaussian-bound]
assumes: [tao-2019-almost-all]
tags: [convergence, rebound, first-passage, ordinary-clock]
---

# A last exit delays visits to each high site

## Statement

Give each integer $n\in[X,X^{1.001}]$ weight proportional to $1/n$. Follow the
ordinary positive Collatz map $C$ to its first 1, first repeat or
$8\lceil\log_2 n\rceil$ steps, including the terminal site. Write
$Y=\lfloor(\log_2 X)/2\rfloor$, $K=\lceil(\ln Y)^2\rceil$, and measure a
visit's time $t$ in ordinary steps **after** the first entry at or below the
starting cutoff $R$. Only visits through the original stop and $t\le K$
count. Probabilities use the whole original sample.

For an integer $H<Y$ let $\tau_H(y)$ be the least observed arrival time at
site $y$ over the whole sample when the starting cutoff is $H$. Set it to
infinity if there is no arrival by $K$. The source interval, absolute stop,
high gate and observation length stay the same in each experiment. Put
$L=\ln R$, $\mu=3/\ln(4/3)$ and $h=2/\ln(3/2)$.

Fix $0<\epsilon<1$. For $R\to\infty$ with $R\le Y^{1-\epsilon}$, including
$R=\lfloor\sqrt Y\rfloor$, the following holds for $1\le v\le(\mu+h)\sqrt L$:
$$
 \Pr\{\text{some observed }(y,t),\ y\ge Y,\quad
              t\le\tau_R(y)+(\mu+h)L-v\sqrt L\}
        \le C_\epsilon e^{-c_\epsilon v^2}.                         \tag{1}
$$
Each target has its own deadline. For example, fix $0<d<\mu+h$.
The union of all sites whose earliest arrival is at least
$K-(\mu+h-d)L$ has probability $O_\epsilon(R^{-c_\epsilon d^2})$
through the **full** clock. A path that continues past observation is
included. On every gate with a feasible high, (1) also includes the path
that attains the earliest high, even if the deadline is clipped at $K$.
The [earlier earliest-arrival bound](first-attainable-rebound-cutoffs-have-vanishing-weight/README.md)
used a common deadline for every target and the coefficient $\mu-1/\ln 2$.

More generally fix $0<\eta\le1$ and $B>0$. In (1) one can replace the
deadline by
$$
   \mu L+\max_{\lceil R^\eta\rceil\le H<Y}
                   \{\tau_H(y)+h\ln H\}-v\sqrt L,                  \tag{2}
$$
for $1\le v\le B\sqrt L$, with constants depending on $\epsilon,\eta,B$.
An infinite deadline includes every observed visit to that site. A single
exception bounds the union in (2), however many thresholds are tested.

## Proof

### The part of a real visit that can be reproduced

Take an observed visit to $y\ge Y$ after first entering at or below $W<R$.
Let $w$ be that first landing. For $H$ with $H/W$ sufficiently large and
$H<Y$, let $x$ be the **last** site at or below $H$ between $w$ and $y$.
Then $x$ is odd and $H<3x+1$, so $H\le3x$. There is an odd departure
$p$ at or after $w$ and strictly before $x$, since $x>W$. Take the last
such departure. Then $3p+1=2^e x$ for some $e\ge1$. The distinct sites
$p$ and $x$ both precede the observed endpoint, even when that endpoint
is a terminal repeat.

Choose $a\in\{p,x\}$ different from the odd part of $y$. Double $a$ until
the first $n=2^j a\ge X$. Both choices are at most $4^K R<X$ for large
$X$, so $n\in[X,2X)\subset[X,X^{1.001}]$. Follow its successive halvings
to $a$, then the observed suffix from $a$ through $y$. A premature
intersection with an added site $2^i a$ would force a return to $a$ by
halving. Either the endpoint $y$ lies on these halvings, contrary to its
odd part, or the observed suffix already repeated $a$ strictly before
$y$. Any repeat at $y$ itself is admissible. There is no earlier 1 on
this suffix, and its absolute clock is at most $\log_2(2X)+K$, inside
the stop. Thus the lift preserves this particular target, including
targets reached after an earlier high.

From the lift's first $H$-entry to $x$ takes at most four steps. If $a=x$,
the entry is $x$ or $2x$, since $H\le3x$. If $a=p>H$, the same holds on
the halving sequence after $3p+1$. In the remaining case $a=p\le H$, put
$j_0=\lfloor\log_2(H/p)\rfloor$. From the first entry there are $j_0$
halvings, one odd step, and $e$ halvings to $x$. Since
$$
  2^{j_0+e}x=2^{j_0}(3p+1)\le4H\le12x,
$$
we have $j_0+e\le3$.

Write $A_U$ for the raw first time at or below $U$. Iterating
$C^2(u)+2\le(3/2)(u+2)$, with $C(u)+2\le3(u+2)$ for an odd number
of steps, shows that $w$ to $x$ costs at least $h\ln(H/W)-O(1)$ steps.
For $H/W$ sufficiently large this exceeds the four extra steps in the
lift. Its post-entry clock therefore fits $K$ and proves the pathwise bound
$$
  t\ \ge\ (A_W-A_R)+h\ln(H/W)+\tau_H(y)-O(1).                      \tag{3}
$$
The constant is absolute. This argument can be applied to every visit
and every such $H$ on the same original path.

### The inward and outward clocks

The [finite early-descent estimate, equation (1)](fast-descent-between-low-thresholds-has-a-gaussian-bound.md)
bounds the probability of a finite $R$-to-$W$ passage shorter than
$\mu\ln(R/W)-(v/2)\sqrt L$ by $C e^{-c v^2}$ for $v\ge2$.
The pre-entry estimate in the proof of equation (3) there bounds the
probability of any observed high before first $W$-entry, including
nonentry, by $O_\epsilon(W^{-c_\epsilon})$. For slowly growing $R$, apply
that estimate starting from $\lfloor Y^{1-\epsilon/2}\rfloor$.
The post-$R$ segment before entry at $W$ lies in the corresponding
raw descent from this larger cutoff. These are the corrected-Tao parts of
the cited estimates. [Source](../../../sources/tao-2019-almost-all.md)

Take $W=\lfloor\exp(\alpha v\sqrt L)\rfloor$, with
$0<\alpha<\min\{\eta/(2B),1/[4(\mu+h)]\}$. Then $R^\eta/W\to\infty$,
$W^{-c_\epsilon}\le C e^{-c'v^2}$, and
$(\mu+h)\ln W<v\sqrt L/4$. Off the two exceptions, (3) gives for every
observed high and every $H$ in (2)
$$
   t\ge\mu L+h\ln H+\tau_H(y)
              -(\mu+h)\ln W-(v/2)\sqrt L-O(1).
$$
The spare $v\sqrt L/4$ absorbs rounding and the absolute constant, giving
(2). Enlarge $C$ for $1\le v<2$. Choosing $H=R$ proves (1).

## Scope

At $R=\lceil2Y^{\log_3 2}\rceil$ a sampled Mersenne witness reaches a
high inside $K$ at every sufficiently large gate, so the interval in (1)
contains an actual visit there. The explicit witness is in the
[fast-descent result](fast-descent-between-low-thresholds-has-a-gaussian-bound.md).
At $R=\lfloor\sqrt Y\rfloor$, the existence of a high visit on an unbounded
sequence is itself unproved here. If there is one, (1) bounds all visits
up to a logarithmic time beyond the fastest arrival at each site.

There is a specific limit to varying $H$. Suppose that a fixed odd seed
$b$ has a nonrepeating orbit reaching $y$ in $t_b(y)\le K-1$ steps
without visiting 1. If the entire forward orbit is nonrepeating, then for
every $b\le H<Y$ its last site $x\le H$ before $y$ can be lifted directly.
Meeting an added dyadic multiple would return to $x$ and force a cycle.
The lift costs at most one step from $H$-entry to $x$. The climb from $b$
to $x$ costs at least $h\ln(H/(b+2))-O(1)$. Consequently
$$
   \max_{b\le H<Y}\{\tau_H(y)+h\ln H\}\le t_b(y)+h\ln(b+2)+O(1).
$$
Testing more thresholds cannot by itself rule out many sources joining
one sufficiently fast escaping path. Whether the largest individual-site
weight decays through the full square-log clock at the prescribed cutoff
on an unbounded sequence remains open. Novelty beyond the cited comparisons
is undetermined.
