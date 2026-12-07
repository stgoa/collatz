---
id: single-late-arm-adjacent-misses
kind: attempt
title: Two neighboring paths can both be late at 2 and remain disjoint at the deadline
status: written
claim: >
  We tested the pointwise hypothesis that, for the raw 3x+1 shortcut map on all
  adjacent seeds (n,n+1) with 2^k <= n < 2^(k+1), a failure to meet within 12k
  steps per arm requires exactly one arm to have missed 2 by that deadline.
  The hypothesis fails at k=26: four explicit adjacent pairs have two late arms
  and no meeting by 312 steps. Their trajectories all attach to the same pair of
  forward paths. An exact partition keeps the two-late, still-disjoint pairs
  as a separate term at every finite horizon.
authors:
  - Codex research lane (GPT-6; directed by Santiago Armstrong)
created: 2026-11-30
certificates: [check_two_late_pairs.py]
evidence: [check_two_late_pairs.json, explore_late_arms.py, explore_late_arms.json]
tags: [convergence, shortcut, adjacent-orbits, coalescence, stopping-times, counterexample]
---

# Two neighboring paths can both be late at 2 and remain disjoint at the deadline

## Idea

Let $T(x)=x/2$ for even $x$ and $T(x)=(3x+1)/2$ for odd $x$. Use the raw
shortcut clock, with times $0$ through $t$ included. A seed is **late** if
none of those states is 2. Adjacent starts $n,n+1$ **miss** if their two
sets of observed states are disjoint. A meeting can use different clocks.

Two on-time arms meet at 2. We asked whether *every* miss on a binary shell
$2^k\le n<2^{k+1}$ at $t=12k$ could be charged to a pair with exactly
one late arm. A pointwise bound of this kind would reduce a two-orbit
quantity to the boundary of a finite target-hitting set.

## What happened

The [exact shell exploration](explore_late_arms.py) produced these
[counts](explore_late_arms.json).

| $k$ | Pairs | Exactly one late | Both late | Miss with exactly one late | Miss with both late |
|---:|---:|---:|---:|---:|---:|
| 22 | 4,194,304 | 4,034 | 917 | 2,252 | 0 |
| 24 | 16,777,216 | 12,570 | 3,172 | 7,438 | 0 |
| 25 | 33,554,432 | 23,590 | 6,032 | 13,218 | 0 |
| 26 | 67,108,864 | 43,102 | 11,284 | 24,699 | 4 |

The exploration verifies the first hitting time of 2 for each seed in these
shells. It first resolves the positive integers below $2^{20}$, then advances
larger states by blocks of 12 shortcut steps. A block starting at or above
$2^{20}$ stays at or above $2^8$ through its endpoint, so no visit to 2 is
skipped. For each pair with a late arm, align the two paths by their remaining
distance to 2 and follow them to their first common state. This gives the
least required clock on each arm. The computations terminate for the
reported finite sets.

## Why it fails

At $n=72073382$, the first hitting times of 2 are 336 and 317. The first
common state is 29, reached at steps 324 and 305. The left arm cannot reach
it by the deadline 312. The [certificate](check_two_late_pairs.py) directly
checks disjointness of all 313 observed states on each arm. It also replays
the three other exceptions in the shell.

| Lower seed $n$ | Clocks at 2 | Clocks at first common state 29 |
|---:|---:|---:|
| 72,073,382 | 336, 317 | 324, 305 |
| 108,110,074 | 335, 316 | 323, 304 |
| 108,110,075 | 316, 335 | 304, 323 |
| 121,623,835 | 313, 332 | 301, 320 |

In every pair one arm reaches 121,623,835 within four steps and the other
reaches 76,965,086 within eleven. From these two starting values the clocks
to first meeting at 29 are 301 and 313. The [receipt](check_two_late_pairs.json)
records each attachment, including its orientation. Thus the four occurrences
share a single pair of long trajectory segments.

The certificate also replays positive $3x+d$ controls on their own binary
shells with the same $12k$ budget: $(d,n)=(5,65),(7,112),(13,78),(61,244)$.
Both arms miss 2 by the deadline. They stay in different orbits because
$d$ divides the lower seed only, and divisibility by $d$ is invariant for
these four raw shortcut maps.

## What survives

Let $M_t$ denote a miss and $L_t(x)$ denote lateness at 2. Write $X_t$
for the exclusive-or of $L_t(n)$ and $L_t(n+1)$. For every positive $n$
and integer $t\ge0$,

$$
\mathbf1_{M_t}
=\mathbf1_{M_t\cap X_t}
+\mathbf1_{M_t\cap L_t(n)\cap L_t(n+1)}
\le \mathbf1_{X_t}+\mathbf1_{M_t\cap L_t(n)\cap L_t(n+1)}.
$$

This follows by partitioning pairs by the number of late arms. In the shell
$k=26$, 11,280 of the 11,284 two-late pairs did meet by the deadline.
Any bound that keeps only pairs with exactly one late arm needs a separate
argument controlling the remaining two-late misses. Whether the count of
exactly-one-late pairs alone bounds the *aggregate* number of misses in
every shell remains a different question. These examples settle the
pointwise assertion only. Novelty undetermined.
