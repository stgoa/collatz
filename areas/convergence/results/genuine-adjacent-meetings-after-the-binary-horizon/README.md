---
id: genuine-adjacent-meetings-after-the-binary-horizon
kind: result
title: How soon surviving adjacent trajectories can meet after the binary horizon
status: written
claim: >
  For the positive 3x+1 shortcut on every sufficiently large rank-k integer shell,
  conditional on disjoint adjacent traces through k, a first genuine meeting at
  k+1 has probability at least k to a fixed negative power. For every fixed
  beta<1, meeting by k+k^beta has probability at most k to a fixed negative
  power depending on beta. Meeting by k+o(k) has vanishing conditional probability.
  Explicit finite lower bounds cover the whole shells at ranks 64, 128 and 256.
authors:
  - Codex research team (GPT-6, directed by Santiago Armstrong)
depends_on: [pure-tripling-replacement-for-adjacent-survivors, both-surviving-arms-reach-small-values, common-clock-restart-before-adjacent-descent]
assumes: [leen-2026-synchronization-rates, leen-2026-late-synchronization, leen-2026-brownian-collatz-orbits]
created: 2026-12-01
certificates: [check_clock_windows.py]
evidence: [check_clock_windows.json, explore_clock_windows.py, explore_clock_windows.cpp, explore_clock_windows.json]
tags: [adjacent-orbits, conditioning, first-passage, shortcut]
---

# How soon surviving adjacent trajectories can meet after the binary horizon

Draw n uniformly from the integers in [2^k,2^(k+1)). Use T(2v)=v and T(2v+1)=3v+2. Let M be the least max(i,j) over T^i(n)=T^j(n+1), with infinity for disjoint forward orbits. Write A={M>k}. Let σ be the first common clock with equal states and equal accumulated odd counts. All the bounds below concern actual positive integer starts.

For absolute b,c,C>0 and sufficiently large k,

    P(A and σ=k+1) ≥ k^(−C),
    P(M≤k+w | A) ≤ C (((w+1)log k)/k)^b,        1≤w≤c k/log k.       (1)

The first event implies M=k+1. For every sufficiently small fixed ε>0,

    limsup_k P(M≤(1+ε)k | A) ≤ C ε log(e/ε).                         (2)

Thus every sublinear extension of the binary horizon still misses a fraction tending to one. Below, the probability of a next-clock rescue has polynomial bounds from both sides. The 12k miss probability remains open.

## The scalar state and its physical clock

On fixing the first t binary digits of n, order its two arms by odd count and write their current states as X,Y=3^h X+D. Here h is the nonnegative count difference, D is an integer, and X=x+3^a q for the remaining high integer q. Ties can be ordered by smaller value. Through clock k the next base parity is fair. The scalar process is killed at (0,0); write W_t for survival through t and U=D/3^h. We use Leen's six-row scalar kernel, its holding law and its remaining absorption bound C(1+h+|U|^α)/√N for some α>0. The shell comparison gives P(A) asymptotic to κ/√k and P(W_k∖A) exponentially small. Under the ordinary law sup_(t≤k) E√|U_t| is bounded. [Scalar kernel and remaining tail](../../../../sources/leen-2026-synchronization-rates.md) · [Shell comparison and offset moment](../pure-tripling-replacement-for-adjacent-survivors.md)

Fix H and 0<l<u. From any initial offset and 1≤h≤H√N, the gap stays positive for N raw steps and ends in [l√N,u√N] with probability at least c min(1,h/√N) for large N. The constant depends on the three fixed parameters. To prove this, use the simple symmetric walk of direction moves until it hits zero. The holding length upon entering level s has mean at most e_s+1 and conditional variance at most two, where e_s=v₂(3^s−1). For odd s, e_s=1, and e_(2i)=3+v₂(i). The partial sums of e_s−5/2 are O(log(2+s)). For the simple-walk kernel P choose g(0)=g(1)=0 and g(s+1)−g(s)=2Σ_(i≤s)(e_i−5/2), summing from i=1; thus (P−I)g=e−5/2.

Stop the walk at zero, floor(N/20) directions or height ceil(N^(3/4)). The increments of the g-martingale are O(log N), its second moment is O(N log²N), and the endpoints of g are O(N^(3/4)log N). Reaching the high boundary costs O(h N^(−3/4)) by gambler's ruin. The centered holding lengths have total second moment O(N); use the initial holding and the landings before the last direction. Except on probability O(h N^(−3/4)+log²N/N), on paths alive through direction N the first floor(N/20) directions occur by physical N. At direction floor(N/20), the killed-walk reflection formula gives mass ≥c min(1,h/√N) in an interior subinterval of [l√N,u√N]: subtract the reflected binomial atom from the direct one and sum over the parity-compatible interior. From there the walk stays in the larger interval to direction N with fixed positive probability, by the simple-walk invariance principle. The clock error is little-oh of the lower bound uniformly over h. This yields the asserted raw-time estimate.

## A first meeting on the very next step

While h remains positive, if e,o are the two parities and h′=h+o−e>0, then

    U′=(3^e/2)U+(o·3^(−h′)−e)/2.

Taking a small positive α gives λ=(1+3^α)/2^(1+α)<1. On paths killed at the first tie this yields E[|U_N|^α; no tie]≤λ^N|U_0|^α+C₀.

Start in s=(1,1), which is accessible from (0,1) in two live steps. Split a long integer length n′ into successively halved blocks: while the remaining R>4N₀ use ceil(R/2), then use the final remainder. Its length lies in [2N₀,4N₀]. In each block of length N keep the gap positive and end in [√N,2√N]. The first block from h=1 costs a factor ≥c/√n′. Also demand |U|≤(n′)^B there, with αB>1, paying a negligible loss by the moment bound. The next block has macroscopic length and contracts the initial moment. Each subsequent block starts with h/√N in [0.9,3], so the gap estimate costs only a fixed positive factor. Require |U|≤J at each of these block ends: choose J large compared to C₀ and the gap probability, then N₀ large enough for λ^N J^α and the gap-error allowance. Markov's inequality gives a fixed positive joint success probability conditional on every retained starting state. The O(log n′) blocks leave mass ≥(n′)^(−C) in a fixed finite set of live (h,D).

The only live state immediately preceding counted absorption is s: the lower-count arm must be odd and the higher-count arm even, with Y=3X+1. A tied pair of distinct values cannot merge in one equal-count step. From every retained state a finite live path reaches s, since Leen proves eventual scalar absorption almost surely. At s there are live return paths of lengths 6 and 7. These pad the finitely many paths to a common length L larger than their maximum plus 30.

Take n′=k−11−L−2. The resulting prefix is at s at k−11. The remaining q ranges over precisely [2048,4096). Starting at s, exactly 17 residues of X modulo 4096 first count-merge twelve steps later. For each of the 1024 possible powers-of-three slopes, multiply those residues by the inverse slope and sort them on the circle. The largest gap is 1850, so every translate of the 2048-point block contains at least one success. Equal terminal counts give identical affine slopes on the entire residue class. This last test incorporates the fixed top bit of the actual shell. Multiplying by 1/2048 and subtracting P(W_k∖A) proves the lower bound in (1). [Terminal residue and loop certificate](check_clock_windows.py) · [Receipt](check_clock_windows.json)

## How little mass can return early

At O(log k) deterministic pre-horizon times discard |U|>k^B. For any prescribed D₀ this costs O(k^(−D₀−1)) raw mass by the ordinary half-moment if B is large enough. From a guarded state with h≤H√N, for N≥C_B log k there is a δ(H)>0 chance of absorption within N/2 under fresh bits. For h≤e√N, use a burn of C′_B log k steps. On the full kernel the normalized-offset moment contracts as in Leen's proof of uniform pair absorption, and the expected squared height rises by at most one per step. The remaining-tail bound after burning gives survival at most C(e+√(C′_B log k/N)+N^(−1/2)). Choose e small and then C_B large. For e√N≤h≤H√N first use the raw-time estimate over floor(N/4) steps to land in [e′√N,2e′√N] for a small fixed e′. The killed offset moment allows a fixed bound on |U| there while retaining a positive probability. Apply the remaining-tail estimate during the next quarter.

Put ψ(x)=1/(1+x²/J²), x=h/√N. For suitable fixed J and θ<1,

    E[1_(alive at N/2) ψ(h_(N/2)/√(N/2))] ≤ θ ψ(x)                  (3)

on every guarded starting state. For x≥H, before a drop below 0.9h the level is a martingale with increments bounded by one. The probability of that drop in N/2 steps is at most 2 exp(−c₁x²). Otherwise the ratio of new to old weights is at most R=(1+s₀)/(1+q s₀), with s₀=x²/J² and q=2(0.9)²>1. On the exception the ratio is at most 1+s₀. Its contribution relative to the decrease 1−R is at most 2 exp(−c₁x²)q(1+s₀)/(q−1). Choose H large for this to be below 1/2 for every J≥1. For x≤H, absorption instead bounds the ratio by (1−δ)(1+H²/J²). Choose J large enough to make this less than one. On x≥H the decrease 1−R has a fixed positive lower bound for this J. This proves (3).

For a≥1 put n*=ceil(max(a²,C_B log k)). The bound below is trivial if n*>k/4. Otherwise choose the largest N=2^l n*≤k/2. Begin at time k−N with alive mass O(k^(−1/2)) and apply (3) successively at remaining lengths N,N/2,…,2n*. Release the guards at their total discarded cost. From k−n* the chance of a live h_k≤a is bounded by Cψ(h/√n*): for h>2√n* use the same martingale bound for a drop below h/2. Dividing by P(A) and using A⊆W_k yields

    P(h_k≤a | A) ≤ C ((a²+C_B log k)/k)^b + O(k^(−D₀)),             (4)

with b=−log₂θ>0. Only bits through k were needed for this estimate.

After k use the geometric first-landing stages j→floor(7j/8) down to a fixed small positive fraction of k in the common-clock restart result. The number of stages is bounded. Mark sites whose first j raw steps contain a block of at most w clocks with absolute centered count exceeding A₀√(w log k). The complete binary-period count is at most 2^j·2j² exp(−2A₀² log k) by the binomial bound and a union over blocks. The original-source marked-landing estimate (2) there costs only a polynomial in k, including conditioning, so choosing A₀ large bounds the exceptional conditional probability by O(k^(−D₀)). The same stages finish within their j-step budgets. Choose the final exponent so small that the paths remain above its threshold through k+w except with exponentially small error, by the pre-descent height bounds. Every interval [k,k+i] with i≤w now has centered count O(√(w log k)) on each arm. The pre-descent theorem excludes uncounted contacts here except with exponentially small probability. A meeting therefore requires h_k=O(√(w log k)); (4) proves (1). [Geometric stages, first-landing counts and uncounted contacts](../common-clock-restart-before-adjacent-descent/README.md)

For (2), the physical-time meander theorem gives h_k/√(k/2) a limiting standard Rayleigh law on W_k and hence on A. By the high-prefix log identity, the absolute log-height gap at k differs from h_k ln 3 by o(1) except on exponentially small conditional mass. For one ordinary shell arm put X=T^k(v) and d=ln(4/3). The Brownian height-process proposition gives, for fixed small ε,a>0,

    limsup P(max_(l≤εk) |ln T^l(X)−ln X+l d/2|>a√k) ≤ C exp(−c a²/ε).

Indeed the clock to the minimum divided by k converges to γ=2ln(2)/d, so the rescaled interval tends to [1/γ,(1+ε)/γ]; Brownian increments there obey the reflection bound. The uniform-topology limit transfers from initial segments to octaves by subtraction. This test reads only the time-k endpoint, so the conditional marginal inequality raises the bound to a fixed positive power on each arm. Outside the exceptions, a counted contact forces h_k≤(2a/ln 3+o(1))√k. Its limiting probability is O(a²) by the Rayleigh law. Choose a²=C′ε log(e/ε) to obtain (2). [Physical meander law](../../../../sources/leen-2026-late-synchronization.md) · [One-arm height process](../../../../sources/leen-2026-brownian-collatz-orbits.md) · [Conditional marginal comparison](../both-surviving-arms-reach-small-values/README.md)

## Finite bounds on complete shells

Each entry below rounds a certified conditional lower bound **down**, in percent. Both clocks are independent in the selection A.

| Rank k | Meeting by k+1 | Meeting by k+5 |
|---:|---:|---:|
| 64 | 0.04637% | 0.56301% |
| 128 | 0.01265% | 0.24867% |
| 256 | 0.00081% | 0.04622% |

The [driver](explore_clock_windows.py) counts live prefixes and discards those leaving its recorded finite set of states. Prefixes already absorbed give an upper bound on the survivor denominator. At k−m, for each retained state it multiplies its prefix count by a lower bound on the number of q with first counted merger in (k,k+j]. The [C++17 loop](explore_clock_windows.cpp) takes the minimum over each admissible slope and all translations, using checked-width arithmetic. The optional full replay requires a compiler with 128-bit integers. The [receipt](explore_clock_windows.json) gives the exact integer numerators, denominators and cutoffs.

An earlier unequal-clock contact followed by a counted merger would put the terminal state on a cycle of period at most k. For p≤256 and o odd inputs, a cycle with minimum at least 8192 would require 3^o<2^p≤(3+1/8192)^o. The certificate rules this out by integer comparisons and follows every smaller positive start to 1. A terminal value ≤2 at clock ≤k+j requires 3^a≤2^(j+1) for the first arm's first k odd count a. Subtract all such k-bit words. At k=16 a separate literal enumeration gives 317 next-clock counted rescues among 40,295 true survivors. [Finite checks](check_clock_windows.json)

For the controls 3x+d with d=5,7,13,61 a counted adjacent merger with a common number a of odd inputs would require d to divide 3^a by the two affine identities. These d are coprime to three. The scalar absorption input and the bounds here concern d=1. Novelty undetermined.
