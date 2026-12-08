---
id: three-odd-sites-force-large-squareclass-disagreement
kind: result
title: Three nearby odd sites force a large product of primes with differing valuation parity
status: written
claim: >
  Assume the announced degree-four number-field abc inequality. For every ε>0,
  any three odd sites at distinct times spanning J shortcut steps of the positive
  3x+1 map, with first value x, obey log x ≤ (1+ε) log(r01 r02 r12) + Aε J + Bε
  for effective constants, where rij is the squarefree part of the product of
  the two values. For 0≤θ<1/4 there are effective cθ,Hθ such that in any window
  of at most cθ log H shortcut steps, H≥Hθ, the unordered pairs among odd
  sites of height at least H with rij≤H^θ form a matching with at most one edge.
authors:
  - OpenAI Codex research sessions (GPT-6, directed by Santiago Armstrong)
created: 2026-12-08
assumes: [alpoge-2026-announced-number-field-abc]
certificates: [check_squareclass_matching.py]
evidence: [check_squareclass_matching.json]
tags: [squareclasses, valuation-parity, odd-orbits, number-field-abc]
---

# Three nearby odd sites force a large product of primes with differing valuation parity

## Statement

Use the positive shortcut map $T(x)=x/2$ for even $x$ and $T(x)=(3x+1)/2$ for odd $x$, continuing through cycles. Write $\operatorname{sf}(u)=\prod_{v_p(u)\text{ odd}}p$ for the squarefree part of a positive rational $u$. Mark three odd values $x_0,x_1,x_2$ in chronological order. Let $J$ be the number of shortcut steps from the first mark to the last, including all intervening halvings. The marked times must be distinct. Their values may repeat.

Write $r_{ij}=\operatorname{sf}(x_i x_j)$. A prime divides $r_{ij}$ exactly when its valuations at $x_i,x_j$ have different parities. Hence $r_{01}r_{02}r_{12}=P^2$, where $P$ is the product, with each prime counted once, of all primes whose three valuation parities differ somewhere. Under the [announced number-field abc inequality](../../../../sources/alpoge-2026-announced-number-field-abc.md), for every $\varepsilon>0$ there are effective $A,B$ such that
$$
 \log x_0\le(1+\varepsilon)\log(r_{01}r_{02}r_{12})+AJ+B. \tag{1}
$$
In particular, if $J=o(\log x_0)$ along a sequence with $x_0\to\infty$, then $P\ge x_0^{1/2-o(1)}$. All logarithms are natural.

For $0\le\theta<1/4$, take a window of at most $c_\theta\log H$ shortcut steps and retain any odd sites of value at least $H\ge H_\theta$. Join two marked times by an undirected edge when $r_{ij}\le H^\theta$. **There is at most one such pair in the entire window.** The graph is a matching and deleting at most one mark leaves all pairwise squarefree parts greater than $H^\theta$. The constants $c_\theta,H_\theta$ are given below. Values at unmarked times may be smaller than $H$. At $\theta=0$, each squareclass occurs at most twice among the marks, including the class of perfect squares.

## Proof

**Affine offsets.** Restart the clock at $x=x_0$. Write $t_i$ for the clock of $x_i$, and $a(t)$ for the number of odd departures before $t$. With $a_i=a(t_i)$, iteration gives
$$
 \frac{2^{t_i}x_i}{3^{a_i}}=x+\delta_i,\qquad
 \delta_i=\sum_{\substack{0\le t<t_i\\ T^t(x)\ \mathrm{odd}}}\frac{2^t}{3^{a(t)+1}}.
$$
Each earlier mark is itself an odd departure, so $0=\delta_0<\delta_1<\delta_2<2^J$. The denominators divide $3^J$. Each nonzero offset difference has numerator of absolute value at most $6^J$ in lowest terms. Put $u_i=\sqrt{x+\delta_i}>0$ and $w_i=u_i/u_0$. The squareclass of $w_i^2$ has representative $k_i=\operatorname{sf}(2^{t_i}3^{a_i}x x_i)$, with $k_0=1$.

**Two equal signatures.** If $k_i=k_j$ for $i<j$, the positive numbers $3^J u_i$ and $3^J u_j$ have integer squares in the same squareclass. They are distinct positive integer multiples of the same square root of a squarefree integer. Consequently
$$
 3^{-J}\le u_j-u_i=\frac{\delta_j-\delta_i}{u_j+u_i}\le\frac{2^J}{2\sqrt{x}},
 \qquad x\le 36^J/4. \tag{2}
$$
This argument includes the case when neither signature is $k_0$.

**Three distinct signatures.** The nontrivial classes $k_1,k_2$ are independent modulo squares, so $K=\mathbb Q(w_1,w_2)$ is totally real of degree four. Set
$$
 \lambda=\frac{w_2-1}{w_1-1}=\frac{u_2-u_0}{u_1-u_0}.
$$
The strict offset inequalities imply $\lambda\ne0,1$. The embedding fixing $w_1$ and negating $w_2$ gives
$$
 |\sigma\lambda|=\frac{(u_2+u_0)(u_1+u_0)}{\delta_1}\ge\frac{4x}{2^J},
 \qquad 4h(\lambda)\ge\log x-J\log 2. \tag{3}
$$
For the radical, let $S$ consist of $2,3$ and the prime divisors of the numerators of the three differences $\delta_j-\delta_i$, $i<j$. In $K(u_0)$ the $u_i$ are integral outside $S$, since $(3^J u_i)^2$ is an integer. The product $(u_j-u_i)(u_j+u_i)=\delta_j-\delta_i$ is a unit outside $S$, so both factors are units there. Both $\lambda$ and $1-\lambda$ are ratios of such differences. Their valuations therefore vanish in $K$ at every prime above $p\notin S$. Since $\sum_{\mathfrak p\mid p}\log N\mathfrak p\le4\log p$,
$$
 R_K(\lambda)\le\sum_{p\in S}\log p\le (3J+1)\log 6. \tag{4}
$$
Common prime divisors of the marked values require no separate radical term.

To bound the field discriminant, write $k_{12}=\operatorname{sf}(k_1k_2)$. The three inequalities $k_1\le6r_{01}$, $k_2\le6r_{02}$, and $k_{12}\le6r_{12}$ follow by cancelling rational squares. The trace matrix of the four independent algebraic integers $1,\sqrt{k_1},\sqrt{k_2},\sqrt{k_{12}}$ is diagonal with entries $4,4k_1,4k_2,4k_{12}$. Its determinant is the field discriminant times the square of the lattice index. In particular
$$
 |D_K|\le4^4 k_1k_2k_{12}\le4^4 6^3 r_{01}r_{02}r_{12}. \tag{5}
$$

**Effective constants.** Choose $n\ge0$ with $\eta=1/(n+1)\le\varepsilon$. The degree-four statement gives $h(\lambda)\le(1+\eta)(R_K(\lambda)+\tfrac14\log|D_K|)+C_{4,n}$, with the explicit $C_{4,n}$ in the source. Equations (2)–(5) prove (1), even with $\eta$ in place of $\varepsilon$, on taking
$$
 A=\max\{\log36,\ \log2+12(1+\eta)\log6\},\qquad
 B=(1+\eta)\big(4\log6+\log(4^4 6^3)\big)+4C_{4,n}.
$$

**Unordered pairs.** If one mark belongs to two close pairs, the squarefree part for the opposite pair divides the product for the two incident pairs. This holds at each prime by adding the two parities modulo two. Thus $r_{01}r_{02}r_{12}\le H^{4\theta}$, whether the shared mark is first, middle, or last. To handle two disjoint close pairs, write $s_i=\operatorname{sf}(x_i)$ for each of the four marks. For two marks $i<j$, the intervening branch has $2^t x_j=3^a x_i+v$, where $0<v\le6^J$ by the affine-offset bound restarted at $x_i$. Thus $\gcd(s_i,s_j)\le\gcd(x_i,x_j)\le6^J$ and $s_i s_j=r_{ij}\gcd(s_i,s_j)^2$. Across two disjoint close pairs this gives $\prod_{i=1}^4 s_i\le H^{2\theta}6^{4J}$, using any numbering of the four marks. Select the three smallest $s_i$. Their product is at most $(\prod_{i=1}^4 s_i)^{3/4}$, so the product of their three pair labels is at most $H^{3\theta}6^{6J}$.

In either case reorder the selected triple chronologically and apply (1) to its earliest mark, whose value is at least $H$. Choose $n$ with $b=1-4\theta(1+\eta)>0$ and put $A'=A+6(1+\eta)\log6$. Either configuration implies $b\log H\le A'J+B$. Take $c_\theta=b/(2A')$ and $H_\theta=\exp(2(B+1)/b)$. The two inequalities $J\le c_\theta\log H$ and $H\ge H_\theta$ give a contradiction. The disjoint-pair argument on its own works for every $\theta<1/3$, by using $1-3\theta(1+\eta)$ instead of $b$.

## Certificates

[The finite certificate](check_squareclass_matching.py) checks the affine offsets, valuation parities and all three choices of shared vertex on 2,431 genuine triples. It reconstructs the common lattice on the 139 triples with a repeated signature and checks the norms of both $\lambda$ and $1-\lambda$ on the other 2,292. For 6,737 four-mark configurations it also checks the common-divisor bound, the three-smallest-product bound and all three disjoint pairings. Its [receipt](check_squareclass_matching.json) includes actual cycles for the positive $3x+d$ controls $d=1,5,7,13,61$. The large-height conclusion uses the announced inequality.

## Remarks

For two consecutive odd-only steps $U(x)=(3x+1)/2^{v_2(3x+1)}$, the unconditional [two-step square test](../adjacent-equal-squarefree-labels-detect-one/README.md) proves $xU^2(x)$ is a square precisely when $x=1$, with no height bound. The earlier [short-window rank bound](../squareclass-rank-of-shortcut-odd-step-outputs/README.md) counts independent squareclasses. The [three-site counting argument](../three-odd-squareclasses-bound-orbit-visits/README.md) bounds the number of starts for three prescribed classes, and the [squarefree-height estimate](../squarefree-height-along-odd-orbits/README.md) controls the kernels of individual values on average. Here the estimate concerns the size of the primes on which three arbitrary sites disagree, uniformly in their classes. For example, $2^k-1$ has the increasing odd values $2^{k-j}3^j-1$ at clocks $0\le j<k$. High triples on this family must satisfy the same bound. The condition therefore allows sustained ascent at changing positive starts.

Restricting the marks to odd sites ensures a positive offset difference. On pure halvings the values $16m^2,4m^2,m^2$ lie only four shortcut steps apart and all three pairwise squarefree parts equal one, for arbitrarily large odd $m$.

Novelty beyond the stated comparisons is undetermined.
