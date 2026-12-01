---
id: small-predecessor-gains-with-prescribed-first-drop
kind: result
title: Small predecessor gains along climbs with prescribed first-drop times
status: written
claim: >
  For the positive 3x+1 shortcut, fixing s≥1, η>0 and N gives arbitrarily large odd
  starts m reaching 1 with s successive odd exponents one, predecessor lower-density
  gain less than a factor 1+η up to the climb endpoint y, and first strict drop at
  precisely ceil((s+1) log₂ 3) shortcut steps. Neither predecessor tree meets [1,N].
authors:
  - Codex research team (GPT-6, directed by Santiago Armstrong)
created: 2026-12-01
depends_on: []
assumes: [freelan-lab-2026-predecessor-density-growth]
certificates: [check_prescribed_first_drop.py]
evidence: [check_prescribed_first_drop.json]
tags: [convergence, inverse-trees, density, first-passage]
---

# Small predecessor gains along climbs with prescribed first-drop times

## Statement

Put $T(n)=n/2$ for even $n$ and $T(n)=(3n+1)/2$ for odd $n$. For odd $x$ let $U(x)$ be its next odd value and call $v_2(3x+1)$ its odd exponent. Write $P(x)$ for all positive starts visiting $x$, including $x$, and $d(x)$ for its lower natural density. Define $\sigma(m)=\min\{i\ge1:T^i(m)<m\}$.

Fix $s\ge1$, $\eta>0$ and a finite integer $N$. There are arbitrarily large odd $m$ coprime to 3 reaching 1 such that

1. The first $s$ odd exponents are one. At $y=U^s(m)$ the next odd exponent is exactly $q=\lceil(s+1)\log_2 3\rceil-s$.
2. $0<d(m)\le d(y)<(1+\eta)d(m)$, and $\sigma(m)=s+q$ on the shortcut clock.
3. $P(m)\subseteq P(y)$ and $P(y)\cap[1,N]=\varnothing$.

Thus even the *complete* finite first-drop time and the relative gain over the initial climb together give no uniform rank by which one must see either tree. Given any proposed finite rank bound depending on these two parameters $\sigma$ and $\eta$, select $N$ above every start in its tested ranks. This applies also to a fixed progression of adjacent pairs by taking $N$ above both endpoints. The relative density comparison is over the $s$ ascending steps.

## Proof

**Prescribing the exponent at the endpoint.** We show the first two properties concerning the odd word and its density with any fixed $q\ge1$. We use the notation of [Freelan Lab, §§3, 5, 7](../../../../sources/freelan-lab-2026-predecessor-density-growth.md). Fix a sufficiently large nonperiodic ancestor $b$ of 1 for which the sampling lemma applies. All its ancestors are nonperiodic. Write $g(z)=z d(z)$ on positive odd integers. The positive inverse operator is $L=\sum_{e\ge1} T_e$, where $T_e$ evaluates at the integral inverse child $I_e(z)=(2^ez-1)/3$, with weight $3/2^e$, and vanishes on the other ternary classes. Ordinary inverse words give $g\ge L^r g$ on these ancestors. A word of length $r$ and exponent sum $S$ has operator mass $2^{-S}$. Mass multiplies under composition.

Suppose that every sufficiently large odd unit $m$ in this tree whose first $s+1$ exponents are $1,\ldots,1,q$ has $d(U^s m)\ge(1+\eta)d(m)$. Section 7 chooses an integer $k\ge1$ and $r=k+s$. On targets outside $-1\bmod3^r$ its block $K$ equals $L^r$. On that class it equals $(1+\eta)T_{(1^s)}L^k$. Indeed, the first $s$ inverse ones from $y$ give the actual unit $m=(2/3)^s(y+1)-1\equiv-1\bmod3^k$, and $y/m\ge(3/2)^s$. Under our hypothesis this licenses $g(y)\ge Kg(y)$ whenever the next odd exponent **at $y$** is $q$ and the intermediate starts are sufficiently large. The choice of $k$ and the computation $m(K)>1$ in §7 use only $s,\eta$ and the ternary word masses. Here $m(K)$ denotes operator mass. A full length-$r$ word has a single output class modulo $3^r$, so the restriction still gives a nonnegative word block.

At the outer odd parent use the block
$$
K'=\sum_{e\ne q}T_e L^r+T_q K.
$$
Every integral $q$-child $y=I_q(z)$ has $v_2(3y+1)=q$ since $z$ is odd. Thus on the $q$ branch the hypothesis justifies $K$, and on all other branches ordinary domination applies. This gives $g(z)\ge K'g(z)$ throughout the sufficiently high part of the tree. The words all have length $r+1$, and $m(K')=1+2^{-q}(m(K)-1)>1$.

To see the contradiction with integer sampling, take $n=\lceil(\log J)^2\rceil$ blocks at the integer ancestors in Lemma 5.1, of scale $R_J\asymp_b(4/3)^J$. Its depth parameter $(r+1)n+1$ is below the permitted fixed multiple of $J$ for large $J$. Each integral inverse step from a sufficiently large $z$ stays above $z/2$. Hence all intermediate starts exceed $R_J2^{-(r+1)n-1}$ up to allowing equality and eventually exceed the fixed cutoff. Iterating the domination and using the paper's unit floor $g\ge c_0$ yields, exactly as at the end of §7,
$$
 b\ge g(b)\ge c_b\, m(K')^n/\sqrt J,
$$
which is impossible. We obtain arbitrarily large qualifying $m$. Nesting gives $d(m)\le d(y)$, and the unit floor gives positivity.

**First strict drop.** Choose the stated $q$. The first $s$ steps increase and $y=(3/2)^s(m+1)-1$. For $1\le h\le q$ the next shortcut values are
$$
T^{s+h}(m)=\frac{3^{s+1}(m+1)-2^{s+1}}{2^{s+h}}.
$$
The slope in $m$ exceeds one for $h<q$ and is less than one for $h=q$. The inequalities are strict since $3^{s+1}$ is not a power of two. All sufficiently large qualifying $m$ therefore have the indicated complete first-drop time.

**Finite observation.** The finitely many integers up to $N$ which reach 1 visit only finitely many states, including the subsequent cycle. Choose $y$ beyond the maximum of those states. Any start visiting $y$ would reach 1, so the remaining starts up to $N$ cannot visit $y$ either. The nesting follows because $m$ visits $y$.

## Certificates

The [integer certificate](check_prescribed_first_drop.py) constructs convergent starts by reversing an odd word from 1. It replays every shortcut to check the prescribed exponents and the first strict drop, and traces an entire finite interval to 1 to exclude both marked sites there. Its [receipt](check_prescribed_first_drop.json) illustrates the clock and finite-interval statements. The density conclusion uses the proof above.

## Lean

No Lean formalisation.

## Remarks

Theorem B of the cited source proves the arbitrarily small gain for a prescribed initial run of exponent-one steps. The extra outer inverse letter permits a specified full first-drop clock while retaining that gain. The absence from finite intervals concerns the onset of individual predecessor trees. It gives no asymptotic frequency of late meetings for a pair of starts and no upper bound on the sizes of the witnesses. The density input concerns positive $3x+1$.

## History

2026-12-01. Written from an investigation of the converse from long finite first drops to observable adjacent late meetings.
