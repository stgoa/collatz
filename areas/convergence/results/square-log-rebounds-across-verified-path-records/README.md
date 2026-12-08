---
id: square-log-rebounds-across-verified-path-records
kind: result
title: High visits in the square-log window across the verified path records
status: written
claim: >
  For ordinary 3x+1 with the stopped reciprocal source, Y=floor((log2 X)/2),
  R=floor(sqrt Y) and K=ceil((ln Y)^2), the largest post-landing high-site
  weight is positive in exactly ten closed integer bands for 500<=Y<2^142.
  Between them it is exactly zero. Six lower edges have an exact dyadic
  harmonic formula for the largest individual weight. The small gates
  1<=Y<500 are also classified, including dependence on X at gates 9 to 16.
  Exclusion uses Barina's reported complete shortcut path records below 2^71.
authors:
  - OpenAI Codex research sessions (GPT-6, directed by Santiago Armstrong)
created: 2026-12-08
assumes: [barina-2025-convergence-2-71]
certificates: [check_record_frontier.py]
evidence: [check_record_frontier.json]
tags: [convergence, rebound, occupation, ordinary-clock, computation]
---

# High visits in the square-log window across the verified path records

## Statement

Use the [high-target experiment](../high-target-concentration-tests-convergence/README.md).
For integer $X\ge4$, put $V=X^{1001/1000}$, $Z_X=\sum_{X\le n\le V}1/n$,
$Y=\lfloor (\log_2 X)/2\rfloor$, $R=\lfloor\sqrt Y\rfloor$, and
$K=\lceil(\ln Y)^2\rceil$. Choose the integer $n$ with weight $1/(nZ_X)$.
Under the ordinary map $C$, halve an even integer and send an odd integer
$x$ to $3x+1$. Stop at the first 1, first repeat, or $8\lceil\log_2 n\rceil$
ordinary steps. Include the terminal site. Count visits beginning at first
entry into $[1,R]$ and through $K$ further ordinary steps, subject to this
stop. Let $Q_X$ be the maximum, over individual $y\ge Y$, of the fraction of
the **original** sample visiting $y$ in this segment.

For every $X$ giving $500\le Y<2^{142}$, $Q_X$ is positive on precisely
the following union. For each indicated zero-based row of Bařina's path
record table let $s_i$ be the starting integer and $p_i$ its maximum
under the ordinary map through first arrival at 1. The endpoints are inclusive.

$$
 \bigcup_{i\in\{5,37,43,44,62,63,73,76,88,92,93\}} [s_i^2,p_i]\cap\mathbb Z.
$$

Only the intervals from rows 62 and 63 overlap. This gives ten positive
bands and eleven intervening or exterior bands with weight exactly zero.
The first positive band is $[729,9232]$. The last positive gate is

$$
 P=113298124744388651798242538014293435290632 .
$$

For every $P<Y<2^{142}$, no trajectory from $[1,R]$ ever reaches $Y$
before 1, even with an unlimited observation clock. The [interval receipt](check_record_frontier.json)
lists all endpoints and counts. Coverage of all smaller seeds is the external
input. Each positive witness and its clocks are checked here.
[Bařina, Section 6](https://link.springer.com/article/10.1007/s11227-025-07337-0#Sec14) ·
[Author's record table](https://pcbarina.fit.vut.cz/path-records.htm)

There is also an exact **weight**, beyond the positivity test. For each
$i\in\{5,62,73,76,92,93\}$ and all $s_i^2\le Y<(s_i+1)^2$,
the probability of visiting any high site and $Q_X$ agree. Both equal

$$
 \frac{1}{Z_X}\sum_{e\ge0:\ X\le 2^es_i\le V}\frac{1}{2^es_i}.
 \tag{1}
$$

In particular the largest individual weight lies between
$1/(2XZ_X)$ and $2/(XZ_X)$ on these gates. On the whole first such range,
$729\le Y\le783$, all contributing paths reach the common site 790 at
the 34th ordinary step after landing at 27.

For $1\le Y<500$ the following rules are exhaustive.

| Gate | Condition for a positive $Q_X$ |
|---|---|
| $1$ | Every allowed $X$, with $Q_X=1$ |
| $9$ through $16$ | $[X,V]$ contains $3\cdot2^e$ for some $e\ge0$. The value is (1) with seed 3 |
| $49$ through $52$ | Every allowed $X$ |
| All other gates below 500 | $Q_X=0$ |

## Proof

**How path records can exclude the whole sample.** Every first physical
$R$-landing from above is in $(R/2,R]$. For $R<2^{71}$ take the last
reported strict shortcut record $s_i\le R$, with shortcut maximum $t_i$.
Every ordinary site starting from $m\le R$ is either a shortcut site or
twice the next shortcut site, so its height is at most $2t_i$. At every
rising record used in the displayed union, $p_i=2t_i$. The checker also
handles the initial records 1 and 2 directly. Thus if every record with
$s_i^2\le Y$ has ordinary peak below $Y$ and $Y\ge500$, there is no high
site from any possible landing. Scanning the table and comparing these
integer endpoints gives the union stated above. This proof uses the
reported completeness of the record list in addition to the convergence
verification. Convergence through a finite cutoff alone supplies no peak
bound. [Published record computation](../../../../sources/barina-2025-convergence-2-71.md)

**Realizing the support inside the original clocks.** For $Y\ge500$ the
source window contains $[X,2X)$ since $X\ge2^{1000}$. For a witness
$s\le R$ let $m=2^j s$ be its unique dyadic lift into $(R/2,R]$ and choose
the unique dyadic lift of $m$ into $[X,2X)$. Its initial halvings first
enter at $m$, then take $j$ further steps to $s$. Every chosen $s>1$
reaches 1. A future visit to an earlier point of this padded trajectory
would force a repeat before first arrival at 1. Thus no such repeat cuts
off the high visit. There is room after the initial halvings in the global
deadline since $K\le Y\le(\log_2 n)/2$. Here $(\ln Y)^2\le Y$ for
$Y\ge1$, as follows by maximizing $\ln Y/\sqrt Y$.

On each large contributing interval $[s_i^2,p_i]$, add the worst padding
at $Y=p_i$ to the record's first ordinary peak clock. The sum is at most
692 and below the square-log budget already at the *lower* endpoint of
each such interval. The certificate compares integers using $\ln2>2/3$.
For the small band $[729,9232]$, only the seeds 27 and 31 are needed.
The faster available crossing on each gate passes the exact deadline.
For instance at $Y=1781$ the budget is 57 and the seed 31 reaches 2158
at clock 56. The record seed 27 alone misses the deadline on 848 gates.
Using peak heights without testing the times would skip this issue.

**Why six intervals have exact weights.** At the lower edge in (1) the
cutoff is $R=s_i$. The preceding record has ordinary peak strictly below
$s_i^2$, and the orbit from $s_i$ reaches at least $(s_i+1)^2-1$ within
the budget already at $Y=s_i^2$. Hence $s_i$ is the only possible successful
first landing. All six $s_i$ are divisible by 3. No odd departure can
reach a multiple of 3, since $3x+1$ is coprime to 3 and subsequent halvings
preserve that fact. Thus the original starts reaching $s_i$ are exactly
its dyadic multiples in the sample. They share the same first high site.
Summing their weights proves (1). The lower estimate uses the dyadic lift
in $[X,2X)$ and the upper estimate sums a geometric progression from
the least lift at or above $X$.

**Small windows.** For $R\le22$, direct replay of starts in $[1,R]$ gives
successive prefix maxima $1,2,16,52,160$ on the respective ranges
$R=1$, $R=2$, $3\le R\le6$, $7\le R\le14$, $15\le R\le22$.
With the physical landing shell and original clock, the only successful
low labels on the small gates are 1, 3 and 7 as listed above. At $Y=1$
the window contains just $n=X$ for $4\le X\le15$, and each reaches 1
by its own deadline. For seed 3 the dyadic argument proves (1) even if
no such lift is present. The only two lifts that can occur as $X$ varies
at a given $9\le Y\le16$ are $3\cdot2^{2Y-1}$ and $3\cdot2^{2Y}$.
For either such $s$ the exact source range is
$\lceil s^{1000/1001}\rceil\le X\le s$.

For $49\le Y\le52$ one has $R=7$. The receipt gives thirteen odd starts
whose first landings at or below 7 are all at 7 within 48 steps.
Normalizing each start into $[1,2)$ by a power of two, the largest ratio
of successive normalized starts, including the wrap to the next octave,
is $63/59$. Since $(63/59)^{1000}<2^{98}\le X$, at least one dyadic lift
lies in every required source window. Its native trajectory first enters
at 7 and reaches 52 five steps later. The initial halvings, the 48-step
bound, and these last five steps fit the global deadline. The five steps
fit $K$.

**A larger cohort at the last positive gate.** At $Y=P$ row 93 also
furnishes an odd starting point $u=308399686461396119551$ on its
trajectory. It satisfies $R/2<u\le R$, $(4u-1)/3>R$ and $3\nmid u$.
The ordinary orbit from $u$ first reaches $P$ in 565 steps. At every odd
$v>1$ coprime to 3, exactly two exponents $e\in\{2,\ldots,7\}$ give
$2^e v\equiv4$ or $7\pmod9$. Each $(2^e v-1)/3$ is an odd parent
coprime to 3, strictly between $v$ and $64v$. Iterating these two choices
backwards from $u$ for $h=\lfloor\log_{64}(X/u)\rfloor$ generations
produces $2^h$ distinct odd leaves below $X$. Distinct paths at a fixed
depth give distinct leaves by determinism of the odd-to-odd map.
All parents exceed $R$ and all intervening even states exceed $R$ before
the final halving into $u$. Distinct odd leaves have distinct dyadic lifts
into $[X,2X)$. These paths reach $P$ after at most
$\lceil\log_2(2X)\rceil+8h+565$ steps from their lifts, within $D(n)$,
and within $K$ after landing at $u$. They give the finite lower bound

$$
 Q_X\ \ge\ \frac{2^{\lfloor\log_{64}(X/u)\rfloor}}{2XZ_X}
 \qquad (Y=P).
$$

At the very next gate every high-site weight is zero. Thus even positivity
at this deadline can change between consecutive gates.

## Certificates

The [checker](check_record_frontier.py) takes the 98 reported record
seeds as data. It recomputes every peak through 1 in both ordinary and
shortcut clocks, checks the first peak times, and matches a digest of
the source table's rank, seed and shortcut-peak columns. For the first
large band it bounds logarithms by rational Taylor intervals to resolve
the integer deadlines. The [receipt](check_record_frontier.json) includes
the six nonempty dyadic weight ranges, the small-window exceptions, and
the last gate's unit witness.

## Scope

The zeros are exact for the full square-logarithmic experiment throughout
the stated finite range. The exclusion beyond the last positive gate
uses the author's exhaustive search, which was not rerun here. Before
applying the record argument at larger cutoffs, one would need coverage
of the new seed range and timely witnesses where a high visit is possible.
The [asymptotic clock comparison](../post-descent-clock-concentrates-between-low-thresholds/README.md)
remains applicable there. Neither the finite table nor its terminal zero
interval proves decay at an unbounded sequence of square-log gates.
Novelty outside the comparison with the published record data is undetermined.
