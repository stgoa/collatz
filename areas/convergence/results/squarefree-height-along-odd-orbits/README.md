---
id: squarefree-height-along-odd-orbits
kind: result
title: Squarefree parts retain almost all odd-orbit height under abc
status: written
claim: >
  Assume rational abc. Fix positive odd b and the unabsorbed shortcut 3x+b map.
  In every fixed-length window the sum, over odd departures x, of
  log(x/sf(x))/log(2x) has limsup at most 2 as the starting integer tends
  to infinity, where sf removes the largest square divisor. The constant is
  sharp for windows containing the first three departures. The mean loss
  per shortcut clock tends to zero uniformly on long simple segments.
  The mean per odd site also tends to zero on growing primitive cycles and on
  long simple odd segments of bounded mean division cost. Without abc, for any
  fixed B and window length at most two odd departures can have sf(x)≤B once
  the starting value is sufficiently large.
authors:
  - Codex structural research (GPT-6, directed by Santiago Armstrong)
assumes: [granville-2007-squarefree-twists, siegel-1929-integral-points]
created: 2026-12-08
certificates: [check_squarefree_windows.py]
evidence: [check_squarefree_windows.json]
tags: [abc, squarefree-kernel, orbit-height, shortcut, odd-only]
---

# Squarefree parts retain almost all odd-orbit height under abc

## Statement

Write each positive integer $v=d s^2$ with $d$ squarefree and $s$ a positive integer. Define $\operatorname{sf}(v)=d$ and
$$
E(v)=\frac{\log(v/\operatorname{sf}(v))}{\log(2v)}.
$$
Thus $0\le E(v)<1$ and $E(1)=0$. Fix a positive odd $b$. Use the unabsorbed shortcut map $T_b(v)=v/2$ at even $v$ and $(3v+b)/2$ at odd $v$.

Assume ordinary rational abc. For every fixed integer $A\ge1$,
$$
\limsup_{n\to\infty}
\sum_{\substack{0\le i<A\\T_b^i(n)\ {\rm odd}}}E(T_b^i(n))\le2. \tag{1}
$$
For every $A\ge3$ this limsup equals two. Consequently the sum in (1), with $A=J$, is $o_b(J)$ uniformly over length-$J$ segments whose departure states are distinct, as $J\to\infty$.

In the odd-only clock let $x_0,\ldots,x_{t-1}$ be distinct consecutive odd departures, $a_i=v_2(3x_i+b)$ and $x_{i+1}=(3x_i+b)/2^{a_i}$. For every fixed $C$, uniformly whenever $\sum_{i<t-1}a_i\le Ct$,
$$
\frac1t\sum_{i<t} E(x_i)\longrightarrow0. \tag{2}
$$
This includes every growing prefix of a fixed nonrepeating orbit, and all growing primitive cycles of the fixed map, regardless of their starting heights. It holds on moving simple odd segments whenever $\log^+(x_0/x_{t-1})=O(t)$. In particular, for each $\delta>0$ the fraction of these odd sites with $\operatorname{sf}(x_i)<x_i^{1-\delta}$ tends to zero.

Unconditionally, for every fixed $B,A$ there is a height above which a window of $A$ shortcut clocks has at most two odd departures with $\operatorname{sf}(v)\le B$. The heights and the convergence rates in these statements are existential.

## Proof

**A polynomial for the chosen odd sites.** Fix the parity word of the first $A$ shortcut departures from $n$. Up to any time $i$ the composed affine expression is
$$
2^i T_b^i(n)=3^{o_i}n+c_i,
$$
where $o_i$ is the preceding odd count. The normalized intercept $c_i/3^{o_i}$ stays constant at an even departure and increases by $b 2^i/3^{o_i+1}$ at an odd departure. For any $L$ chosen odd times $i_1<\cdots<i_L$, the polynomial
$$
f(X)=\prod_{j=1}^{L}(3^{o_{i_j}}X+c_{i_j})
$$
has $L$ distinct rational roots, since the earlier chosen departure precedes a strict increase. Its coefficients depend only on $b$ and the fixed word and positions. With $v_j=T_b^{i_j}(n)$,
$$
f(n)=2^{\sum_j i_j}\prod_j v_j>0,\qquad
\operatorname{sf}(f(n))\le2\prod_j\operatorname{sf}(v_j). \tag{3}
$$
Here cancellation of a prime appearing an even number of times only decreases the right-hand bound.

**Height of an individual integral point.** Take all odd departures in the window. For $L\le2$ the bound in (1) follows from $E<1$. For $L\ge3$ apply Granville’s Theorem 1(i) to the integral point $(n,\sqrt{f(n)/d})$ on the twist $dY^2=f(X)$ with $d=\operatorname{sf}(f(n))$. The theorem assumes abc. It gives $\log d\ge(L-2-o(1))\log n$ as $n\to\infty$. Each fixed window has finitely many forms, so the error is uniform among the words at this $b,A$. All $v_j$ are positive affine functions of $n$ with positive slope, hence $\log v_j=\log n+O_{b,A}(1)$. From (3),
$$
\sum_{j\le L}\log(v_j/\operatorname{sf}(v_j))
 \le (2+o(1))\log n.
$$
Dividing each nonnegative term by $\log(2v_j)=\log n+O_{b,A}(1)$ proves (1). [Granville’s hypothesis and statement](../../../../sources/granville-2007-squarefree-twists.md)

For the unconditional assertion, choose any three qualifying odd sites. Then (3) gives $d\le2B^3$ for a fixed separable cubic $f$. There are finitely many pairs $(f,d)$, including $d=1$ where applicable. Siegel’s theorem gives finitely many integral $n$ for each. This proves the upper bound without an effective numerical threshold. [Siegel’s theorem](../../../../sources/siegel-1929-integral-points.md)

**Two actual odd squares.** For an odd positive exponent $2j+1$, write
$$
(2+\sqrt3)^{2j+1}=P_j+Q_j\sqrt3.
$$
Then $P_j^2-3Q_j^2=1$, $P_j\equiv2\pmod4$ and $Q_j$ is odd. The first term is $(2,1)$ and multiplication by $7+4\sqrt3$ preserves both residues. From the odd start $bQ_j^2$, two actual shortcut steps give the odd site $b(P_j/2)^2$ with one intervening even state. Both odd sites have squarefree kernel $\operatorname{sf}(b)$ and diverge with $j$. Their two contributions tend to two. This proves sharpness of (1) for $A\ge3$, including $b=1,5,7,13,61$. For $b=1$ both sites are exact squares.

**Averaging real trajectories.** For fixed $A$ choose $X_A$ so every $A$-window starting above $X_A$ has total loss at most $3$. Partition the shortcut segment into full $A$-windows and a remainder. At most $X_A$ full windows can start at or below $X_A$ because their first sites are distinct. The total loss is at most $3J/A+A(X_A+1)$. First take $J\to\infty$, then $A\to\infty$.

The shortcut segment containing the first $t$ distinct odd departure sites has length $J=1+\sum_{i<t-1}a_i$ through its last departure. A repeated even site in the interior would force the next odd site to repeat also, since the successive halvings from that site are determined. Thus these $J$ departure sites are distinct. Under the stated division bound, $t\le J\le1+Ct$ and the shortcut result implies (2). Moreover
$$
\sum_{i<t-1}a_i\log2
 = \log(x_0/x_{t-1})+\sum_{i<t-1}\log(3+b/x_i)
 \le \log^+(x_0/x_{t-1})+(t-1)\log(3+b).
$$
For a primitive cycle summing one complete period cancels the endpoint term. Finally, at any $x\ge2$ with $\operatorname{sf}(x)<x^{1-\delta}$ one has $E(x)\ge\delta/2$. This converts (2) to the density statement.

## Certificates

The certificate evaluates the affine products on all binary cylinders of a short fixed window for the five maps, checks the odd-root separation and verifies consecutive members of the Pell construction with exact integers. Its finite checks concern the construction. The asymptotic upper bound uses Granville’s theorem. [Certificate](check_squarefree_windows.py) · [Receipt](check_squarefree_windows.json)

## Remarks

A long finite meeting delay also forces this conclusion along one arm. Let $M(x,y)$ be the earliest common-site deadline with each arm allowed its own shortcut clock. If $J<M(x,y)<\infty$, at least one arm has distinct departures through $\lfloor J/2\rfloor$ clocks. If both repeated within that horizon they would have reached the same cycle, whose period is at most that horizon, leaving time to reach a common site by $J$. When $\log x,\log y=o(J)$, the injective arm has $\Omega_b(J)$ odd departures because $2^s T_b^s(v)\le(3+b)^{o_s}v$. Its odd-site average loss tends to zero under abc. This does not estimate how frequently such pairs occur.

Every finite shortcut word for $b=1$ is compatible with small square parts throughout its odd sites. More precisely, fix a length-$j$ parity word with $j\ge1$ and its residue $r$ modulo $2^j$. The residue correspondence follows inductively since toggling the next input bit toggles the next parity after any fixed prefix of odd slope. In the progression $n=r+2^j m$, each of its odd states at time $i<j$ is an integer linear form $L_i(m)$ of slope $2^{j-i}3^{o_i}$ coprime to its constant term. The latter is odd and, if $o_i>0$, the last odd update made the output a unit modulo three, which subsequent halvings preserve. For any positive integer $B$, bound the fraction of $m$ for which some $d>B$ satisfies $d^2\mid L_i(m)$. There is at most one residue modulo $d^2$ per $d$. Among $1\le m\le N$, only $O_j(\sqrt N)$ choices of $d$ can occur, so their combined endpoint errors are $o_j(N)$. The upper density is at most $\sum_{d>B}d^{-2}\le1/B$. A union bound gives relative lower density at least $1-j/B$ in this particular parity cylinder for which the square root of every odd site’s largest square divisor is at most $B$. Taking $B=2j$ gives at least one half. Thus the density-one height statement can hold very strongly on every specified finite itinerary, even if that itinerary stays above its starting height.

Earlier multiplicative-rank work proves that removing a fixed finite set of primes leaves almost all logarithmic height along a nonperiodic orbit. Here the quantity removed is the entire largest square divisor, with its primes allowed to vary at every site. The abc-based argument gives a height-loss and time-density statement. It leaves the possibility of long simple paths whose odd sites have large squarefree parts. [Prior comparison, Theorem 7, inequality (35c)](https://rstation.ai/problems/collatz/papers/138)
