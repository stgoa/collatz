---
id: extremes-of-climbs-above-descending-records
kind: result
title: The largest climb above a descending Collatz record
status: written
claim: >
  In the stopped reciprocal ordinary 3x+1 sample, follow the first descent
  from H to S=floor(H^0.99), where H grows and H≤floor((log₂ X)/2).
  The largest ratio of an ordinary site to its running minimum, divided by
  log(H/S), has a Fréchet limit with explicit scale. Disjoint intervals of
  normalized log depth have independent limiting counts of large climbs.
  The largest climb's log depth is asymptotically uniform and independent
  of its normalized size. An integrable upper envelope holds simultaneously
  across all first-entry cutoffs between a growing floor and H.
authors:
  - OpenAI Codex research sessions (GPT-6, directed by Santiago Armstrong)
created: 2026-12-09
depends_on: [post-descent-clock-concentrates-between-low-thresholds, rebound-probability-and-dispersion-at-nearby-scales]
assumes: [tao-2019-almost-all, blackwell-1948-renewal-theorem]
certificates: [check_record_climbs.py]
evidence: [check_record_climbs.json]
tags: [convergence, ordinary-clock, first-passage, renewal, extremes]
---

# The largest climb above a descending Collatz record

## Statement

Draw an integer $n\in[X,X^{1.001}]$ with weight proportional to $1/n$.
Follow ordinary positive Collatz, counting $x\mapsto3x+1$ at odd $x$
and the subsequent halving separately. Stop at first 1, first repeat or
$8\lceil\log_2 n\rceil$ steps, including the terminal site. Let $A_h$
be the first ordinary clock at or below $h$. Fix an integer cutoff
$H=H(X)\to\infty$ with $H\le\lfloor(\log_2 X)/2\rfloor$, and put
$S=\lfloor H^{.99}\rfloor$, $L=\ln(H/S)$.

Start with the landing at $A_H$ as the first record low. Each subsequent
strict record low ends one excursion and starts the next. Assign to each
excursion from $A_H$ through $A_S$ its starting record $r$, its greatest
ordinary value $p$, and its climb ratio $p/r$. If the source stops before
$A_S$, assign no excursions. Write $Z_H$ for the largest ratio, taking
one for an empty set. The original sample, including misses, satisfies
$$
      \Pr(Z_H\le zL)\ \longrightarrow\ \exp(-\kappa/z)
      \qquad(z>0).                                                    \tag{1}
$$
The constant $\kappa=2c_+c_-$ is given below. In particular, climbing by a
factor exceeding $\ln H$ above some record has limiting probability
$1-e^{-.01\kappa}>1/100$.

For disjoint intervals $I_j\subset[0,1]$ and fixed $z_j>0$, count
excursions with depth $\ln(H/r)/L\in I_j$ and $p/r>z_jL$.
These counts converge jointly to **independent Poisson variables** of
means $\kappa |I_j|/z_j$. For the excursion attaining $Z_H$, choose the
earliest in case of a tie, and write $p_H$ for its peak. Then
$\ln(H/p_H)/L$ tends to the uniform distribution on $[0,1]$,
independently in the limit of $Z_H/L$. Use any fixed convention for the
location on a miss. These statements locate the largest *ratio* along
the descent. The largest absolute height may occur in another excursion.

There is also a simultaneous bound over a longer descent. Let
$g:[1,\infty)\to[1,\infty)$ be nondecreasing with
$\int_1^\infty du/g(u)<\infty$. For $W\to\infty$ and any $W<H$
as above, except on an original fraction
$$
 O\left((\ln W)^{-a}+\int_{.9\ln W}^\infty\frac{du}{g(u)}\right),     \tag{2}
$$
the path reaches $W$ within its stop and every observed value $x$ from
$A_H$ through $A_W$ satisfies $x/m\le g(\ln m)$, where $m$ is its
running minimum from $A_H$. Here $a>0$ is absolute. For example one
may take $g(u)=u(1+\ln u)^{1+\epsilon}$ for fixed $\epsilon>0$.
The bound still holds if either or both endpoints are selected after
seeing the trajectory by taking first entries at cutoffs in $[W,H]$,
in descending order.

## Proof

### The height of one excursion

Let $B_i$ be the independent fair shortcut log increments $\ln(3/2)$
and $-\ln2$, and $V_j=\sum_{i=1}^j B_i$. Write $D$ for the magnitude
of the drop when $V$ first goes strictly below zero. Let $D_+$ be the
first strict upward ladder height under the exponential tilt, which gives
the up-step probability $3/4$. Both stopping times are finite by their
respective drifts. We have $0<D\le\ln2$ and $0<D_+\le\ln(3/2)$. Set
$$
 c_-=\frac{1-\mathbb E e^{-D}}{\mathbb E D},\qquad
 c_+=\frac{1-\mathbb E_* e^{-D_+}}{\mathbb E_* D_+}.
$$
For $M=\sup_j V_j$ the exponential tilt and the limiting upward
overshoot give $e^x\Pr(M>x)\to c_+$ and $\Pr(M>x)\le e^{-x}$ for
$x\ge0$. In detail, sum the tilted probabilities of the first upward
crossing prefixes with their factors $e^{-V_j}$. The tilted walk has
positive drift, and its successive upward ladder heights are bounded
independent copies of $D_+$. The two possible heights $\ln(3/2)$ and
$\ln(9/8)$ have irrational ratio. Thus the limiting expectation of the
exponential of minus the overshoot is $c_+$ by
[Blackwell's renewal theorem](../../../../sources/blackwell-1948-renewal-theorem.md).

Let $E$ be the greatest log height through the first downward record,
including time zero. At that record the walk restarts independently.
Writing $f(x)=\Pr(M>x)$ gives, for $x>0$,
$$
 f(x)=\Pr(E>x)+\mathbb E[{\bf1}_{E\le x}f(x+D)].
$$
Multiplication by $e^x$ and bounded
convergence give $e^x\Pr(E>x)\to c_+(1-\mathbb E e^{-D})$.
The model inserts a value twice the shortcut endpoint at every upward
step, exactly as the ordinary map does. An excursion starting down has
ratio one. In any other excursion the shortcut maximum is attained at
an upward step, so its ordinary peak ratio $P$ is $2e^E$. Consequently
$$
 \Pr(P>s)\sim\frac{\kappa\,\mathbb E D}{s},\qquad
 \Pr(P>s)\le\frac{2}{s}\quad(s\ge2).                                \tag{3}
$$
For $0<x\le b$, $1-e^{-x}\ge x(1-e^{-b})/b$. Applying this to both
ladder heights gives $\kappa\ge1/(3\ln(3/2)\ln2)>1.1$, which implies
the stated one-percent bound.

### The disjoint depth intervals

In the comparison walk start at a landing $w\in(H/2,H]$ independent
of the fresh bits, and run until first entry at or below $S$.
Let $(D_i,P_i)$ be the successive independent copies of the pair
$(D,P)$, and $d_j=\sum_{i\le j}D_i$, $d_0=0$. The number of completed
excursions is $N=\min\{j:d_j\ge\ln(w/S)\}$. The excursion with index $i$
starts at depth $(\ln(H/w)+d_{i-1})/L$. Its inclusion in the block
depends only on the preceding drops. There is no unfinished excursion
at this first entry.

Write $\mu_D=\mathbb E D$. By the strong law, uniformly for
$i\le 2L/\mu_D$, $d_i=i\mu_D+o(L)$ in probability, and
$N=L/\mu_D+o_P(L)$ uniformly over these $w$. Thus one can first use
deterministic index sets $(i-1)\mu_D/L\in I_j$ in place of the depth
bins, truncating at $L/\mu_D$. In these disjoint index sets the counts
are independent binomials. Their rare-event limits by (3) have the stated
Poisson means. To justify replacing indices, discard deterministic strips
of width $\epsilon L$ indices about the finitely many bin boundaries
and the two endpoints. Outside the strips the assignments agree with
probability tending to one for each fixed $\epsilon$. The probability
of any qualifying mark in the strips is $O(\epsilon)$ by (3) and a
union bound. Send $\epsilon$ to zero. This permits arbitrary dependence
between a single excursion's height and its subsequent drop.

It follows that maxima on a finite partition have independent limiting
laws $\Pr(Z(I)/L\le z)\to\exp(-\kappa |I|/z)$ for positive-length
bins. Indeed the joint event is the absence of a qualifying mark
in every bin, with possibly different thresholds. The reciprocals of
these limit maxima are independent exponentials of rates $\kappa|I|$.
Their minimum and its winning bin are independent, and the chance of
winning is the bin length. There is zero limiting probability of a tie.
Taking arbitrary interval partitions gives the joint limit of the
strongest ratio and its starting depth. Replacing its starting record by
its peak changes normalized depth by $\ln Z_H/L=o_P(1)$, by (1).

### Carrying the record clocks to ordinary integers

Use the [early path coupling](../rebound-probability-and-dispersion-at-nearby-scales/README.md#coupling-the-two-short-trajectory-segments),
with $J=\lfloor(\log_2 H)/4\rfloor$. The physical $H$-landing law,
including nonentry, is within $O((\ln H)^{-a})$ in total variation of
the moderate odd reciprocal source from corrected Tao transport. On
complete binary blocks the latter couples to a continuous log-uniform
initial value independent of its future shortcut bits, the first bit
forced odd. The native and multiplicative paths through $2J$ differ
by $O(H^{4/5})$ at each shortcut site, also at each inserted ordinary
site. The two paths first cross $H$ together by $J$, and first cross
$S$ together within $J$ additional shortcut steps, except with
probability $O(H^{-c})$. For the second boundary the possible initial
log heights within the error at a fixed time and grade form an interval
of length $O(H^{4/5}/S)$, and there are $O(J^2)$ such pairs. Fresh
bits after the model's first $H$-entry are fair and independent of its
stopped prefix. These comparisons apply whenever $X\ge H^{1.001}$.
[Simultaneous threshold coupling](../width-of-a-high-interval-controls-its-rebound-probability/README.md#the-landing-and-the-walk-above-the-next-low-cutoff)

One also needs all the native record clocks. Within the fresh segment,
for any two shortcut sites separated by $b\le J$ steps with $a$ odd
departures, the log of their actual ratio differs from
$\ln(3^a/2^b)$ by at most $O(J/S)$: each odd step from $x$ adds
$\ln(1+1/(3x))$, and all departures before the $S$-landing exceed $S$.
For $1\le b\le J$ the integer $3^a$ differs from $2^b$, so
$|\ln(3^a/2^b)|\gg 2^{-J}$. This exceeds the entire correction.
Every strict ordering of shortcut sites therefore agrees, and inserted
sites cannot create new lows. On each matched excursion the native
ordinary ratio and model ratio differ by a multiplicative
$\exp(O(J/S))$, by the same ratio estimate including any insertion.
The native normalized depth of its initial record differs from the
model depth by $O(H^{4/5}/(SL))$. The boundary-strip proof applies
again. Changing a fixed mark threshold by a factor tending to one
preserves its Poisson limit by (3), or by squeezing with fixed relative
errors. This proves the joint counts and (1) with native values.

Every trajectory with a later first $S$-entry visits no site twice before
that entry, and cannot visit 1 first. On the original sample the absolute
deadline leaves $2J$ ordinary clocks after first $H$-entry, except on
$O((\ln H)^{-a})$. The [spare-clock proof](../post-descent-clock-concentrates-between-low-thresholds/README.md#a-weighted-comparison-at-the-full-square-logarithmic-deadline)
uses $3/\ln(4/3)<8/\ln2$ and $2J=o(\ln X)$ in this range. All failures
remain in the denominator.

### An envelope for the whole descent

The block proof gives the finite bound
$\Pr(Z_h>s)\ll(1+\ln h)/s+O((\ln h)^{-a})$ for every $s\ge3$.
Indeed at the model landing the expected number of excursions through
the lower cutoff is at most $(\ln(h/S)+\ln2)/\mu_D$ by summing the
expected drops up to $N\wedge k$ and then letting $k\to\infty$.
A mark at index $i$ is independent of whether the block includes it,
which is decided by earlier drops. Use (3) and the same uniform ratio
error and source coupling. Block noncompletion has probability
$O((\ln h)^{-a})$.

Tile the descent by $h_0=H$, $h_{j+1}=\lfloor h_j^{.99}\rfloor$ until
first $h_{j+1}\le W$. One can bound the last partial block by the full
one. Its lower cutoff is at least $\lfloor W^{.99}\rfloor$.
Write $u_j=\ln h_j$. In a block, every starting record before the final
landing exceeds $h_{j+1}$, so a violation costs
$O(u_j/g(.98u_j)+u_j^{-a})$ for large $W$. At the ending landing
the ratio is one. The errors sum geometrically to $O((\ln W)^{-a})$.
For the main terms, each $u_j/g(.98u_j)$ is at most a constant times
$\int_{.97u_j}^{.98u_j}du/g(u)$. These intervals have bounded overlap
because $u_{j+1}/u_j$ stays between $.98$ and $.99$. Their union is
above $.9\ln W$. This proves (2) simultaneously, with no independence
assumption across blocks. Each first entry encountered from above is a
new global minimum, including the case where a single landing crosses
several cutoffs. Thus resetting at any selected first entry preserves
the subsequent running minimum.

## Certificates

The [checker](check_record_climbs.py) enumerates all 256 eight-bit parity
words. On a native high integer representative of each word it tests
strict ordinary site order against exact multiplicative ratios, record
and peak clocks, and the separate ordinary odd output. It also replays
five finite first-entry segments and the small-height cycle
$1,4,2,1$, where native and model strict record clocks can differ.
The [receipt](check_record_climbs.json) records only those finite tests.

## Remarks

Iglehart's 1972 paper derives the excursion height tail for a negative-drift
walk and the extreme-value law for the associated queue. Doney and Maller
give the same decomposition of the all-time maximum in their discrete
random-walk discussion. The proof above applies that argument at
descending *height* cutoffs on a stopped sample of ordinary integer orbits.
[Iglehart](https://doi.org/10.1214/aoms/1177692642) ·
[Doney–Maller, §2](https://doi.org/10.1214/105051605000000016)

The [fixed-gate result](../rebound-probability-and-dispersion-at-nearby-scales/README.md)
prices the first visit above an absolute height. The
[interval result](../width-of-a-high-interval-controls-its-rebound-probability/README.md)
prices visits to specified absolute heights. Here the denominator of a
climb is the running minimum on the same orbit. Its order-$\ln H$ gains
can occur far below either absolute gate. The unrestricted square-log
high-site question remains open. Novelty beyond the cited comparisons
is undetermined.

## History

**2026-12-09.** Weaver credits §§5–7 of the 19 November 2026 draft
*High excursions through the first Collatz orbit minimum* with studying
climbs above running minima over a finite horizon and the ascent and return
times with a lower barrier. This node samples starts with weight $1/n$ on
$[X,X^{1.001}]$ and counts large climbs in disjoint intervals of log depth
between first entry at $H$ and first entry at $\lfloor H^{.99}\rfloor$.
A versioned copy of the November draft was unavailable for checking its
sampling law and depth intervals, so exact priority remains open.
[Weaver, paper 215, §1](https://rstation.ai/problems/collatz/papers/215/v1)
