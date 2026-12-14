---
id: record-growth-at-the-half-height-threshold
kind: result
title: Record growth at the half-height threshold
status: reviewed
claim: >
  On one unbounded positive odd-only 3x+1 orbit let M_t be the running high
  and D=limsup M_t/x_t. For D<2 put f_j={j log_2 3} and let q be the first
  j>=1 with f_j<1-log_2 D. Every sufficiently late strict record has its
  next record within q odd steps with gain at least 2^(f_q). The lower rate
  f_q/q in bits per odd step is attained in the limit on arbitrarily long
  finite segments satisfying the same drawdown bound and then reaching 1.
  If D<=2, x_t/t^B tends to infinity for every fixed B>0.
  If M_t/x_t<=2 eventually, log(x_t) is at least c t^(1/(A+2)) eventually
  for any exponent A giving ||g log_2 3|| >= c' g^(-A), and log(x_t) is
  at least c'' t^(1/3) infinitely often without this Diophantine input.
  If D=2 and late windows have no uniform doubling time, centered limits
  of arbitrarily long windows on this seed include a mechanical coding
  of rotation by log_2 3 modulo one.
authors:
  - OpenAI Codex research sessions (GPT-6, directed by Santiago Armstrong)
created: 2026-12-13
assumes: [bugeaud-2022-two-logarithms]
certificates: [check_record_returns.py]
reviewed_by:
  - by: Claude review lane (Fable 5.2; independent subagent; directed by Santiago Armstrong)
    date: 2026-12-14
    link: REVIEW-2026-12-14-claude-review-lane.md
    scope: "The whole node at commit bb0286d: all four sections of the proof re-derived and the constants recomputed (9/8 at cap 3/2, g <= 2 ceil(log_3 y) + 1, the bound 1/(2Q) on the distance to an integer, t = O(Q^3), the band count); Bugeaud's Theorem 1.1 read in the linked PDF and found to give the exponent as used; brute force of the first-return lemma for every odd y below 10^6 and 15 caps (failing only at y = 9 and y = 33, as an asymptotic lemma may), 46 extremal segments ending at 1, the octave bound on 1,987,917 prefixes and by exact enumeration for 400 random heights up to 133 bits, the word list for k <= 13 and the Diophantine step for 12 convergent denominators; the certificate, with five mutated copies all failing; controls (the conclusions are conditional on an unbounded orbit, so no cycle is excluded; the unconditional octave bound holds on 194 actual 3x+d cycles). Verdict: holds. Not checked: the asymptotic conclusions on data (no unbounded orbit is known); the proof of Bugeaud's theorem; the paper cited in the Remarks; novelty; no Lean. The reviewer is not an author of this node (author: Codex, GPT-6); it was launched by the Claude lane"
tags: [convergence, records, drawdown, irrational-rotation]
---

# Record growth at the half-height threshold

## Statement

Use the odd-only map $x_{t+1}=(3x_t+1)/2^{e_t}$ on positive odd
integers, with $e_t=v_2(3x_t+1)$. Let $M_t=\max_{0\le i\le t}x_i$.
A strict record is a state larger than every earlier state. Fix an
unbounded orbit. Its states are distinct by determinism, so $x_t\to\infty$.
Write $\lambda=\log_2 3$, $f_j=\{j\lambda\}$ and
$D=\limsup_t M_t/x_t$.

If $D<2$, put $d=\log_2 D$ and
\[
q=\min\{j\ge1:f_j<1-d\}.
\]
Irrationality of $\lambda$ makes this set nonempty. Each sufficiently
late record $y$ has a next record $Y$ at a gap $g$ satisfying
\[
1\le g\le q,\qquad \log_2(Y/y)\ge f_g\ge f_q.
\]
In particular, on all sufficiently late intervals of $n$ steps,
$\log_2(x_{t+n}/x_t)\ge n f_q/q-O_D(1)$. The same conclusion with
the corresponding $q$ holds if $D$ is replaced by any given upper bound
$D_0<2$. For $D_0=3/2$, $q=2$ and $2^{f_q}=9/8$.

The rate is sharp on finite integer data. For each $1\le D_0<2$ and
each number of blocks $b$, there are arbitrarily high positive segments
of $bq$ odd steps satisfying $M_i/x_i\le D_0$ with running high measured
from the segment start. Their only new records occur at multiples of
$q$, and their endpoint gain in bits per step tends to $f_q/q$. They
can all be chosen to hit 1 on the next odd step.

If $D\le2$, then $x_t/t^B\to\infty$ for every fixed $B>0$. Consequently
any escaping orbit with $x_t\le t^B$ infinitely often, for even one
fixed $B$, falls below $(1/2-\varepsilon)M_t$ infinitely often for some
fixed $\varepsilon>0$ depending on the orbit.

Under the stronger **eventual** bound $M_t/x_t\le2$, for some
$c>0$ there are infinitely many $t$ with $\log x_t\ge c\,t^{1/3}$.
For every $A>0$ admitting a constant $a>0$ such that
$\|j\lambda\|\ge a j^{-A}$ for every $j\ge1$, there is also an eventual
bound $\log x_t\gg t^{1/(A+2)}$. Here $\|\cdot\|$ denotes distance to
the nearest integer. Such an $A$ exists by the cited two-logarithm
bound. This existence is the only external input.

There is a qualitative conclusion under the weaker condition $D=2$.
Suppose that for every positive $L$ there are arbitrarily late $t$
with $x_{t+L}<2x_t$. Then the orbit contains windows of unbounded length
whose maximum divided by minimum tends to two. A centered subsequence of
these windows has a two-sided limit with logarithmic relative heights in
$[0,1]$ and division word given by the lower or upper mechanical coding
of the rotation by $\lambda$ modulo one. Every finite block of this limit
therefore occurs arbitrarily late on the specified orbit.

## Proof

### First return of the logarithmic phase

From a current record $y=x_t$, let $S_j$ be the total valuation of the
next $j$ steps. The exact height equation is
\[
\log_2(x_{t+j}/y)=j\lambda-S_j+\eta_j,\qquad
\eta_j=\sum_{i=t}^{t+j-1}\log_2(1+1/(3x_i)).
\]
For fixed $j$ the positive $\eta_j$ tends to zero on the escaping orbit.
If there were no new high through $q$, the left side at $q$ would be
nonpositive. Since $0<f_q<1-d$, it would be at most
$f_q-1+\eta_q<-d-\delta$ for a fixed $\delta>0$ and all sufficiently
late records. This contradicts the limsup drawdown bound. At the next
record $g\le q$, take all $\eta_j$, $1\le j\le q$, smaller than
$\min_{1\le j\le q}(1-f_j)$. The smallest positive lift of the phase
is then $f_g+\eta_g$. Every earlier $f_j$ in the defining search for
$q$ is at least $1-d>f_q$. Summing over complete record gaps gives
the interval inequality, since the two partial gaps use at most $2q$
steps and all late heights are within a bounded factor of the current
record.

For sharpness prescribe a block of homogeneous log heights
$h_0=0$, $h_j=f_j-1$ for $0<j<q$, and $h_q=f_q$.
The exponents $e_j=\lambda+h_{j-1}-h_j$ for $1\le j\le q$ are positive
integers. When $q=1$ the exponent is one. For $q>1$ the first exponent
is two, the interior exponents are one or two, and the last is one
because $f_q<f_{q-1}$. The intermediate heights lie in $[-d,0)$.
Concatenate $b$ copies, each based at the last height of its predecessor.

To realize any finite prescribed word of length $k$ followed by a hit
of 1, work backwards from its terminal odd value $y$. Integrality of
the $k$ inverse steps specifies one residue $y=r\bmod 3^k$. Indeed the
numerator of the full inverse is $2^S y-C$, with $S$ the total
valuation, and its divisibility by $3^k$ implies integrality at every
partial inverse by reducing modulo the corresponding power of three.
Choose $y=(4^m-1)/3$ in this residue with $m$ arbitrarily large. This
is possible since $v_3(4^{3^i}-1)=i+1$ by induction using the
difference of cubes, so 4 generates the subgroup congruent to 1 modulo
3 in the units modulo $3^{k+1}$. Each inverse is then positive and odd
for large $m$ and has exactly the prescribed forward valuation. All
sites grow with $m$, and $y$ goes to 1. Within each block the positive
affine correction raises each log ratio above $h_j$ and tends to zero
for fixed $b,q$. Thus even an intermediate $h_j=-d$ respects the
drawdown cap. The strict signs at all other comparisons give the
claimed records and limiting gain.

### Length of a record gap at half height

A segment of distinct odd sites in $[H,2H)$, $H>1$, has at most
$2\lceil\log_3 H\rceil$ internal odd steps. For $0\le u<1$ and
$m\in\mathbb Z$ define the real lift
\[
F_H(m+u)=m+\log_2(3\,2^u+1/H).
\]
It is strictly increasing and right-continuous, including at integers,
and commutes with translation by one. While an orbit stays in this
octave, its first $j$ valuations have sum $\lfloor F_H^j(u)\rfloor$,
where $u=\log_2(x/H)$ at the start. Each of these floors has at most
one cut on $[0,1)$. Thus all internal length-$k$ words are drawn from
at most $k+1$ possibilities. Since $F_H(u)>u+\lambda$, every such
word has $2^{S_k+1}>3^k$. Two odd starts of the same word differ by
a multiple of $2^{S_k+1}$, by subtracting their affine endpoint
equations and using oddness of both endpoints. With
$k=\lceil\log_3 H\rceil$, two different sites in the band cannot share
a word. A segment of $m\ge k$ internal steps gives $m-k+1\le k+1$,
as claimed.

Under the eventual half-height bound, the $g$ sites starting with $y$
and ending just before $Y$ lie between $y/2$ and $y$. Their smallest
site $H$ is odd, hence $2H$ is even and exceeds $y$. Applying the
octave bound gives $g\le 2\lceil\log_3 y\rceil+1$. In the height
equation $\eta_g\ll g/y$. If $\|g\lambda\|\ge a g^{-A}$, then for
large $y$ this correction is less than $\|g\lambda\|/2$, and the
positive record gain in bits is at least $\|g\lambda\|\gg(\log y)^{-A}$.
Through a record of log height $s$ there are consequently $O(s^{A+1})$
late gaps, each of length $O(s)$. Since $x_t\ge M_t/2$ eventually,
$t\ll(1+\log x_t)^{A+2}$. The standard lower bound applied to
$g\log 3-p\log 2$ with $p$ nearest to $g\lambda$ supplies some finite
$A$. [Bugeaud, Theorem 1.1](../../../../sources/bugeaud-2022-two-logarithms.md)

For the elementary subsequence estimate take arbitrarily large coprime
$P,Q$ with $|\lambda-P/Q|<1/Q^2$ (continued fractions). For
$1\le g\le Q/2$ this gives $\|g\lambda\|\ge1/(2Q)$ by comparison
with $gP/Q$. Choose a small absolute $b>0$ so that for large $Q$
every record $y<\exp(bQ)$ has gap at most $Q/2$ once the half-height
bound applies. Reaching the first record above $Q^2$ takes $O(Q^2)$
steps because all earlier sites are distinct positive integers. The
crossing overshoots by a factor of at most two. From there up to the
first crossing of $\exp(bQ)$, the correction $O((\log y)/y)$ is
$o(1/Q)$ uniformly. Each record adds at least $1/(2Q)$ in log base
two. There are $O(Q^2)$ such records and each gap has $O(Q)$ steps.
At the crossing $\log x_t\ge bQ$ and $t=O(Q^3)$.

### Counting visits when the drawdown approaches two

Fix $k\ge1$. There are a $\delta_k>0$ and a height cutoff such that
all length-$k$ words in segments above the cutoff with max/min ratio
at most $2(1+\delta_k)$ belong to a common list of at most $k+1$
words. Otherwise take a sequence of excluded words in ever higher,
ever narrower bands with limiting width one in log base two.
Normalize each log height by subtracting the smallest. Compactness
gives $u_0,\ldots,u_k\in[0,1]$ with
$u_j=u_0+j\lambda-S_j$. The exponents are bounded, so a constant
subsequence suffices. Away from a visit to zero modulo one, each $u_j$
is the unique representative of its phase. At most one phase hits zero,
and either endpoint choice agrees with a small one-sided shift of the
intercept for the division word. The mechanical length-$k$ words are
constant on the $k+1$ arcs cut by the distinct phases $-j\lambda$
for $0\le j\le k$. These are the promised list.

Consider a simple segment in $[H,2(1+\delta_k)H]$ above this cutoff,
shrinking $\delta_k$ below $1/2$ if necessary. Take
$m=\lceil\log_3 H\rceil+4$. An internal word of $m$ steps has
$S_m\ge m\lambda-\log_2(2(1+\delta_k))$ by the height equation.
Consequently $2^{S_m+1}$ exceeds the band width. All such words
start at distinct integers and are distinct. Chop each into blocks of
$k$ and one remainder. Each full block has at most $k+1$ choices.
There are boundedly many possibilities for the remainder for fixed $k$
because each exponent is bounded throughout the band. Thus the number
of steps in the segment is
\[
 O_k\bigl(m+(k+1)^{m/k}\bigr)
 =O_k\bigl(\log H+H^{\log(k+1)/(k\log3)}\bigr).
\]

Now suppose $D\le2$. Choose $\eta>0$ sufficiently small that
$(2+\eta)(1+\eta)\le2(1+\delta_k)$ and discard an initial segment
so that $M_i/x_i\le2+\eta$. Partition running highs into geometric
intervals $[Y,(1+\eta)Y)$. Each nonempty interval labels consecutive
times, during which the physical states lie in
$[Y/(2+\eta),(1+\eta)Y]$. Apply the segment count and sum over the
geometric sequence of $Y$ up to $M_t$. For fixed $k$ this gives
$t=O_k(M_t^{\log(k+1)/(k\log3)}+(1+\log M_t)^2)$ with the initial
cutoff allowed to depend on the orbit. The exponent tends to zero
with $k$. Since $M_t=O(x_t)$, this proves the superpolynomial claim.

### What happens if the running high stalls

Under $D=2$, all sufficiently late states satisfy $x_i\ge M_i/(2+o(1))$,
uniformly on tails. If some fixed $k,\eta>0$ gave
$M_{t+k}\ge(1+\eta)M_t$ eventually, iterating would force
$x_{t+L}\ge2x_t$ eventually for a fixed multiple $L$ of $k$. Its
failure supplies arbitrarily late windows of $2n$ steps with
$M_{t+2n}<(1+1/n)M_t$. Their max/min ratios are at most $2+o(1)$.
Center the windows and use log heights relative to their smallest site.
Compactness gives limits $u_j\in[0,1]$ and integer exponents $e_j$ for
all $j\in\mathbb Z$. Exponents lie in a fixed finite alphabet on these
windows by the height ratios. The affine correction tends to zero at
each fixed position, giving $u_{j+1}=u_j+\lambda-e_j$.
The phases modulo one therefore fill a dense irrational rotation.
This forces the limiting width to be one and the original ratios to
tend to two. At every phase except zero there is exactly one
representative in $[0,1]$. A single possible visit to zero can use
either endpoint. Taking successive differences gives the claimed
mechanical coding in both cases.

## Certificates

The [integer checker](check_record_returns.py) tests threshold equalities,
the record positions of the repeated extremizing words, and the real
octave length bound on finite positive segments. The general statements
follow from the proof above.

## Remarks

Lyapunov Weaver gives the exact order of all states in a finite octave
and characterizes its division words. The argument here uses a
monotone real lift to bound the duration before the next record and
a first return of the logarithmic phase to bound the growth along one
seed. Novelty of the record-rate conclusions is undetermined.
[Weaver, Theorem 1 and §2](https://rstation.ai/problems/collatz/papers/222/v1)

There is no general bound on $M_t/x_t$ in this argument. Nothing here
excludes an escaping trajectory that crosses below half its running high. Even uniform
exponential growth is compatible with the necessary inequalities above.

## History

- 2026-12-14: independently reviewed (see `reviewed_by` and the review file); verdict holds, with no
  error and no gap. Applied: one sentence of the Remarks now says "nothing here excludes" instead of
  "may", so that it cannot be read as asserting that an escaping orbit exists. Not applied (optional
  suggestions): a longer wording of the claim's sentence on the sharpness of the rate `f_q/q`, which is
  true as it stands; renaming `eta`, `b`, `m` and `Y`, each of which carries two meanings in the proof.
  The statement and the proof are unchanged. Status set to `reviewed`; the node stays conditional on
  Bugeaud's bound for the Diophantine exponent.
