---
id: fixed-moduli-do-not-control-late-rebounds
kind: result
title: Fixed congruences and descent estimates allow a common high rebound
status: written
claim: >
  For each prescribed modulus and finite collection of native trajectories
  there is a map preserving them, every even step, the two trajectory
  approximations, the reciprocal pre-entry sparse-set estimate and all four
  explicit Lau bounds. Its odd outputs agree with 3n+1 eventually modulo
  every fixed integer and have ratio tending to one to 3n+1. On the
  original stopped reciprocal sample a common high site has positive lower
  mass at every strictly supercritical logarithmic post-entry clock and at
  the square-logarithmic clock. This is an obstruction for those inputs.
authors:
  - OpenAI Codex research sessions (GPT-6, directed by Santiago Armstrong)
created: 2026-12-08
depends_on: [sparse-edits-realize-the-post-descent-clock-bound, power-sparse-sets-are-avoided-through-first-descent]
assumes: [tao-2019-almost-all, inselmann-2024-shortcut-trajectory-approximation, lau-2026-all-cutoff-predecessor-density]
certificates: [check_residues.py]
evidence: [check_residues.json]
tags: [convergence, occupation, first-passage, perturbation, congruences]
---

# Fixed congruences and descent estimates allow a common high rebound

## Statement

Let $C$ be ordinary positive Collatz. Fix an integer $M\ge1$ and a finite set
of positive starting integers. There exists a map $F$ agreeing with $C$ along
their entire native trajectories and modulo $M$ at every input. It halves every
even integer and takes every odd $n$ to a positive even integer at most $3n+1$.
It differs from $C$ at most $O(\ln(2U))$ times through $U$. Moreover
$F(n)/C(n)\to1$, and for every fixed integer $m\ge1$ there is a threshold
beyond which $F(n)\equiv C(n)\pmod m$. The threshold may depend on $m$.

The map has the two-sided power-saving trajectory estimates in the ordinary
and shortcut clocks, the reciprocal sparse-set avoidance estimate through
first descent, and all four Lau predecessor bounds with their original
constants and cutoffs. The estimates are specified below.

Use the original integer sample $n\in[X,X^{1.001}]$ with weights proportional
to $1/n$. Stop at the first 1, first repeat or $8\lceil\log_2 n\rceil$
ordinary steps, including the endpoint. Put $Y=\lfloor(\log_2 X)/2\rfloor$
and $R=\lfloor Y^\beta\rfloor$, $0<\beta<1$. Watch at most $K$ more ordinary
steps from the first physical site at most $R$. Keep all sources in the
denominator, including those stopping before entry. Put
$\mu=3/\ln(4/3)$ and $h=2/\ln(3/2)$. The **same** map $F$ has, for each
fixed $c>\beta\mu+h$, a site $y_Y\ge Y$ visited in this window by a fraction
with positive lower limit at $K=\lfloor c\ln Y\rfloor$. The conclusion also
holds at $K=\lceil(\ln Y)^2\rceil$.

## Proof

### Native paths with prescribed residues and spacing

We construct an increasing sequence of odd integers $w_i$, indexed from zero,
and replace each departure by $F(w_i)=2w_{i+1}$. The ratio
$w_{i+1}/w_i$ will tend to $3/2$ from below. Every $w_i$ will have a
known native path to 1 that contains no other selected site.

At stage $k\ge1$ choose integers $A_k,d_k\to\infty$ nondecreasing and positive,
and nested moduli $s_k$ prime to six, with $s_k\mid s_{k+1}$. Arrange that
$2^{A_1}3^{d_1}s_1$ is divisible by $M$ and that every integer prime
to six eventually divides $s_k$ (use the corresponding part of a factorial).
Suppress the subscript $k$ in the formulas for one stage.

Choose $P$ a positive multiple of the orders of 2 modulo $3^{A+d+2}$ and
$s$, treating orders modulo one as one. For an integer $m$ to be fixed below put
\[
 h_m=1+3^m,\qquad v_0=(2^{h_m}-1)/3,\qquad
 v_r+1=(2/3)^r(v_0+1).
\]
For each of finitely many $r\ge0$ and each integer $j\ge1$ define
\[
 z=(2^{1+Pj}v_r-1)/3,\qquad w+1=(2/3)^A(z+1).
\]
The candidate integers at this stage are these $w$. Write $q=2/3$.
In fact $w=q^{A+1}v_r\,2^{Pj}+q^{A+1}-1$. Their logarithms therefore
approach the arithmetic progressions with phases $\ln(q^{A+1}v_r)$ and
period $P\ln2$ as $j$ grows.

Here is how we arrange the phases and residues simultaneously. For an
index $i$ restrict $r$ to the class $-i-A-1$ modulo the order of $3/2$
in the units modulo $s$ (use period one for $s=1$). On each such class,
$r\ln(2/3)$ is dense modulo $P\ln2$, since a rational relation would
equate a nonzero power of three to a power of two. For any prescribed
$\eta>0$, finitely many $r$ in **each** class suffice to leave gaps
smaller than $\eta/4$ on that circle. Now choose $m$ distinct from all
previous stage parameters, large enough that
$m\ge \max r+A+d+2$. We may take $m$ arbitrarily large below. For these
finitely many $r$, $\ln v_r=\ln(v_0+1)+r\ln q+o(1)$ as $m$ grows.
The added phase is common. By enlarging $m$ and then the height threshold,
each permitted class supplies a candidate in every open log-height interval
of length $\eta$ above that threshold. The strict gap margin absorbs the
perturbations of both endpoints, including at period boundaries.

We impose one more condition when choosing $m$. If
$o=\operatorname{ord}_s(2)=3^u b$, $3\nmid b$, take $m\ge u$ divisible by
$\operatorname{ord}_b(3)$, treating modulus one as unrestricted. Then
$3^m$ is zero modulo $3^u$ and one modulo $b$. Consequently $v_0+1$
has a well-defined residue $B_s$ independent of such $m$ modulo $s$.
For $s\mid s'$ these residues are compatible, since the order of 2
modulo $s$ divides its order modulo $s'$. The definitions give, at index $i$,
\[
        w+1\equiv q^{A+1+r}(v_0+1)
                 \equiv (3/2)^i B_s\pmod s .
\]
All fractions here have invertible denominators modulo $s$.

For exact divisibility at 2 and 3, $v_0+1=2(2^{3^m}+1)/3$ has 2-adic
valuation one and 3-adic valuation $m$. The latter follows by iterating
$x^3+1=(x+1)(x^2-x+1)$ from $x=2$, since $x\equiv-1\bmod3$ makes
the second factor $3\bmod9$. Thus $v_r$ is odd and $v_3(v_r+1)=m-r$.
The congruence $2^{Pj}\equiv1\bmod3^{A+d+2}$ now gives
$3^{A+d}\mid z+1$. Also $v_2(z+1)=1$. Every candidate is an odd integer
congruent to $-1$ modulo $2^A3^d$.

The full native odd-to-odd valuation word from a candidate to 1 is
\[
     \underbrace{1,\ldots,1}_{A},\quad 1+Pj,\quad
     \underbrace{1,\ldots,1}_{r},\quad h_m .
\]
Indeed a valuation-one step multiplies the shifted state $x+1$ by $3/2$.
These runs lead successively to $z$ and $v_0$, with the intervening long
halving chain from $3z+1$ to $v_r$. All these odd sites are $2\bmod3$
until 1, by the divisibility margins above. The two displayed large exponents
are both greater than one. If one candidate were a strict native descendant
of another before 1, its valuation word would be a proper suffix with both
large exponents. Its final exponent forces the identical stage $m$, hence the
identical initial run length $A$. No proper suffix retaining both large
exponents has that initial run length. The native cycle of 1 contains no
candidate. This also proves nonincidence across stages.

### Choosing one trajectory for all precisions

Fix $\eta_k>0$ decreasing to zero with $2\eta_1<\ln(3/2)$. Choose strictly
increasing stage thresholds $D_k\to\infty$ large enough for the interval
property with $\eta_k$ for every class, and such that for $w\ge D_k$,
$v_0(k)\le w^{1/k}$ and $A_k+1\le(\ln w)/k$. Start with a stage-one
candidate of index zero above $D_1$. Given $w_i$, let $k$ be the largest
stage with $D_k\le w_i$. Choose a candidate in the class for index $i+1$
at stage $k$ in the open interval
\[
      ( (3/2)e^{-2\eta_k}w_i,\ (3/2)e^{-\eta_k}w_i ).
\]
Its log width is $\eta_k$. The selected heights grow at least geometrically.
Hence the stage numbers increase to infinity, the ratios converge to $3/2$,
and $\ln w_i/i\to\ln(3/2)$. For each prime power dividing $2^{A_k}3^{d_k}s_k$,
a pair of consecutive sites chosen at stages at least $k$ satisfies
$2w_{i+1}\equiv3w_i+1$ modulo that prime power. For the part prime to six
this follows by multiplying the index-$i$ residue of $w_i+1$ by $3/2$.
For the powers of two and three both shifted states vanish. This proves the
asserted global and eventual congruences. The strict upper ratio gives
$F(w_i)<3w_i+1$ and the limit gives $F(w_i)/(3w_i+1)\to1$.

Each prescribed native path can visit at most one selected odd site, by
nonincidence. Retain only a tail beyond these finitely many sites and define
$F$ using that tail. It preserves the prescribed native paths even if some
have unknown forward behavior. For a supplied finite transcript one may just
start above its largest value. Tail removal preserves every congruence just
proved. Denote the first retained site by $w_*$.

### Transferring the statistical estimates

Before the first physical landing at or below $L$, a discrepancy requires a
native visit to the selected set. It has at most $O(\ln(2U))$ sites through
$U$. Apply the native sparse-set estimate to its union with any set of
count $O(U^{1-\alpha})$, $\alpha>0$. This gives the same polylogarithmic
bound for nonentry or a pre-entry visit to the test set under $F$, for the
original reciprocal sources with $X\ge2L$. Both paths include the same
ordinary steps through the landing whenever no discrepancy occurs.
[Tao-based reciprocal estimate](../power-sparse-sets-are-avoided-through-first-descent.md)

For the ordinary and shortcut clocks write respectively $\nu=3/\ln(4/3)$
and $\nu=2/\ln(4/3)$. From each selected $w$ its **native** path reaches
1 within $(1/\ln2+o(1))\ln w$ steps in either clock. Reaching $v_r$
takes $2A+1+(1+Pj)$ ordinary steps, where
$1+Pj=\log_2((3z+1)/v_r)\le \log_2 w+O(A+1)$. Reaching 1 from there
costs another $2r+1+h_m$. Since $v_r+1=(2/3)^r(v_0+1)\ge2$ and
$h_m=\log_2(3v_0+1)$, this costs $O(\ln(v_0+1))$. The stage
thresholds give the claim, and the shortcut clock is shorter. Fix $a$
strictly between $1/\ln2$ and the smaller $\nu$. The native passage to 1
then takes at most $a\ln w+O(1)$ on both clocks.

Take a native start $n$ satisfying the two-sided Inselmann estimate with
tolerance $\theta>0$. Up to $J=\lfloor\nu\ln n\rfloor$ its native log
height at time $t$ differs from $\ln n-t/\nu$ by at most $\theta\ln n$.
If its first edit is at $w$ at time $t\le J$, follow the native path
from $w$ to 1. If it ends within $J$, comparing the upper
envelope at $t$ with the lower one at its end gives
\[
 (1-a/\nu)\ln w\le 2\theta\ln n+O(1).
\]
If the passage ends later, its length exceeds $J-t$, which by the upper
envelope at $t$ is at least $\nu(\ln w-\theta\ln n)-1$.
In both cases $\ln w=O(\theta\ln n+1)$. The lower envelope at $t$ gives
$J-t\le\nu(\ln w+\theta\ln n)$. Thereafter $F$ grows at most fourfold per
step, so every remaining modified log height is $O(\theta\ln n+1)$.
The upper envelope with tolerance $\epsilon$ is everywhere at least
$\epsilon\ln n$ on this log scale. From $t$ on the lower envelope is
at most $\ln w-(\epsilon-\theta)\ln n$. Taking $\theta$ small compared
to $\epsilon$ proves the modified bounds using positivity. For each
$\epsilon>0$ the native exceptional count through $U$ is
$O_\epsilon(U^{1-\delta_\epsilon})$ for some $\delta_\epsilon>0$.
The two-step bound $F^2(x)+2\le(3/2)(x+2)$ also holds, since odd outputs
are even and never larger than the native ones, and every even step agrees.
[Inselmann, Theorems 2.18 and 3.7](https://arxiv.org/html/2402.03276v3)

### All cutoffs and the common high site

Put $H=2^{2^{2^{163}}}$ and $\kappa=25/11$. Given $t=2^bv$ prime to
three with $v$ odd, choose $e\in[b+6,b+11]$ with $2^ev\equiv4\bmod9$,
using the six distinct powers of 2 modulo 9. Then $s=(2^ev-1)/3$ is odd,
$s\equiv1\bmod3$, and $21\le s/t<683$. A native path reaching $s>1$
cannot have previously departed a selected site, by its native odd future.
From $s$, the unchanged steps to $t$ and to $v$ cost at most 12 ordinary
steps and one odd step respectively. These are covered by $10.46\ln(s/t)$
and $3.4881\ln(s/t)$.

Set $B=N/(Ht^\kappa)$ and take $B\ge1$. For $N\ge Hs$ the unrounded
native shell estimate supplies at least $N/[2^{212}(Ps)^\kappa]$ odd
starts below $N$ reaching $s$ within both Lau clocks, for a fixed
$P\ge2^{100}$ with $H\ge2^{212}P^3$. The count is at least
$B P^{3-\kappa}/683^\kappa>B$, since $3-\kappa=8/11$ and
$683^\kappa<2^{23}$. The extra steps after $s$ fit both clocks after
adding before taking floors. For $N<Hs$ we have $Ht\le N$ and $B<683$.
In each of the first 683 blocks of six positive exponents choose the unique
$\ell$ with $2^\ell s\equiv4\bmod9$. The distinct odd $n_\ell=(2^\ell s-1)/3$
are $1\bmod3$, below $2^{4109}t<Ht$, and unchanged through $s$ and $t$.
Since $n_\ell/t>4\cdot2^\ell$, the $\ell+13$ ordinary and two odd steps
fit both budgets. Thus for every $N$ at least $\lfloor B\rfloor$ odd
starts below $N$ reach $t$ in $\lfloor10.46\ln(n/t)\rfloor_+$ ordinary
steps and its odd part in $\lfloor3.4881\ln(n/t)\rfloor_+$ odd steps,
with natural floors. The other three bounds follow by specialization.
[Pinned statements and proof inputs](../../../../sources/lau-2026-all-cutoff-predecessor-density/README.md) ·
[Unrounded shell estimate](../sparse-edits-realize-the-post-descent-clock-bound/README.md)

Finally, native fast odd predecessors of the fixed site $w_*$ have positive
lower weight in every sufficiently large reciprocal window. Their prefix
count is at least $dU-O(1)$ for fixed $d>0$, giving unnormalized window
weight at least $d\ln(X^{1.001}/X)-O(1)$ by partial summation.
All agree through their first $w_*$. No other retained site could occur
earlier. No even double of a later site could occur either, as its next
step would visit that site. These prefixes have no repeat or 1 before
$w_*$, and their common modified suffix introduces only new sites.

For any fixed $\theta>0$ sufficiently small, the native block estimate
gives the time from first $R$-landing to $w_*$ at most
$\mu\ln R/(1-\theta)+O(1)$ on a positive fraction of the original sample.
Specifically, take $W\ge w_*$ fixed so large that pre-$W$ encounters with
the exceptional sites for the ordinary trajectory estimate cost less than
half the fast predecessor fraction. Successive blocks from a site $u>W$
last up to $\lfloor\mu\ln u\rfloor$ and end with log height at most
$\theta\ln u$, or cross $W$ first. Their durations sum to the stated
bound. Among sites at most $W$ whose native trajectories reach $w_*$, the
maximum remaining first-hit time is finite.
[Native block estimate](../sparse-edits-realize-the-post-descent-clock-bound/README.md)

The first retained odd site at least $Y$ lies $(h+o(1))\ln Y$ ordinary
steps after $w_*$, by $\ln w_i/i\to\ln(3/2)$ and two steps per selected
edge. It is the same integer for the entire cohort. Choosing $\theta$
small places it inside any specified $c\ln Y$ as above. The native fast
prefix to $w_*$ costs at most $10.46\ln(n/w_*)$ ordinary steps. Even
adding $\lceil(\ln Y)^2\rceil$ fits the original deadline for large $X$
since $10.46<8/\ln2$. This proves both lower bounds.

## Certificates

The [checker](check_residues.py) tests 112 residue identities on sixteen
candidates, including three transitions between stages and a zero residue
$B_{19}$. It separately follows three native valuation words to 1 on
integers constructed exactly. The [receipt](check_residues.json) records
the parameters and words. The density of admissible heights and the
choice of an infinite trajectory follow from the proof.

## Remarks

These edits have unbounded absolute size. Indeed a uniform additive
bound and eventual agreement modulo any larger integer would force
eventual equality. Congruence for every modulus comes with a modulus-dependent
threshold. The construction shows that descent estimates, the predecessor
counts, any finite verified collection of trajectories and these congruences
together permit persistent concentration after descent. The late upper
bound for exact positive $3n+1$ remains open. Novelty outside the
comparisons above is undetermined.
