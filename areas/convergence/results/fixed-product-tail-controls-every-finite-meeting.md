---
id: fixed-product-tail-controls-every-finite-meeting
kind: result
title: A power tail for the fixed component product controls every finite meeting
status: written
claim: >
  For positive shortcut 3x+1, the fixed within-component product distance has
  a positive moment exactly when every pair of positive integers whose trajectories
  meet has a meeting deadline bounded by one polynomial in their sizes. A computable
  modulus for the vanishing of that tail exists exactly when eventual orbit intersection
  for this fixed map is decidable. Neither property is assumed or proved.
authors:
  - Codex research team (GPT-6, directed by Santiago Armstrong)
created: 2026-12-01
depends_on: [one-terminal-law-prices-ordinary-finite-meeting-bands, one-fixed-tail-bounds-late-adjacent-survivors]
assumes: [wren-2026-fixed-valuation-syracuse-atoms]
tags: [convergence, coalescence, inverse-trees, shortcut, computability]
---

# A power tail for the fixed component product controls every finite meeting

## Statement

For the positive shortcut $T(2v)=v$, $T(2v+1)=3v+2$, write $M(x,y)$ for the least $\max(i,j)$ with $T^i(x)=T^j(y)$, or $\infty$ if the two paths never meet. Let $\pi$ be the [fixed terminal law](one-terminal-law-prices-ordinary-finite-meeting-bands.md). Choose an eventual-meeting component $C$ with probability $\pi(C)$, then independently sample two sites in it from $\pi(\cdot\mid C)$. Write $h(t)$ for the probability that their finite distance exceeds $t$. This is the scalar law appearing in the [bound on actual late adjacent survivors](one-fixed-tail-bounds-late-adjacent-survivors.md).

Then $h(t)=O(t^{-\delta})$ for some $\delta>0$ if and only if there are constants $B,D>0$ such that
$$
 M(x,y)\le B(xy)^D\qquad\text{whenever }M(x,y)<\infty.                       \tag{1}
$$
Existence of some positive moment is equivalent to existence of some positive power tail. There is also a computability equivalence. A computable modulus means a total algorithm that, given $j\ge1$, returns an integer $L(j)$ for which $h(t)\le 2^{-j}$ for all $t\ge L(j)$. Such a modulus exists if and only if an algorithm decides, on every positive input pair, whether $M(x,y)<\infty$.

## Proof

**Two incomparable predecessor trees.** From each start $x$, remove its initial factors of two. If its odd part is divisible by three, take one induced odd step, removing all factors of two from $3u+1$. One obtains an odd $a$ coprime to three in $O(1+\log x)$ shortcut clocks, of size $O(x)$. Do the same for $y$ to obtain $b$. If $a=b$ the two initial pieces already give the required bound. Otherwise consider the parents of $a$ for the induced odd map $U(u)=(3u+1)/2^{v_2(3u+1)}$.

Among $3\le e\le14$ there are six exponents of the parity satisfying $2^ea\equiv1\pmod3$. Their powers modulo 9 cycle twice through the three classes $1,4,7$ after multiplication by $a$, because $2^2$ has order three modulo 9. Exactly four therefore give $9\nmid2^ea-1$. The integers
$$
 p=(2^ea-1)/3
$$
for those four exponents are distinct odd units, with $U(p)=a$ in at most 14 shortcut steps. For a given root there is at most one periodic odd parent, namely its predecessor on its cycle if it is periodic. A single forward orbit visits at most one *nonperiodic* odd parent of that root: after it visits one, the next odd state is the root, and any different parent it visits subsequently must recur on a circuit with the root. Consequently the two forward orbits of $a,b$ meet at most three candidate parents of $a$. Choose $p_a$ outside both orbits. Independently choose $p_b$ outside both for the root $b$.

These two odd parents are incomparable. They are distinct since their odd successors differ, and every subsequent odd site from $p_a$ lies on the orbit of $a$, excluding $p_b$. The reverse conclusion follows the same way. This includes a root on the $1,2$ cycle. For example $a=1,b=5$ allow $p_a=85,p_b=13$: the intervening even sites are $128,64,32,16,8,4,2$ from 85 to 1, and $20,10$ from 13 to 5.

Every pair of starts visiting the respective incomparable parents has all its common states at or after both marked visits on the two clocks. A common state before both would put the two parents on the same future ray; a common state before just one would make that parent reachable from the other. It follows that if $t=M(p_a,p_b)<\infty$, every such predecessor pair has a finite deadline at least $t$. The original pair has deadline at most $t+O(1+\log(xy))$, by the triangle inequality and the bounded parent segments. Finiteness is equivalent for the original and marked pairs.

**Testing the two trees with independent ordinary samples.** Set $k=\lfloor t/32\rfloor$ for large $t$. If $2^k<\max(p_a,p_b)$ then $t=O(1+\log(xy))$ already. Otherwise sample two independent integers uniformly from $[1,2^k]$. The finite predecessor floor gives probability at least $c/(p_a p_b)\ge c'/(xy)$ that they visit their respective parents. [Wren, Theorem 1](../../../sources/wren-2026-fixed-valuation-syracuse-atoms.md)

Omit the upper singleton $2^k$ and ranks below $k/2$ on either arm, at a total cost $O(2^{-k/2})$. Conditional on their two remaining ranks $j,j'$, the inputs are independent ordinary shell starts. Couple each separately to the stationary law $\pi$. The two representatives are independent; the error that either is not physically visited by $7k$ is $O(k^{-c_0})$, uniformly for $k/2\le j,j'<k$. A finite contact no earlier than $t$ then requires these two representatives to be in the same component with $M>t-7k-1$: a contact of the latter by $t-7k-1$ would give an original contact before $t$. Under independent sampling from $\pi$ this same-component tail weights each conditional component test by $\pi(C)^2$, bounded by the weight $\pi(C)$ in $h$. Thus
$$
 \frac{c'}{xy}\le h(t-7k-1)+C k^{-c_0}.                                   \tag{2}
$$
The constants are uniform over original pairs. A power bound on $h$ gives a polynomial bound on $t$ by (2), and hence (1). Conversely both marginals of the within-component product are $\pi$, which has a polynomial tail in the size of its sampled integer. Under (1), $M>t$ forces at least one sampled integer to exceed $(t/B)^{1/(2D)}$, giving a power tail for $h$. The tail-integral formula and Markov's inequality prove the assertion about positive moments.

**An effective modulus.** If the finite-meeting relation is decidable, one can compute $D_R$, the largest finite $M$ for $x,y\le R$. First classify all those pairs. For each positive verdict, extend the two finite traces until they meet and find its least deadline. For $t\ge D_R$, $h(t)\le2\pi\{z>R\}$. The polynomial size tail thus gives a computable modulus by increasing $R$ with the requested precision.

Conversely a computable modulus, together with (2), gives one computable bound for every finite marked deadline as a function of the input sizes. Choose the requested precision with $2^{-j}<c'/(4xy)$ and take $t$ large enough that $t-7\lfloor t/32\rfloor-1\ge L(j)$ and $C\lfloor t/32\rfloor^{-c_0}<c'/(4xy)$. Then (2) is impossible. The elementary size exception and the initial and parent clock costs are computably bounded as well. Simulating both original paths up to this bound decides whether they ever meet. This is an equivalence about **existence** of algorithms: a rational lower bound below each positive constant and an integer upper bound above each finite coefficient can be hardwired. The argument does not extract numerical constants from the external theorems or assume that $\pi$ is a computable measure.

## Remarks

No convergence hypothesis or classification of the components is needed. The lower argument uses two independent predecessor samples solely to test the proposed scalar $h$. The actual adjacent survivors need not have independent components or independent clocks. An upper power bound on the actual survivor miss rate alone does not supply the product-law premise used in (2).

## History

2026-12-01. Written to establish the worst-case cost of an effective terminal product-law estimate.
