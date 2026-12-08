---
id: successive-doublings-identify-cycle-and-escape-densities
kind: result
title: Successive doublings identify cycle and escape densities
status: written
claim: >
  For positive shortcut 3x+1, start a new climb at each first value strictly
  exceeding twice the previous base. Assuming the cited preprint inputs, the
  natural density of starts completing exactly j climbs and entering any given
  cycle C is p_C (1-w) w^j, where p_C is its basin density and w is the
  fair-parity walk's probability of crossing 2. The infinite-count atom is
  exactly the density of unbounded orbits. Any fixed k-climb test identifies
  success or the terminal cycle within n(3^k-1) shortcut steps from n.
authors:
  - OpenAI Codex research sessions (GPT-6, directed by Santiago Armstrong)
created: 2026-12-08
assumes: [leen-2026-brownian-collatz-orbits, weaver-2026-first-excursion-peaks]
certificates: [check_excursion_law.py]
evidence: [check_excursion_law.json]
tags: [convergence, shortcut, excursions, renewal, natural-density]
---

# Successive doublings identify cycle and escape densities

## Statement

Use the positive shortcut map $T(n)=n/2$ for even $n$ and $(3n+1)/2$ for odd $n$, including the cycle $1,2$. Begin at clock $t_0=0$ with base $b_0=n$. After a success define
$$
 t_{i+1}=\min\{t>t_i:T^t(n)>2b_i\},\qquad b_{i+1}=T^{t_{i+1}}(n).
$$
Stop on an empty set. Write $L(n)$ for the number of successes. A failed climb leaves a bounded positive orbit with a unique eventual cycle $C(n)$. An unbounded orbit completes infinitely many climbs. Let $p_C$ denote the natural density of the basin of a cycle $C$, and $e$ the natural density of unbounded orbits.

For independent fair bits $B_i$ define
$$
 S_t=3^{B_1+\cdots+B_t}/2^t,\qquad
 w=\Pr\{S_t>2\text{ for some }t\ge1\}.
$$
Under the stated external inputs, for every $j\ge0$ and every positive shortcut cycle $C$,
$$
 \operatorname{dens}\{L=j,\ C(n)=C\}=p_C(1-w)w^j.
 \tag{1}
$$
The other outcome, $L=\infty$, has density $e$. The joint laws on these countably many outcomes converge in total variation. Thus for each $k\ge1$,
$$
 \operatorname{dens}\{L\ge k\}=e+(1-e)w^k.
 \tag{2}
$$
More precisely, a minimal crossing word is a finite bit string whose slope first exceeds two at its last bit. For any prescribed list of $j$ such words $v_1,\ldots,v_j$, the density of starts realizing exactly this list and then failing on the way to $C$ is $p_C(1-w)2^{-\sum_i |v_i|}$.

These limits also hold on every fixed proportional interval $[AX,BX]$, $0<A<B$, optionally restricted to a fixed progression of odd modulus. Initial integers range over both parities.

Already $\{L=0,C(n)=C\}$ measures $(1-w)p_C$ by a terminating test. One fixed $k$ in (2) determines $e$ from the test's density. Alternatively, for **every** integer choice $k(X)\to\infty$, the fraction passing the $k(X)$ climbs tends to $e$. The formulas leave all physical basin densities unevaluated.

## Proof

**A decision for each finite test.** From base $b$, a climb succeeds or repeats a positive state within $2b$ steps. Before either event all states are distinct and in $[1,2b]$. A repeat reveals the cycle. A crossing must depart an odd state at most $2b-1$, so its new base satisfies $2b<b'\le3b-1$. Testing for $k$ successes or identifying the cycle on the first failure therefore takes at most $2n\sum_{i=0}^{k-1}3^i=n(3^k-1)$ shortcut steps. Infinitely many successes imply unboundedness, and after any finite number an unbounded trajectory must cross its next threshold. These assertions apply to every input without a density assumption.

**The restarted fair walk.** At each finite crossing the subsequent bits are independent fair bits. The ratios of subsequent walk heights to the crossing height therefore have the original law. Iteration gives probability $w^k$ of at least $k$ successes, with probability $(1-w)w^j$ of exactly $j$. An ordered list of minimal crossing words specifies the corresponding concatenated fair prefix; failure on the fresh suffix has probability $1-w$. Two initial ones show $w\ge1/4$. The walk $S_t$ is a positive mean-one martingale, so stopping at the first strict crossing or a fixed horizon gives $w\le1/2$ after the horizon tends to infinity.

**Which integer visits can complete a climb?** Write $m(n)=\min_{t\ge0}T^t(n)$ and let $\tau_*(n)$ be its first occurrence. Leen's minimum and arithmetic-progression theorems supply a probability law $\mu$ on the positive integers. The minimum has this same limiting law on every fixed residue class. The mass of each physical fate, bounded or unbounded, is consequently the $\mu$-mass of the minima with that fate. In particular $e+\sum_C p_C=1$. The implication for an arbitrary set of minima follows by truncating a tight law on a countable set. [Leen's preprint](../../../../sources/leen-2026-brownian-collatz-orbits.md)

For uniform starts in the given interval and odd-modulus class, Weaver's Section 8 proves the late-visit bound
$$
 \lim_{H\to\infty}\limsup_{X\to\infty}
 \Pr\{T^t(n)\ge n\text{ for some }H<t\le\tau_*(n)\}=0.
 \tag{3}
$$
The order of limits matters. For $J=\lceil(\log X)^{2/3}\rceil$, a visit at or above $n$ between $J$ and the minimum would make the centered maximal lag, divided by $\sqrt{\log n}$, exceed a positive constant times $J/\sqrt{\log X}$. Leen's shape-of-descent corollary gives tightness of that lag. From $H$ through $J$ the integer affine intercept costs at most $3^J=o(X)$ in the numerator. Thus a return to at least $n$ requires an initial word with slope greater than one. The probability of such a slope at some $t>H$ under the fair model is at most $\sum_{t>H}\rho^t$ for $\rho=(1+\sqrt3)/(2\sqrt2)<1$, by applying Markov's inequality to $\sqrt{S_t}$. The residue transfer through $J$ costs $O(2^J/X)$ on the specified progression. [Weaver's late-visit estimate and its inputs](../../../../sources/weaver-2026-first-excursion-peaks.md)

For a fixed finite list of minima with bounded forward orbits, their **entire** future trajectories have a common finite maximum. For $X$ large this maximum lies below $n$ in the sampling interval. Every successful climb exceeds $n$. Consequently the chance, on this list of minima, of missing any success by cutting the trajectory off at clock $H$ is bounded by the left-hand event in (3). This one estimate controls all the resets on a trajectory.

**Transfer of the count and its terminal cycle.** Fix $H$. The first $H$ parities identify a unique class modulo $2^H$, since each step on a specified parity branch has odd numerator slope after clearing its factor of two. Equivalently, lifting a class by $2^H$ reverses the next parity while preserving the first $H$. These words are asymptotically uniform, also after fixing an odd-modulus class by the Chinese remainder theorem. Leen's progression theorem on each refinement makes the word independent of the limiting minimum.

On any nonempty segment of such a fixed word the multiplier is $3^u/2^v$, $v\ge1$. It cannot equal $2$. The actual segment has that slope and a bounded additive term depending only on $H$, while every candidate base before clock $H$ is at least $n/2^H$. Thus for large $X$ the finite integer path and its multiplicative word give the same strict crossing decisions, recursively resetting at exactly the same clocks. No independence at the random crossing clocks of the integer map is required.

Take a finite list of bounded-orbit minima ending on $C$. The preceding comparison gives its $\mu$-mass times the fair $H$-step outcome law in the limit $X\to\infty$. Equation (3) permits $H\to\infty$. In the fair walk the number of successes is finite almost surely, so its truncated counts stabilize. Finally enlarge the list of minima, using tightness of $\mu$, to obtain (1). The infinity outcome has its exact unbounded-orbit frequency. Coordinate convergence to a probability law on a countable discrete space gives total variation convergence by truncating to a finite subset of arbitrarily large limiting mass. The identical finite-clock comparison retains the words completed by each crossing, which gives the displayed refinement for a prescribed list. This proves (2) and permits the varying test $k(X)$. Natural densities follow by taking differences of cumulative counts, or by discarding $n<\delta X$ and then sending $\delta$ to zero.

## Certificates

The [exact check](check_excursion_law.py) counts surviving fair words through 800 steps and bounds later crossings by a geometric series. Its outward-rounded intervals are
$$
 0.427369206939\le w\le0.427369207005,\qquad
 0.182644439039\le w^2\le0.182644439097 .
$$
All 32,768 words of length 15 give 4,586 with two successful climbs. Their exact completion-clock counts agree with the convolution of the two first-crossing counts. On the physical shortcut orbit of $27$, the five crossing heights are $62,161,350,890,2429$, at clocks $2,7,17,22,38$. The next climb fails in the basin of $1$. The check also labels failures in finite octaves and replays actual cycles of $3x+d$ for $d=1,5,7,13,61$. The density results for integer starts concern positive $3x+1$. [Deterministic receipt](check_excursion_law.json)

## Remarks

Weaver's Section 8 and the earlier Discussion 111 already give the peak law through the minimum and its bounded-basin applications. Weaver also sums over bounded-orbit minima to obtain the fraction of starts lying in capped cycle components. Discussion 111 gives the complementary single-crossing constant. The extra step here is the law of consecutive climbs from their **attained** crossing heights, jointly with the actual cycle on failure. Novelty beyond the cited work is undetermined. [Prior peak law and discussion](../../../../sources/weaver-2026-first-excursion-peaks.md)
