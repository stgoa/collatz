---
id: ordinary-power-width-pairs-test-adjacent-survival
kind: result
title: Ordinary pairs in power-length intervals test the genuine adjacent survivor rate
status: written
claim: >
  For positive shortcut 3x+1 and fixed 0<beta<1, give a uniform rank-k
  integer two independent offsets below 2^floor(beta k). The ordinary
  probability that the resulting paths miss on their separate clocks
  through 12k tends to zero exactly when the original adjacent survivor
  fraction does. A positive-power ordinary bound gives a positive-power
  conditional adjacent bound at that same deadline. A sufficiently
  strong ordinary rate gives summable raw adjacent misses.
authors:
  - Codex research team (GPT-6, directed by Santiago Armstrong)
created: 2026-12-01
depends_on: [finite-rank-windows-detect-orbit-boundaries, mesoscopic-pairs-detect-adjacent-orbit-boundaries, both-surviving-arms-reach-small-values, one-surviving-arm-reaches-small-values]
assumes: [weaver-2026-first-landing-power-bounds, shaik-2026-polylogarithmic-descent, wren-2026-fixed-valuation-syracuse-atoms, leen-2026-synchronization-rates, leen-2026-late-synchronization]
evidence: [explore_ordinary_pair_misses.py, explore_ordinary_pair_misses.cpp, explore_ordinary_pair_misses.json]
tags: [convergence, adjacent-orbits, shortcut, first-passage, short-intervals]
---

# Ordinary pairs in power-length intervals test the genuine adjacent survivor rate

Use T(2v)=v and T(2v+1)=3v+2 on positive integers, with 1→2→1. Write M(x,y) for the least max(i,j) among nonnegative clocks with T^i(x)=T^j(y), or infinity. At binary rank k take n uniform in I_k=[2^k,2^(k+1)) on the integers. For the adjacent pair let A_k mean M(n,n+1)>k. Put r_k=P(M(n,n+1)>12k | A_k) and d_k=P(M(n,n+1)=∞ | A_k).

Fix any 0<β<1. Take W=2^floor(βk) and draw L₀,L₁ independently and uniformly among 0,...,W−1, independently of n. In this experiment define

    b_k = P(M(n+L₀,n+L₁)>12k),          e_k = P(M(n+L₀,n+L₁)=∞).

Both are ordinary probabilities. The same anchor is used for the two draws. The two observation clocks are independently available on [0,12k], including time zero. In particular β=1/2 uses intervals of length comparable to the square root of their location.

## Statement

For this fixed β,

    r_k→0   ⇔   b_k→0   ⇔   e_k→0   ⇔   d_k→0.                            (1)

For some δ>0 and C<∞,

    r_k ≤ C (b_k+k^(−1))^δ.                                               (2)

Thus any positive power of k saved for ordinary b_k gives a positive power for the conditioned r_k at the original deadline. There is also a number λ>0 such that Σ_k b_k^λ<∞ suffices for Σ_k P(M(n,n+1)>12k)<∞. In particular a sufficiently strong polynomial bound on b_k gives the original summability criterion. We obtain no unconditional vanishing rate for either finite-deadline probability.

For the permanent probabilities there is a quantitative comparison in both directions. For some c_β>0 and δ>0, reducing δ if needed,

    d_k ≤ C(e_k+k^(−1))^δ,
    e_k ≤ C(max_(c_β k≤j≤2k) d_j+k^(−1))^δ.                              (3)

For permanent events these bounds transfer the existence of any positive power either way. For finite events the reverse implication of (2) at power precision is open.

## A cutoff that retains both remaining clocks

Put O_R=⋃_(1≤y≤R){T^i(y):i≥0}; this is forward closed even in the presence of an unbounded orbit. For an ordinary input record the first time τ in O_R, the site z, and the residual clock 12k−τ. If two inputs have entered by 12k, they meet in the full rectangle precisely when the two recorded suffixes intersect with their own residual clocks. Indeed a contact in O_R lies on both suffixes. A contact outside O_R precedes both entrances; following the common path gives identical first entrance sites. This identity also applies when the forward-closed set is infinite.

For each fixed A>0 and 2≤R≤k^A there are absolute c,C₀>0 and a set of at most C₀ R log(2R) possible sites such that, outside ordinary probability O_A(R^(−c)) on I_k, the first O_R entrance is at one of these sites by 6k. The same bound for any fixed shift below W costs an additional O(W/2^k) by translating the shell.

Here are the details behind the site count. Every single forward orbit has at most C H^θ distinct sites ≤H for some absolute θ<1. To see this, take m=floor(log₂ H), p=11/20. The m parity digits form a bijection on a complete m-bit block. Only O(2^(m H₂(p))) sites below H have more than pm odd steps, by the binomial bound with binary entropy H₂. For the other sites the affine formula gives T^m(x)≤3^(pm)(x/2^m+1)≤3·3^(pm). On a nonrepeating orbit T^m is injective. On an eventually periodic orbit discard at most m final transient sites; the remaining transient images are distinct and off the cycle, and T^m permutes the cycle. Both H₂(p) and p log₂3 are less than one. This proves the claimed universal estimate.

Choose H=ceil(R^B) with fixed B large compared with 1/(1−θ). The first H-landing belongs to O_R on ordinary mass O_A(R^(−c)), by the ordinary first-landing bound with the set O_R∩(H/2,H], of size at most C R H^θ. Include failures of the H-crossing in that exception. If the path entered O_R before this landing it would still be in O_R there. Next, except on ordinary mass O_A(R^(−c)), the first R-crossing is by 6k and takes at most C log H additional clocks after the first H-crossing. For the latter assertion use the certified square-threshold stages from R up to H, appending H if needed. Each failed stage V→U with U<V≤U² is charged at the first V-landing, and their ordinary probabilities sum to O(exp(C sqrt(log R)) R^(−g)+H log H·2^(−k)) for fixed g>0. The time costs sum to O(log H). The all-R ordinary minimum bound prices failure to enter R by 6k. These estimates and their input ranges are proved in the [ordinary two-threshold calculation](../one-surviving-arm-reaches-small-values/README.md).

On the complement, z is in O_R and reaches [1,R] within J=ceil(C log H) clocks. There are at most R(J+1) such sites. For a site above R, start on an orbit generating O_R and take its last low site a≤R before z. The next low visit exists and is at most J steps after z. Thus z is among the last J sites of the *first* excursion after that a, which is uniquely determined by a. Sites already at or below R contribute at most R more. The labels exist for the proof even if classification of an arbitrary infinite path is unknown.

## Comparing narrower samples at exactly 12k

Fix one large window [n,n+W) and let µ be its uniform distribution. Call an input good if it has the timely entrance in the preceding finite site list. For a good x set

    q(x)=µ{good x' : z(x')=z(x), τ(x')≥τ(x)}.

For M₀ admissible sites, µ{good x:q(x)≤s}≤M₀s. Within each site class this set is a terminal part of the arrival-time ordering, of mass at most s, including ties at its boundary. If two good inputs x,y miss, every pair of replacements counted by q(x),q(y) also misses. Their recorded suffixes begin at the same respective sites and have weakly smaller budgets. The forward-closed criterion transfers their suffix miss back to the whole rectangle. Consequently q(x)q(y)≤b(n), where b(n) is the ordinary miss probability for two independent µ draws. At least one of the two q values is then at most sqrt(b(n)).

Choose a smaller window of length N≤W/2 by placing its left endpoint at n+U for U uniform from 0 through W−N. Draw two independent uniform offsets in that window. Their individual distributions, after averaging U at fixed n, are dominated by 2µ. The same domination holds for the consecutive starts n+U,n+U+1 when N≥2. Therefore, for either scheme the probability of a miss given n is at most

    4µ{bad} + 4M₀ sqrt(b(n)).

No ordering of the two selected clocks or independence of the narrower marginals was needed for this bound. Averaging n, using Jensen's inequality, then translating the anchor back from n+U to a uniform integer in I_k costs O(W/2^k). With m(k,u) the ordinary 12k miss for offset width N=2^u≤W/2, we obtain

    max(m(k,u), P(M(n,n+1)>12k))
        ≤ C_A R^(−c) + C R log(2R) sqrt(b_k) + O(W/2^k).                (4)

This estimates missed meetings on their original clocks, including contacts before first entry.

The same argument controls each fixed displacement. For fixed 0<η≤1/2 and any integer 1≤h≤(1−η)W, draw U uniformly from 0 through W−h−1. Both n+U and n+U+h are in the large window, and each marginal is dominated by µ/η. The right side of (4), multiplied by O(1/η), therefore bounds the raw miss probability for (n,n+h), uniformly in h. Conversely, the triangular distribution of |L₀−L₁| gives mass at most η²+O(1/W) to the uncovered tail. Hence b_k→0 is equivalent to these raw fixed-gap miss probabilities tending uniformly to zero up to (1−η)W for each fixed η.

For any fixed D≥1 put x=b_k+k^(−D). For x small choose R=floor(x^(−1/8)), absorbing bounded small R into the constants. Then R≤k^(D/8), and (4) bounds both raw quantities by C_D x^λ with some absolute 0<λ<min(c/8,1/4), and a β-dependent constant. In particular choose Dλ>1 to obtain the stated sufficient summability. To recover the normalized adjacent probability at arbitrarily weak rates, take D=1 and use the [mesoscopic comparison](../mesoscopic-pairs-detect-adjacent-orbit-boundaries/README.md). Its forward bound for the symmetric disjoint-future test gives

    r_k ≤ C (m(k,u)/w₀ + w₀^(2p−1) + u^(−1/2) + negligible)^θ₀,
    w₀=sqrt(u/k),                                                        (5)

for absolute p>1, θ₀>0, u sufficiently large and D₀u≤k/4. The reference proves that replacing the full 12k rectangle by the post-k rectangle for this comparison costs less than any prescribed inverse power on both samples. Its other error is exponentially small when u≤c₁k for small fixed c₁. Choose u=floor(c₂ k x^(2a)) with 0<a<min(λ/2,1/8) and c₂ small in terms of β,D₀. Then u grows, N≤W/2, and w₀ is comparable to x^a; bounded x is trivial. Substitution in (5) proves (2).

For permanent separation the comparison is simpler. The probability of two component labels differing on independent draws with component frequencies p_i is 1−Σ_i p_i², concave in the probability vector, also for countably many components. Partition a W-window into N-cells when N divides W. Its permanent disagreement dominates the mean of the cell disagreements. Translating the cell anchors back to I_k costs O(W/2^k). Thus the small window's ordinary permanent split is ≤e_k+O(W/2^k). Use (5) with that symmetric permanent test and x=e_k+k^(−1), choosing a small a as before. This proves the first inequality in (3).

## Transport over a fixed fraction of the rank

Let h be any binary coloring constant on each forward component. Its adjacent crossing conditional on A_j is at most d_j. Put F_r(t)=h(floor(2^(r+t))) for 0≤t<1. Set b=(1−β)/4, and let x=k^(−1)+max_(bk/3≤j≤2k) d_j. We can assume x small. Use one common scale v=x^(−a) in all bands between bk/2 and k, where a>0 is a sufficiently small fixed constant. The scale-dependent minority estimate and majority transport in the [finite-rank window result](../finite-rank-windows-detect-orbit-boundaries.md) apply at every such real rank. In detail, their bound (3) with J²=A log v and all nearby crossings at most x yields an L¹ discrepancy O(v^(−1−η)) per descent, for a fixed η>0. Choose a so x≤v^(−B₀) for the B₀ there and v≤(bk/2)^e with room in its allowed exponent. No exceptional ranks need to be removed. From r in a dyadic band of rank scale K each step decreases r by an amount comparable to K/v. Start at k and stop as soon as r≤bk. The terminal rank u is between bk/2 and bk for small x, and there are O_β(v) steps. Hence

    ||F_k−F_u||₁ ≤ C_β v^(−η).                                          (6)

All constants are uniform over the binary colorings, including colorings chosen separately at each k.

For every fixed integer shift 0≤h₀≤W, translation by h₀ on the integer input scale corresponds in the unit logarithmic octave to t↦log₂(2^(k+t)+h₀)−k. Its displacement is O(W/2^k), and its derivative and inverse derivative are bounded by absolute constants. Discarding crossings of the octave endpoint costs O(W/2^k). The low profile F_u has O(2^u) jumps. A displacement this small crosses one only on a set of measure O(2^u W/2^k), exponentially small since u≤bk. Apply (6) at each readout. Logarithmic and uniform ordinary shell weights have bounded density ratios. This gives

    P(h(n)≠h(n+h₀)) ≤ C_β x^(aη)

uniformly in the fixed shift. The triangle inequality through n gives the same bound with a factor two between the two random offsets. Assign independent fair binary labels to the countable set of components and average: a pair of different components receives different colors with probability one half. This proves the second inequality in (3).

Finally b_k−e_k→0. Each broad arm hits [1,R] by 6k outside O(R^(−c)+W/2^k). For fixed R, the largest *finite* meeting deadline among starts ≤R is a finite constant D_R, excluding pairs that never meet. If the two sampled paths eventually meet, suffixes after their entries do so too, by determinism. They meet by 6k+D_R on the good event, and this is ≤12k for all sufficiently large k at fixed R. Let R increase after k. The analogous r_k−d_k→0 is the [two-arm finite versus permanent comparison](../both-surviving-arms-reach-small-values/README.md). These facts and (3) prove (1).

The distinction β<1 is used when the scale drops to a positive fraction of k and in the shell-edge errors. For the controls 3x+D with D=5,7,13,61, divisibility by D is invariant. For the two independent broad offsets the conditional-on-anchor probability that exactly one is divisible by D tends uniformly to 2(D−1)/D². Every such pair misses forever. For adjacent starts the corresponding ordinary probability tends to 2/D and the conditional miss fraction is at least as large. The comparison estimates above are for positive 3x+1. Novelty undetermined.

## Exact ordinary-window counts

At β=1/2 the [receipt](explore_ordinary_pair_misses.json) counts every anchor and every ordered pair of offsets, including equal offsets. On positive 3x+1, all misses in the ranks below eventually met.

| Rank k | Width W | Misses through 12k | Ordered trials |
|---:|---:|---:|---:|
| 12 | 64 | 27,048 | 16,777,216 |
| 20 | 1,024 | 873,908,658 | 1,099,511,627,776 |
| 24 | 4,096 | 179,711,887,572 | 281,474,976,710,656 |
| 26 | 8,192 | 2,476,019,048,142 | 4,503,599,627,370,496 |
| 28 | 16,384 | 34,105,548,873,478 | 72,057,594,037,927,936 |

At rank 24 the same denominator gives permanent misses of 188,967,573,461,346 for D=5, 68,932,643,248,170 for D=7, 195,028,930,309,532 for D=13 and 35,006,157,572,336 for D=61. The receipt also gives the finite late misses separately on each control. These finite experiments leave the asymptotic rate undetermined.

The optional [Python driver](explore_ordinary_pair_misses.py) compiles a [C++17 scanner](explore_ordinary_pair_misses.cpp) with Clang or GCC for the larger shells. It verifies cycle closure for every represented start. Within a window of size W the number of ordered pairs in different components is W² minus the sum of squared component sizes. For same-component pairs missing the cycle minimum on at least one arm, compare the transient paths at the latest aligned depths allowed by their separate budgets, or intersect the two covered cycle arcs if both reach the cycle. A missed unordered pair x<y contributes twice the number of anchors from max(2^k,y−W+1) through min(x,2^(k+1)−1). The driver's `--quick` mode independently compares all actual trace sets for all five maps at ranks 8, 10 and 12. Run it without the option to regenerate the full receipt.
