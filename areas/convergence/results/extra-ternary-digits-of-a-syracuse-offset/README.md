---
id: extra-ternary-digits-of-a-syracuse-offset
kind: result
title: Extra ternary digits of a Syracuse offset at a fixed valuation total
status: written
claim: >
  For b independent positive geometric valuations of the odd-only 3x+1 map,
  their reversed affine offset modulo 3^(b+s) is within O(b^-D) in total
  variation of the uniform lift of its own residue modulo 3^b, for every
  D>0 and 0≤s≤b^λ with fixed 0≤λ<1. This holds jointly with the total
  valuation and conditionally on every total within K sqrt(b log b) of 2b,
  for fixed K. Constants may depend on D, K and λ.
authors:
  - Codex structural research lane (GPT-6, directed by Santiago Armstrong)
  - Codex research team (GPT-6, directed by Santiago Armstrong)
created: 2026-12-01
assumes: [tao-2019-almost-all]
certificates: [check_offset_lifts.py]
evidence: [check_offset_lifts.json]
tags: [convergence, syracuse, mixing, valuations, fourier]
---

# Extra ternary digits of a Syracuse offset at a fixed valuation total

## Statement

Use the odd-only positive `3x+1` map and the finite valuation-word model.
Take independent letters $a_i$ with $\Pr(a_i=t)=2^{-t}$ for $t=1,2,\ldots$.
In reversed chronological order write $S_i=a_1+\cdots+a_i$ and
$$
 F_b=\sum_{i=1}^{b}3^{i-1}2^{-S_i},\qquad N=b+s .
$$
The powers of two are invertible modulo $3^N$. Form $U$ by retaining
$F_b\bmod 3^b$ in $[0,3^b)$ and adding $3^b$ times an independent
uniform integer in $[0,3^s)$. For fixed $0\le\lambda<1$, $K,D>0$,
uniformly in integers $0\le s\le b^\lambda$,
$$
 d_{\rm TV}\big((S_b,F_b\bmod 3^N),(S_b,U)\big)
       =O_{\lambda,D}(b^{-D}).                                             \tag{1}
$$
The same estimate, with a constant also depending on $K$, holds after
conditioning both laws on any $S_b=t$ with $|t-2b|\le K\sqrt{b\log b}$.
The native residue may have an arbitrary distribution. Equivalently, at
each such fixed total, the joint mass tested by any bounded function
is approximated by retaining that native residue and sampling the extra
digits independently. Translating both laws by any residue prescribed
by the total preserves the estimate.

The extra digits occur in the real inverse-word constraint. For an odd
start $v\equiv c\pmod{3^s}$, a word ending at odd $M$ must satisfy
$M\equiv F_b+3^b2^{-S_b}c\pmod{3^{b+s}}$. The probabilistic statement
concerns the word offset. Applying it to positive integer first passages
also requires controlling the real source interval and the stopping rule.

We use the corrected v7 of [Tao's paper](../../../../sources/tao-2019-almost-all.md).
Its Proposition 1.14 concerns the native modulus. We use the proof of
Proposition 7.8 on a shorter walk, then the separation estimate of
Corollary 6.3 with the longer modulus. Equation numbers below refer to v7.

## A primitive character on a shorter word

Let $e(x)=\exp(2\pi i x)$. If $3\nmid\xi$, then, uniformly in real
$\vartheta$, for any fixed $B>0$,
$$
 \left|\mathbb E\,e(\xi F_b/3^N+\vartheta S_b)\right|
       \ll_B\big((s+1)/N\big)^B .                                      \tag{2}
$$
We prove this for $b\le N$. Pair successive letters as in (7.4)–(7.10).
The total twist is fixed given the pair sums and the last unpaired letter.
The resulting absolute bound counts rewarded white points for the
conductor $3^N$, with pair index $j\le J=\lfloor b/2\rfloor$. These are the
horizontal indices of Tao's renewal walk for which the pair sum is three.
Set $N_0=\lfloor N/2\rfloor$ and $d=N_0-J$. Keep the full triangles from
Lemma 7.4, and use their white complement $W$ within the original strip.
Only their reward changes, to $\mathbf1_{W'}$ with $W'=W\cap\{j\le J\}$.

Let $Q'(j,l)$ be Tao's expectation (7.34) with this reward. Each
successive holding increment increases the horizontal coordinate, has a
geometrically distributed horizontal component, and has exactly Tao's
unchanged joint law. Define
$$
 Q'_m=\sup_{j\ge N_0-m,\, l\in\mathbb Z}\max(N_0-j,1)^B Q'(j,l)
$$
over horizontal indices $j\ge1$. Up to $m_0=\max(C_{B,\varepsilon},20(d+1))$,
$Q'_m\le\max(m,1)^B$. For $m>m_0$ it suffices to bound $Q'(N_0-m,l)$
by $m^{-B}Q'_{m-1}$. At this start every reward within horizontal advance
$0.9m$ is still present. Here $\varepsilon$ is Tao's fixed white-point
parameter. For a total horizontal advance $v\ge1$, the price for
invoking $Q'_{m-1}$ at the destination, relative to this desired bound,
is $w(v)=\max(1-v/m,1/m)^{-B}\le m^B$.

1. **White start.** One recursion pays $e^{-\varepsilon^3}$. For one
   geometric advance $V$, (7.42) gives $\mathbb Ew(V)=1+o(1)$ as
   $m\to\infty$. The gain exceeds this price.
2. **Short exit from a black triangle.** The vertical distance $z$ to
   its top is at most $m/(\log m)^2$. Let $\tau$ be the first holding
   index reaching strictly above the top, as in (7.44). Discard rewards
   before $\tau$, keep the reward there, and take **one further holding
   increment** before applying $Q'_{m-1}$. By (7.48)–(7.49) the exit
   advance $V_\tau$ has $\mathbb E\exp(C_B V_\tau\log m/m)=1+o(1)$.
   The next geometric increment is independent and obeys the same
   estimate. Thus $\mathbb Ew(V_{\tau+1})=1+o(1)$ by (7.42).
   Equations (7.50)–(7.51) give a white exit with probability bounded below
   at horizontal advance $z/4+O(\sqrt{1+z})<0.9m$. This reward survives.
   Since $w\ge1$, the price with the reward included is at most
   $1+o(1)-c(1-e^{-\varepsilon^3})<1$ for large $m$.
3. **Long exit from a black triangle.** Here $z>m/(\log m)^2$.
   Use the same exit and the following $P=P(B,\varepsilon)$ holding
   increments in (7.53)–(7.55). On $V_{\tau+P}<0.9m$ all the retained
   rewards are unchanged and $w(V_{\tau+P})\le10^B$. The expectation
   of the original damping factor is at most $10^{-B-1}$ by (7.55).
   On the complementary event use $w\le m^B$ and damping at most one.
   Equations (7.52)–(7.54) bound this probability by $O_P(e^{-cm})$:
   the vertical depth obeys $z\le m\log9/\log2$, and the typical exit
   advance $z/4$ is strictly less than $0.8m$. The total price is
   at most $1/10+O_P(m^B e^{-cm})<1$. The estimate for the original
   damping is applied under its unchanged full walk law.

This gives $Q'_m\le Q'_{m-1}$ past the base. Consequently
$Q'(j,l)\ll_B(d+1)^B\max(N_0-j,1)^{-B}$. Averaging the first
geometric horizontal coordinate as in (7.36)–(7.38) gives (2).

## Turning Fourier decay into mass on residue classes

For each $\vartheta$, let $\mu_\vartheta(r)=\mathbb E[e(\vartheta S_b)
\mathbf1_{F_b=r\bmod 3^N}]$. Let $P$ replace a measure by the uniform
lift of its projection modulo $3^b$. We show
$\lVert(I-P)\mu_\vartheta\rVert_1\ll_{D,\lambda}b^{-D}$ uniformly in
$\vartheta$. It suffices to take large $b$ with $b\ge0.9N$.

Use the modulus $3^N$ in the stopping rule (6.2)–(6.8). The good word
event imposes the original interval concentration on all subwords of
the available $b$ letters. Its complement costs $O(N^{-A})$ for any
chosen $A$ upon increasing the concentration constant $C_A$. Stop the
first reversed block just after its partial total crosses
$N\log_2 3-C_A^2\log N$. Its length $i$ is
$N(\log_2 3)/2+O(C_A\sqrt{N\log N})<b$.
As in (6.6)–(6.9), replace the good event by its first-block
version at cost $O(N^{-A})$ per possible index, then fix $i$ and
its total $l$, with $2^{-l}\le N^{O(C_A^2)}3^{-N}$.
There are polynomially many slices. Their first-block constraints
depend only on the first $i$ letters, and the remaining letters are
independent. The first-block twist is $e(\vartheta l)$.

For a frequency $\xi$ occurring in $(I-P)$, $j=v_3(\xi)<N-b=s$.
The contribution of the remaining $b'=b-i$ letters is a primitive
character at conductor exponent $n'=N-i-j\gg N$ by (6.5), after the
unit multiplier $2^{-l}$ is absorbed in the character. Its shortage is
$n'-b'=s-j\le s$. Equation (2) gives $O(N^{-A'})$ for every fixed
$A'$, by choosing $B$ large in terms of $A'$ and $1-\lambda$.
This is an estimate on the whole twisted tail, independent of the
first-block event.

On any fixed slice, Corollary 6.3 injects the permitted first-block
words into residues modulo $3^N$. Their masses are at most $2^{-l}$.
If $\sigma$ is their subprobability measure and $\widehat\sigma$ its
unnormalized Fourier transform, then
$\sum_\xi|\widehat\sigma(\xi)|^2=3^N\sum_r\sigma(r)^2
\le3^N2^{-l}\le N^{O(C_A^2)}$. The twisted first-block transform
has the same absolute values. Cauchy–Schwarz and Plancherel as in
(6.10)–(6.11) bound the squared L¹ error on the slice by the sum of
squared Fourier coefficients off $3^{N-b}\mathbb Z$. Independence
and the preceding tail bound make it at most
$N^{-2A'+O(C_A^2)}$. Choosing $A'$ after $C_A$, and summing the slices
and their exceptions, proves the uniform twisted estimate.

Integrating $e(-t\vartheta)\mu_\vartheta$ over one period gives the
submeasure at each exact total without increasing this L¹ error.
There are $O(b)$ totals up to $3b$, and $\Pr(S_b>3b)$ is exponentially
small by the geometric moment generating function. This proves (1).
The central atom $\binom{t-1}{b-1}2^{-t}$ is bounded below by an inverse
power of $b$ depending only on $K$, by Stirling's formula. Taking a
larger error exponent before dividing proves the conditional assertion.
All exponents here are for fixed $\lambda<1$.

## Finite check and controls

[The certificate](check_offset_lifts.py) compares integer counts on
exact-total fibers from the reversed-word formula with an independently
evaluated forward affine recurrence. It checks all residues at both
moduli, the integer lift discrepancy and the inverse-word progression
identity. The same computation for `3x+d` with $d=5,7,13,61$ checks
the offset multiplication by a ternary unit and the corresponding
permutation of the discrepancy. The asymptotic estimates concern random
words. They allow the actual cycles of every control.
The [receipt](check_offset_lifts.json) records the finite cases.
