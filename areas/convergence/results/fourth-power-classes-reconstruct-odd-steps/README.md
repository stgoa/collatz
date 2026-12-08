---
id: fourth-power-classes-reconstruct-odd-steps
kind: result
title: Fourth-power classes reconstruct odd Collatz steps up to one bit
status: written
claim: >
  For every positive odd x under the odd-only 3x+1 map S, the fourth-power-free
  part of x(3x+1) determines x uniquely. The fourth-power-free part of xS(x)
  has at most two sources, with at most one for each parity of v₂(3x+1).
  Infinitely many labels attain this bound. An entire ordered string of one or
  more such odd-step labels admits at most two trajectories, and one exponent
  parity at any marked step suffices to recover the trajectory.
authors:
  - Codex research team (GPT-6, directed by Santiago Armstrong)
created: 2026-12-08
assumes: [togbe-voutier-walsh-2005-quartic-pell]
certificates: [check_edge_reconstruction.py]
evidence: [check_edge_reconstruction.json]
tags: [odd-only, fourth-powers, pell-equations, reconstruction]
---

# Fourth-power classes reconstruct odd Collatz steps up to one bit

## Statement

Write K₄(w) for the unique fourth-power-free positive integer such that w/K₄(w) is an integer fourth power. For each positive odd x put k(x) = v₂(3x+1), $S(x)=(3x+1)/2^{k(x)}$, and h(x) = K₄(xS(x)). The clock counts odd steps, including the fixed step at 1.

The label K₄(x(3x+1)) determines x. Removing the power of two leaves h(x). Each value of h has at most two sources x, and the pair (h(x), k(x) mod 2) determines x. The proof gives a finite inverse for arbitrary prospective labels and infinitely many pairs attaining the bound of two.

Consequently any N distinct odd departures have at least ⌈N/2⌉ distinct labels h(x), whether they are selected from one trajectory or several. For any nonempty ordered sequence of consecutive labels, one additional bit, the parity of the exponent at any specified position, determines the ordered sequence of actual states including its final endpoint. These statements permit repeated visits to a state. The counting bound counts distinct departures.

## Proof

**The full product.** Put g = K₄(x(3x+1)) and x(3x+1) = gz⁴. Completing the square gives

$$
 (6x+1)^2-12g z^4=1.
$$

The coefficient 12g is nonsquare whenever such a point exists, since two positive integer squares cannot differ by one. For any positive nonsquare D divisible by four, denote the positive Pell solutions by Tⱼ+Uⱼ√D = (T₁+U₁√D)ʲ, ordered by j ≥ 1. Every Tⱼ is odd and T₂ⱼ = 2Tⱼ²−1 ≡ 1 (mod 4). In the quartic equation with D = 12g the required first coordinate 6x+1 is 3 modulo four. If two positive quartic solutions exist then the larger comes from even index two or four by Theorem 1.1(i). Hence at most one solution has the required first coordinate modulo four. This proves injectivity. [Togbé–Voutier–Walsh](../../../../sources/togbe-voutier-walsh-2005-quartic-pell.md)

**Recovering the removed power of two.** Suppose xS(x) = hz⁴, with h and z odd. Fix the bit s = k(x) mod 2 and set D = 12·2ˢh. In the Pell equation X²−DU² = 1 we have

$$
 X=6x+1,\qquad U=2^{(k(x)-s)/2}z^2.
$$

The index j of this solution is odd by the same congruence modulo four. The integers Uⱼ/U₁ satisfy the recurrence L₀ = 0, L₁ = 1 and Lⱼ₊₂ = 2T₁Lⱼ₊₁−Lⱼ. Thus Lⱼ is odd at every odd index and v₂(U) = v₂(U₁). In particular

$$
             k(x)=s+2v_2(U_1).
$$

This determines $K_4(x(3x+1))=2^{k(x)\bmod 4}h$. Injectivity for the full product now determines x.

**Finite inverse.** Given a positive odd fourth-power-free h and a proposed bit s, discard square D. Compute its fundamental Pell solution (T₁,U₁), put t = v₂(U₁), B = U₁/2ᵗ and E = 4ᵗD. The fundamental solution for E is (T₁,B). Indeed every positive Pell solution for E yields one for D with the same first coordinate and the displayed solution already realizes the smallest possible first coordinate. The test now seeks a solution of X²−Ez⁴ = 1 with z odd, X ≡ 7 (mod 12) and s+2t ≥ 1.

Let ℓ be the squarefree part of B. It suffices to test the single power (T₁+B√E)ˡ. If the quartic has just one positive solution, Theorem 1.1(ii) prescribes index ℓ. If it has two, the only possible odd index is one and B is a square, so again ℓ = 1. Test whether its second coordinate is an odd square and its first coordinate gives a positive odd x = (X−1)/6. Check the exponent and label directly for this candidate. These tests also reject inputs which have no preimage. Computing a fundamental Pell unit and factoring B are finite operations, with no asserted efficiency bound. [Togbé–Voutier–Walsh](../../../../sources/togbe-voutier-walsh-2005-quartic-pell.md)

**An ordered string.** Write xᵢ₊₁ = S(xᵢ), kᵢ = k(xᵢ), hᵢ = h(xᵢ). For i ≥ 1, xᵢ and xᵢ₊₁ are both units modulo three. From $2^{k_i}x_{i+1}=3x_i+1$ we get $x_{i+1}\equiv(-1)^{k_i}\pmod3$. All fourth powers of units are one modulo three, so

$$
              h_i\equiv(-1)^{k_{i-1}+k_i}\pmod 3\qquad(i\ge1).
$$

Thus the supplied bit recovers the other exponent parities going in either direction. Apply the one-step inverse to each label, and take S of the last source to obtain the endpoint. For prospective strings, verify that the recovered endpoints join. The argument also works when the initial x₀ is divisible by three, since it never uses h₀ modulo three.

**Sharpness on odd-step outputs.** Let Xⱼ+Yⱼ√2 = (71+47√2)(3+2√2)ʲ. At j = 14 the coefficient pair modulo 900 is (175,751), and (3+2√2)⁶⁰ is (1,0) modulo 900. These identities follow by powering the two integer coordinates, as checked by the certificate. For every j = 14+60t with t ≥ 0, set n = (Xⱼ/25−1)/6 and m = (Yⱼ−1)/6. The congruences give n ≡ 1 and m ≡ 5 modulo six. Both can therefore occur as odd-step outputs. For either unit a, choose e ≥ 1 with 2ᵉa ≡ 1 modulo three to obtain the positive odd predecessor (2ᵉa−1)/3.

The norm identity Xⱼ²−2Yⱼ² = 623 = 5⁴−2 gives

$$
             5^4 n(3n+1)=2 m(3m+1).
$$

Taking the two-adic valuation gives k(n)=k(m)+1. Removing these powers of two gives 5⁴nS(n)=mS(m), so h(n)=h(m) at opposite exponent parities. The first pair is n = 23,922,120,145 and m = 422,887,334,375. The n grow strictly with j. Since each label has at most two sources, this family yields infinitely many distinct labels with two sources.

## Certificates

The [certificate](check_edge_reconstruction.py) checks the finite Pell congruences, samples the inverse on positive and empty fibers, and replays successive labels and the four additive controls. Its [receipt](check_edge_reconstruction.json) records the ranges and outcomes.

## Remarks

For the additive odd-only map $S_d(x)=(3x+d)/2^{v_2(3x+d)}$, completing the square yields (6x+d)²−12x(3x+d) = d². The quartic Pell classification used above requires right-hand side one. The certificate checks actual cycles for d = 5, 7, 13 and 61 in their own maps. The counting result describes how an orbit records its successive states and gives no upper bound on how many labels an orbit can visit. Novelty undetermined.

## History

2026-12-08. Written from a study of products of consecutive odd states and their fourth-power-free parts.
