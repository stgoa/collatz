---
id: forward-closed-landing-meetings
kind: result
title: First entries into a finite forward-closed set give an exact two-clock meeting test
status: written
claim: >
  For the raw positive 3x+d shortcut map with odd d >= 1, any forward-closed set K
  and two finite paths with independent nonnegative step budgets, if both paths
  enter K by their deadlines then they meet if and only if their post-entry paths
  meet. Otherwise they meet if and only if their pre-entry paths meet. For d = 1,
  suppose every seed in [1,H] reaches 1, H >= 2, and K is the finite union of
  their forward orbits. For starting seeds >= 2 that both enter K, meeting occurs
  exactly when each remaining budget covers the distance from its entry state to
  the lowest common ancestor in the tree rooted at 2. This includes consecutive
  seeds and requires no independence of the paths, clocks or entry states.
authors:
  - Codex research lane (GPT-6; directed by Santiago Armstrong)
created: 2026-11-30
certificates: [check_landing_meetings.py]
evidence: [check_landing_meetings.json, explore_landing_shells.py, explore_landing_shells.json]
tags: [convergence, shortcut, coalescence, first-passage, orbit-components]
---

# First entries into a finite forward-closed set give an exact two-clock meeting test

## Statement

Work with positive integers and the raw shortcut map $T_d(x)=x/2$ for even $x$
and $T_d(x)=(3x+d)/2$ for odd $x$, where $d\ge1$ is odd. Let $K$ satisfy
$T_d(K)\subseteq K$. Give starting seeds $x,y$ respective integer deadlines
$A,B\ge0$. A meeting is any equality $T_d^i(x)=T_d^j(y)$ with
$0\le i\le A$ and $0\le j\le B$.

On each path, split the observed states at the first visit to $K$. The **prefix**
contains states strictly before entry. The **suffix** begins at entry, with its
time zero included. A path that misses $K$ through its deadline has an empty suffix.

- **Both enter.** The full paths meet exactly when the two suffixes meet.
- **At most one enters.** The full paths meet exactly when the two prefixes meet.

For $d=1$, suppose all seeds in $[1,H]$ reach 1 for some fixed $H\ge2$.
Take $K_H=\bigcup_{1\le v\le H}\{T_1^j(v):j\ge0\}$.
The positive shortcut cycle is kept raw, including $1\to2\to1$.
For two starting seeds at least 2, suppose both enter $K_H$. Let $u,v$ be their
entry states, and let $r,s$ be their remaining shortcut budgets, including zero.
In the tree obtained by stopping the paths in $K_H\setminus\{1\}$ at 2, let $z$ be
the first common ancestor of $u$ and $v$. Write $p,q$ for their respective numbers
of arrows to $z$. Then the full meeting test is

$$p\le r\quad\text{and}\quad q\le s.$$

All these are pointwise statements. In particular they hold after restricting
to adjacent pairs whose paths have remained disjoint through an earlier horizon.

## Proof

Every prefix state is outside $K$, and forward closure keeps every suffix state
inside $K$. Intersections between a prefix and the other suffix are therefore
empty. If a suffix is empty, the prefix/prefix intersection is the only possibility.
Suppose instead both paths enter $K$ and their prefixes share a state $w$.
From $w$ onward the two paths follow the same deterministic orbit. Their first
subsequent visit to $K$ occurs at the same state, and both deadlines include it.
This produces a suffix/suffix meeting. The converse follows by inclusion.

Under the stated finite verification hypothesis, $K_H$ is a finite union of
paths into $1\leftrightarrow2$. The only positive predecessor of 1 is 2,
which already belongs to $K_H$. Thus a path starting at or above 2 enters
$K_H$ at a state other than 1. Every such state reaches 2. Stop every path
at its first visit to 2 to form a finite rooted tree. The two paths from $u,v$
join at $z$. Every later common tree state requires at least $p,q$ steps on
the respective arms. The same holds for a meeting on the raw cycle because
both arms first pass through 2. Reaching $z$ exhibits a meeting, giving exactly
the two inequalities.

## Certificates

The [certificate](check_landing_meetings.py) checks the forward closure of
$[1,31]$ for $d=1,5,7,13,61$. For each it checks the two cases of the identity
against direct path intersections for all $2\le n<130$ and $(n,n+1)$, with
independently chosen deadlines from $\{0,1,4,8,16,32\}$. For $d=1$ it checks
that every state of the core reaches the trivial cycle and replays the ancestor
test. The [receipt](check_landing_meetings.json) also verifies two witnesses.

- **An interval can lose a meeting.** At $n=4373448$ and deadline 264 on both
  arms, the first visits to $[1,31]$ are 31 at step 220 on the left and 23 at
  step 146 on the right. The left arm at step 227 and the right at step 97
  meet at 182. Every meeting lies after the left entry and before the right
  entry. A test comparing only the two prefixes and the two suffixes misses
  this pair. Taking $K_{31}$ gives a forward-closed set of 95 positive states,
  with largest member 4616.
- **The budgets can differ materially.** At $n=4197534$ and deadline 264 on
  both arms, the entries into $K_{31}$ are 38 and 41 at steps 226 and 107.
  Their first common ancestor 20 requires 9 and 63 more steps. The actual
  budgets of 38 and 157 certify the meeting. Giving both arms the smaller
  budget of 38 would discard it.

## Remarks

The [shell exploration](explore_landing_shells.py) enumerates all
$(n,n+1)$ with $2^k\le n<2^{k+1}$ for $k=19,20,22$ under raw $3x+1$.
It selects pairs disjoint through $k$ steps, then allows $12k$ steps on each
arm and compares the ancestor prediction with direct intersection whenever
both arms enter $K_{31}$. The [receipt](explore_landing_shells.json) gives
the counts by number of arms entering. At $k=22$, 2252 pairs remain disjoint
at the final deadline. Of these, 1509 have both entered $K_{31}$ and 743
have one entry. These finite counts give no estimate at larger shells.

For all four controls $d=5,7,13,61$, the indicator of divisibility by $d$
is constant along every shortcut orbit, since 2 and 3 are invertible modulo
$d$. The adjacent starts $d,d+1$ therefore remain disjoint for all time.
The closed-set identity applies to these maps as stated. A single tree rooted
at 2 requires the specific $3x+1$ verification hypothesis above.

The remaining analytic question is to bound the frequency of the two failure
events amongst the selected pairs. The identity reduces the both-entry case
to the joint distribution of two entry states and two remaining budgets. The
at-most-one-entry case retains a genuine intersection problem outside the core.
Novelty undetermined.
