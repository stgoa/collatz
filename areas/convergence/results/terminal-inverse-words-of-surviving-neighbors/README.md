---
id: terminal-inverse-words-of-surviving-neighbors
kind: result
title: The last inverse words of surviving neighboring orbits retain a positive information rate
status: written
claim: >
  In the positive 3x+1 shortcut, select any fixed positive fraction of
  the ordinary adjacent early-survivor mass on odd starts whose two
  one-step images reach specified fixed targets. For C log k≤L≤k/2,
  the last L inverse edges before the two first target visits have
  mutual information at least cL and joint total variation distance
  tending to one from the product of their selected marginal laws.
  The timed double-survivor populations at targets 5 and 85 separately
  realize the required mass on every sufficiently large shell.
authors:
  - Codex research team (GPT-6, directed by Santiago Armstrong)
created: 2026-12-01
depends_on: [conditioned-adjacent-landings, first-uncounted-meetings-track-the-later-entrance, one-surviving-arm-reaches-small-values, double-surviving-neighbors-reach-a-prescribed-target]
assumes: [shaik-2026-polylogarithmic-descent, weaver-2026-first-landing-power-bounds]
evidence: [explore_inverse_words.py, explore_inverse_words.json]
tags: [convergence, first-passage, adjacent-orbits, inverse-tree, entropy]
---

# The last inverse words of surviving neighboring orbits retain a positive information rate

Use the positive shortcut T(2v)=v, T(2v+1)=3v+2, with its cycle continued.
For odd n=2v+1 of binary rank k the starts studied here are
u=T(n)=3v+2 and x=T(n+1)=v+1=ceil(u/3). Fix positive targets a,b and
c₀>0. Select any set F_k of at least c₀ 2^k/√k such n for which the
original adjacent paths from n,n+1 are disjoint on the two independent
inclusive clocks 0,…,k and u,x eventually visit a,b respectively.
There is no time restriction on those visits. Draw n uniformly on F_k.

## Statement

Write W₀,W₁ for the last L shortcut edges preceding the **first** visits
of u to a and x to b, in reverse order. The word records the predecessor
parities. Together with the terminal target these reconstruct the states:
the even predecessor of z is 2z and the odd one, when legal, is (2z−1)/3.
The paths start at least 2^(k−1) and each shortcut reduces a value by
at most a factor of two, so the stated lengths exist for large k.

There are C,c>0 such that for all sufficiently large k and all integers
C log k≤L≤k/2,

    I(W₀;W₁) ≥ c L,
    d_TV(law(W₀,W₁), law(W₀) ⊗ law(W₁)) = 1−o(1).

The little-o is uniform over those lengths and all admissible F_k, with
a,b,c₀ fixed. Mutual information and unmarked logarithms use nats.
In particular a positive information rate persists on the proven
timed double-survivor populations with a=b=5 and separately a=b=85.
In each population all three neighboring orbits visit the same target,
with separated first clocks, and both adjacent edges survive to k.
The linked words on these populations lie entirely in the basin of 1.
The theorem leaves the frequency of reaching different components open.
[Positive mass on each timed population](../double-surviving-neighbors-reach-a-prescribed-target/README.md)

## Proof

**Sparse pairs of first landings.** Choose a sufficiently large fixed
A and a dyadic P between k^A and 2k^A. For a dyadic height P≤Y≤2^(k/4),
let y_i be each original seed's first site ≤Y by 5k, with a failure
symbol on timeout. The original seeds and their one-step images exceed
Y, so the sites are identical for the linked starts. First crossing P
by 5k fails on o(1) of F_k for A sufficiently large, by the ordinary
polynomial passage estimate and division by p=|F_k|/2^k. It follows
that both Y sites are present with probability 1−o(1), uniformly in Y.

The deterministic counting argument for paired first landings applies
also to these larger Y. Write J=(Y/2,Y]∩ℕ. At a first crossing at i≤5k
with s odd inputs and starting value N one has

    log y = log N + s log 3 − i log 2 + E,       0≤E≤5k/(3Y).

Consequently possible pairs in J² occupy a set Γ with O(k²) entries
per row. Indeed log(y₁/y₀) is within 2^(−k)+5k/(3Y) of
Δs log 3−Δi log 2. Each of O(k) differences Δs permits O(1)
differences Δi, since the ratio lies between 1/2 and 2, and the
permitted interval for y₁ has length O(k+Y2^(−k)). At fixed clock
and landing, at most one odd count has a source interval intersecting
the original octave (the centers differ by a factor of three). The
interval has length O(2^k k/Y). Summing the integer counts over the
clocks bounds each finite selected marginal atom by O(k²/(pY)).
The translated octave endpoint costs the same bound. Thus

    P((y₀,y₁)∈Γ) ≥ 1−o(1),       (P_y₀ ⊗ P_y₁)(Γ) ≤ C₁ k^(9/2)/Y.

Testing relative entropy on Γ gives
I(y₀;y₁) ≥ (1−o(1))(log Y−(9/2)log k)−O(1), by the binary
relative entropy formula. All probabilities use the selected law.
[Paired first-landing counts and the 5k clock](../conditioned-adjacent-landings.md)

**Reading the landings from the terminal words.** Fix R>max(a,b).
Write τ_V for an arm's first visit to [1,V]. From P up to Y form the
list P,P²,P⁴,…, appending Y as soon as the next entry would exceed it;
use the list in descending order. For U<V consecutive entries, V≤U².
Among J_V=(V/2,V] the proportion of starts for which the certified
descent to U within O(log V) steps fails is
O((1+log V)^3 U^(−g)), with g>0 absolute. Sites already ≤U cost no
time. Charge failures to the original start's *first* visit to [1,V].
For any subset S of J_V, its ordinary first-landing mass is at most

    C exp(C√log V)(|S|/V+V^(−g)) + O(V2^(−k)).

These bounds hold on the entire listed range. The sum of the stage
errors is at most k^(−Ag+o(1))+O(2^(−3k/4) log k), since the thresholds
square and there can be only one appended terminal stage. Choose A
with Ag>1. Both arms then descend from their first Y sites to P at
cost O(log Y), outside o(1) of F_k even after division by p.
[Ordinary first-landing estimate (4) and its certified stages](../one-surviving-arm-reaches-small-values/README.md)

From P down to the fixed R, the two-arm result gives
0≤τ_R−τ_P≤C_A log k except on a fraction e(R)+o_k(1) of ordinary
adjacent survivors, where e(R)→0. Its duration constant is independent
of fixed R because the logarithms of the squared stages sum to O(log P).
Each F_k has a fixed positive share of the ordinary early-survivor
mass, so conditioning further multiplies this error by at most a
fixed constant. After τ_R the time until the first prescribed target
is at most D_R, the largest *finite* time from a site ≤R to either
target among sites reaching that target. This is a fixed finite number,
since both selected paths actually reach their targets.
[Two-threshold good event for genuine survivors](../first-uncounted-meetings-track-the-later-entrance/README.md)

Choose a fixed C₂ large enough and take Y=2^floor(L/C₂). Increasing
the lower length constant C puts Y≥P and leaves enough room that
the O(log Y) stages, C_A log k and D_R together fit into L for all
sufficiently large k at each fixed R. Also Y≤2^(k/4) and
log Y≥9 log k after increasing C. Read each word backward and
return the last site ≤Y. Whenever τ_Y is present in the word, this
readout gives exactly y_i. Take k to infinity and then R to infinity:
each resulting marginal error ε_i=o(1) uniformly in the stated
lengths and selections. Literal decoding must reach out at least
log₂(Y/(2a)) edges on the first arm, since y₀>Y/2 and inverse
steps increase a value by at most a factor of two.

The true pair of word readouts belongs to Γ with probability 1−o(1).
Under independent words with the same selected marginals the
corresponding probability is at most C₁k^(9/2)/Y+ε₀+ε₁=o(1).
This proves the total variation limit. To retain the information
coefficient, the elementary decoding inequality gives
H(y_i|W_i)≤h₂(ε_i)+ε_i log(Y+1)=o(log Y): split by whether decoding
is correct, then count the at most Y+1 possible site symbols on
error. The chain rule gives

    I(W₀;W₁) ≥ I(y₀;y₁)−H(y₀|W₀)−H(y₁|W₁)
             ≥ log Y−(9/2)log k−o(log Y).

Since log Y is a fixed positive multiple of L up to rounding and
is at least 9 log k, the conclusion follows. In particular, at
Y comparable to k^B for any sufficiently large fixed B, a terminal
word of length O_B(log k) retains at least
(B−9/2−o(1))log k nats.

## Finite evidence and scope

The exploration enumerates every odd source of ranks 12, 16 and 18.
It retains true double early survivors in which all three first visit
5 or all three first visit 85 by 12k, and separately counts the
subpopulation with equal outer clocks and separated same-phase target
clocks. For each word length the
receipt gives the exact denominator, total variation from the product
of the two selected marginals, and their mutual information in bits.
At rank 18 there are 10,060 separated target-5 triples; their
nine-edge linked words have mutual information 0.065045 bits. The 92
target-85 triples give 1.130231 bits at nine edges before the clock
selection, and none satisfy that selection on this shell. A separately
chosen rank-29 odd start 552,856,281 gives three first-85 clocks
(132,48,132) with both edges disjoint through 29. This witness is
excluded from every frequency estimate. [Exploration](explore_inverse_words.py) · [Joint and product counts](explore_inverse_words.json)

The inverse-path literature distinguishes physical predecessor-density
weights from correction-weighted canonical laws at a fixed root.
Here both marginals are taken from the same selected finite integer
population. Neither a hypothesized coupling of two canonical laws
nor an independent choice of inverse roots enters the proof. The
analytic descent and synchronization inputs concern 3x+1; in the
four positive 3x+d controls, opposite divisibility classes can stay
permanently separate. Novelty undetermined. [Valbuena, basin densities and canonical traces](https://doi.org/10.5281/zenodo.23025885) · [First-landing bounds and canonical inverse laws, §§8–10](https://rstation.ai/problems/collatz/papers/12)
