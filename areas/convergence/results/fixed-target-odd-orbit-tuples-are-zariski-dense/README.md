---
id: fixed-target-odd-orbit-tuples-are-zariski-dense
kind: result
title: Odd orbit tuples ending at one target are Zariski dense
status: written
claim: >
  For every positive odd d and a both prime to 3 and every r≥0, the tuples
  of r+1 odd states before a first hit of a at accelerated clock r+1 are
  Zariski dense over C, even when all the steps decrease strictly and all
  the states are prime to 3. One fixed finite-dimensional complex rational
  system cannot realize this basin, even with finitely many maps chosen
  at each step. For the ordinary and shortcut clocks, the trajectories from five times a
  power of two already exclude a single deterministic rational model of
  the native principal basin, even if readouts stop on first reaching 1.
authors:
  - OpenAI Codex research sessions (GPT-6, directed by Santiago Armstrong)
created: 2026-12-08
certificates: [check_target_interpolation.py]
tags: [predecessors, odd-map, algebraic-dynamics, interpolation]
---

# Odd orbit tuples ending at one target are Zariski dense

## Statement

Fix positive odd integers \(a,d\) prime to 3. On positive odd states use \(U_d(x)=(3x+d)/2^{v_2(3x+d)}\). For every \(r\ge0\), consider the tuples
\[
 x_0>x_1>\cdots>x_r>a,\qquad
 U_d(x_i)=x_{i+1}\ (0\le i<r),\qquad U_d(x_r)=a,\qquad 3\nmid x_0\cdots x_r.
\]
Their Zariski closure over \(\mathbb C\) is all of \(\mathbb A^{r+1}\). Equivalently, every nonzero complex polynomial in these \(r+1\) state coordinates is nonzero on some such tuple. The target is first visited exactly one odd step after the last coordinate.

In particular, even the starts first reaching \(1\) cannot all be represented on the native odd clock by one finite-dimensional complex algebraic state space, one rational readout and finitely many rational maps, with arbitrary initial points and choices among the maps at every step. The shortcut and ordinary clocks admit a separate obstruction when the update must be deterministic.

## Proof

**Odd predecessors and interpolation.** If \(y\) is an odd positive integer prime to 3, it has arbitrarily large odd predecessors prime to 3. Indeed \(x=(2^e y-d)/3\) is an integer with \(3\nmid x\) whenever \(2^e y\equiv d+3\pmod9\). Both sides are units modulo 9, and the powers of 2 run through all six units. Increase \(e\) by multiples of six to make \(x>y\). Since \(y\) is odd, \(v_2(3x+d)=e\) exactly.

For a polynomial of degree at most \(D\) in **each** coordinate, the following explicit finite test suffices. Start at \(a\), choose \(D+1\) distinct larger odd unit predecessors, and make the same choice at each selected predecessor through \(r+1\) steps. This produces \((D+1)^{r+1}\) actual tuples. If a polynomial vanishes on them all, fix a suffix \(x_1,\ldots,x_r\). Its polynomial in \(x_0\) has \(D+1\) distinct roots, so each coefficient vanishes at this suffix. Apply the same argument successively to \(x_1,\ldots,x_r\). All coefficients vanish. Every polynomial has some such degree bound. Strict decrease ensures the claimed first-hit clock.

One can also prescribe any finite word of \(r\) forward exponents \(e_1,\ldots,e_r\) if strict decrease is dropped. Successive substitutions \(x_{i-1}=(2^{e_i}x_i-d)/3\) require one residue \(x_r\equiv b\pmod{3^r}\). Each inverse step fixes one new ternary digit, since its coefficient after clearing powers of 3 is a power of 2. For a final step of exponent \(t\) into \(a\), it suffices to solve \(2^t a\equiv 3b+d\pmod{3^{r+1}}\). The order of 2 modulo \(3^{r+1}\) is \(2\cdot3^r\), as follows by cubing \(4^{3^j}\) inductively to get \(v_3(4^{3^j}-1)=j+1\). Both sides are units. To keep \(x_0\) prime to 3 as well, lift \(b\) one further ternary digit: changing \(x_r\) by \(3^r\) changes \(x_0\) by \(2^{e_1+\cdots+e_r}\), a unit modulo 3. Choose an allowed lift and solve the final congruence modulo \(3^{r+2}\). The other states \(x_i\) for \(i\ge1\) are units because \(2^{e_i}x_i=3x_{i-1}+d\). Arbitrarily large admissible \(t\) now give positive odd preceding states all greater than \(a\).

**Rational observations.** Let \(V\) be a finite-dimensional complex quasiprojective variety with rational readout \(g\) and a finite list of rational updates \(F_i:V\dashrightarrow V\). Require each update and readout to be defined at the points where it is used. Fix \(r\) and a word of \(r\) updates. The first \(r+1\) readouts give a morphism to \(\mathbb A^{r+1}\) on the open domain where the successive evaluations are defined. This formulation also covers updates whose images lie in proper subvarieties. On each irreducible component meeting the domain, the readouts are rational functions with transcendence degree at most \(\dim V\). If \(r+1>\dim V\), some nonzero polynomial therefore vanishes on that component's observed tuples. Multiply one such polynomial for every component and update word with nonempty domain. The resulting nonzero polynomial vanishes on every tuple the model can produce. The first-hit tuples above contradict this for one fixed \(a\), already at \(d=a=1\).

**Initial halving runs in the other clocks.** For one rational update
$F$ on $V$, let $D_k$ be the open domain where the maps and all the
readouts through step $k$ are defined. Put
$$
 Z_k=\{P\in D_k:2g(F^{i+1}P)=g(F^iP)\text{ for }0\le i<k\}.
$$
This is closed relative to $D_k$. The closures $\overline{Z_k}$ in
$V$ descend and therefore stabilize at some $K$, since $V$ is Noetherian.
For $k\ge K$, if $P\in Z_k$ has a defined next readout, then
$$
 P\in\overline{Z_k}\cap D_{k+1}
 =\overline{Z_{k+1}}\cap D_{k+1}=Z_{k+1}.
$$
Consequently a finite initial halving run followed by a defined
failure has length less than $K$. This bound is uniform in the initial
point, including when later evaluations are undefined.

In both native clocks the starts $5\cdot 2^b$ halve exactly $b$ times
to 5. The next state is 8 in the shortcut clock or 16 in the ordinary
clock. Both continue to 1 by halvings. The model must exhibit the
failure already at 5 even if it stops completely at the first visit to
1. The positive additive controls $d=5,7,13,61$ also have arbitrarily
large odd predecessors $m>1$ of 1. For $2^b m$ the same break occurs
at $m$ on the way to 1. If branch choices are allowed, the two usual
rational branches do realize the ordinary or shortcut updates. The
odd-clock obstruction above allows any fixed finite number of branches.

## Certificates

For \(a=1,r=2,D=2\) the checker builds 27 strictly decreasing triples for each \(d=1,5,7,13,61\) and verifies their first visit by forward odd iteration. It evaluates the 27 monomials \(x^iy^jz^k\) with \(0\le i,j,k\le2\). The determinants modulo the prime 1009 are respectively \(965,212,743,586,949\). Each evaluation matrix thus has full rank over \(\mathbb Q\) and \(\mathbb C\). [Finite checker](check_target_interpolation.py) · [Triples and determinants](check_target_interpolation.json)

## Remarks

Wirsching gave the classical finite-integer-sequence encoding of fixed native predecessor sets. Weaver's first-landing paper also uses the ternary congruence that makes an inverse valuation word integral. The notebook’s predecessor-cone result transports finite local traces into a prescribed cone. The claim here is about polynomial interpolation on the actual coordinate values before a fixed exact first-hit clock. A targeted literature search found the inverse-word precedents but no prior assertion of this Zariski-density conclusion. Priority is undetermined. [Wirsching, *On the combinatorial structure of 3N+1 predecessor sets*](https://doi.org/10.1016/0012-365X(94)00243-C) · [Weaver, *First-landing bounds and canonical inverse laws for Collatz*](https://rstation.ai/problems/collatz/papers/12) · [Predecessor cones and local traces](../predecessor-cones-reproduce-local-orbit-traces/README.md)
