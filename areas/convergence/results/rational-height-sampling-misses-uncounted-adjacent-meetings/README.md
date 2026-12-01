---
id: rational-height-sampling-misses-uncounted-adjacent-meetings
kind: result
title: Rational sampling reproduces early survival and misses an integer source of meetings
status: written
claim: >
  Choose positive reduced m/b uniformly with m,b≤H and b odd. For the 3x+1
  shortcut pair m/b,m/b+1, k=floor(log₂H), and fixed C above the usual descent
  constant, conditional on disjoint full traces through k the probability of
  a meeting through Ck with different clocks or odd counts is H^(−1+o(1)).
  The same exponent holds for permanent equal-clock synchronization through Ck
  without any counted merger. For each fixed 1≤c<2 the actual two-clock
  survival probability through ck is asymptotic to the Haar counted survival
  constant divided by sqrt(ck). The reduced rationals agree in total variation
  with Haar measure on the first (2−ε)k input bits for every fixed ε in (0,1).
authors:
  - Codex research team (GPT-6, directed by Santiago Armstrong)
depends_on: [surviving-adjacent-orbits-visit-one-prescribed-target, pure-tripling-replacement-for-adjacent-survivors]
assumes: [leen-2026-synchronization-rates]
evidence: [explore_rational_meetings.py, explore_rational_meetings.json]
created: 2026-12-01
tags: [convergence, rational-orbits, coalescence, conditioning, shortcut]
---

# Rational sampling reproduces early survival and misses an integer source of meetings

## Statement

Let H be a positive integer, let `k=floor(log₂H)`, and choose x uniformly from the finite set of positive rationals `m/b` in lowest terms with `m,b≤H` and odd b. The bound is on the height of x. Its neighbor is x+1. Run the raw shortcut `T(x)=x/2` on even inputs and `T(x)=(3x+1)/2` on odd inputs, with parity taken modulo two and the orbit continued through cycles. Write `o_i(x)` for the number of odd departures before time i. A witness is an equality `T^i(x)=T^j(x+1)`. It is **counted** if i=j and the two accumulated counts agree, and **uncounted** otherwise. These definitions apply to individual witnesses, including those in a repeated cycle. Write A_t for the absence of any witness with both times in [0,t].

Let `γ=2 ln 2 / ln(4/3)`. For each fixed C>γ and `K=floor(Ck)`, both of the following conditional probabilities have order **H^(−1+o(1))** as H→∞. The exponent notation means that the logarithm of each probability divided by ln H tends to −1.

* Given A_k, an uncounted witness occurs with both clocks at most K.
* Given A_k, the two states become equal at a common clock at most K, stay equal forever afterward, and never have a counted merger at any clock.

In an integer shell of rank k, the second conditional probability has a positive lower bound independent of k. The rational and integer laws agree on the *leading frequency of the original survivors*. In fact, if κ is Leen's positive adjacent counted-survival constant, then for each fixed `1≤c<2`,

    P_height(A_floor(ck)) ∼ κ/√(ck),      P_height(A_floor(ck) | A_k) → 1/√c.     (1)

The same holds for `c=2` with deadline `floor(2k−6 log₂k)` in place of 2k. This accuracy comes from a bound on the entire residue distribution. For `H≤q=2^s` its total variation from uniform modulo q is at most `C₀ min(1, √q log(2q)/H)`. Above `s=(2+ε)k` that distance tends to one for every fixed ε>0.

## Which denominators permit an uncounted witness?

Keep the original denominator b on both trajectories, even after cancellation might be possible. A numerator N at either clock has parity `e=N mod 2` and successor `(3^e N+be)/2`. Put `b₀=b/3^v₃(b)`. Modulo b₀, which is coprime to both 2 and 3, the two initial numerators m and m+b have the same unit residue. At any witness,

    2^j 3^o_i(x) ≡ 2^i 3^o_j(x+1)  (mod b₀).                              (2)

Cancel powers of 2 and 3. An uncounted witness has a nonzero pair of exponent differences. Thus b₀ divides one of the **positive** integers

    |3^h−2^d|     or     |3^h 2^d−1|,     0≤h,d≤K, (h,d)≠(0,0).

Unique factorization ensures these numbers are nonzero, including when just one exponent vanishes. There are at most `2(K+1)²` of them, all at most `6^K`. The argument takes no bound on the trajectories or on m.

Each positive N≤6^K has at most `exp(O(K/log(K+2)))` divisors. Indeed primes at most √K contribute at most `O(√K log(K+2))` to the logarithm of the divisor count. For larger primes the sum of their exponents is at most `2K ln(6)/ln K`, and an exponent e contributes at most e ln 2. Bounded K is absorbed in the implied constant. Multiplying by the possible powers of 3 in b shows that at most

    O((1+log H)(K+1)²) exp(O(K/log(K+2)))                                (3)

odd denominators b≤H permit **any numerator** to give such a witness. This is `H^o(1)` for `K=o(log H log log H)`, in particular for K proportional to k. There are then at most `H^(1+o(1))` eligible reduced roots. Counted contacts satisfy the identity in (2) for every denominator.

Even a longer deadline `K≤(ln H)^A`, for fixed A>1, gives a conditional probability at most `H^(−1/A+o(1))` for any uncounted witness given A_k. To see this, fix `1−1/A<σ<1`. Each candidate N≤6^K has O(K) distinct prime factors. Its number of divisors up to H is at most

    H^σ ∏_{p|N}(1−p^(−σ))^(−1) ≤ H^σ exp(O_σ(K^(1−σ))) = H^(σ+o(1)).

The logarithm of the product is bounded by a constant times the sum of `p^(−σ)` over these primes, in turn bounded by summing over the first O(K) positive integers. The union over candidate N and powers of three costs only a power of log H. Each remaining denominator admits at most H input numerators. Divide by the `Θ(H²/√k)` survivor count proved below, then let σ decrease to `1−1/A`.

## Why the rational model reproduces the early binary law

For `q=2^s≥H`, first allow all representations with `1≤m,b≤B≤H` and odd b. Let F(r) count those with `m≡br mod q`, and put `L=ceil(B/2)`. In additive Fourier expansion of the congruence the zero mode is BL/q. At mode `1≤h<q`, the normalized m-sum has absolute value at most `C/min(h,q−h)` by the geometric-series formula. The b-sum is a progression of L terms with step two. Averaged in r its absolute value is bounded by

    C log(2q) + L gcd(2h,q)/q.

Indeed `2hr/q` runs uniformly over a grid of `q/gcd(2h,q)` points. The zero point contributes the second term, and the other points cost a harmonic sum by the geometric-series bound. Summing the modes gives

    Σ_{r mod q} |F(r)−BL/q| ≤ C q log²(2q).

For the grid error, group `h≤q/2` by `v₂(h)=j`. Each term `gcd(2h,q)/h` is at most `2/(h/2^j)`, whose sum within one group is `O(log(2q))`. There are at most s groups and the other half is symmetric. Here L≤q. The trivial upper bound for the same sum is 2BL.

Impose coprimality by inclusion-exclusion over the odd common divisors g of m,b. Dividing both by g preserves the residue of their quotient. With `B=floor(H/g)`, Möbius inversion and the triangle inequality give an absolute sum of errors at most

    C Σ_{g≤H} min((H/g)², q log²(2q)) ≤ C′ H √q log(2q).

Split at `H/(√q log(2q))`, using the trivial total when this number is below one. The total number of reduced roots is asymptotic to `(H²/2)∏_{p odd prime}(1−p^(−2))`, a positive multiple of H², by the same inversion and the convergent sum of inverse squares. Dividing gives the stated total variation bound. Lower ranks follow by reduction modulo a smaller power of two. At `q≥H²` two different reduced roots cannot share a residue: their nonzero cross determinant has absolute value strictly less than H². Consequently the total variation is exactly one minus the number of reduced roots divided by q. Above `(2+ε)k` it tends to one.

For prime moduli, the corresponding square-root threshold for equidistribution of height-bounded fractions appears in Cojocaru and Shparlinski. The elementary power-of-two estimate above supplies the needed error in this model. [Distribution of Farey Fractions in Residue Classes](https://arxiv.org/abs/0705.3861)

Leen's counted nonmerger through t is a union of residues modulo 2^t with uniform density `q_t∼κ/√t`. This property extends to odd-denominator inputs by the same finite affine formulas: when counts agree the two endpoint slopes agree, so equality is constant throughout each cell. Take `t=floor(ck)` for `1≤c<2` or `t=floor(2k−6 log₂k)`. Use `q=max(2^t,2^ceil(log₂H))` and project to the required t bits. The total variation error is `o(1/√k)`. By (3) removing roots having an uncounted contact through t changes ordinary probability by at most `H^(−1+o(1))`. Thus the true disjointness probability is asymptotic to `q_t`. The nesting of A_t proves (1). [Counted-survival source and binary cylinders](../../../../sources/leen-2026-synchronization-rates.md)

## Sharpness from the integer denominator

By (1) the number of roots satisfying A_k is of order `H²/√k`. Dividing the bound after (3) by this number gives the claimed conditional upper exponent. For the lower bound, use the complete integer shell `I_l=[2^l,2^(l+1))` with `l=k−1`, contained in the box at denominator one. On a subset of size at least `c₂2^l/√l`, the orbits never have a counted merger and synchronize permanently at 1 by `γl`. In particular they have an uncounted witness by K. [Positive mass of genuinely synchronized integer pairs](../surviving-adjacent-orbits-visit-one-prescribed-target/README.md)

The same subset, up to exponentially small shell mass, survives the extra clock `k=l+1`. Here are the details of this one-clock endpoint. Outside an exponentially small exceptional set, both count paths satisfy `|o_i−i/2|≤ηl+1` simultaneously through l+1, for any fixed small η>0. Up to l this follows from the binomial prefix bound on a full residue system; the last bit changes the centered count by at most one. Every visited state through that time is at least `2^{l−i}3^{i/2−ηl−1}≥c₃3^{(1/2−η)l}`. Comparing the exact multiplicative formulas at a contact, with `a=i−j, b′=o_i(x)−o_j(x+1)`, gives

    |b′ ln 3−a ln 2| ≤ 2^(−l)+O(l·3^(−(1/2−η)l)).

The odd-step correction at departure v is `ln(1+1/(3v))`. Also `|b′−a/2|≤2ηl+2`, hence `|a|+|b′|≤Cηl+O(1)` since `ln 2−(ln 3)/2>0`. A nonzero logarithm on the left has size at least `2^(−|a|)3^(−|b′|)` by the integer numerator and denominator of its exponential. For sufficiently small η this contradicts the displayed upper bound. Thus a contact would have been counted. Removing the exponential exception leaves at least a constant times `H/√k` genuinely surviving integer inputs with permanent synchronization and no counted merger. Dividing by the height-box survivor count proves a lower bound `c₄/H` for both events. [Original shell argument](../pure-tripling-replacement-for-adjacent-survivors.md)

For 2-adic Haar input an uncounted witness has probability zero even with unlimited clocks. On each fixed pair of branch words it is an equality of rational affine functions of x with different slopes `3^a/2^i` and `3^b/2^j`; it singles out at most one rational x. There are countably many such pairs. Thus a sampling procedure can reproduce every early binary statistic in total variation and still suppress a mode of rescue known to occur with positive conditional frequency on the integers. These bounds leave open the integer probability of disjointness through 12k.

## Finite exploration and controls

The [standard-library replay](explore_rational_meetings.py) exhausts reduced boxes for the positive `3x+D` shortcut maps with D equal to 1, 5, 7, 13 and 61. It checks the modular condition for every uncounted witness found and counts synchronous permanent count gaps separately. At height 64 for D=1, 1,134 of 1,672 roots survive the first six steps. By step 36, 696 of those survivors have an uncounted witness and 91 have synchronized with a permanent count gap. At height 65,536 the denominator filter admits 3,431 of 32,768 odd denominators at time 16 and 25,794 at time 96. The constants in (3) need not be small at these heights. The receipt also gives exact residue total variations at several ranks. [Generated receipt](explore_rational_meetings.json)

For all four controls the fixed numerator update replaces be by Dbe. Reduction modulo b₀ still gives (2), so the same necessary denominator restriction holds even in the presence of their actual nontrivial integer cycles. The positive integer lower bound and the Haar constant above use results for D=1. Lagarias's rational-cycle formula has the related denominator factor `2^length−3^odd-count` for the return of a single trajectory. Here (2) compares prefixes from adjacent inputs and also allows opposite signs of the two exponent differences. Novelty undetermined. [Lagarias, The set of rational cycles for the 3x+1 problem](https://matwbn.icm.edu.pl/ksiazki/aa/aa56/aa5614.pdf)
