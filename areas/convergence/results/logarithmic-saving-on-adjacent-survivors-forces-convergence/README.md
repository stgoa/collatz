---
id: logarithmic-saving-on-adjacent-survivors-forces-convergence
kind: result
title: A logarithmic saving on surviving adjacent pairs would suffice for convergence
status: written
claim: >
  For positive shortcut 3x+1, choose n uniformly on [2^k,2^(k+1)) and condition on
  the independently timed paths of n,n+1 being disjoint through k. There exists an
  absolute finite B such that if the conditional probability of remaining disjoint
  through 12k is O((log k)^(-B)), every positive integer reaches 1. The proof uses
  the cited fixed-valuation Syracuse atom estimate and the local-pair comparison.
  The assumed decay remains open. Every positive power saving in k would suffice.
authors:
  - Codex research team (GPT-6, directed by Santiago Armstrong)
depends_on: [mesoscopic-pairs-detect-adjacent-orbit-boundaries, lau-density-formal-replay]
assumes: [wren-2026-fixed-valuation-syracuse-atoms, lau-2026-positive-density]
created: 2026-12-01
certificates: [check_block_transport.py]
evidence: [check_block_transport.json]
tags: [adjacent-orbits, convergence-criterion, orbit-components, compactness, shortcut]
---

# A logarithmic saving on surviving adjacent pairs would suffice for convergence

## Statement

Use the positive shortcut map T(2n)=n, T(2n+1)=3n+2. Draw n uniformly in the integers I_k=[2^k,2^(k+1)). Let A_k mean that the two traces from n,n+1 are disjoint at times 0 through k, allowing different arrival times. Let r_k(12) be the conditional probability, given A_k, of disjointness through 12k on both arms.

There exists an absolute finite B>0 with the following implication. If r_k(12)=O((log k)^(−B)), then every positive starting value reaches 1. In particular the same conclusion follows from r_k(12)=O(k^(−δ)) for **any** δ>0. The proof needs the decay only for the permanently different labels of the basin of 1. It supplies neither the decay premise nor summability of the unconditional finite-deadline misses under that premise.

More generally, let h be a binary coloring of the positive integers satisfying h(Tn)=h(n) for all n. Set Q_k=P(h(n)≠h(n+1) | A_k). If Q_k=O((log k)^(−B)), then h is constant. An invariant color disagreement precludes every future common state, so Q_k≤r_k(12). Apply the assertion to the indicator of eventually visiting 1. All logarithms without base in estimates below are natural. Constants in the cited inputs have no explicit numerical evaluation here.

## From adjacent crossings to nearly uniform intervals

Put m(k,u)=P(h(n+L₀)≠h(n+L₁)), where the two offsets are independent uniform integers in [0,2^u). This probability uses the original unrestricted shell. For w=√(u/k), the reverse comparison proof gives absolute positive constants and p>1 such that for 2≤J≤c₀√log u and D₀u≤k/4,

    m(k,u) ≤ C w exp(−cJ²) + C exp(CJ²) w Q_k
              + C J^(2p)(u/k)^p + C k^(−1/2)
              + C exp(CJ²) √u (2^(u−k)+exp(−c₁k)).                  (1)

Use the symmetric test of different h labels on the two time-k endpoints. Invariance identifies this test with disagreement of the initial labels. The dependence of the third term on J matters. In the proof from local parents to adjacent auxiliaries, the failed count bracket with distinct parent endpoints costs Cw exp(−cJ²). The four triple failures cost C(J²u/k)^p in raw probability, and the first count ties with labels still different at the observation time cost C/√k. Only the selected adjacent comparison and the edge translations use the exponential cost of choosing the auxiliary bracket. Equation (1) retains these costs before the common exponential factor in the displayed conclusion (3) of that proof. [Reverse comparison and its entrance estimates](../mesoscopic-pairs-detect-adjacent-orbit-boundaries/README.md)

Fix 0<η<p−1 and d>1/η. Take u comparable to k/(log k)^d with fixed comparison constants and set v=k/u. Choose J²=L log v with cL>1/2+η. Eventually J is in the stated range. Choose a single B>d(CL+1/2+η), using the upper exponential constant in (1). Then the first two terms are O(v^(−1−η)), the triple term is O((log v)^p v^(−p)), and the remaining terms are smaller. Thus, uniformly at each of the finitely bounded scale ratios used below,

    m(k,u) = O((u/k)^(1+η)).                                         (2)

We will also use (2) for non-dyadic block widths. For a positive integer D, divide the integers into the blocks [Dq,D(q+1)). The minority fraction in a block is its smaller color proportion. Its ordered color-disagreement fraction is 2b(1−b)≥b if the minority fraction is b. To average over consecutive blocks in an octave of height comparable to 2^k, choose 2^u between 2D and 4D. Each ordered pair of distinct colors within a block appears in at least D sliding windows of width 2^u, counting all integer left endpoints. Summing the resulting bound over the at most a fixed number of neighboring dyadic shells costs a constant factor: their lengths are comparable to the octave under test, and 2^u/D is bounded. Partial edge blocks or omitted anchors within O(D) of a shell endpoint cost O(D/2^k). Thus the mean minority fraction is O((u/k)^(1+η)) whenever u has the scale in (2). This argument holds on a real octave [X,2X) and for the complete blocks meeting it.

## Comparing the colors at two sizes

Let s be a large positive integer, J₀ uniform on [0,2^s)∩ℤ, and a its number of odd inputs in s shortcut steps. Parity coding makes a binomial with parameters (s,1/2). Call |a−s/2|≤√s central. For q≥1,

    T^s(2^s q+J₀) = 3^a q+z,                 z=T^s(J₀),

extending T(0)=0 in this identity. Fix a central a. We need a uniform positive probability of sampling the majority color of a target block of width Q=3^a whenever its minority fraction is at most 1/10.

Restrict to odd J₀, an event of conditional probability a/s. The s-bit parity words starting in an odd input and having a ones are uniformly distributed. Read from the rightmost one to the left to obtain positive gaps e₁,…,e_a whose sum is s. The first gap counts the final odd input and the subsequent even inputs. This is a bijection with compositions of s into a positive parts. With D_i their partial sums, the shortcut affine formula gives

    z=Q J₀/2^s + X_a,           X_a=Σ_(i=1)^a 3^(i−1) 2^(−D_i).

In particular z≡X_a modulo Q (using dyadic inverses). Since D_i≥i, the real correction is at most (3/2)^a−1<Q/4 for a≥2. Hence 0≤z<Q+Q/4. If the residue of z is in [Q/4,Q), it is its actual integer value. The fixed-total atom theorem gives probability ≥c/Q to **each unit residue** given the composition total, with a single c>0 for all central a. It applies since |s−2a|≤C√a with absolute C. At least a fixed proportion of all Q integers are units in [Q/4,Q) of the target majority color, even after deleting a minority of size Q/10. Multiplication by a/s shows, uniformly in q and central a, that h(3^a q+z) has the target majority color with probability at least a fixed c₂>0. [Wren's fixed-valuation input](../../../../sources/wren-2026-fixed-valuation-syracuse-atoms.md)

Let A(q) be the majority color of the source block of width 2^s and B(q,a) the majority of the target block of width 3^a, breaking ties in favor of zero. If the target minority is ≤1/10 and A≠B, at least c₂ of the source words conditional on that a must be source-minority points, by exact T-invariance. Average over central a with the original binomial weights and over q. The unconditional source-minority probability pays for all those disagreements at once. Target blocks with minority >1/10 are paid for by ten times their average minority. The central binomial band has probability bounded below by an absolute constant (for instance by Chebyshev). Consequently, with a drawn from the normalized central band, the mean probability that the two majority colors differ is bounded by a constant times the source mean minority plus the largest target mean minority over the central counts. The individual conditional densities on the source block can be large. They have disappeared upon averaging.

## Compactness of the coloring on each octave

Define f(t)=h(⌊2^t⌋) for t≥0 and F_r(x)=f(r+x), 0≤x<1. For every sufficiently large **real** r, put s=⌊r/(log r)^d⌋. Compare the source and target blocks indexed by q=⌊2^(r−s+x)⌋. Uniform logarithmic x amounts to Lebesgue measure on the real octave [2^(r−s),2^(r−s+1)) with density between constant multiples of 2^(s−r). Within a full unit cell of this octave, the two readouts F_r(x) and F_(r−s+a log₂3)(x) have the colors of the two blocks evaluated at the same fractional position. Replacing each by its majority costs at most a constant times its own minority fraction. Partial cells at the two ends cost O(2^(s−r)). The block estimate above applies to each target octave, whose log rank is r−s+a log₂3 comparable to r, with log block width a log₂3 comparable to s. It applies to the source octave as well.

Averaging the triangle inequality over the central a and then taking a minimizer gives some central a=a(r) for which

    ∥F_r−F_(r−s+a log₂3)∥₁ ≤ C(s/r)^(1+η).                           (3)

The same a works for the entire unit interval of x. Set r′=r−s+a log₂3. Its decrease r−r′ is between two fixed positive multiples of s for all sufficiently large r, since (log₂3)/2<1. Starting at any r≥K with K large, iterate (3) until the first rank below K. That terminal rank lies in [K/2,K]. In a dyadic interval [U,2U] the number of visited ranks is O((log U)^d), and each discrepancy is O((log U)^(−d(1+η))). The total discrepancy above K is bounded uniformly in the starting rank by

    C Σ_(j≥0) (log(2^j K))^(−dη) = O((log K)^(1−dη)) → 0.

For fixed K the set of F_t with t∈[K/2,K] is compact in L¹[0,1]. The underlying f has finitely many jumps on this bounded range extended by one, and translation is continuous in L¹. For every tolerance, (3) therefore places all high-rank profiles within that tolerance of a compact set. The entire family of integer-rank profiles is relatively compact in L¹.

## Why a nonconstant invariant coloring is impossible under the premise

Write V_k=P(h(n)≠h(n+1)) on I_k. Since V_k=P(A_k)Q_k, it tends to zero. On any fixed number of adjacent octaves, the L¹ error between f(t+1) and f(t) tends to zero as the octaves move to infinity: for n=⌊2^t⌋ the doubled cell uses 2n or 2n+1, and h(2n)=h(n). Likewise the error between f(t+log₂3) and f(t) tends to zero. The tripled cell uses 3n,3n+1 or 3n+2. Move at most two unit edges to 3n+2, use h(3n+2)=h(2n+1), then move to 2n. The probabilities of the inspected edge disagreements are O(max V_j) over a bounded number of neighboring ranks, by counting each edge with bounded multiplicity and using the octave density bound. Folding x+log₂3 back to [0,1) uses at most two unit shifts. Every L¹ limit of F_k as k→∞ is consequently invariant under the circle rotation by log₂3 modulo one. This number is irrational by unique prime factorization. Taking Fourier coefficients leaves only the constant term. The limit is still binary because convergence in L¹ forces its distance from {0,1} to vanish. Thus it is constantly zero or constantly one.

If both colors occur, each contains a positive odd target prime to three. From any seed, strip its initial powers of two, then take an odd shortcut step and strip powers of two again to obtain such a target of the same color. For each of the two fixed targets, Lau's theorem supplies ≥c 2^k distinct **odd** predecessors below 2^k for all sufficiently large k. An ordinary visit to an odd target is retained by the shortcut map. Lift each such odd predecessor by the least power of two putting it in I_k. This preserves the color, and distinct odd parts give distinct lifted seeds. Both colors therefore occupy a fixed positive fraction of every large shell, also in logarithmic measure. This contradicts the constant subsequential limit supplied by compactness. [Checked fixed-target density input](../lau-density-formal-replay/README.md)

## A lower obstruction from the actual fork at 8

There is an unconditional example for the same boundary scale, subject to the same literature inputs. Color n by whether its genuine positive shortcut orbit ever visits 5, and let V_k(5) be the raw shell probability that the colors of n,n+1 differ. Then

    V_k(5) = O(1/√k),       limsup_(k→∞) √k (log k)^B V_k(5) = ∞.     (4)

Indeed this coloring respects T except at 5. In the length-s block argument every starting value stays above 5 through s=o(k) steps, since each step halves it at worst. For events involving the full length-k prefix, inspecting the outgoing edge at 5 is exponentially rare in each ordinary shell, also for the translated local starts. A visit before k from a start ≥2^k requires a clock i≥k−log₂5 and an odd count satisfying 3^o≤5, by T^i(v)≥3^o v/2^i. Each eligible parity word and clock produces at most one seed with endpoint 5 by its nonzero affine slope. This costs O(k² 2^(−k)) even in translated shells. Thus (1) applies to the **initial** color crossing with Q_k replaced by V_k(5)/P(A_k) and an exponentially small error (also after its displayed bracket tilt). In the final rotation argument all states being compared exceed 5. The two colors have uniformly positive shell mass by the same odd-predecessor lift at 5 and 85: the path from 85 goes through 128, 16 and 8, and the forward path from 5 cannot visit 85. If V_k(5)/P(A_k) obeyed the logarithmic premise, the compactness contradiction would apply. Leen's P(A_k)≍k^(−1/2) gives the lower statement. For the upper, a disagreement without an early visit to 5 requires unequal time-k states, whose unconditioned probability is O(k^(−1/2)) by the counted pair estimate. In particular a k-dependent saving k^(−δ) beyond the half-power boundary fails for this observable for every δ>0. Opposite 5 labels can meet at 8 under the original map. Under the single edit T(5)=5 these labels separate components and the early paths change only on the same exceptional starts. [Counted pair comparison](../pure-tripling-replacement-for-adjacent-survivors.md) · [Earlier affine branch separation for the visit-to-5 observable](https://rstation.ai/problems/collatz/papers/212)

## Scope and finite checks

For the positive controls 3x+D, D=5,7,13,61, divisibility by D is invariant. Differences in this label occur on the two adjacent residue classes through a multiple of D. Their probability on I_k tends to 2/D, and conditional on early survival it is at least their unconditional probability. Their conditional full miss probabilities cannot obey the decay premise. The [finite certificate](check_block_transport.py) checks the parity-gap, residue and true integer endpoint identities, including the carry condition used for 3x+1, and the invariant-label frequencies for the four controls. The proof uses the positive-map comparison and Wren's stated analytic input. The [receipt](check_block_transport.json) records the finite range. Novelty undetermined.
