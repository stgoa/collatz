---
id: finite-rank-windows-detect-orbit-boundaries
kind: result
title: A nonconstant Collatz component coloring has a boundary in every sufficiently long rank window
status: written
claim: >
  For positive shortcut 3x+1, average the genuine conditional 12k miss
  fractions over 2^l <= k < 2^(l+1). For some absolute 0<w<1 and D<infinity,
  if the sum of the w powers of these averages over L <= l <= D 2^L has
  liminf zero, every positive integer reaches 1. For any nonconstant
  invariant binary coloring the corresponding sum of normalized crossing
  averages is bounded below on every sufficiently late such window.
  The actual visit-to-5 observable satisfies the lower bound as well.
authors:
  - Codex research team (GPT-6, directed by Santiago Armstrong)
created: 2026-12-01
depends_on: [rank-averaged-rescues-imply-convergence, logarithmic-saving-on-adjacent-survivors-forces-convergence, lau-density-formal-replay]
assumes: [wren-2026-fixed-valuation-syracuse-atoms, lau-2026-positive-density, bugeaud-2022-two-logarithms]
tags: [convergence, shortcut, adjacent-orbits, invariant-colorings, rank-averaging]
---

# A nonconstant Collatz component coloring has a boundary in every sufficiently long rank window

Use the positive shortcut T(2n)=n, T(2n+1)=3n+2, continuing through 1 and 2. At rank k take n uniform in the integer interval [2^k,2^(k+1)). A_k means the two starts n,n+1 share no state by clock k on each trajectory. Both clock indices are independently chosen and may be zero. Let r_k be the probability conditional on A_k that they still share no state by clock 12k on each trajectory.

For a sequence x_k≥0 write b_l(x)=2^(−l) Σ_(2^l≤k<2^(l+1)) x_k. This equally weights the ranks after the conditioning in each shell.

## Statement

There exist absolute constants D>1 and 0<w<1 with the following implication:

    liminf_(L→∞) Σ_(l=L,...,ceil(D 2^L)) b_l(r)^w = 0
         implies every positive integer reaches 1.                         (1)

In particular Σ_l b_l(r)^w<∞ is sufficient. The finite-window test can leave arbitrarily many other rank windows uncontrolled.

More generally, for a binary h constant on each forward component put

    Q_k(h) = P(h(n)≠h(n+1))/P(A_k).

This is also the conditional crossing probability because crossed components never meet. If h is nonconstant, there is c_h>0 such that for all sufficiently large integer L,

    Σ_(l=L,...,ceil(D 2^L)) b_l(Q(h))^w ≥ c_h.                           (2)

For the specific observable h(n) recording an eventual visit to 5, (2) holds with the same raw-over-survival normalization. Its two colors can meet at 8. Thus (2) has an unconditional example on the actual map. In (1), apply (2) to membership in the basin of 1, for which Q_k≤r_k. The argument supplies neither a decay rate for r_k nor summability of the ordinary miss probabilities.

## Transport across ranks with a small average crossing probability

Let F_r(x)=h(floor(2^(r+x))) on 0≤x<1, for real r. We detail how the two local bounds of the [rank-averaged rescue result](rank-averaged-rescues-imply-convergence/README.md) depend on the chosen rank scale. Its proof uses the [mesoscopic comparison and majority-color transport](logarithmic-saving-on-adjacent-survivors-forces-convergence/README.md). Below constants in estimates are absolute for invariant h. At the visit-to-5 mark the same estimates hold at sufficiently large ranks by the finite-defect argument there.

For K≤r<2K, K=2^l, take a scale v sufficiently large with v≤K^e for a sufficiently small absolute e>0. Put S=floor(K/v). Consider source blocks of width 2^s for S≤s≤2S and target blocks of width 3^a with |a−s/2|≤sqrt(s). Each of their logarithmic widths u, with integer rounding as in the cited sliding-window proof, is comparable to K/v. The source rank is r and the target rank is r'=r−s+αa with α=log₂3. Both have size comparable to K. For any of these block families its mean minority fraction on its real octave is at most

    C [v^(−1/2) exp(−cJ²) + v^(−1/2) exp(CJ²) max_j Q_j
       + J^(2p) v^(−p) + K^(−1/2) + exp(−c'K)],                        (3)

where p>1, the maximum uses integer ranks within three of the floor of the rank of that octave, and 2≤J≤c₀ sqrt(log u). This is equation (1) of the mesoscopic argument in the logarithmic-saving result and its transfer from sliding windows to block minorities. The final exponential absorbs the edge correction for these ranges. Fix 0<η<p−1. Choose J²=A log v with A large enough for cA>1/2+η, then choose a fixed B₀>CA+1/2+η. The polynomial in log v multiplying v^(−p) is harmless. Reduce e so the restriction on J holds and e(1+η)<1/2. Thus if all neighboring Q_j≤C₀ v^(−B₀) for a fixed C₀, the minority bound is C v^(−1−η).

We use the following actual choice from each acceptable source rank. Draw s uniformly among the integers S,...,2S and a binomial with parameters (s,1/2) restricted to the central band above. Any unit interval of possible r' has probability at most C/S. Indeed the eligible s lie in an interval of length O(sqrt S) since r−r'=(1−α/2)s+O(sqrt S). Given s, only O(1) values of a qualify and each has probability O(1/sqrt S). All decrements r−r' lie between fixed positive multiples of S for large S.

If the source minority bounds in (3) hold at the source and on a retained set of targets carrying probability at least 1/2, some retained r' satisfies

    ||F_r−F_(r')||₁ ≤ C v^(−1−η).                                        (4)

Here the retained targets can depend on r,s,a. In the cited majority proof, the fixed-total odd-word atom estimate seeds every central target block of small minority with its majority color at a uniformly positive probability. A source/target majority mismatch then charges a source-minority digit. The sum over retained central counts is bounded by the unrestricted source minority divided by the central-band probability. Target blocks of minority greater than 1/10 are charged to their own mean minority on the retained counts. The two profile readouts cost their respective minority fractions. The endpoint cells cost O(2^(s−r)). This proves the bound on the restricted expectation before selecting r'. These steps use the lower atom bound on unit residues stated in the [fixed-valuation source](../../../sources/wren-2026-fixed-valuation-syracuse-atoms.md).

## Summing only inside the chosen window

Fix two large integer band indices l₀≤l₁ and set x_i=b_i(Q) for l₀−3≤i≤l₁+3, setting it to zero elsewhere solely for the following majorant. Write

    a_l = 2^(−εl) + Σ_i 2^(−ε|l−i|) x_i,       v_l = a_l^(−d).

Here d>0 is small enough that d<1/2 and d B₀<1/2. Choose ε>0 with εd<e. Decrease d if necessary so w=dη<1. Consecutive a_l have ratios between 2^(−ε) and 2^ε. Over the indices used in the descent, subadditivity of the w power and summation of a geometric series give

    Σ_(l=l₀−1,...,l₁+1) a_l^w
       ≤ C [2^(−εw l₀) + Σ_(i=l₀−3,...,l₁+3) x_i^w] =: E.              (5)

If E exceeds a fixed small constant then the window already has positive mass for large l₀. Otherwise every a_l in use is small, v_l is sufficiently large for (3), and v_l≤2^(εdl). Call r in band l good when each Q_j within three of floor(r) is at most a_l^(1/2). This implies the hypothesis of (3) with v=v_l. The target ranks of one step at such r, and their neighboring integers, lie in a bounded number of adjacent bands. Their majorants are comparable to a_l. Markov's inequality gives at most C K a_l^(1/2) bad unit intervals there, since the relevant means x_i are at most C a_l. Each bad integer can spoil at most seven adjacent unit intervals. The three bands of padding on the data suffice, including for a step crossing the lower stopping boundary. The sampling bound above makes the bad-target probability at most C v_l a_l^(1/2), less than 1/2 for E small enough. On a good target the minority bound in (3) holds at the originating scale because its v is comparable to v_l.

There is a good integer j in [2^(l₁),2^(l₁+1)) by the same count. From any such j choose good descendants by (4) until r first drops below K₀=2^(l₀). The terminal rank u is in [K₀/2,K₀]. Since every step in band l decreases r by at least c 2^l/v_l, there are O(v_l) steps in that band. Summing (4) gives

    ||F_j−F_u||₁ ≤ C Σ_(l=l₀,...,l₁) v_l^(−η) ≤ C E.                   (6)

All choices used only the data in the padded window.

## A high-rank profile cannot approximate a low-rank one

For every nonconstant invariant h both colors occupy an ordinary fraction bounded below on each sufficiently large integer shell, also with logarithmic weighting. Each color has an odd target coprime to three. Lift its distinct odd predecessors to the given shell by powers of two, as in the [positive-density replay](lau-density-formal-replay/README.md). For the visit-to-5 coloring use the disjoint predecessor sets of 5 and 85, both containing positive proportions by the same lift. Thus the L¹ distance of F_j from *any* constant in [0,1] is at least some m_h>0.

On the unit circle write R for rotation by α. For every sufficiently large integer j one has ||F_j∘R−F_j||₁≤C/sqrt(j). To recall the comparison, doubling maps an input cell to 2n or 2n+1, and tripling uses 3n,3n+1 or 3n+2. The identities h(2n)=h(n) and h(3n+2)=h(2n+1) reduce these comparisons to a bounded number of neighboring edges. Folding back to the unit interval requires at most two unit shifts in logarithmic height. Each edge has bounded multiplicity and ordinary disagreement O(j^(−1/2)) by the adjacent counted bound. The same identities hold above 5 for its visit mark, and the exponentially rare early visit to 5 costs the bound in (3) as in the linked finite-defect proof.

Every G=F_u with K₀/2≤u≤K₀ has total variation on the circle at most C 2^(K₀+1), counting also the seam. Put A_N G=N^(−1) Σ_(i=0,...,N−1) G∘R^i. The fixed two-logarithm bound gives ||mα||_(R/Z)≥c |m|^(−B) for integer m≠0 and some absolute B, by taking the nearest integer to mα. Consequently, for any positive integer H,

    ||A_N G−∫G||₂ ≤ C H^B/N + C Var(G)/sqrt(H).                         (7)

For 1≤|m|≤H the normalized exponential sum of the rotation has absolute value at most C H^B/N, and ||G||₂≤1. For |m|>H use the bound Var(G)/(2π|m|) on the Fourier coefficients and sum their squares. This proves (7) by Parseval. [Lower bound for two logarithms](../../../sources/bugeaud-2022-two-logarithms.md)

Choose H=ceil(exp(4K₀)), then N=ceil(exp((4B+2)K₀)). For each sufficiently large integer j≥exp((8B+6)K₀), both (7) and N/sqrt(j) tend uniformly to zero as K₀ grows. Averaging the rotation errors of F_j and applying the L¹ contraction of A_N now gives

    m_h ≤ ||F_j−∫G||₁
        ≤ C N/sqrt(j) + ||F_j−G||₁ + ||A_N G−∫G||₂.

In particular ||F_j−G||₁≥m_h/2 for every such low-rank profile when K₀ is sufficiently large.

Finally take l₀=L+3 and l₁=ceil(C₁ 2^(l₀)) with C₁ log 2>8B+6. Choose absolute D large enough to include the three upper padding indices of this band in (2). If E is small the good top integer from (6) meets the last separation bound. Hence E≥c'_h. The alternative of large E gives the same conclusion after reducing c'_h. Removing the exponentially small term in (5) proves (2).

For each of the four positive 3x+D controls, D=5,7,13,61, adjacent starts with D dividing exactly one seed lie in different invariant divisibility classes. Their ordinary fraction tends to 2/D, and conditioning on early survival can only increase their fraction. Their b_l(r) therefore stay bounded away from zero. The analytic estimates giving (2) concern the positive 3x+1 map. Novelty undetermined.
