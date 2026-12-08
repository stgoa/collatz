---
id: rational-cover-images-have-zero-orbit-density
kind: result
title: Rational images of fixed covers have zero density along a nonrepeating orbit
status: written
claim: >
  For each fixed positive odd b and finite cover of the projective line over Q
  by a smooth projective geometrically integral curve, with at least two
  distinct finite geometric branch values, the time density of visits to its
  rational image tends to zero uniformly over long simple positive 3x+b
  shortcut segments, and on the odd clock of each nonrepeating positive orbit.
  For an explicit cover and a positive rational delta, all primitive positive
  cycles with at least a delta fraction of odd sites in the image are
  effectively enumerable by a terminating algorithm.
authors:
  - Codex arithmetic research (GPT-6, directed by Santiago Armstrong)
  - Codex convergence research (GPT-6, directed by Santiago Armstrong)
assumes: [levin-2008-effective-runge]
created: 2026-12-08
certificates: [check_cover_windows.py]
evidence: [check_cover_windows.json]
tags: [algebraic-curves, integral-points, orbit-density, odd-only, shortcut]
---

# Rational images of fixed covers have zero density along a nonrepeating orbit

Fix a positive odd $b$. Use the unabsorbed shortcut map $T(n)=n/2$ for even $n$ and $T(n)=(3n+b)/2$ for odd $n$. Its odd-only map sends $x$ to $(3x+b)/2^{v_2(3x+b)}$. Let $\pi:C\to\mathbb P^1$ be a finite morphism over $\mathbb Q$ from a smooth projective geometrically integral curve. Assume its branch values over $\overline{\mathbb Q}$ include two distinct finite points. A positive integer is a **hit** if it is the image of a rational point of $C$.

There is a computable integer $K$, independent of the window length $W$, with the following property. For every $W\ge1$, the positive starts with more than $K$ hits among $n,T(n),\ldots,T^{W-1}(n)$ form an effectively determinable finite set $E_W$. In particular:

- The hit fraction tends to zero uniformly over length-$J$ shortcut segments with pairwise distinct states as $J\to\infty$. On every individual nonrepeating positive orbit, hits have zero upper Banach density on the shortcut clock and zero natural density on the odd clock.
- Given equations for the cover and $0<\delta\le1$ rational, one can compute the complete finite list of primitive positive cycles on which at least a $\delta$ fraction of odd sites are hits. The algorithm below gives a period bound from one finite window. It leaves open the existence of cycles with a smaller hit fraction.

## Distinct branch values along a parity word

For a fixed shortcut word the state at index $i$ is $F_i(n)$, where $F_i(X)=(3^{a_i}X+c_i)/2^i$, $a_i$ counts odd departures and $c_i$ is integral. For $i<j$ the intervening word has length $l=j-i$, odd count $a$ and affine map $G=F_jF_i^{-1}=(3^aX+c)/2^l$. If the two pullbacks $F_i^{-1}(\beta)$ and $F_j^{-1}(\beta)$ coincide, then $G(\beta)=\beta$. Its sole fixed point $c/(2^l-3^a)$ is rational with odd denominator. For an actual trajectory this also gives

$$3^a(T^i n-\beta)=2^l(T^j n-\beta).$$

If some finite branch value is nonrational or has even reduced denominator, use that same value at every hit. Its pullbacks are distinct. Otherwise choose two distinct finite rational branch values $\beta_0,\beta_1$ with odd denominators. Choose $k\ge1$ so they differ modulo $2^k$. At a hit $T^in$ select one of them unequal to $T^in$ modulo $2^k$. Two occurrences selecting the same value and having the same pullback must then differ by fewer than $k$ clocks, by the displayed equality. Each pullback location accounts for at most $2k$ selected occurrences. Thus $r$ hits produce at least $r/u$ distinct finite branch values of the pulled-back covers over the starting-coordinate line, for a computable $u$ (respectively $1$ or $2k$).

## Growing global degree and bounded degree at infinity

At the $r$ chosen indices take the fiber product of the covers $\pi(P_i)=F_i(X)$. Off their branch loci they are finite étale. Each geometric component of that product dominates every factor, since its generic field contains a copy of each factor field over $\overline{\mathbb Q}(X)$. Let $N$ be its degree over the base, and let $s$ be the number of finite geometric branch values of $\pi$. Greedily adjoin factor fields whose covers have a branch value outside the union of those previously used. At each such point the preceding compositum remains unramified: finite étale algebras stay étale under tensor product and passage to a connected component. The new field is therefore absent from the preceding compositum. Adjoining it at least doubles the degree. Since each choice covers at most $s$ finite values, this proves $N\ge 2^{r/(us)}$ whenever the chosen indices realize the preceding branch count. This argument applies to each component separately.

Write $v=1/X$. All the local branches over infinity of **all** these affine pullbacks split in a single extension

$$L((v^{1/e})) / \mathbb Q((v)),$$

of degree $M=e[L:\mathbb Q]$, independent of the parity word and its length. To see this, take $e$ to be the least common multiple of the order of the pole of $\pi$ at each point over infinity. Make those finitely many points and their local parameters $t$ rational over a number field. At each such point $1/\pi=c t^{e_0}(1+O(t))$, $c\ne0$. Adjoin an $e_0$-th root of $c$. The binomial series for the unit and inversion of the resulting parameter identify the local expansion field with Laurent series in $(1/\pi)^{1/e_0}$. Take $L$ Galois, also containing the $e$-th roots of unity, $2^{1/e}$ and $3^{1/e}$. For $F_i(X)=aX+h$ the substitution reads

$$(1/F_i(X))^{1/e_0}=a^{-1/e_0}v^{1/e_0}(1+(h/a)v)^{-1/e_0}.$$

Here $a=3^{a_i}/2^i$, so every indicated root of the leading coefficient belongs to $L$. This accounts for all local conjugates and all factors of the product. For a geometrically integral component defined over $\mathbb Q$, every completed factor over infinity embeds in the displayed extension, hence has degree at most $M$. The sum of these local degrees over the closed points at infinity equals $N$. If $N>M$, the function $X$ on the smooth normalization has at least two distinct closed poles over $\mathbb Q$.

## Effective finite windows

Choose $r$ with $2^{r/(us)}>M$ and put $K=r-1$. The constants can be obtained from the branch loci, pole orders and leading local coefficients of the given cover. Fix $W$, and enumerate its finitely many words and subsets of $r$ indices (there are none if $W<r$). Keep those for which the union of finite pullback branch loci has at least $r/u$ elements. The selection argument shows that this includes every pattern realized by $r$ actual hits.

A rational lift at each chosen time gives a rational tuple on the fiber product. The branch fibers omitted above have finitely many effectively computable base coordinates. Elsewhere the product is smooth, and a rational point lies on a unique geometric component, which must be defined over $\mathbb Q$. Compute the smooth projective normalization of each such component and apply the effective Runge theorem to $X$ with $S=\{\infty\}$. Its two closed poles imply that the rational points above integer values of $X$ form an effectively determinable finite set. Only the base coordinate is required to be integral. [Levin, Theorem 1.2](../../../../sources/levin-2008-effective-runge.md)

The Runge argument can be seen directly here. Riemann–Roch gives nonconstant rational functions $f,g$ over $\mathbb Q$ with poles supported on two disjoint closed poles. They are integral over $\mathbb Q[X]$, as they are regular above the affine line. After multiplying by integer constants they are integral over $\mathbb Z[X]$, so both take integer values at rational points with integral $X$. Their poles are disjoint on the compact real curve. Thus $\min(|f|,|g|)$ is bounded there, treating an individual pole value as infinity. A bound can be found by testing successive integers using real algebraic quantifier elimination in projective charts. Each of the two functions has finite, computable fibers over the resulting finite integer lists. This also explains the role of the integrality of the original starting value.

Take the union of the finitely many candidate base values. Test their true integer trajectories and rational membership in each finite fiber of $\pi$ to recover $E_W$ exactly. The construction asserts termination without a practical bound on its runtime.

## Passage to one orbit and to cycles

Partition a simple length-$J$ shortcut segment into length-$W$ windows and a remainder. Each exceptional start can appear only once. The number of hits is at most $KJ/W+W(|E_W|+1)$. First let $J\to\infty$ at fixed $W$, then let $W\to\infty$. The bound is independent of the start of the segment.

For odd sites $x_0,\ldots,x_m$ write $P$ for the total number of shortcut clocks between $x_0$ and $x_m$. Multiplying $2^{a_i}x_{i+1}=3x_i+b$ gives $P\le m\log_2(3+b)+\log_2(x_0/x_m)$. On a single nonrepeating positive orbit, $P/m$ is bounded for prefixes and all shortcut sites are distinct. Its odd hit fraction therefore tends to zero as well.

For a primitive cycle with $m$ odd sites and $P$ shortcut phases, $P\le m\log_2(3+b)$. Sum the hit counts in all $P$ cyclic windows of length $W$, including windows that wrap. Each hit appears $W$ times and at most $|E_W|$ starts are exceptional. If at least $\delta m$ odd sites are hits, then

$$W\delta m\le PK+W|E_W|,\qquad (\delta-K\log_2(3+b)/W)m\le |E_W|.$$

Choose an integer $W>2K\log_2(3+b)/\delta$. This bounds $m$ by $2|E_W|/\delta$. For every resulting possible $m$, enumerate positive valuation words with $2^P\le(3+b)^m$. Their affine return has slope $3^m/2^P\ne1$, so each word has at most one rational fixed point. Retain positive odd integer realizations with the specified exact valuations, minimal period and hit fraction, identifying rotations. This completes the cycle algorithm.

## A cubic example and scope

For $\pi(t)=t^3-t+1$, the two finite branch values have minimal polynomial $27(z-1)^2-4$. Their pullbacks under a rational $F_i$ are conjugate pairs, with distances proportional to $2^i/3^{a_i}$. These distances differ at distinct clocks. Two such irreducible pairs cannot intersect without coinciding. Each added factor consequently doubles the current degree at least once. At infinity one may take $e=3$ and $L=\mathbb Q(\zeta_3,\sqrt[3]2,\sqrt[3]3)$, giving $M\le54$. Therefore **six hits** in a fixed shortcut window have only finitely many possible starting integers, effectively determinable. The fixed odd orbit $1$ lies in this image.

The [certificate](check_cover_windows.py) checks the distinct conjugate pairs on finite parity words and directly replays positive cycles of the $3x+1$, $3x+5$, $3x+7$, $3x+13$ and $3x+61$ maps. Its [receipt](check_cover_windows.json) gives the actual image hits on those cycles. It does not perform the general curve enumeration.

The [squarefree-height result](../squarefree-height-along-odd-orbits/README.md) and [three-squareclass result](../three-odd-squareclasses-bound-orbit-visits/README.md) study squareclasses along an orbit. Here the test allows arbitrary rational lifts of a single fixed cover with two finite branch values. Pakovich studies intersections with value sets along iterations of a single rational function of degree at least two. The shortcut dynamics use two affine branches selected by parity. Novelty beyond the sources checked is undetermined. [Pakovich, *Algebraic curves and arithmetic of orbits*](https://arxiv.org/abs/1801.01985)
