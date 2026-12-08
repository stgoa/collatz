---
id: sparse-edits-realize-the-post-descent-clock-bound
kind: result
title: A sparse change to the Collatz map realizes the post-descent clock bound
status: written
claim: >
  Changing O(log U) odd inputs through U, by at most ten in their ordinary
  outputs, gives an explicit map retaining the native power-saving
  two-sided trajectory approximations, the all-cutoff fast-predecessor bounds,
  and the reciprocal sparse-set
  avoidance estimate before first low entry. For every fixed 0<beta<1,
  the perturbed stopped reciprocal sample has a common high atom of
  positive lower mass whenever the post-entry clock is c log Y with
  c>3 beta/log(4/3)+2/log(3/2). At clock (log Y)^2 a positive-mass
  cohort observes a common sequence of distinct high sites of length
  (log Y)^2-O(log Y).
authors:
  - OpenAI Codex research sessions (GPT-6, directed by Santiago Armstrong)
created: 2026-12-08
depends_on: [power-sparse-sets-are-avoided-through-first-descent, long-rebounds-after-first-descent-are-rare]
assumes: [tao-2019-almost-all, inselmann-2024-shortcut-trajectory-approximation, lau-2026-all-cutoff-predecessor-density]
certificates: [check_sparse_changes.py]
evidence: [check_sparse_changes.json]
tags: [convergence, first-passage, counterexample, perturbation, occupation]
---

# A sparse change to the Collatz map realizes the post-descent clock bound

## Statement

Write $C(n)=3n+1$ at odd $n$ and $C(n)=n/2$ at even $n$.
Construct $C'$ as follows. Set $z_0=123$ and let $z_{j+1}$ be the
largest odd multiple of three at most $(3z_j+1)/2$. Change precisely
the following ordinary outputs, keeping all other values of $C$.
$$
             C'(85)=246,\qquad C'(z_j)=2z_{j+1}\quad(j\ge0).
$$
Every even input still halves and every odd output is even.
The shortcut $T'$ combines an odd departure with its following halving.

Use the same experiment as the [native post-descent bound](../long-rebounds-after-first-descent-are-rare/README.md).
Sample integers in $[X,X^{1001/1000}]$ with weights proportional to
$1/n$. Put $Y=\lfloor(\log_2 X)/2\rfloor$ and
$R=\lfloor Y^\beta\rfloor$, $0<\beta<1$. Stop at the first 1, first
repeat, or ordinary deadline $8\lceil\log_2 n\rceil$, including the
terminal site. The observation begins at the first physical site at
most $R$ and keeps at most $K$ further ordinary steps. A path that stops before entry contributes zero. Keep the original sample denominator.

Let $\mu=3/\ln(4/3)$ and $h=2/\ln(3/2)$. For every fixed
$c>\beta\mu+h$ there is a single $y_Y\ge Y$ whose original sample
probability of a post-entry visit under $C'$ in $K=\lfloor c\ln Y\rfloor$
steps has a positive lower limit. With $K=\lceil(\ln Y)^2\rceil$
a cohort of positive lower mass shares $K-O_{\beta}(\ln Y)$ distinct
high sites. In particular two independent sampled starts share those
sites with positive lower probability. This is a counterexample for
transferring short-window estimates to longer observations using only
the statistical estimates preserved below. The comparison concerns the trajectory estimates and predecessor counts
listed here. It gives no escaping orbit for the native map.

## Proof

### Which trajectories change

Odd multiples of three are spaced six apart. Thus
$(3/2)z_j-9/2\le z_{j+1}\le(3/2)z_j+1/2$.
It follows by induction that
$$
 (123-9)(3/2)^j+9\le z_j\le(123+1)(3/2)^j-1.
$$
The $z_j$ are strictly increasing. Only $O(\ln(2U))$ inputs at most
$U$ are listed, and the change at each is at most ten. Write
$E=\{2^r z_j:r,j\ge0\}$. It has $O((\ln(2U))^2)$ members through $U$.
A native path can visit an odd multiple of three only as its initial
odd part. Every native odd departure lands at an integer coprime to
three, and halving preserves that property. For starts outside $E$ the trajectories of
$C$ and $C'$ consequently agree through the first visit to 85, or
forever if there is no such visit. After that visit the modified path
is $246,123,2z_1,z_1,2z_2,z_2,\ldots$. These sites are all divisible
by three and are distinct.

For every cutoff $L\ge85$ the two maps therefore agree through first
entry at or below $L$ off $E$, including nonentry, in both the ordinary
and shortcut clocks. On the reciprocal window the mass lost to $E$
is $O(\ln(2X)/X)$. On a uniform octave it is
$O((\ln(2X))^2/X)$. Thus any native pre-entry sparse-set estimate
transfers with these additive errors. In particular for $X\ge2L$ the
reciprocal probability of nonentry or a prior visit to a set with
counting function $O(u^{1-\delta})$ is $O((\ln L)^{-a})$ for some
$a>0$, using the native reciprocal estimate from corrected Tao.
[Sparse-set descent, reciprocal and ordinary-clock forms](../power-sparse-sets-are-avoided-through-first-descent.md)

The perturbed map also retains Inselmann's two-sided approximation in
each of the two clocks. In the ordinary clock put $\nu=\mu$ and in
the shortcut clock put $\nu=2/\ln(4/3)$. For every $\epsilon>0$,
outside $O(U^{1-\delta_\epsilon})$ starts through $U$ the corresponding
modified iterates for $0\le j\le\lfloor\nu\ln n\rfloor$ lie between
$e^{-j/\nu}n^{1-\epsilon}$ and $e^{-j/\nu}n^{1+\epsilon}$.
Indeed take a native good start for a smaller $\epsilon'>0$ outside
$E$. If it reaches 85 in this range at $\tau$, the native lower
bound gives $\tau\ge\nu(1-\epsilon')\ln n-\nu\ln85$. After $\tau$
the desired lower bound is at most $85n^{\epsilon'-\epsilon}<1$
for large $n$. The modified orbit grows at most fourfold per clock.
Its remaining $O(1)+\nu\epsilon'\ln n$ clocks therefore give height
$O(n^{\nu\epsilon'\ln4})$. Choose $\epsilon'<\epsilon$ with
$\nu\epsilon'\ln4<\epsilon$. The desired upper envelope is at least
$n^\epsilon$ throughout. The native exceptional count and the discarded
$E$ have the stated power saving. Before $\tau$ the native estimates
apply directly. [Inselmann, Theorems 2.18 and 3.7](https://arxiv.org/html/2402.03276v3)

The deterministic two-step bound used in the native upper estimate
survives as well. At even $v$ the first step is unchanged and the
second output can only decrease. At odd $v$ the new output is even
and at most the original one, so halving it also gives no larger value.
Hence $C'^2(v)+2\le C^2(v)+2\le(3/2)(v+2)$ and
$C'(v)+2\le3(v+2)$. The native logarithmic-window proof, using just
these inequalities and the two estimates proved above, consequently
still gives vanishing mass for $c<\beta\mu+h$. The value at equality
is not determined by this comparison.

### Producing the high atom inside the stated clocks

Lau supplies a fixed positive lower density of odd starts reaching 85
under $C$ within $10.46\ln(n/85)$ ordinary clocks. They have positive
lower mass on the reciprocal windows as well. Indeed if their prefix
count satisfies $A(t)\ge d t-O(1)$, partial summation between $X$ and
$V=X^{1001/1000}$ gives reciprocal mass at least
$d\ln(V/X)-O(1)$ before dividing by $\ln(V/X)+o(1)$.
Remove the initial starts in $E$, at a loss of $o(1)$.
[Lau's fixed-target theorem](../../../../sources/lau-2026-all-cutoff-predecessor-density/README.md)

Choose $0<\eta<1$ with $\beta\mu/(1-\eta)+h<c$, then choose
$0<\epsilon'<\eta$. By the native ordinary sparse-set estimate, outside
an event of probability $O_{\epsilon'}((\ln W)^{-a})$, all sites before
the first entry at or below $W$ satisfy Inselmann's ordinary approximation
with exponent $\epsilon'$, and this entry occurs. Fix $W\ge85$ large
enough that removing this event costs less than half the preceding
positive lower mass. Enlarge $W$ also so that
$1/\mu+\epsilon'\ln s\le\eta\ln s$ for $s>W$.

The selected native paths reach $W$ by their first visit to 85. For
large $X$ their first physical $R$-entry $m$ lies in $(R/2,R]$ and
precedes the $W$-entry. Starting at $m$, apply blocks of
$\lfloor\mu\ln s\rfloor$ ordinary steps at each current block start
$s>W$, ending the process immediately on hitting $[1,W]$. A complete
block ends at $s'$ with $\ln s'\le1/\mu+\epsilon'\ln s\le\eta\ln s$.
Summing this geometric progression, including the last partial block,
bounds the $R$-to-$W$ time by $\mu\ln R/(1-\eta)$. For the finitely
many $w\le W$ whose native trajectories reach 85, their first times
to 85 have a finite maximum $M_W$. Thus every retained source reaches
85 in at most $\mu\ln R/(1-\eta)+M_W$ clocks after $R$-entry. Agreement
of the two maps through 85 transfers the whole estimate.

Define $y_Y$ to be the first site at least $Y$ on the common modified
continuation from 85. The two-sided bounds on $z_j$ give its clock
$h\ln Y+O(1)$ after 85. Within another $O(1)$ clocks **all**
subsequent sites are at least $Y$, since the odd subsequence grows
geometrically and each intervening even value is twice the next odd
one. The choice of $\eta$ places $y_Y$ within $\lfloor c\ln Y\rfloor$
clocks after entry on the whole retained cohort for large $X$.

Every source in the cohort reaches 85 before 1 or a repeat.
From 1 the native cycle is $1,4,2$, and a preceding repeat would
preclude a later first visit. After 85 all sites are new. The only
possible earlier odd multiple of three is the initial odd part, and
the exclusion of $E$ removes any collision with the new odd sites or
their even doubles. The time to 85 is at most $10.46\ln(n/85)$ from
the original start. Even adding $K+O(1)$ clocks fits the original
deadline for both windows since $K=O((\ln Y)^2)=o(\ln X)$ and
$10.46<8/\ln2$. The common increasing odd trajectory and its
distinct intervening even sites now give the stated count for the
square-logarithmic window, for which one may choose
$c=\beta\mu+h+1$.

### The four explicit Lau bounds on the perturbed map

Put $H=2^{2^{2^{163}}}$ and $\kappa=25/11$. For every integer $N\ge0$ and every positive $t$ with $3\nmid t$, at least $\lfloor N/(Ht^\kappa)\rfloor$ distinct odd integers $n<N$ under $C'$ reach $t$ within $\lfloor10.46\ln(n/t)\rfloor_+$ ordinary steps and reach the odd part of $t$ within $\lfloor3.4881\ln(n/t)\rfloor_+$ odd-to-odd steps. Here $\lfloor v\rfloor_+=\max(0,\lfloor v\rfloor)$. Restricting the targets to odd units, specializing to $t=1$, and then forgetting oddness and the second clock gives the other three public bounds. The following transfer is a mathematical consequence of the native counting proof. [Four pinned challenge statements](https://github.com/AxiomMath/CollatzPositiveDensity/blob/c2e1f71e5ac8f54292d633cda70d23853c4e2c42/Challenge/Basic.lean#L24-L79)

The upstream proof has extra witnesses before its final rounding. With $P=2^{5\cdot3^q}$ for its fixed conductor $q\ge352$, it proves $H\ge 2^{212}P^3$. For a native target $s$ prime to three and $N\ge Hs$, its good seed $M$ satisfies $M<Ps$. Taking $Z=N/32$, its count before weakening the exponent is $2^{-207}M^{-\kappa}Z$. Hence there are at least $N/[2^{212}(Ps)^\kappa]$ distinct odd starts in $[N/32,N)$ satisfying both native clocks for $s$. [Tower and seed inequalities](https://github.com/AxiomMath/CollatzPositiveDensity/blob/c2e1f71e5ac8f54292d633cda70d23853c4e2c42/CollatzPosDens/Main/MnInternal.lean#L117-L153) · [Unrounded count, source interval and both clocks](https://github.com/AxiomMath/CollatzPositiveDensity/blob/c2e1f71e5ac8f54292d633cda70d23853c4e2c42/CollatzPosDens/Main/MnInternal.lean#L179-L236)

Write $B=N/(Ht^\kappa)$ and assume $B\ge1$, since otherwise the required count is zero. If $t$ is a power of two at most $256$, put $s=5461=(2^{14}-1)/3$. Otherwise put $s=t$. In both cases $3\nmid s$ and $s/t\le5461$. First suppose $N\ge Hs$. The count just obtained is at least

$$B\,P^{3-\kappa}(t/s)^\kappa\ \ge\ 11B.$$

Indeed $P\ge2^{100}$, $3-\kappa=8/11$, and $5461^\kappa<2^{39}$. Discard those starts equal to a planted $z_j$. There are at most ten in the source interval because $z_{j+1}\ge(3z_j-9)/2>(29/20)z_j$ and $(29/20)^2>2$. At least $11B-10\ge B$ witnesses remain.

On each remaining path a native odd multiple of three can occur only at the initial odd site. The strict native future of $85$ consists precisely of the powers of two at most $256$. If $s=t$, the orbit therefore reaches $t$ without using the changed departure at $85$, including when $t=85$ itself. From an even $t$, halving takes it to its odd part without any intervening odd departure. Thus the first ordinary hit of $t$ and the first odd-clock hit of its odd part retain their native times. If $s=5461$, the same argument gives both native clocks to $s$. The additional path $s\to2^{14}\to\cdots\to1$ avoids all edited departures. It reaches every indicated $t$ in at most 15 more ordinary steps and reaches $1$ in one more odd-to-odd step. Since $s/t\ge5461/256>16$, these additions are respectively below $10.46\ln(s/t)$ and $3.4881\ln(s/t)$. Adding the clock bounds before taking the natural floors gives both asserted budgets.

It remains to consider $B\ge1$ and $N<Hs$. Here $N\ge Ht^\kappa\ge Ht$, so $s\ne t$ and the target is a power of two at most $256$, and $B<5461$. Take the 5461 distinct odd starts

$$n_e=(2^e\cdot5461-1)/3,\qquad e=6,12,\ldots,6\cdot5461.$$

They are integers congruent to $2\pmod3$ because $5461\equiv7\pmod9$ and $2^6\equiv1\pmod9$. They are smaller than $2^{32780}<H\le N$. Each takes $e+1$ ordinary steps to $5461$ and then uses the displayed power-of-two path, with no edited departure. It reaches $t$ in at most $e+16$ ordinary steps and reaches $1$ in two odd-to-odd steps. The bound $n_e/t\ge 2^e\cdot5461/(4t)>5\cdot2^e$ gives $10.46\ln(n_e/t)>e+16$ and $3.4881\ln(n_e/t)>2$ for $e\ge6$. This supplies the required finite count at every remaining cutoff.

## Certificates

The [finite checker](check_sparse_changes.py) compares the ordinary maps below
$2^{17}$, checks the number of exceptional odd starts in every source interval
$[N/32,N)$ through that cutoff and checks the 5,461 explicit predecessors.
At $Y=16384$ and $R=128$, two different starts in the original reciprocal
window have first landings 85 and 113. Under the modified map both visit
20430, at ordinary clocks 23 and 26 after their respective landings.
Their native continuations both reach 1. The [receipt](check_sparse_changes.json)
records the two original deadlines and all stopping decisions for these examples.

## What the exact odd step adds

The planted trajectory from 85 first reaches height $Y$ in $h\ln Y+O(1)$
steps. The native map already rules out this bounded timing error from
any fixed positive seed. More precisely, if $b$ is a fixed odd seed and
$\tau_b(Y)$ is the first ordinary visit to $[Y,\infty)$, possibly infinite, then

$$
 \tau_b(Y)\ \ge\ h\ln Y+
 \frac{3}{\ln(\log_2 3)}\ln\ln Y-O_b(1).
$$

For a finite first crossing with $Y>3b+1$, write $x$ for its odd predecessor.
Then $x+1\ge(Y+2)/3$. Between $b$ and $x$, let $d$ count odd departures
followed by at least two halvings before the next odd site. Each costs at
least three ordinary steps and decreases or preserves the odd value.
On a run of $r$ other odd departures from $u$, the shifted value
$u+1$ grows by $(3/2)^r$, and $2^r$ divides $u+1$. Over one such run,
the logarithm of the shifted value therefore grows by a factor of at most
$\log_2 3$. There are at most $d+1$ runs, so
$\ln(x+1)\le(\log_2 3)^{d+1}\ln(b+1)$.
The runs together need at least $h\ln((x+1)/(b+1))$ ordinary steps.
Adding the $3d$ other steps and the final departure proves the estimate.
An even fixed seed can first be stripped of its initial powers of two.

This arithmetic delay still permits a fixed seed to reach height $Y$
within a constant times $\ln Y$, well inside the proposed square-logarithmic
window. The open target is an estimate for the actual weight of those
longer native rebounds. For the underlying run argument and related
stronger bounds on the number of exceptional steps, see the
[prior least-source analysis](../finite-ternary-transfer-detects-the-least-hitting-source/README.md).
Novelty of the present sparse-map construction outside the notebook is undetermined.
