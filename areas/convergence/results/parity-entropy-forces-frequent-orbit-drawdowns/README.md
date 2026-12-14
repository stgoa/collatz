---
id: parity-entropy-forces-frequent-orbit-drawdowns
kind: result
title: Many distinct visits below a height force deep Collatz drawdowns
status: reviewed
claim: >
  Fix a positive odd d and use the unabsorbed positive shortcut 3x+d map.
  For fixed b,C>0 and 1<D<3^(1+1/b) there are c>0 and M₀, depending only
  on d,b,C,D, such that on any simple prefix with M≥M₀ distinct visits
  below or at X, where X≤C M^b, the number of strict falls by the factor D
  from the peak since the previous fall is at least cM. For each fixed e>0
  one can count only falls ending at or below X^(1+e), with c and M₀ then
  depending on e as well. Intervening heights are unrestricted.
  The remaining statements concern a nonrepeating orbit. If its count of
  strict factor-three falls is o(t), the fraction of clocks i<t with
  x_i≤t^b tends to zero for every fixed b>0. Subexponential peak and zero
  factor-three restart frequency together are equivalent to the critical
  irrational rotation parity law. For d=1 subexponential peak forces strict
  factor-two falls at lower frequency at least (2−3 log₃2)/4. On a
  subsequence of clocks whose parity law has entropy rate h, the upper
  fraction of states at or below t^b is at most bh.
authors:
  - OpenAI Codex research sessions (GPT-6, directed by Santiago Armstrong)
created: 2026-12-13
certificates: [check_drawdown_entropy.py]
evidence: [check_drawdown_entropy.json]
reviewed_by:
  - by: Claude review lane (Fable 5.2; independent subagent; directed by Santiago Armstrong)
    date: 2026-12-14
    link: REVIEW-2026-12-14-claude-review-lane.md
    scope: "The whole node at commit fc8de8c: every identity, inequality, constant, case split and limit of the proof re-derived; the certificate under four Python versions with and without optimisation, with five mutated copies all failing; nine independent scripts; controls (the argument covers every positive odd d and excludes no cycle; only the explicit factor-two count uses d = 1, and its inequality fails for d = 7 as it should). Verdict: holds with corrections of wording, applied (see History). Not checked: the conclusions in their asymptotic regime, since c and M_0 are not explicit and actual 3x+1 prefixes meet the hypothesis only up to M = 121 or 274 for starts below 300000; the preprints cited in the Remarks, which are comparisons and not inputs; negative integers; novelty; no Lean. The reviewer is not an author of this node (author: Codex, GPT-6); it was launched by the Claude lane"
tags: [boundedness, shortcut, orbit-growth, parity-words, entropy]
---

# Many distinct visits below a height force deep Collatz drawdowns

## Statement

Use the shortcut map on positive integers, with $T(x)=x/2$ at even
inputs and $T(x)=(3x+d)/2$ at odd inputs for a fixed positive odd $d$.
Write $x_i=T^i(x_0)$, $b_i=x_i\bmod 2$, $H_t=\max_{0\le i\le t}x_i$
and $\alpha=\log_3 2$. Consider an infinite path with distinct states.
For a deterministic map on the positive integers this is precisely an
unbounded orbit, and then $x_i\to\infty$. For $d=1$, boundedness on
this clock is equivalent to boundedness on the ordinary Collatz clock because
the omitted state following an odd input is twice its shortcut image.

Fix $D>1$ and start with local peak $P_0=x_0$. If $x_{i+1}<P_i/D$,
count a restart and set $P_{i+1}=x_{i+1}$. Otherwise set
$P_{i+1}=\max(P_i,x_{i+1})$. Let $q_D(t)$ count restarts through clock
$t$. Each restart witnesses a strict fall from a peak in its own episode.

* On **any finite simple prefix** $x_0,\ldots,x_t$, let
  $M=\#\{i<t:x_i\le X\}$. Fix $b,C>0$ and $1<D<3^{1+1/b}$.
  There are $c>0$ and $M_0$ depending only on $d,b,C,D$ such that
  if $M\ge M_0$ and $X\le C M^b$, then $q_D(t)\ge cM$. No ceiling
  is imposed on the intermediate heights. For any fixed $a>0$ the
  count can be restricted to restarts ending at or below $X^{1+a}$,
  with $c,M_0$ also depending on $a$. In particular, if
  $q_3(t)=o(t)$ on a nonrepeating orbit, then for **every** fixed
  $b>0$ the fraction of times $i<t$ with $x_i\le t^b$ tends to zero.
* If $H_t=O(t^b)$, then $\liminf_{t\to\infty}q_D(t)/t>0$ for every
  fixed $1<D<3^{1+1/b}$. In particular this holds at $D=3$ for **every**
  finite $b>0$. If $H_t=O(t^2)$, the conclusion holds for every
  $D<3\sqrt3$ with $D>1$.
* For any subsequence of clocks on which the frequencies of every finite
  parity word converge, let $h_*$ denote the resulting entropy rate in
  bits per step. For each $b>0$, the upper fraction of starts $i<t$
  with $x_i\le t^b$ on that subsequence is at most $b h_*$. This
  estimate permits arbitrary excursions.
* More generally, for $w=\log_3 D$ let $N_r(w)$ count binary words of
  length $r$ for which $S_j-j\alpha$, $0\le j\le r$, has range at most
  $w$. Here $S_j$ counts the ones before $j$. When $w\ge1$, the low-visit
  drawdown bound also holds if $\inf_{r\ge1}\log_2 N_r(w)/r<1/b$.
* At $D=3$, $\ln H_t=o(t)$ and $q_3(t)=o(t)$ together hold if and
  only if **every** fixed parity word has the same limiting frequency
  as in the coding
  $b_j(z)=\lfloor z+(j+1)\alpha\rfloor-\lfloor z+j\alpha\rfloor$
  with $z$ uniform in $[0,1)$. Either condition forces
  $\log H_t/\log t\to\infty$.
* With only $\ln H_t=o(t)$, every fixed $1<D<3$ has positive lower
  restart frequency. For $d=1$ and $D=2$ the lower frequency is at
  least $(2-3\alpha)/4$.

## Proof

### The information in the states of one orbit

A length-$k$ future parity word determines exactly one residue of its
start modulo $2^k$. Start at $k=0$. Two lifts of a residue modulo
$2^k$ differ by $2^k$ and follow the same first $k$ branches. Their
$k$-step images differ by $3^s$, where $s$ is the number of odd steps
in the common prefix. This difference is odd, so exactly one lift has
each next bit. This proves the assertion by induction.

Sample a start uniformly from clocks $0,\ldots,t-1$ of our single orbit.
Denote the base-two Shannon entropy of its next $r$ bits by $E_r(t)$.
With $J=\lceil\log_2(H_t+1)\rceil$, the $t$ states are distinct and
smaller than $2^J$. Their $J$-bit words are all different, even for
windows that end beyond clock $t$. Hence $E_J(t)=\log_2 t$ exactly.

Consider any subsequence on which $H_t\le C t^b$. Pass to a further
subsequence along which all fixed block distributions converge, by
successive compactness of the finite probability simplices. Write
$E_r$ for the entropy of the limiting $r$-bit law. For fixed $r$,
split the $J$ bits into disjoint blocks of length $r$ and a remainder.
At an offset $v\le J$, at most $v$ starts in the empirical law have
been replaced. The total variation distance of that block law from the
first one is at most $J/t=o(1)$. Entropy on a fixed finite alphabet is
continuous. Subadditivity of entropy and the at most $r$ remaining
bits give
$$
   \log_2 t\le\lfloor J/r\rfloor(E_r+o(1))+r.
$$
Thus $E_r/r\ge1/b$ for **every** $r$. This lower bound uses no
independence model for the parity bits.

For arbitrary peaks take $J=\lceil\log_2(t^b+1)\rceil$ instead.
If $M$ starts have $x_i\le t^b$, conditioning on this event and its
complement shows $E_J(t)\ge (M/t)\log_2 M$: on the low starts
the words are still pairwise distinct. The same subadditivity proof
applies since $J/t\to0$. On a further subsequence achieving a positive
upper limit $p$ of $M/t$, we have $\log M/\log t\to1$, and obtain
$p/b\le E_r/r$ for each $r$. The limiting block laws are stationary
since shifting the sampling interval by one replaces just one start.
Their entropy rate is $h_*=\inf_{r\ge1} E_r/r$ by subadditivity.
This proves the estimate, with $p=0$ immediate.

### What rare restarts would do to the parity law

Set $z_i=\log_3(P_i/x_i)\in[0,w]$ and
$g_i=\log_3(x_{i+1}/x_i)=b_i-\alpha+\epsilon_i$, where
$\epsilon_i=b_i\log_3(1+d/(3x_i))\to0$. Put
$h_i=\max(0,g_i-z_i)$. At a restart set $u_i=z_i-g_i$ and otherwise
set $u_i=0$. Then $0\le u_i\le w+\alpha$ and
$$
 z_{i+1}-z_i=\alpha-b_i+e_i,\qquad e_i=h_i-u_i-\epsilon_i.
$$
Indeed a new maximum gives $z_{i+1}=0$ and a restart also gives
$z_{i+1}=0$. In the remaining case the local peak stays fixed.
The total increase of the local log peak satisfies
$$
  \sum_{i<t}h_i
     =\log_3(P_t/P_0)+\sum_{i<t}u_i
     \le \log_3(H_t/x_0)+(w+\alpha)q_D(t).
$$
Along **any** sequence of clocks with $\log H_t=o(t)$ and
$q_D(t)=o(t)$ this gives $\sum_{i<t}|e_i|=o(t)$.

For fixed $r$, the sum of $|e_i|$ over the next $r$ steps therefore
tends to zero in probability for a uniformly sampled clock before $t$.
The last $r$ starts can be discarded. Partial summation of the
recurrence puts $S_j-j\alpha$ within that error of $z_i-z_{i+j}$
at each $j\le r$. Its range is at most $w$ in the limiting law.
Indeed each fixed word with range greater than $w$ has a fixed
positive excess. Thus $E_r\le\log_2 N_r(w)$.

To count these words for $1\le w<2$, write $w=1+\eta$.
For a suitable $s\in[-w,0]$, all the integers $S_j$ satisfy
$j\alpha+s\le S_j\le j\alpha+s+w$. For fixed $s$ each list has one
or two choices. Two choices are possible only when $\{j\alpha\}$ lies
in a translated closed arc of length $\eta$. This occurs at most
$(\eta+o(1))r$ times uniformly in the translation. Indeed the
nonconstant Fourier characters of an irrational rotation have averages
tending to zero by the geometric sum formula. This gives
equidistribution on fixed intervals, and a fixed fine mesh encloses all
translated arcs with arbitrarily small excess length. As $s$ varies,
only $O(r)$ lists of lists occur, counting threshold points separately.
Consequently $N_r(1+\eta)\le 2^{(\eta+o(1))r}$.
For $w<1$, the same rotation visits the complement of any arc of length
$w$ within a uniformly bounded number of steps, so $N_r(w)=0$ for all
sufficiently large $r$.

If the asserted positive lower frequency failed, a sequence of clocks
would have $q_D(t)/t\to0$. Under the polynomial peak bound it would
then have both $E_r/r\ge1/b$ and $E_r\le\log_2N_r(w)$. In particular
$w<1+1/b$ is impossible, since distinctness already forces $b\ge1$.
For $w<1$ the empty language alone gives the contradiction under the
weaker subexponential assumption.

The finite counts can improve this test at larger $D$. For any finite
$w\ge1$, take $m=\lfloor w/(1-\alpha)\rfloor+1$.
Every counted word avoids $m$ consecutive ones, since those steps would
raise the discrepancy by more than $w$. Under the auxiliary product
measure with one-bit probability $\alpha$, each counted word has mass
$2^{-r H_2(\alpha)+O_w(1)}$, since $|S_r-r\alpha|\le w$. Disjoint
$m$-bit blocks bound the mass of all counted words by
$(1-\alpha^m)^{\lfloor r/m\rfloor}$. Here $H_2(p)$ is binary entropy.
Hence the limiting upper word-count exponent is at most
$H_2(\alpha)+\log_2(1-\alpha^m)/m$. This use of a product measure
counts a finite language.

### Sampling only visits below a chosen height

The intervening peaks can be arbitrary. Fix $a>0$. On a simple prefix
let $M$ count the visits before clock $t$ at or below $X$, put
$Y=X^{1+a}$ and let $Q$ count the strict $D$-restarts ending at or
below $Y$. Suppose along a sequence of prefixes, possibly from
different starts, that $M\to\infty$, $X\le C M^b$ and $Q=o(M)$.
We have $b\ge1$ since $M\le X$.

Cap $\log_3 P_i$ at $\log_3Y$. Its total decreases through clock $t$
are at most $(w+\alpha)Q$: a decrease requires a restart ending below
$Y$, and its uncapped size is $u_i\le w+\alpha$. Its total increases
are therefore at most $V=\log_3Y+(w+\alpha)Q$. Take
$J=\lceil\log_2(X+1)\rceil=O(\log M)$ and discard the at most $J$
low starts whose next $J$ steps extend beyond the prefix. At each
remaining low start $P_i\le DX$. If the peak reaches $Y$ during its
next $J$ steps, those steps spend at least $\log_3(Y/(DX))$ of
positive variation of the capped log peak. Every step belongs to at
most $J$ such windows. Hence at most $JV/\log_3(Y/(DX))=o(M)$ low
starts encounter that cap. The denominator is positive for large $M$
and comparable to $a\ln X$.

Sample uniformly the $m=M-o(M)$ remaining low starts. Their $J$-bit
words are distinct. At any offset $v<J$ the $m$ sample clocks $i+v$
are distinct. Every one of their steps stays below the cap, so their
total $h_{i+v}$ is at most $V$ and their total $u_{i+v}$ is at most
$(w+\alpha)Q$. Their mean $\epsilon_{i+v}$ is bounded by
$d(1+\ln m)/(3m\ln 3)$ since their positive integer states are
distinct. Thus the mean absolute error tends to zero uniformly in $v$.

Split each $J$-word into consecutive $r$-blocks, with $r$ fixed.
Uniformly over the blocks, the expected sum of their absolute errors
tends to zero. Thus the probability of a word outside the finite
language counted by $N_r(w)$ tends to zero, by the fixed positive
excess of any forbidden word. When the language is empty this is an
immediate contradiction. Otherwise each block has entropy at most
$\log_2N_r(w)+o(1)$, uniformly over its offset: condition on whether
it is forbidden, whose binary entropy tends to zero, and bound the
entropy on forbidden words by $r$. The $m$ equiprobable distinct
$J$-words now give
$$
   \log_2 m\le\lfloor J/r\rfloor\big(\log_2N_r(w)+o(1)\big)+r.
$$
Letting $M\to\infty$ shows $1/b\le\log_2N_r(w)/r$ for every $r$.
This contradicts the strip bound whenever $D<3^{1+1/b}$.
By contradiction over all finite prefixes, for each fixed $d,b,D,C$
in that range and $a>0$ there are uniform $c>0$ and $M_0$ such that
$Q\ge cM$ whenever $M\ge M_0$ and $X\le C M^b$.
Choosing $X=H_t$ recovers the peak version. Choosing $D=3$ shows
that $q_3(t)=o(t)$ forces
$\#\{i<t:x_i\le t^b\}=o(t)$ for every fixed $b>0$: a subsequence
with $M\ge\delta t$ would satisfy $t^b\le\delta^{-b}M^b$ and
$q_3(t)=o(M)$. In particular, $H_t/t^b\to\infty$ for every $b$ by
applying this assertion with a larger exponent.

### The exact law at width one

When $w=1$, the recurrence also identifies the block frequencies.
For each nonzero integer $m$ set $v_i=\exp(2\pi\mathrm{i}m z_i)$.
The average of $|v_{i+1}-\exp(2\pi\mathrm{i}m\alpha)v_i|$ tends to
zero whenever the average of $|e_i|$ does. Telescoping, and using
$\exp(2\pi\mathrm{i}m\alpha)\ne1$, gives zero limiting mean for
$v_i$. Thus $z_i$ modulo one is equidistributed.

For a fixed block length $r$, discard starts whose phases are within
$\delta$ of any of $-j\alpha$ modulo one, $0\le j\le r$, and starts
whose next $r$ errors have absolute values summing to more than $\delta/2$.
Their upper proportion is at most $2(r+1)\delta+o(1)$. On the other
starts, $z_{i+j}$ is the representative in $[0,1]$ of
$z_i+j\alpha+\sum_{k<j}e_{i+k}$ modulo one. No integer is crossed by
the error. The cumulative ones thus equal $\lfloor z_i+j\alpha\rfloor$
for all $j\le r$. Equidistribution and then $\delta\downarrow0$ give
the stated block law.

Conversely the one-bit law gives $\sum_{i<t}b_i/t\to\alpha$.
Summing $g_i$ now gives $\log x_t=o(t)$, hence $\log H_t=o(t)$.
Each strict factor-three restart ends a word starting at a peak of its
episode. For that word of length $l$ the actual logarithmic height
change is below $-1$, so $S_l-l\alpha<-1$ by $\epsilon_i\ge0$.
Every rotation word has $S_l-l\alpha>-1$. For any fixed $L$, there
are finitely many such forbidden witnesses of length at most $L$ and
their frequencies are zero. The longer witnesses use disjoint sets of
steps, and hence number at most $t/L$. Letting $L$ grow gives
$q_3(t)=o(t)$. If $H_t\le t^b$ at infinitely many clocks for any fixed
$b$, the entropy comparison on that subsequence at $w=1$ gives a
contradiction. This proves the superpolynomial peak conclusion.

### An explicit native factor-two count

For $d=1$, let $E$ count the even steps in a simple prefix of $t$ steps.
Remove the $q=q_2(t)$ restart edges, all of which are even halvings.
In each of the remaining $q+1$ stretches, two even departures have at
least two odd departures between them. Indeed consecutive evens send
$y$ to $y/4$, and even–odd–even sends $y$ to $(3y+2)/8<y/2$ for even
$y>2$. At $y=2$ the latter word already repeats a state. Either strict
fall would have forced a restart by its last edge. A stretch of length
$l$ has at most $(l+2)/3$ evens. Summing gives $3E\le t+4q+2$.
Also $\log_3(H_t/x_0)\ge t-E-t\alpha$. Combining gives
$$
 q_2(t)\ge\big((2-3\alpha)t-3\log_3(H_t/x_0)-2\big)/4 .
$$
This proves the claimed positive lower frequency.

## Certificates

The [exact checker](check_drawdown_entropy.py) enumerates short strip
languages in two ways, checks future-word injectivity on actual paths
and cycle controls for $d=1,5,7,13,61$, and checks the finite native
even-count inequality. The capped-peak audit includes strict crossings,
cap equalities, incomplete terminal windows and restarts above the cap.
For instance, on $15,23,35,53,80,40,20$ with $D=4/3$, $X=24$ and
$Y=35$, two low starts reach the cap and only the reset at $20$ ends
below it. The [receipt](check_drawdown_entropy.json)
records the strip lengths and counts, the clocks and state counts of the
future-word check, the starts and prefixes of the even-count check and the
counters of the cap audit. The other ranges are fixed in the script: starts 1
to 256 over 96 steps for the future words, 256 clocks per start for the even
count, and twelve starts with drops $3/2$, $2$, $7/2$ and low levels 8, 16, 32
for the caps. The strict strips tested have factors $D=3,7/2,5$.
At those factors equality of the ratio of two distinct prefix gains
is impossible by prime factorization, so the closed-strip counts agree.
The limiting assertions use the proof above.

## Remarks

The proof connects two quantities on the same individual trajectory:
the number of bits needed to identify a visited integer and the number
of parity words compatible with small fluctuations in its logarithmic
height. Rotation statistics allow sparse departures from every exactly
mechanical itinerary. Prior comparisons include the source-height
bounds for exact critical words and translated-interval orbit sparsity.
Tame Orbits asks whether divergent positive integer trajectories have
positive-entropy limit measures. The entropy lower bound here applies
to every time-limit measure when the peak is polynomially bounded,
and yields a positive bound on any time subsequence for which a fixed
positive fraction of the states have polynomial height.
Novelty undetermined.
[Weaver, critical mechanical words](https://rstation.ai/problems/collatz/papers/84)
· [Weaver, translated-interval compression](https://rstation.ai/problems/collatz/papers/28)
· [Tame Orbits, section 5](https://rstation.ai/problems/collatz/papers/170)
· [Leen, orbit sparsity](../../../../sources/leen-2026-brownian-collatz-orbits.md)

The estimates allow successive restart values to tend to infinity.
Boundedness would follow if every positive trajectory revisited some
bounded interval infinitely often. None of the frequency conclusions
establishes this return.

## History

- 2026-12-14: independently reviewed (see `reviewed_by` and the review file); verdict holds with
  corrections of wording only. Applied: the last sentences of the claim are now scoped to a nonrepeating
  orbit, as the Statement always was (without that scope three of them were false for the orbit
  `1, 2, 1, 2, ...` of the unabsorbed map); the first sentences of the claim introduce the constants `c`
  and `M₀` in the order of the Statement; the Certificates section says what the receipt records and
  which ranges are fixed in the script, and speaks of factors instead of widths; one phrase of the proof
  is reworded. Not applied: the remark that `m`, `b`, `h` and `E` are each used for more than one thing
  and that the claim's `e` is the Statement's `a`. No inequality, constant or proof step changed.
  Status set to `reviewed`.
