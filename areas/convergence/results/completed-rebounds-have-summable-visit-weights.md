---
id: completed-rebounds-have-summable-visit-weights
kind: result
title: Completed rebounds have summable visit weights
status: written
claim: >
  On the stopped reciprocal ordinary 3x+1 sample, count any high visit
  within the full square-log clock after first square-root entry when 1
  or an actual repeat is subsequently observed within a fixed polynomial
  in log Y of that entry. The suprema of the original probabilities on
  successive unit intervals of log log log Y have finite sum. The same
  holds for all high targets at fixed power-gap cutoffs and for sparse
  high sets up to cutoff Y−1. With only the original absolute stopping
  deadline for completion, the corresponding suprema are summable on
  the explicitly stated wider intervals. For an observed high followed
  within a polynomial in log Y further ordinary steps by a raw visit
  at or below b and strictly below Y, the triple-log interval suprema
  sum to O_ν(1+b^ν) for every ν above binary entropy at log base 3
  of 2, even on escaping orbits.
authors:
  - OpenAI Codex research sessions (GPT-6, directed by Santiago Armstrong)
created: 2026-12-09
depends_on: [fast-descent-between-low-thresholds-has-a-gaussian-bound, post-descent-clock-concentrates-between-low-thresholds, subdiffusive-windows-for-adjacent-meeting-deadlines, tao-transport-gives-power-savings-on-reciprocal-windows]
assumes: [tao-2019-almost-all]
tags: [convergence, ordinary-clock, first-passage, rebound, summability]
---

# Completed rebounds have summable visit weights

## Statement

Sample the integers $n\in[X,X^\gamma]$ with probability proportional to
$1/n$, where $\gamma=1.001$ and $Y=\lfloor(\log_2 X)/2\rfloor$. Iterate
the ordinary positive Collatz map $C$ (halve an even state, send odd $x$
to $3x+1$). Stop at 1, the first repeated state, or $8\lceil\log_2 n\rceil$
steps, including the terminal state. Let $A_R$ be first raw entry into
$[1,R]$, infinite on a miss, and put $K=\lceil(\ln Y)^2\rceil$.

A **completed rebound** visits a specified $B\subseteq[Y,\infty)\cap\mathbb N$
during the observed clocks $[A_R,A_R+K]$, and the actual stop is at 1 or
a repeat, at or after that visit and by $A_R+F(Y)$. Merely reaching the
absolute clock does not certify completion. An actual arrival at 1 or a
repeat at the final clock qualifies. All probabilities keep the original
sample denominator. Fix $\beta>0$. The estimates cover two ranges of
integer cutoffs $Y^\beta\le R<Y$.

* $R\le Y^{1-\epsilon}$ for fixed $\epsilon>0$, with arbitrary $B$,
  including the entire high range. This covers $R=\lfloor\sqrt Y\rfloor$
  by choosing $\beta<1/2$.
* $|B|\le Y^{1-\delta}$ for fixed $0<\delta\le1$, allowing $R$ up to
  $Y-1$ and in particular a cutoff $\lfloor Y/b(Y)\rfloor$ in this range.

Let $p_F(Y)$ denote the supremum of the completed-rebound probabilities
over the allowed $R,B$ and $4^Y\le X<4^{Y+1}$. For any fixed $A,P>0$
with $F(Y)\le A(1+\ln Y)^P$, set
$I_k=\{Y\in\mathbb N:k\le\ln\ln\ln Y<k+1\}$. Then
$$
                     \sum_{k\ge k_0}\ \sup_{Y\in I_k}p_F(Y)<\infty .       \tag{1}
$$
A polynomial in $\ln Y$ counted from the observed high is also covered
by adding $K$. In particular (1) bounds the weighted sum of $p_F(Y)$
with weights $1/(Y\ln Y\ln\ln Y)$, since the weights sum to $O(1)$ on
each $I_k$.

Let $p_{\rm abs}(Y)$ use the original absolute deadline alone for
completion, keeping the same square-log clock for the high. Choose an
integer $M_0\ge10$ and put $M_{k+1}=\lceil\exp(M_k^2)\rceil$. Then
$$
                \sum_{k\ge0}\ \sup_{M_k\le Y<M_{k+1}}p_{\rm abs}(Y)<\infty .
                                                                            \tag{2}
$$
Both results concern observed completion. They leave open the full-window
weight of high visits whose paths have not yet reached 1 or repeated.
In (1) and (2) the high may even occur anywhere between first $R$-entry
and the qualifying stop, since its time from entry is bounded by the
completion clock.

**Return to a low site.** Keep the full square-log deadline for the
observed high. Let $u_b(Y)$ instead count a subsequent raw visit to
some $a\le b$ with $a<Y$ within $A(1+\ln Y)^P$ steps **from the high**.
Take the same suprema over original source, cutoff and target choices.
The low visit may use extra time beyond the original stop, and $a$ may
already have occurred before the high. Write $h=H_2(\log_3 2)$, where
$H_2(p)=-p\log_2p-(1-p)\log_2(1-p)$. For every $h<\nu<1$ and integer $b\ge1$,
$$
                    \sum_{k\ge k_0}\sup_{Y\in I_k}u_b(Y)\ll_\nu 1+b^\nu. \tag{2a}
$$
The constant is independent of $b$. In particular, for $0<\theta<1/\nu$,
the mean of these worst-gate probabilities on $J\le k<2J$ with moving
threshold $b=\lfloor k^\theta\rfloor$ is $O_\nu(J^{\theta\nu-1})$.
Even the threshold $b=k$ has a power saving. This applies to paths
whose later trajectory escapes as well.

## Proof

### Comparing different gates with one higher source

For integer $W$ write $Z_W$ for the first ordinary site at or below $W$
on the raw path, with a separate symbol on failure. From above $W$, a
successful $Z_W$ is the unique dyadic multiple of the first odd landing
in $(W/2,W]$. Taking the odd part of an all-integer reciprocal source
changes the corresponding odd-source law in total variation by
$O(1/\ln X)$, uniformly for such landing tests. These facts follow by
stripping the initial halvings and comparing the harmonic masses of the
shifted interval endpoints. [Physical and odd landing comparison](post-descent-clock-concentrates-between-low-thresholds/README.md)

Put $G_i=2^{\gamma^i}$ and let $N_i$ be the odd reciprocal source on
$[G_i,G_{i+1}]$. For $W\le G_{i-1}$ the two $Z_W$ laws from $N_i$ and
$N_{i+1}$ differ by $O((\ln G_i)^{-a})$ in total variation for some
$a>0$. Indeed, corrected Tao Proposition 1.11 compares their first odd
landings at $G_{i-1}$ by (1.20). Its failure bound (1.19) permits the
separate failure symbol. Continue to first odd $W$-entry and take the
dyadic lift. Consequently the same estimate holds between $N_i$ and
**any** later $N_m$, by summing a geometric series starting at $i$.
[Corrected Tao comparison](../../../sources/tao-2019-almost-all.md)

If $G_i\le X<G_{i+1}$, the odd window $[X,X^\gamma]$ is contained in the
union of the $N_i,N_{i+1}$ windows. Their harmonic normalizers divided by
the original odd normalizer sum to $O(1)$, uniformly in $X$. Thus, for
every test $E$ of the raw physical label and any $m\ge i+1$,
$$
 \Pr_X(Z_W\in E)\le C\Pr_{N_m}(Z_W\in E)+O((\ln X)^{-a}),\qquad
 W\le G_{i-1}.                                                            \tag{3}
$$
Decrease $a$ if needed for odd stripping. For a finite list of gates,
choose the same $m$ beyond all their indices. Their comparison labels
are then actual points on **one** path, in order of decreasing cutoff.
The source-end error in (3) allows arbitrary finite lists without
postulating an invariant source distribution.

### The local completion clock

Write $T(w)$ for the number of ordinary steps from $w$ until 1 or its
first local repeat, taking $T(1)=0$ and $T(w)=\infty$ on escape. Set
$L=\ln Y$ and $W=\lfloor Y^\kappa\rfloor$, where
$0<\kappa<\min(\beta,1/10,1/(10(\mu+1)\ln4))$ and
$\mu=3/\ln(4/3)$. In either stated target range the probability of an
observed high before first $W$-entry, including nonentry, is $O(W^{-c})$.
For sparse $B$ use its counting bound $|B\cap[1,u]|\le u^{1-\delta}$.
For all highs use the fixed power gap in the pre-entry estimate.
[Reciprocal sparse-set bound](tao-transport-gives-power-savings-on-reciprocal-windows.md)
· [Power-gap estimate in the proof of (3)](fast-descent-between-low-thresholds-has-a-gaussian-bound.md)

Periodic $W$-landing labels also have original probability $O(W^{-c})$.
Indeed their number in $(W/2,W]$ is $O(W^{1-c_0})$ by the periodic-site
count in the [ordinary deadline proof](post-descent-clock-concentrates-between-low-thresholds/README.md).
Apply the [power bound for sparse landing sets](tao-transport-gives-power-savings-on-reciprocal-windows.md).
If the first occurrence of a repeated site precedes $W$-entry, the
$W$-label lies on the intervening cycle, which this removal covers.
A path stopping at 1 before $W$-entry cannot supply the later high.

A remaining completed rebound must arise from a finite $w=Z_W$ with
$$
       (1-\kappa)L/\ln4\ \le\ T(w)\ \le\ F(Y).                            \tag{4}
$$
Each step multiplies height by at most 4, so any high after $w$ takes
at least the lower number of clocks. Completion at 1 or a repeat is by
the upper clock because $A_R\le A_W$ and a repeat cannot refer back past
$w$. For (2) use $F(Y)=20Y$ at large gates, since
$8\lceil\log_2 n\rceil\le16\gamma(Y+1)+8$. Consequently (3) prices each
original event by $C$ times the probability of (4) on the one comparison
path, with additive error $O(W^{-c}+Y^{-a})$.

### Counting compatible completion times

Consider any finite list with $L_j=\ln Y_j$ and
$L_{j+1}\ge L_j^d$ for some fixed $d>\max(P,1)$, starting with $L_1$
sufficiently large. Write $w_j=Z_{W_j}$ on the comparison path. Except
with probability $O(W_{j-1}^{-c})$, both labels are finite and the
ordinary passage from $w_j$ to $w_{j-1}$ takes
$D_j\le(\mu+1)\ln W_j$. This is the two-sided
[ordinary clock bound, equation (1) and following sentence](fast-descent-between-low-thresholds-has-a-gaussian-bound.md)
at the two cutoffs with $v=\sqrt{\ln W_j}$, including failure. It applies
to the odd comparison source as well because the odd starts have
proportion bounded below in an all-integer harmonic window. Restricting
an event to odd starts therefore costs only a constant. The common source can be chosen large
enough for every cutoff in the list.

Break the list at each failed transition. On every successful transition
$$
                 T(w_{j-1})\le T(w_j)\le D_j+T(w_{j-1}).                 \tag{5}
$$
No repeat and no 1 can occur strictly before a successful first entry to
a lower cutoff. A later local repeat either occurs within the suffix
from $w_{j-1}$ or meets the earlier prefix. In the latter case $w_{j-1}$
is already periodic, and the repeat takes at least its period from
$w_j$. For a path ending at 1 the times add, since all its sites before
first reaching 1 are distinct.
These observations give both inequalities, also when both clocks are
infinite. A failure symbol cannot satisfy (4).

On a consecutive run of successful transitions starting at index $r$,
the total elapsed time through $j$ is at most
$2(\mu+1)\kappa L_j$ since the $L_j$ at least double. By (4)–(5),
a marked index on the run requires its **single** initial clock to satisfy
$$
                  L_j/(2\ln4)\le T(w_r)\le A(1+L_j)^P .
$$
These intervals are disjoint at the stated separation, for $L_1$ large
enough. Each run therefore contributes at most one mark. The expected
number of runs is at most $1+\sum_{j\ge2}O(W_{j-1}^{-c})=O(1)$.
Summing the original errors as well gives a bound on the sum of completed
probabilities independent of list length and all choices. For (2) the
same proof uses intervals $[L_j/(2\ln4),20Y_j]$ and succeeds whenever
$\ln Y_{j+1}\ge Y_j^2$.

To obtain (1), choose one nearly maximizing gate and source test in
each of finitely many $I_k$. Split their indices into $m$ residue
classes with $e^{m-1}>\max(P,1)$. Within each class
$L_{j+1}\ge L_j^{e^{m-1}}$, so the finite sum is $O(m)$. Pass to the
suprema and then increase the finite list. In (2), separate alternate
intervals. Across the skipped interval, $\ln Y_{j+1}\ge Y_j^2$ by the
definition of $M_k$. This proves both sums.

### Counting first and second visits to each low site

Discard the same pre-$W$ high exception. The low-return event requires
the following test on the single label $w=Z_W$. Visit $B$ by $K$ clocks
from $w$ and no later than its first local 1 or repeat, then follow the raw
path for at most $A(1+L)^P$ further clocks to a qualifying low site. The
original high was observed, so dropping its earlier history can only
enlarge this test. Transfer it by (3).

On a run of successful transitions the path from $w_j$ reaches $w_r$
in at most $2(\mu+1)\kappa L_j$ clocks. Every high from $w_j$ takes at
least $(1-\kappa)L_j/\ln4$ clocks. Thus $w_r$ occurs strictly before the
selected high. For any qualifying $a$ take its first occurrence after
that high. From $w_r$ up to the high there was at most one visit to
$a$, since all states before the first local repeat were distinct and a
terminal high that is itself a repeat is different from $a$. Hence
the first post-high visit is either the first or the second occurrence
of this particular $a$ on the raw path from $w_r$. Its clock belongs to
$$
                 [L_j/(2\ln4),\ K_j+A(1+L_j)^P].
$$
Choose $d>\max(P,2)$ in the separated list so these intervals are disjoint.
Only the low sites actually visited from the one root $w_r$ contribute.
Every ordinary positive orbit contains $O_\nu(b^\nu)$ distinct sites
up to $b$. Here are details of the uniform estimate. Write $N(b)$ for
the supremum of the corresponding counts for the shortcut map, which
combines an odd departure with the following halving. Choose
$1/2<p<\log_3 2$ with $H_2(p)<\nu$ and put $m=\lfloor\log_2 b\rfloor$.
The length-$m$ parity word is a bijection on each complete block of
$2^m$ residues, since lifting the input by $2^i$ changes its date-$i$ value
by the odd number $3^s$ when the prefix has $s$ odd departures.
Thus $O(b^{H_2(p)})$ inputs up to $b$ have more than $pm$ odd
departures. For all others the affine iteration with $s\le pm$ gives
an endpoint at most $3^s(b/2^m+1)\le 3 b^{p\log_2 3}$.
These endpoints are on the same orbit. They are distinct for distinct
inputs there, after discarding at most the last $m$ transient sites
before a cycle. All remaining transient images are distinct and
transient, and the iterate permutes the cycle. This gives
$$
 N(b)\le O(b^{H_2(p)}+\ln b)+N(3b^{p\log_2 3}).
$$
The inner exponent is strictly below one, so induction on the integer
argument gives $N(b)=O_\nu(b^\nu)$. Every additional ordinary site
$3x+1\le b$ comes from a distinct shortcut predecessor $x\le b$.
This uses only the elementary [single-orbit counting argument](subdiffusive-windows-for-adjacent-meeting-deadlines/README.md).

The number of eligible first or second clocks per run is consequently
$O_\nu(b^\nu)$. The expected number of runs is bounded as before, and
the transfer errors are summable independently of $b$. Splitting the
tiles into residue classes proves (2a). On $J\le k<2J$ use the one
larger threshold $\lfloor(2J)^\theta\rfloor$ and divide by $J$.

## Remarks

The [moving-gate averages](averaging-high-visits-over-moving-height-gates/README.md)
bound restricted high visits by target overlap or the time cost of an
intervening dip. Equations (1) and (2) allow any high site at the
square-root cutoff when the observation subsequently records 1 or a repeat.
For $R=\lfloor Y^\beta\rfloor$ and fixed $\beta$ sufficiently close to one,
a separate [inverse-tree construction](fast-converging-paths-make-polynomial-rebounds.md)
exhibits completed rebounds carrying original weight at least a constant
times $R/Y$ at every sufficiently large gate. The earlier
[finite meeting bands](one-terminal-law-prices-ordinary-finite-meeting-bands.md)
also count disjoint clock intervals, for a different observable and source
comparison. The [square-log component-mass result](positive-limits-of-square-log-rebounds-are-component-masses/README.md)
uses a Gaussian limit for individual high sites. The estimates here use
only the corrected-Tao and elementary portions of the cited results.
The argument supplies no modulus for the tails of (1)–(2) and leaves
unfinished rebounds without a prescribed subsequent return unrestricted.
Novelty beyond these comparisons is undetermined.
