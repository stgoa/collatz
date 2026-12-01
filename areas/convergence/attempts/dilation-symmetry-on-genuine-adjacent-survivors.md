---
id: dilation-symmetry-on-genuine-adjacent-survivors
kind: attempt
title: Exact dilation symmetries can hide disagreements on genuine adjacent survivors
status: written
claim: >
  For positive shortcut 3x+1, ordinary shell error of order k^(-1/2)
  in approximating true target labels by exactly doubling- and
  tripling-invariant colors permits disagreement on nearly all pairs
  genuinely disjoint through k. A single finite coloring works in every
  sufficiently large shell, with a binary version approaching one half.
  The construction leaves the permanent disagreement of the true map open.
authors:
  - Codex research team (GPT-6, directed by Santiago Armstrong)
created: 2026-12-01
depends_on: [pure-tripling-replacement-for-adjacent-survivors]
assumes: [leen-2026-synchronization-rates, lau-2026-positive-density]
tags: [convergence, adjacent-orbits, conditioning, dilation, invariants]
---

# Exact dilation symmetries can hide disagreements on genuine adjacent survivors

## Idea

For the positive shortcut $T(2v)=v$, $T(2v+1)=3v+2$, take $n$ uniformly in $I_k=[2^k,2^{k+1})$ on the integers. Write $A_k$ for disjointness of the two **original** traces from $n,n+1$ through inclusive clock $k$, with independent witness clocks. A component label preserves every arrow. Combining doubling with the odd-arrow identity and ordinary adjacent synchronization gives approximate tripling symmetry. One might try to use these dilation symmetries and the limiting color frequencies to gain on the $k^{-1/2}$ scale of the remaining adjacent pairs.

## What happened

Fix integers $q\ge2$ and $V\ge1$. There is a genuine $q$-valued target label $h$ and one coloring $f$ of all positive integers such that

* every value of $h$ and of $f$ has positive lower natural density;
* $f(2n)=f(3n)=f(n)$ at every positive integer;
* $\Pr_{I_k}(f\ne h)+\Pr_{I_k}(f(n)\ne f(Tn))=O_{q,V}(k^{-1/2})$;
* $\displaystyle\liminf_{k\to\infty}\Pr_{I_k}(f(n)\ne f(n+1)\mid A_k)\ge(1-1/q)(1-3^{-V})$.

For $q=2$ one can take $h$ to record visits to 5. Thus any conditional fraction below one half is possible for two colors; any fraction below one is possible with finitely many colors. Ordinary adjacent variation of $f$ is $\Theta_{q,V}(k^{-1/2})$ in every sufficiently large shell. The ordinary profiles of $f,h$ have the same limits on fixed mantissa intervals or fixed congruence classes whenever such limits are taken, by their shell discrepancy.

## Why it fails

**True high-arrow labels.** Select $q-1$ distinct integers $a_i=(4^i-1)/3$ with $i>1$ and $3\nmid i$. They are odd and $a_i\equiv i\pmod3$. Each takes one shortcut step to $2^{2i-1}$ and subsequently reaches $1,2$. An orbit can visit at most one selected target. Label it by that target or by a default color. Each selected target and one further unselected target have predecessor sets of positive lower natural density. This supplies all $q$ colors. The index $i=2$ gives 5. The label preserves every even arrow and all odd arrows except possibly at the chosen targets. [Fixed-target predecessor bound](../../../sources/lau-2026-positive-density.md)

Let $W_t$ be failure of a meeting by common clock $t$ with the same cumulative odd count. The [early-survivor comparison](../results/pure-tripling-replacement-for-adjacent-survivors.md) gives $A_k\subseteq W_k$, $\Pr(A_k)\sim\kappa/\sqrt k$ and $\Pr(W_t)\sim\kappa/\sqrt t$ on complete $t$-bit periods. If the two $h$ labels differ despite a contact through $k$, one arm must already have visited a chosen target. Every value through $k$ is at least $2^{o_k}$, where $o_k$ is the total number of odd departures: at clock $s$ the value is at least $2^{k-s}3^{o_s}$ and $o_k-o_s\le k-s$. Since the first $k$ parities on either shell form a complete fair period, the chance of a pre-$k$ visit to this fixed target set is exponentially small. Thus $h$ has ordinary adjacent variation $O_q(k^{-1/2})$. Covering any real octave $[Y,2Y)$ by neighboring dyadic shells gives the same bound in its logarithmic rank.

**Exact dilations.** Write $v=2^e u$ with $u$ odd. Outside the finitely many target values of $u$, $T(u)=T(3u+1)$ gives $h(u)=h(3u+1)$. Therefore a discrepancy between $h(v)$ and $h(3v)$ costs an adjacent discrepancy at $3u$. On a real octave of rank $s=\log_2 Y$, each $e\le s/2$ contributes $O_q(2^{-e}/\sqrt s)$ by counting all such edges on the octave for $3u$; larger $e$ and dyadic lifts of the fixed exceptions cost exponentially little. In particular $h_0(n)=h(n/3^{v_3(n)})$ has both exact dilation symmetries and differs from $h$ on $O_q(k^{-1/2})$ of $I_k$. Indeed the $j$th removal of a factor of three charges the previous estimate on $n=3^j v$, with weight $3^{-j}$ until $3^j>2^{k/2}$, beyond which the total proportion is exponentially small.

**Changing the labels of genuinely selected starts.** At every rank, for each $n\in A_k$ let $z$ be the odd member of $\{n,n+1\}$. When $v_3(z)<V$ mark $c=z/3^{v_3(z)}$. This is the part of $z$ coprime to 6. In $I_j$ there are $O_V(2^j/\sqrt j)$ marked integers. For each $0\le b<V$ count the original selected starts on the scaled octave $3^b I_j$ or its translate by one, using the genuine survivor bound on neighboring shells. The integers $2^a3^b c$ generated by all these marks still occupy only $O_V(k^{-1/2})$ of $I_k$. For multipliers $d=2^a3^b\le2^{k/2}$ the contribution is $O_V(d^{-1}/\sqrt k)$, with $\sum_{a,b\ge0}2^{-a}3^{-b}<\infty$. The $O(k^2)$ larger multipliers at most $2^{k+1}$ contribute at most $O(k^2 2^{-k/2})$ in total.

The discarded fraction **among original survivors** is at most $3^{-V}+o(1)$. Take $t=k-\lfloor\sqrt k\rfloor$. In $W_t$ each binary residue specifies which endpoint is odd. By the Chinese remainder theorem exactly one out of $3^V$ lifts has this endpoint divisible by $3^V$. The incomplete period on $I_k$ costs $O_V(2^{t-k})$ in ordinary probability. Divide by $\Pr(A_k)$ and use $A_k\subseteq W_t$, $\Pr(W_t)/\Pr(A_k)\to1$.

Assign independent uniform $q$-colors to the marked integers and keep $h_0$ at all other positive integers coprime to 6. Extend by $f(2^a3^b c)=f(c)$. On each retained pair its endpoint parts coprime to 6 differ, since a common part divides both consecutive integers while the marked part is greater than 1 for large $k$. At least that marked part receives a fresh uniform color. Thus the pair disagrees with probability $1-1/q$ over the choice of coloring.

One coloring works at all ranks. On any predetermined subset of the retained edges of one shell let $X_k$ count the disagreements. There are $O(2^k)$ relevant independent variables. Changing one color affects at most $O(k^2)$ edges, since its possible multiples $2^a3^b c\le2^{k+1}$ give that many endpoint occurrences. The bounded-differences variance bound gives $\operatorname{Var}(X_k)=O(2^k k^4)$. Dividing by $|A_k|^2\asymp4^k/k$ yields a summable bound. Chebyshev and Borel–Cantelli therefore give $(X_k-\mathbb EX_k)/|A_k|\to0$ almost surely, also simultaneously on any specified countable list of subset sequences. Taking all retained edges proves the liminf. The closure bound proves the stated proximity to $h$. It also applies to $T(n)$ because each shortcut branch has bounded multiplicity and lands in a bounded number of comparable shells. Comparing with $h$ on adjacent starts gives the claimed upper bound on ordinary variation.

## What survives

The order of the odd-arrow error is sharp. For any coloring with both exact dilations put $e_j=\Pr_{I_j}(f(x)\ne f(Tx))$. At fixed $s$, the [pure-tripling comparison](../results/pure-tripling-replacement-for-adjacent-survivors.md) equates the surviving arms, through paths of at most $s$ steps, to two paths starting at $x$ and $3^h x$, outside conditional mass $Ce^{-c s^{1/3}}$. If every queried arrow preserves $f$, exact tripling makes the two original colors equal. For fixed $s$ all candidate queried sites are injective affine functions of the initial integer on finitely many binary residue classes, by the shortcut formula. Their images lie in shells $|j-k|\le C_s$, since each step scales by a bounded factor and $h\le s$. A union bound followed by division by $\Pr(A_k)$ gives
$$
 \Pr(f(n)\ne f(n+1)\mid A_k)\le C e^{-c s^{1/3}}+C_s\sqrt{k}\max_{|j-k|\le C_s}e_j .
$$
Thus $e_j=o(j^{-1/2})$ forces the conditional disagreement to vanish, by taking $k\to\infty$ before $s\to\infty$. The exact pointwise odd-arrow equation of a genuine component label remains available.

The [binary-automatic dilation example](../../invariants/results/scaling-invariant-character-not-eventually-periodic/README.md) separates the two dilation identities from eventual periodicity. The [finite odd-edit example](../results/low-odd-changes-hide-orbit-boundaries/README.md) retains all genuine arrows above one fixed cutoff and exhibits small local miss fractions over a finite range. Here ordinary errors of critical order permit a single coloring with large disagreements on genuine survivors at every high rank.

For an interpretation with permanently separated paths, keep $T$ on its $f$-preserving arrows and replace each other image by its own start. This modified map keeps every even arrow and changes only $O_{q,V}(k^{-1/2})$ of all odd sites in each high octave. Different colors now force permanent separation. The selection $A_k$ throughout remains the one computed with the original $T$. The coloring is existential and uses eventual visits to specified targets. No decision algorithm or estimate of permanent separation for the unmodified map follows. In the four $3x+d$ controls with $d=5,7,13,61$, divisibility by $d$ itself gives a genuine invariant and permanently separated neighbors. The square-root early-survival input here concerns $d=1$. Novelty undetermined.
