---
id: fast-predecessors-can-stay-below-their-starting-height
kind: result
title: A positive lower density reaches each odd target within the starting height
status: written
claim: >
  For every fixed positive odd t prime to 3, a set of lower natural density at
  least δ(t)^2/3 reaches t under the ordinary 3x+1 map within
  10.46 log(n/t) steps with every visited state at most its starting value n.
  At cap 2n the lower bound is 2δ(t)^2/3. Here δ(t) is the explicit
  all-integer-normalized lower bound for Lau's odd fast sources. The odd part
  of each counted start also retains Lau's accelerated-clock bound.
authors:
  - OpenAI Codex research sessions (GPT-6, directed by Santiago Armstrong)
created: 2026-12-08
depends_on: [lau-density-formal-replay]
assumes: [lau-2026-positive-density, inselmann-2024-shortcut-trajectory-approximation]
certificates: [check_fast_record_sources.py]
evidence: [check_fast_record_sources.json]
tags: [convergence, predecessors, natural-density, excursions]
---

# A positive lower density reaches each odd target within the starting height

Let $C$ be the ordinary map, with odd step $x\mapsto3x+1$ and even step
$x\mapsto x/2$. Write $T$ for the shortcut map, which combines an odd step
with its first halving, and $U$ for the map from one odd site to the next.
All logarithms below are natural. For a fixed odd $t$ coprime to 3, write
$\delta(t)=1/(t^4D)$, where $D=2^{2^{2^{87640}}}$. Lau's theorem supplies
odd sources $m$ of **lower density among all positive integers** at least
$\delta(t)$ that first reach $t$ within both $10.46\log(m/t)$ ordinary
steps and $3.4881\log(m/t)$ odd steps.
[Lau's theorem and kernel replay](../lau-density-formal-replay/README.md)

For $u=1,2$ there is a set of lower natural density at least
$$
                     \frac{u}{3}\,\delta(t)^2                          \tag{1}
$$
of positive starts $n$ whose ordinary path reaches $t$ within
$10.46\log(n/t)$ steps and stays at most $un$ up to and including that hit.
The odd part of $n$ reaches the same $t$ within $3.4881\log(n/t)$ odd
steps. In particular, the cap includes the full integer $3x+1$ at an odd
departure. The target may be transient, periodic or on an unbounded path.
Only its first visit is tested.

At $t=1$ and $u=2$, every successful ordinary path also passes the positive shortcut test of reaching 1 before exceeding $2n$. Consequently that test has lower natural density at least $2\delta(1)^2/3$ among all positive starts. This estimates the successful population directly. The value is far below the fair-walk ceiling used in the [full convergence criterion](../a-capped-first-doubling-test-characterizes-convergence/README.md).

## A cap throughout the fast clock

We first bound an unconditional exceptional set. For each fixed dyadic integer
$A=2^h\ge2$,
$$
 \overline d\{m:\ C^j(m)>Am\text{ for some }0\le j\le10.46\log m\}
 \le 2/A.                                                            \tag{2}
$$
Inselmann's ordinary-map Theorem 1.9 with $\epsilon=1/100$ bounds
$C^j(m)\le (3/4)^{j/3}m^{1.01}$ simultaneously for
$0\le j\le3\log m/\log(4/3)$ on a set of natural density one. Since
$0.285<\log(4/3)<0.3$, this bounds the path strictly below $m$ from
$\lceil(\log m)/4\rceil$ to $j_0=\lfloor10\log m\rfloor$ for all large
$m$ in this set. At $j_0$ the bound is $<m^{0.07}$. Every ordinary step
grows by at most a factor four, so the path stays below
$4m^{0.07+0.46\log 4}<m$ from $j_0$ through $\lfloor10.46\log m\rfloor$.
[Inselmann, Theorem 1.9](../../../../sources/inselmann-2024-shortcut-trajectory-approximation.md)

For $m\le X$ retain $m>\sqrt X$ and put $J=\lfloor(\log X)/4\rfloor+2$.
An ordinary crossing during the remaining early clocks implies
$T^j(m)>(A/2)m$ at some $1\le j\le J$: each inserted ordinary value is
twice the next shortcut image. A shortcut word with $b$ odd departures has
$2^jT^j(m)=3^b m+a_j$, where $0\le a_j\le3^j-2^j$ by induction.
For large $X$ we have $a_j\le3^J<\sqrt X$. Since $A/2$ is a power of two
and $j\ge1$, equality $3^b=2^j A/2$ is impossible. Thus a physical
crossing requires the shortcut word's multiplicative slope $3^b/2^j>A/2$.

Every $J$-letter parity word occurs once per complete period $2^J$: lifting
a start by $2^j$ preserves its first $j$ parities and reverses the next
one. The discrepancy of the early crossing fraction up to $X$ from its
fair-word upper bound is therefore at most $O(2^J/X)+O(X^{-1/2})$.
For independent fair bits, the running product of $1/2$ and $3/2$ is a
nonnegative martingale starting at one. Stopping at its first strict crossing
of $A/2$ or time $J$ bounds the crossing probability by $2/A$. Together
with the density-one trajectory estimate this proves (2).

## Counting disjoint heights

Write $\delta=\delta(t)$. For a fixed $k\ge0$, pad the odd source by
$k$ initial halvings, taking $n=2^km$, and put $q=2^{-k}$. If (2)'s
exception is avoided at $A=u/q\ge2$, the entire path from $n$ to $t$ fits
below $un$. Apart from finitely many $m\le t$, the time to $t$ is at most
$$
 k+10.46\log(m/t)\le10.46\log(n/t),
$$
since $10.46\log2>1$. An integer clock automatically satisfies the
floored deadline. Removing the initial halvings leaves the original odd
source and its odd-step bound. On this stratum the resulting lower density,
normalized by all integers $n$, is at least $q(\delta-2q/u)$.

Take $q_0$ to be the largest reciprocal power of two at most $u\delta/2$.
All the terms with $q=q_0 2^{-i}$, $i\ge0$, are nonnegative. Since the
cores are odd these are disjoint exact binary-valuation strata. Sum any
finite number of their lower densities and then pass to the limit:
$$
  \underline d\ \ge\ 2q_0\delta-\frac{8q_0^2}{3u}
    =u\delta^2\left(2s-\tfrac83s^2\right),\qquad
    s=\frac{q_0}{u\delta}\in(1/4,1/2].
$$
The concave quadratic equals $1/3$ at both endpoints. This proves (1).

## Scope and comparisons

Krasikov and Lagarias already count paths remaining below the common
enumeration ceiling $X$ in their $\pi_t^*(X)$ and derive a power-exponent
predecessor bound. Here the ceiling scales with each individual start, the
count is linear, and the first-hit clock is prescribed. Lau's constructive
theorem supplies both clocks; its first-crossing conditions concern inverse
valuation words, with barriers imposed only after a block's lower length
cutoff. The proof here uses the formal theorem statement as a black box.
Weaver's Section 8 gives peak laws using Leen's terminal-data and
shape-of-descent results. This lower bound uses the two inputs named above
and gives an explicit fraction in terms of the fast-source lower bound.
Priority for the precise joint cap, clock and density estimate is undetermined.
[Krasikov–Lagarias, Section 2](https://arxiv.org/pdf/math/0205002) ·
[Lau, construction and first-crossing definition](https://hexagonmath.org/api/v1/works/2610.00249v1/source?path=main.tex) ·
[Weaver, Section 8](https://rstation.ai/problems/collatz/papers/215/v1)

For $3\mid t$, any path reaching $t$ consists of halvings up to that point,
since an odd departure produces a unit modulo three. Its possible sources
$2^kt$ have zero density. At $3x+d$ with $d=5,7,13,61$, divisibility by
$d$ is preserved, so target basins can be confined to one congruence class.
The asymptotic argument uses the positive $3x+1$ map alone. The [finite
certificate](check_fast_record_sources.py) checks actual ordinary peaks,
the odd-clock and padding identities, and strict slope comparisons, including
additive control trajectories. [Receipt](check_fast_record_sources.json)
