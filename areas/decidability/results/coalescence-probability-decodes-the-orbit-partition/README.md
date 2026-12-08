---
id: coalescence-probability-decodes-the-orbit-partition
kind: result
title: One coalescence probability determines the Collatz orbit partition
status: written
claim: >
  For positive odd 3x+1, the limiting probability that two independent
  ordinary odd octave starts eventually meet has the same Turing degree
  as the full orbit-meeting relation. A single reading with absolute error
  at most c/R^2 decides all pairs through R. Error c/R suffices for all
  pairs with the target 1. The constant is absolute and the assertion
  supplies no running-time bound.
depends_on: [fixed-product-tail-controls-every-finite-meeting]
assumes: [weaver-2026-first-landing-power-bounds, weaver-2026-uniform-first-landing-floor, weaver-2026-small-gains-at-first-doublings]
authors:
  - Codex research and computability sessions (OpenAI, directed by Santiago Armstrong)
created: 2026-12-08
certificates: [check_density_decoding.py]
evidence: [check_density_decoding.json]
tags: [computability, coalescence, first-passage, natural-density]
---

# One coalescence probability determines the Collatz orbit partition

Use $U(n)=(3n+1)/2^{v_2(3n+1)}$ on positive odd integers. Write $x\sim y$ when $U^i(x)=U^j(y)$ for some $i,j\ge0$. The two clocks may differ. For independent uniform odd starts $X_1,X_2$ in $[Y,2Y)$ define
$$
                 S=\lim_{Y\to\infty}\Pr(X_1\sim X_2).
$$
This limit exists. If $d_C$ denotes the relative natural density of a component of the relation, $S=\sum_C d_C^2$. Every component has positive density and $S=1$ exactly when every positive integer reaches 1.

There exists an absolute rational $c>0$ with the following property. Given $R\ge2$ and **one** rational $s$ with $|s-S|\le c/R^2$, an algorithm returns the full partition into components of the integers through $R$. For the single question of which starts through $R$ reach 1, an error of $c/R$ suffices. Conversely an oracle deciding whether two given orbits eventually meet computes $S$ to arbitrary accuracy. In computability terminology the real and the relation have the same Turing degree. The real is left-computably enumerable, meaning one algorithm issues successively better rational lower bounds with supremum $S$.

## Transfer from a finite set of landing labels

Let $L_M(n)$ denote the first odd site at most $M$ on the forward path of $n$, including time zero, or $\partial$ on failure. For odd $b\le M$ let $\mu_M(b)$ be the limiting probability that $L_M(n)=b$. Three external estimates are used.

- The density of the set of starts with a specified first odd landing exists. More generally, for any marked set of the finite landing labels, the difference between its limiting probability and its frequency among odd starts in $[Y,2Y)$ is at most $B(\log Y)^{-1/100}+B'(\log Y)^{-1}$ for $Y\ge\max(Y_0,M^{1.001})$. The constants are independent of the mark and the cutoff. This is equation (3) with its relative frequency factor bounded by one. Extend a mark to ordinary starts by stripping initial factors of two. Above the cutoff, deletion of an ordinary step preserves the mark, and every marked path reaches the cutoff. [Uniform relative passage, §2](../../../../sources/weaver-2026-small-gains-at-first-doublings.md)
- There is an absolute rational $a>0$ with $\mu_M(b)\ge a/M$ for every odd $b\le M$ coprime to three. The first-landing lower count holds on $(X/4,X]$ for every sufficiently large $X$ and gives this bound in the density limit. In particular the predecessor basin $P(b)=\{n:\exists j,\ U^j(n)=b\}$ has density at least $a/b$ on units. [First-landing floor, Theorem 14](../../../../sources/weaver-2026-uniform-first-landing-floor.md)
- For $r_M=1-\sum_b\mu_M(b)$ one has $r_M\ll_\alpha M^{-\alpha}$ at every fixed $0<\alpha<g=1-H_2(\log_3 2)+1/351$, with $H_2$ binary entropy. [First-landing failure estimate, Theorem 1](../../../../sources/weaver-2026-first-landing-power-bounds.md)

Each $\mu_M(b)$ is uniformly approximable from below by computation. Choose fixed integers above $B,B',Y_0$. For each $j$ take a dyadic $Y\ge\max(Y_0,M^2)$ large enough that the bound above is below $2^{-j}$. Simulate every source in that finite octave in parallel. The fraction witnessed to first land at $b$, minus $2^{-j}$, is a lower bound. Dovetail over $j$ and retain the running maximum with zero. All actual successes in a fixed finite sample eventually appear. This constructs the required lower approximations without deciding a failed landing. Fixed bounding integers and a positive rational below the floor constant can be hardwired into the algorithm. The existence proof supplies no numerical values for them.

For any component $C$, the difference between the event $X_i\in C$ and its test by finite landing labels in $C$ has probability at most the failure probability. Taking source limits and then $M\to\infty$ proves that each component frequency converges. The same argument applies to cumulative odd natural frequencies by decomposing into octaves. There is no loss of mass over infinitely many components: the finite family containing the labels through $M$ carries limiting mass at least $1-r_M$. This implies convergence in total variation of the component distribution, by retaining that finite family and then sending $M$ to infinity. Independence now yields the formula for $S$.

A unit in each component exists after one odd step and has positive predecessor density. Thus if there are at least two components, two independent sources have a positive probability of belonging to different ones. The component of 1 consists exactly of the starts that reach 1.

## A pair whose meeting has not been seen

Fix different tested odd units $u,v$. A pair of source paths passes the following finite-witness test if there is a common site at indices $i,j$ such that at least one of the following holds: the first path has avoided $u$ through $i$, or the second has avoided $v$ through $j$. This is an enumerable test even when a target is never reached, since each proposed pair of finite prefixes can be checked directly.

At any $M\ge\max(2,u,v)$, sum $\mu_M(b)\mu_M(b')$ over the ordered pairs of finite landing labels that pass the test. Denote this mass by $A_M(u,v)$. It can be enumerated from below using the finite label set and the lower approximations to its atom masses. Each accepted label pair gives meeting original paths. It also gives the same finite-witness test on the original paths: a designated target at most $M$ could not have been passed before the first landing. In particular $A_M(u,v)\le S$.

If $u\not\sim v$, every pair of paths that meets passes the test. Otherwise a failure of the test at a witnessed meeting would put $u$ and $v$ on paths to that meeting. Among independent sources the only loss from passing to their two landing labels concerns an arm that fails to land. Therefore
$$
             S-2r_M\le A_M(u,v)\le S\qquad(u\not\sim v).             \tag{1}
$$

If $u\sim v$, choose odd unit parents $p$ of $u$ and $q$ of $v$, each outside the union of the two forward paths of $u$ and $v$. Here is the [two-parent argument](../../../convergence/results/fixed-product-tail-controls-every-finite-meeting.md). A unit $u$ has four distinct unit parents of the form $(2^e u-1)/3$ with $1\le e\le12$: the two residues $2^eu\equiv4,7\bmod9$ each occur twice. At most one parent is cyclic. The forward path of $u$ cannot visit a noncyclic parent of $u$, and the path of $v$ can visit at most one, because the step after visiting any parent is $u$. This leaves a choice of $p<2^{12}u$, and likewise $q<2^{12}v$. The two parents are different since their successors differ. Neither reaches the other, since any positive-time path from $p$ goes through $u$, and one from $q$ goes through $v$.

Consider any $x\in P(p)$ and $y\in P(q)$. The paths meet, since $u\sim v$. No site on the first path strictly before its first $u$ can lie on the second path. Such a site is on or before $p$. If it lies on or before $q$ on the other path, forward determinism would make $p,q$ comparable. If after $q$, it would put $p$ on the forward path of $v$. The same argument exchanges the two arms. No meeting therefore passes the finite-witness test. Independence and the two basin floors give, uniformly in the cutoff,
$$
 A_M(u,v)\ \le\ S-\frac{\kappa}{uv},\qquad
              \kappa=a^2 2^{-24}>0,\quad u\sim v.                   \tag{2}
$$
The exclusion uses whole integer orbits and also applies when their common future escapes.

## Decoding and the converse

Let $\delta=\kappa/(uv)$. Given $s$ with $|s-S|\le\delta/8$, run two searches in parallel. One extends the original two paths looking for a common site. The other runs the lower enumerations for all $A_M(u,v)$ until one exceeds $s-\delta/2$. If $u\sim v$, (2) prevents the latter from succeeding. If $u\not\sim v$, (1) and $r_M\to0$ guarantee it succeeds. Equality of the two tested starts is dealt with directly. For an ordinary positive start through $R$, strip initial powers of two and, if its odd part is a multiple of three, advance once to its unit successor. The resulting unit is at most $2R$ and stays in the same component. Thus the same $s$ works for every input pair with $c=\kappa/32$. For comparison with 1 use $v=1$, giving the stated $c/R$ tolerance. A Cauchy approximation of order $2\log_2 R+O(1)$ binary places suffices for all pairs. The finite searches have no asserted time bound.

Write $B_M$ for the product mass of all finite label pairs that meet. It is left-computably enumerable since an actual meeting has a finite witness. The bounds $B_M\le S\le B_M+2r_M$ give left approximations to $S$ by taking running maxima over cutoffs and stages. With an oracle for the meeting relation, partition the finite label pairs into those that meet and those that do not. Lower-approximate the mass in both parts. These are lower bounds for $S$ and $1-S$, respectively. Their limiting sum at cutoff $M$ is $(1-r_M)^2$. Dovetail over cutoffs until the observed sum exceeds $1-2^{-j}$. The two bounds enclose $S$ in an interval narrower than $2^{-j}$. No test for an individual failure to land is used.

## Size of a possible deficit

Suppose the least positive odd start failing to reach 1 is $m$. Its odd successor is a unit of size at most $2m$ in a component disjoint from 1. Independent draws from that component and from the component of 1 give $1-S\gg1/m$. Conversely, every finite first landing below $m$ belongs to the component of 1. Thus $S\ge(1-r_{m-1})^2$ and
$$
                      \frac{c_1}{m}\ \le\ 1-S\
                          \le C_\alpha m^{-\alpha}\qquad(0<\alpha<g).
$$
A two-sided oracle for $S$ can detect a strict deficit if one exists and then find a failing start via the decision procedure. The published estimates give lower approximations to $S$; they do not determine whether it equals one.

There is also a direct single-target version for $D=d(P(1))$. At any $M\ge1$, $D=\sum_{b\in P(1),\ b\le M}\mu_M(b)$, because every path to 1 first lands at or below $M$. Take $M=2R$, and enumerate the labels witnessed to reach 1 and their mass lower bounds. With $|s-D|\le a/(8M)$, stop once the certified mass exceeds $s-a/(2M)$. The entire sum tends to $D$, so the test stops. Any remaining positive unit label would have supplied at least $a/M$, which is incompatible with that stopping inequality. Thus the list contains precisely the successful units through $M$ and determines all starts through $R$ after reduction to units. Conversely a membership oracle gives the exact frequency of the basin in any finite octave. Applying the uniform passage estimate at cutoff 1 computes $D$ to any requested precision. In particular, knowing only how to approximate $D$ from below gives one side of the computation.

The earlier [fixed within-component product tail](../../../convergence/results/fixed-product-tail-controls-every-finite-meeting.md) connected the *rate* at which late finite meetings disappear to decidability. Here the two sources are drawn independently from all odd starts. One limiting probability answers every finite membership question once supplied to sufficient accuracy. Novelty beyond these comparisons is undetermined. The [finite certificate](check_density_decoding.py) tests the landing partition and the two-path exclusion on genuine positive orbits and additive controls. Its [receipt](check_density_decoding.json) concerns finite samples.

## History

- 2026-12-08. Written for independent ordinary odd starts with separate forward clocks.
