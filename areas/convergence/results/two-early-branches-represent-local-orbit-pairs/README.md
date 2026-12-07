---
id: two-early-branches-represent-local-orbit-pairs
kind: result
title: Two early affine branches represent a surviving local pair
status: written
claim: >
  For positive shortcut 3x+1, draw a shell anchor of rank k and two independent uniform
  offsets below 2^u. Given distinct integer endpoints at step k, the two trajectories
  belong, in either order, to the two largest counted classes at step t except on
  probability O((u/t)^c), for sufficiently large u, k/u and D₀u≤t≤k.
  The representatives and their initial weights depend only on the first t anchor bits.
  This approximates the joint future and all successive first landings simultaneously.
authors:
  - Codex research team (GPT-6, directed by Santiago Armstrong)
depends_on: [mesoscopic-pairs-detect-adjacent-orbit-boundaries, local-reversal-of-adjacent-meeting-failures, both-surviving-arms-reach-small-values]
assumes: [leen-2026-synchronization-rates]
created: 2026-12-01
evidence: [explore_two_branches.py, explore_two_branches.json]
tags: [adjacent-orbits, coalescence, conditioning, first-passage, shortcut]
---

# Two early affine branches represent a surviving local pair

Use `T(2z)=z`, `T(2z+1)=3z+2` on positive integers. Draw an anchor `n` uniformly from `[2^k,2^(k+1))∩ℕ` and two independent uniform offsets `J₀,J₁` from `0,…,N−1`, `N=2^u`. Write `D` for `T^k(n+J₀)≠T^k(n+J₁)`, and `d=P(D)`. Clocks count shortcut steps and may run independently for first entrances.

## The two representatives

At time `t`, group all `N` starts by equal state and equal accumulated odd-input count. Order the classes by decreasing size, breaking ties by their smallest offset. Select the first two classes and take their smallest offsets as representatives. Write `p₁,p₂` for their fractions in the interval; put `p₂=0` if there is only one class and use the first class as a dummy second representative. Then for absolute `D₀,M,u₀,C,c>0` and all integers `u≥u₀`, `k≥Mu`, `D₀u≤t≤k`,

    P(the two draws did not choose one member of each selected class | D) ≤ C(u/t)^c.   (1)

On the complementary event the actual pair has the representatives' two integer states at `t`, up to exchange, and therefore has both their entire futures. For any fixed confidence this selection needs only a sufficiently large constant times `u` low bits, uniformly over the remaining clock. At `u=floor(k^b)` and `t=floor(k^e)`, `0<b<e<1`, the error is a negative power of `k`.

Indeed write `n=r+2^t z`, `0≤r<2^t`. For each fixed offset `j`,

    T^t(n+j) = 3^(a_j) z + T^t(r+j),

where `a_j` is the odd count on `r+j`. Extend `T(0)=0` only for evaluating this intercept. Equal-count, equal-state classes are exactly the equal affine formulas. Thus the representatives, their two formulas and `p₁,p₂` depend only on `r`. Conditional on this prefix the high integer `z` remains uniform in `[2^(k−t),2^(k−t+1))` **before** the final distinctness test.

There is an explicit approximating law. Weight the shell by `2p₁p₂`, retain only anchors where the two representatives have distinct states at `k`, and put their two trajectories in fair random order. This unnormalized measure is exactly the successful part of the original joint measure on `D`, including its anchor. When the right side of (1) is less than one, its normalization has total variation distance at most that right side from the conditional law of the anchor and both histories from `t` onward. The represented mass before normalization is `E[2p₁p₂·1_(representatives distinct at k)]`.

## Proof of the conditional error

For a fixed anchor write `π_i` for the class fractions in decreasing order, `q=1−π₁−π₂`. Three independent offset samples give three different classes with probability at least `(1−∑π_i²)q≥q²`: after two different classes were sampled their combined mass is at most `π₁+π₂`, and `∑π_i²≤π₁`. For each deterministic triple of offsets of diameter at most `2^u`, the moment bound for three translated starts is `E σ^p≤C(1+u)^p` for some absolute `p>1`, where `σ` is the first counted merger of any two. Counted mergers persist. The finite event through `t` is a union of `t`-bit cylinders, so it has the same probability on the actual shell. Averaging the triple inequality gives `E q²≤C(u/t)^p`. If `B` is the event that either of the two original samples lies outside the two selected classes, then `P(B)≤2 E q≤C(u/t)^(p/2)`. [Moment proof for translated starts](../local-reversal-of-adjacent-meeting-failures.md)

First take `t≤k/2`. The event `B` is known given the `t` low bits and the two offsets. On that prefix orient the two sampled affine states by count, write them as `x,3^h x+c₁` with `h≥0`, and set `U=|c₁|/3^h`. The canonical lower state has odd slope in the unrevealed bits. The uniform pair bound gives

    P(D | prefix and offsets) ≤ C (1+h+sqrt(log(2+U)))/sqrt(k)               (t≤k/2).

The proof couples the two actual integer endpoints by time `k`, using the signed-translate bound and `h` adjacent comparisons. It applies to these arbitrary affine entrance pairs. [Uniform prefix comparison](../pure-tripling-replacement-for-adjacent-survivors.md) · [Underlying scalar law](../../../../sources/leen-2026-synchronization-rates.md)

The numerator has `r`th moment `O_r(t^(r/2))` for each fixed `r≥2` in the unconditioned two-offset law. Each fixed start has binomial marginal odd count through `t`. For a fixed `0<α<1` both affine intercepts have uniformly bounded `α`-moments, by the update `b′=(3^ε b+ε)/2` with fair parity `ε`. The sorted normalized offset is bounded by their sum plus a term of `α`-moment at most `C 2^(αu)ρ^t`, where `ρ=(1+3^α)/2^(1+α)<1` (use the sum of the two ordinary moments after sorting). Taking `t≥D₀u` gives `E U^α≤C` and bounds every fixed moment of `sqrt(log(2+U))`. [Entrance moments](../mesoscopic-pairs-detect-adjacent-orbit-boundaries/README.md)

The finite comparison in that node gives `d≥c₀ sqrt(u/k)` uniformly for sufficiently large `u` and `k/u`: apply its inequality for `Q_k` to the distinct-endpoint test, with `Q_k=1`, and make its additive remainder sufficiently small. Hölder's inequality now gives

    P(B | D) ≤ C_r sqrt(t/u) P(B)^(1−1/r)
             ≤ C_r (u/t)^((p(1−1/r)−1)/2).

Choose `r>max(2,p/(p−1))` for a positive exponent. For `k/2<t≤k`, simple division by `d` already gives `P(B|D)≤C sqrt(k/u)(u/t)^(p/2)≤C′(u/t)^((p−1)/2)`, which is stronger. Under `D` the samples cannot belong to the same early class, so the loss in (1) equals `P(B|D)`. The high digits were averaged only after the early selection.

## First landings and dependence on the anchor

For `R≥1`, let `Y_i(R)` be the first state at most `R` reached from arm `i`'s time-`k` endpoint, with a cemetery symbol for a missed visit. Run the same readout on the two representatives. All cutoffs are preserved on the single success event. For `S<R`, the change in the probability of different first landings is exactly the probability of different landings at `R` followed by equal landings at `S`, since equal readouts at `R` give equal smaller readouts. Two cemetery symbols record agreement of the readouts even when the trajectories have no common state. For every sequence of cutoffs, the probability law of this entire history of agreements is within the error of (1) of the weighted two-branch experiment. The probability that the two particular branches collide on any chosen octave remains to be bounded. An orbit component label, read from each successful landing, persists at every smaller successful entrance.

Two different independence comparisons can be quantified. Let `ε=C(u/t)^c` and condition throughout on `D`. Write `Y₀,Y₁` for any common discrete readout from each time-`k` state, and `J` for their actual joint law together with the anchor. Construct `J_fib` by drawing the anchor with its true conditional law, then drawing the two readouts independently from their true individual laws **given that same anchor and D**. Then

    |TV(J,J_fib) − P(Y₀≠Y₁ | D)/2| ≤ 4ε.                                  (2)

Given an anchor, couple the pair to a fair random swap of the representatives' readouts. On success the two orders have equal conditional mass by symmetry. Where no selection succeeds, use any fixed pair of readouts and its fair swap. This approximation has expected total variation error at most `ε` over the conditional anchors. The corresponding product of the two one-arm marginals changes by at most `2ε`. For a fixed fair swap of two different values the total variation from the product of its marginals is exactly `1/2`; equal values give zero. The differing-readout probability also changes by at most `ε`. This proves (2).

Now take `R=floor(k^a)` with any fixed `a>0`, `u=floor(k^b)`, `t=floor(k^e)`, `0<b<e<1`. In the true law conditional on `D`, each single landing marginal `μ` satisfies `sup_y μ(y)≤C k^(−δ)` for some `δ>0`, including the cemetery. Indeed test whether at least one of two different endpoints has landing `y`. Under the adjacent-survivor law the two-arm entrance bound for the singleton, or its failure term for the cemetery, gives a negative power uniformly in `y`. First landing from the original seed agrees with first landing from its time-`k` state except on exponentially small mass, by the high-prefix bound in the local-pair comparison. Its finite Hölder inequality transfers this uniform power bound to the present ensemble. The two marginals agree by exchangeability. [Two-arm cutoff estimate](../both-surviving-arms-reach-small-values/README.md) · [Finite transfer and high-prefix estimate](../mesoscopic-pairs-detect-adjacent-orbit-boundaries/README.md)

For each anchor the two representatives specify a set of at most two landing values. Under `J` both actual landings are in it with probability at least `1−ε`. If the readouts are instead drawn **independently of the anchor**, with the same genuine single-arm marginal, the probability even the first lies in that set is at most `2 sup_y μ(y)`. Thus total variation from `J` tends to one with a power saving for this second comparison, whether the two anchor-independent landings are drawn jointly or separately. Equivalently the actual marginal entropy is at least `δ log k−O(1)`, but conditional on the full anchor the landing entropy is at most `log 2+o(1)`. For the latter, mark representation failure, charge its binary entropy and bound the remaining uncertain alphabet by `R+1` on that event: the excess is at most `h₂(ε)+ε log(R+1)=o(1)`, with natural logarithms. The information the anchor carries about either true landing is consequently at least `δ log k−O(1)`.

## Exact finite example and scope

The [exploration](explore_two_branches.py) enumerates complete positive shells, every ordered offset pair with replacement, and the class counts for three draws. For `k=15,u=3,t=12`, 1,433,006 out of the 2,097,152 ordered anchor-and-offset choices have different step-`k` endpoints. The two selected early classes cover 393,972 of these. First landings after `k` differ for 1,302,110 choices at cutoff 256, 899,506 at cutoff 16, 541,948 at cutoff 8 and none at cutoff 1. The coverage of the two representatives is about 27.5% at these small parameters. The same endpoint counts are run for `3x+D`, `D=5,7,13,61`, at `k=11,u=3,t=8`. Divisibility by `D` is invariant for those controls; the analytic comparison uses only positive `3x+1` inputs. [Generated receipt](explore_two_branches.json)

Weaver's growing-block Theorems 5 and 7 compare selected offsets on a higher affine branch at deadlines comparable to a prescribed initial count gap squared. Here both representatives and their weights are selected from all translates starting at equal counts, and the final distinctness condition can be imposed arbitrarily far beyond selection. The result *Conditioned adjacent landings* studies the unanchored pair of adjacent integers using restrictions on pairs of landing values. Formula (2) retains the interval anchor and uses a different comparison law. None of these finite-window or distributional statements establishes collapse. Novelty undetermined. [Growing blocks and selected references](https://rstation.ai/problems/collatz/papers/124)
