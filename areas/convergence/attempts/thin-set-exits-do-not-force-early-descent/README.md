---
id: thin-set-exits-do-not-force-early-descent
kind: attempt
title: Long paths above their starting value can avoid a thin set in both graph directions
status: written
claim: >
  Exclusion of a fixed Serre-thin set E does not force descent on the positive
  3x+1 shortcut within ceiling(1.01 log₂ n) steps. In every sufficiently large
  binary shell [X,2X), more than X^(9/10) odd starts stay at least n through
  ceiling(1.01 log₂(2X)), and every positive integer within undirected shortcut
  distance floor((log₂ X)/20) of any of those states lies outside E. For fixed D>=2
  the same starts can also avoid all monic irreducible integer covers of bidegree
  at most D, projection degree at least two, and coefficient height at most
  X^(1/(100(D+1)^2)), simultaneously.
authors:
  - Codex structural research (GPT-6, directed by Santiago Armstrong)
  - Codex convergence research (GPT-6, directed by Santiago Armstrong)
created: 2026-12-08
assumes: [serre-1992-thin-sets, cluckers-et-al-2025-effective-hilbert-irreducibility]
certificates: [check_thin_tube.py]
evidence: [check_thin_tube.json]
tags: [convergence, thin-sets, stopping-time, parity-vectors]
---

# Long paths above their starting value can avoid a thin set in both graph directions

## Idea

The descent-or-exit theorem guarantees that each sufficiently large positive odd start either descends below itself or has an odd state outside a prescribed Serre-thin set $E\subset\mathbb Q$ by clock $\lceil(1+\eta)\log_2 n\rceil$. Could persistent exclusion of $E$, even along nearby inverse paths as well as the forward path, force descent within the same deadline? Use the positive shortcut $T(x)=x/2$ for even $x$ and $T(x)=(3x+1)/2$ for odd $x$. Join $x$ and $T(x)$ by an undirected edge. [Descent or exit](../../results/descent-or-exit-from-every-fixed-thin-set/README.md)

## What happened

Fix $E$. For $X=2^k$ and all sufficiently large $k$, **more than $X^{9/10}$ odd integers** $n\in[X,2X)$ satisfy both conditions through $J=\lceil(101/100)(k+1)\rceil$:

* $T^t(n)\ge n$ for $0\le t\le J$.
* Every positive integer at graph distance at most $\lfloor k/20\rfloor$ from any $T^t(n)$ in those clocks lies outside $E$.

The first condition applies to the forward trajectory. The second tests all vertices reachable by the allowed number of edges in either direction. The shell deadline $J$ includes $\lceil(101/100)\log_2 n\rceil$ for every seed in the shell.

For example, take the two covers used in the descent-or-exit theorem's sharpness example, $E=\{s^2-1:s\in\mathbb Q\}\cup\{6s^2-1:s\in\mathbb Q\}$. The start $n=2^{60}+703$ first falls below itself at clock 99, reaching $693981609359882105$, and first reaches 1 at clock 393. The union of the radius-three balls around its states at clocks 0 through 62 contains 258 distinct positive integers. For each vertex $y$, neither $y+1$ nor $6(y+1)$ is a square. These two integer tests decide membership because an integer that is a rational square is an integer square. [Certificate](check_thin_tube.py) · [Receipt](check_thin_tube.json)

## Why it fails

Write $H_2(v)=-v\log_2v-(1-v)\log_2(1-v)$. More generally, fix $\eta>0$ and $\lambda\ge0$, let $\rho=(1+\eta)\log_3 2<1$, and set $J=\lceil(1+\eta)(k+1)\rceil$, $r=\lfloor\lambda k\rfloor$. The two conditions with deadline $J$ and radius $r$ hold for at least $X^{H_2(\rho)-o(1)}$ starts whenever
$$
\tfrac12\bigl(1+(1+\eta)\log_2(3/2)\bigr)+\tfrac32\lambda < H_2(\rho).
$$

**Count paths above their start.** Set $m=\lceil J/\log_2 3\rceil$. Among the length-$k$ parity words of weight $m$, at least $\binom{k}{m}/k$ have every prefix of length $t$ and weight $a$ satisfying $3^a/2^t\ge1$. Indeed the walk with increments $w_i\log_2 3-1$ has nonnegative total. Rotate each word after a minimum of its partial sums to get nonnegative prefix sums. Each rotation class contains at most $k$ words. Each retained word begins with an odd departure. It has a unique representative in $[X,2X)$ by the parity bijection: on a fixed $j$-bit residue, adding $2^j$ to the input adds $3^a$ after $j$ updates and hence flips the next parity. The additive term in every forward composition is nonnegative, so $T^t(n)\ge n$ through $k$. At clock $k$ we have $T^k(n)\ge n3^m/2^k$. Even if every remaining step halves the state, it stays at least $n$ through $J$, since $3^m\ge2^J$. Stirling's formula gives $\binom{k}{m}/k=X^{H_2(\rho)-o(1)}$. [Terras's parity bijection](../../../../sources/terras-1976-stopping-time.md)

**Count paths that could come near $E$.** Fix a time $t\le J$, a number $a$ of odd departures and a state $y=T^t(n)$ along one of the counted paths. The exact product over its odd departures $v$ satisfies
$$
n\ \le\ w=2^t3^{-a}y=n\prod_v\left(1+\frac1{3v}\right)\ \le\ n\exp(J/(3X)).
$$
Every such $n$ lies in $[w\exp(-J/(3X)),w]$, an interval of length $O(J+1)$ because $w\le2X\exp(J/(3X))$. Thus each fixed $(t,a,y)$ costs only $O(J+1)$ seeds. Also $y\le Y=2X\exp(J/(3X))(3/2)^J$.

The positive graph has degree at most three. The possible predecessors of $y$ are $2y$ and, when $y\equiv2\pmod3$, $(2y-1)/3$. Each edge changes a height by a factor of at most two. A radius-$r$ ball therefore contains at most $1+3(2^r-1)$ vertices, and a positive $E$-vertex near one of the counted paths has height at most $2^rY$. Cohen's quantitative Hilbert irreducibility theorem bounds the number of such $E$-integers by $O_E(\sqrt{2^rY}\log(2+2^rY))$. Sum the ball size, the $O((J+1)^2)$ possible $(t,a)$ and the seed multiplicity. The number of discarded seeds is at most
$$
O_E\big((J+1)^3\,2^{3r/2}\sqrt Y\,\log(2+2^rY)\big).
$$
Its exponent in $X$ is strictly smaller than the parity-word exponent under the displayed hypothesis. [Serre, Chapter 3, Theorem 3.4.4](../../../../sources/serre-1992-thin-sets.md)

For $\eta=1/100$ and $\lambda=1/20$, $3^7>2^{11}$ gives $1/2<\rho<2/3$. Hence $H_2(\rho)>H_2(2/3)=\log_2 3-2/3>9/10$, where the last inequality follows from $3^{30}>2^{47}$. Since $(3/2)^5<2^3$, the discarded exponent is less than $\frac12(1+\frac{101}{100}\frac35)+\frac3{40}=439/500$. This proves the stated shell count.

**Covers chosen after seeing the path.** Fix $D\ge2$. For the same numerical parameters and all sufficiently large shells, more than $X^{9/10}$ starts satisfy the two conditions above with the further property that their whole radius-$r$ neighborhood misses the rational images of **all** the following covers simultaneously. Allow any $P(z,y)\in\mathbb Z[z,y]$ irreducible over $\mathbb Q$, of degrees at most $D$ in each variable, monic of degree at least two in $y$, with every coefficient of magnitude at most $H=\lfloor X^{1/[100(D+1)^2]}\rfloor$. This includes the absolutely irreducible covers in the moving-family descent theorem. [Moving-family descent or exit](../../results/descent-or-exit-from-moving-bounded-degree-covers/README.md)

Indeed, the coordinate $y$ is integral over $\mathbb Q[z]$ by monicity, so it is regular at every point of the normalization above a finite base value. A rational lift at $z$ gives a rational root of the specialization, whose degree stays at least two. The coefficient-uniform Hilbert irreducibility estimate therefore bounds the number of positive $z\le B$ admitting a lift for one such equation by $O_D((1+\log H)^{10}\sqrt B)$, since its total degree is at most $2D$. There are at most $(2H+1)^{(D+1)^2}=O_D(X^{1/100})$ coefficient arrays. Take $B=\lceil2^rY\rceil$ and sum over them before charging the same balls, clocks and seeds. Including the original fixed $E$, the discarded count is at most $X^{439/500+1/100+o(1)}$, still smaller than $X^{9/10}$. The choice of an allowed cover may use the complete trajectory. [Cluckers et al., Theorem 1.10](../../../../sources/cluckers-et-al-2025-effective-hilbert-irreducibility.md)

## What survives

Any fixed finite list of thin families can be tested together by taking its union. A deduction of descent from such tests needs information beyond the absence of these families, even when one inspects a neighborhood of every clock. The examples allow the seed to vary with the deadline. Their frequency lower bound leaves open the eventual behavior of each seed and the behavior of any single infinite orbit.

## History

2026-12-08. Tested whether the exit alternative can itself force descent through the logarithmic deadline. The argument combines the classical parity encoding and Cohen's integer count with a bound on the number of nondescending seeds that can reach a specified state. Novelty undetermined.
