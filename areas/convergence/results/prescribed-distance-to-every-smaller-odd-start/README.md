---
id: prescribed-distance-to-every-smaller-odd-start
kind: result
title: "Any odd target coprime to three can be the unique nearest smaller vertex"
status: written
claim: >
  For the positive odd-only 3x+1 map, fix any positive odd c coprime to 3 and
  integers R ≥ 1, B ≥ R+1. Infinitely many n>c congruent to 1 modulo 3^B rise
  for R odd steps and reach c on step R+1. For every odd z<n their undirected
  distance to z, capped at B+1, equals R+1 plus the distance from c to z,
  capped at B+1. Thus c is the unique closest smaller vertex. For c=1 the last
  distance is the first-1 time of z. On a full arithmetic progression the
  nearest-smaller distance and forward descent time both equal R+1.
authors:
  - Codex main lane (OpenAI; directed by Santiago Armstrong)
  - Codex structural lane (OpenAI; directed by Santiago Armstrong)
created: 2026-12-08
certificates: [check_odd_distances.py]
evidence: [check_odd_distances.json]
tags: [convergence, inverse-trees, descent, graph-distance]
---

# Any odd target coprime to three can be the unique nearest smaller vertex

## Statement

Let $S(x)=(3x+1)/2^{v_2(3x+1)}$ on the positive odd integers. Give each edge $x\to S(x)$ length one in either direction. Write $d(x,z)$ for the resulting graph distance and $\tau(z)$ for the first $t\ge0$ with $S^t(z)=1$. Use infinity for disconnected vertices or a missing visit.

Fix a positive odd target $c$ coprime to 3 and integers $R\ge1$ and $B\ge R+1$. Infinitely many $n>c$ have their first $R$ odd steps of valuation one and $S^{R+1}(n)=c$. They can be chosen so that **every** positive odd $z<n$ satisfies

$$
\min\{d(n,z),B+1\}
   =\min\{R+1+d(c,z),B+1\}.                         \tag{1}
$$

Thus $c$ is the unique closest smaller vertex, at distance $R+1$. With $c=1$ these starts provably reach 1, and $d(1,z)=\tau(z)$ because each shortest path to the fixed point follows the forward orbit. The radius $B$ can be specified independently of $R$. On a full arithmetic progression the distance to the nearest smaller odd vertex also equals $R+1$, witnessed by the first forward descent there.

## Proof

**Protecting the ascent.** For any odd $n>1$, set $a=v_2(n+1)-1$, $b=v_3(n-1)$. For all $0\le i\le a$ the orbit follows the increasing formula
$x_i=(3/2)^i(n+1)-1$. If $S^t(y)=x_i$ for a positive odd $y$, then

$$
                   t\le i+b\quad\Longrightarrow\quad y\ge n.    \tag{2}
$$

Here the inverse exponents have no upper bound. Each inverse step takes $v$ to $I_e(v)=(2^e v-1)/3$ for some $e\ge1$. On positive inputs $I_e(v)+1\ge(2/3)(v+1)$. If $t<i$ this gives $y+1\ge(3/2)^{i-t}(n+1)>n+1$.

Suppose $i\le t\le i+b$. Apply the same sequence of inverse maps to the auxiliary value $c_0=2(3/2)^i-1$. Write $c_\ell$ for its value after $\ell$ steps, $E_\ell$ for their exponent sum, and
$A_\ell=2^{E_\ell-i}3^{i-\ell}$. The corresponding physical state equals $c_\ell+A_\ell(n-1)$ by affinity. Up through $\ell=i$, the lower bound just used gives $c_\ell+1\ge 2(3/2)^{i-\ell}\ge2$. For $i\le\ell\le t$, the difference $A_\ell(n-1)$ is an even integer since $E_\ell\ge\ell$ and $3^{\ell-i}\mid n-1$. Thus each of these auxiliary states is an odd integer. Starting from $c_i\ge1$, they remain positive because $I_e(v)>0$ at every positive integer $v$. Finally $I_e(v)+1\le (2^e/3)(v+1)$ gives $2\le c_t+1\le2A_t$. Hence $A_t\ge1$ and $y=c_t+A_t(n-1)\ge n$. This comparison specializes Weaver's positive comparison root to a pure ascent.

**Landing at the prescribed target.** Choose an arbitrarily large exponent $e$ satisfying
$$
  2^e c\equiv -2+3^{R+1}2^{1-R}\pmod {3^{R+1+B}},
  \qquad
  n=2^R\frac{2^e c+2}{3^{R+1}}-1 .                                  \tag{3}
$$
The negative exponent of 2 denotes a modular inverse. Both $c$ and the right side of the congruence are units, and 2 generates the units modulo any $3^h$. Indeed $4-1=3$ and cubing $1+3^j u$, with $3\nmid u$ and $j\ge1$, raises the valuation of its difference from 1 by exactly one. Thus 4 has order $3^{h-1}$ and 2 has order $2\cdot3^{h-1}$. Taking larger representatives of an exponent class gives distinct positive $n>c$. The quotient in (3) is an even integer, so $2^{R+1}\mid n+1$. The congruence gives $n\equiv1\pmod {3^B}$. The ascent formula yields $3x_R+1=2^e c$, proving that the next odd site is $c$. Every odd image is coprime to three, as required by this last step.

A shortest undirected path follows forward edges to a common point and then inverse edges. After traversing an edge backwards, the only forward edge returns immediately to the preceding vertex. A shortest path to $z<n$ of length at most $B$ therefore gives $S^i(n)=S^t(z)$ with $i+t\le B$. If $i\le R$, (2) excludes this meeting because $t\le B\le b$. Otherwise the path from $n$ passes through $c$ on its first $R+1$ forward edges, so it costs at least $R+1+d(c,z)$. Whenever $c$ and $z$ are connected, concatenating the path from $n$ to $c$ with a shortest path from $c$ to $z$ gives the reverse bound on $d(n,z)$. If they are disconnected, $n$ lies in the component of $c$ and both sides of (1) are capped. These cases prove the formula.

**A progression realizing the nearest-smaller distance.** Fix a choice from (3) with $2^{R+e}>3^{R+1}$. All $n'=n+2^{R+e+1}3^B j$, $j\ge0$, have the same prescribed odd exponents through the $(R+1)$st step and the same ternary residue. The final site there is $c+3^{R+1}(n'-n)/2^{R+e}<n'$. The first $R$ steps increase. Equation (2) excludes every path of length at most $R$ to a smaller odd integer, proving the assertion about the progression.

## Certificates

The [integer replay](check_odd_distances.py) verifies the prescribed ascents, visits to several targets and exclusions on finite examples. Its inverse search prunes branches using the minimum possible value after all remaining odd steps. The [receipt](check_odd_distances.json) records the search and the four scaled controls. It also tests all smaller starts in a finite example whose target lies on a nontrivial control cycle.

## Remarks

Weaver proved extra inverse-depth bounds for ternary multiples and for a shifted class of multiples of three. A subsequent paper used the positive comparison root 1 on the exact layers $v_3(n-1)=b$, including the shifted-height inequality and the clearing of the dyadic denominator used in (2). Our use of this comparison is elementary. The added conclusion is (1), which specifies all smaller vertices throughout a prescribed undirected ball at any supplied odd unit target. Every component contains such a target, since every forward image is coprime to three. Thus this finite pattern occurs in every component, regardless of its eventual behavior. The earlier notebook construction prescribes a first drop and controls the change in predecessor *density*. [Weaver's comparison arguments](../../../../sources/weaver-2026-inverse-minima-and-positive-comparison-roots.md) · [First drops and predecessor density](../small-predecessor-gains-with-prescribed-first-drop/README.md)

For each $d\in\{5,7,13,61\}$, scaling all sites by $d$ intertwines $S$ with the odd-only $3x+d$ map. Every odd predecessor of a multiple of $d$ is itself divisible by $d$, since $3$ is invertible modulo $d$. Thus the component of $dc$ is the scaled component of $c$. It realizes the same distances, with $dc$ as the unique nearest smaller vertex of the scaled examples. These examples give lower bounds on how far a search for a smaller source must go. Descent from arbitrary positive integers remains open.
