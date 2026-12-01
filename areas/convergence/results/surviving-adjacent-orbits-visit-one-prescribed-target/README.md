---
id: surviving-adjacent-orbits-visit-one-prescribed-target
kind: result
title: Surviving adjacent orbits can both visit a prescribed target near the descent clock
status: written
claim: >
  For the positive shortcut 3x+1 map in the binary shell of rank k, condition on
  the two independent-clock traces from adjacent starts being disjoint through k.
  For each fixed positive target coprime to three and fixed H>0, on every sufficiently
  large shell a positive conditional fraction have both first target visits at least
  H sqrt(k) earlier than the typical descent clock, and separated by at least H sqrt(k).
  A second positive fraction have both first visits at least H sqrt(k) later with the
  same separation. All these clocks can be restricted to a fixed multiple of sqrt(k)
  from the typical clock. For target one a positive fraction merge at equal global
  clocks by the typical clock minus H sqrt(k), while their accumulated odd counts
  never agree at a common state and equal clock. The unconditional fraction of
  adjacent pairs that never merge with equal clock and counts is of order 1/sqrt(k).
authors:
  - Codex research team (GPT-6, directed by Santiago Armstrong)
depends_on: [pure-tripling-replacement-for-adjacent-survivors]
assumes: [lau-2026-positive-density, leen-2026-synchronization-rates, leen-2026-late-synchronization, leen-2026-brownian-collatz-orbits]
created: 2026-12-01
evidence: [explore_paired_target_clocks.py, explore_paired_target_clocks.json]
tags: [convergence, shortcut, coalescence, conditioning, stopping-times]
---

# Surviving adjacent orbits can both visit a prescribed target near the descent clock

## Statement

Use the positive shortcut map `T(2v)=v`, `T(2v+1)=3v+2`, continuing through the cycle containing 1. Choose n uniformly from `I_k=[2^k,2^(k+1))∩ℕ`. Let A_k mean that the two traces of n and n+1 through k are disjoint, allowing different clocks. Fix a positive target z with `3∤z` and any real H>0. Let t₀ and t₁ be the two **first** shortcut times at z, with infinity allowed. Put

    α = log₂3,    γ = 1/(1−α/2) = 2 log(2)/log(4/3).

There are constants 0<η and B>H, depending only on z,H and the cited bounds, such that for every sufficiently large k, each of the following events has probability at least η conditional on A_k.

* Both first visits lie in `[γk−B√k, γk−H√k]` and `|t₀−t₁|≥H√k`.
* Both first visits lie in `[γk+H√k, γk+B√k]` and `|t₀−t₁|≥H√k`.

For any fixed integer ℓ≥1 one may additionally require `t₀≡t₁ (mod ℓ)` in both statements, allowing the constants to depend on ℓ. In particular, take z=1 and ℓ=2. The cycle 1→2→1 puts both arms at 1 at the later first visit. A positive fraction of the genuine survivors thus merge at **equal global times** by `floor(γk−H√k)` and remain equal thereafter. At 12k the residual probability of no asynchronous meeting has limit superior strictly below one. The late event concerns first visits to z. Its two arms may have met at another state earlier.

## Proof

### One orbit at a prescribed target

Write τ_z(x) for the first shortcut clock at z. Leen’s *Every target* corollary gives natural density `h_z Φ(t)` to the set of integers visiting z by `μ ln x+tσ√ln x`, with `μ=2/ln(4/3)`, `σ²=2(ln 3)²/ln(4/3)³`, Φ the standard normal distribution function, and h_z the density of all its shortcut predecessors. Here h_z>0. If z is odd, this follows from Lau’s positive lower density of ordinary predecessors, since an ordinary visit to an odd value survives the shortcut. Otherwise write `z=2^v w`, w odd. Choose `e≥v+1` with `2^e w≡1 mod 3` and with the odd integer `b=(2^e w−1)/3` coprime to three. Such a choice exists: increasing an eligible e by two changes b to 4b+1, cycling its residue modulo three. The shortcut path from b passes z, so its positive-density predecessors establish h_z>0. [Fixed-target clock law](../../../../sources/leen-2026-brownian-collatz-orbits.md) · [Positive density for odd targets](../../../../sources/lau-2026-positive-density.md)

By subtracting the cumulative density counts below Y and 2Y, the mass in any real octave `[Y,2Y)` of the slab `|τ_z(x)−μ ln x|≤σ√ln x` tends to `h_z(Φ(1)−Φ(−1))` as Y tends to infinity. The two endpoint conventions have the same limit by continuity of Φ. Fix θ>0 below half this limiting mass.

### A lower bound for adjacent prefixes with two prescribed odd counts

Let `o_u(x)` count odd inputs in the first u steps. For any fixed `b₁<b₂` and λ>0 there exists d>0 such that, for every sufficiently large u, a fraction at least `d/√u` of the lower residues p mod 2^u have their two sorted counts `o_u(p),o_u(p+1)` in the respective windows

    u/2 + (b₁±λ)√u,     u/2 + (b₂±λ)√u.                                (1)

Narrow λ if necessary to keep the intervals disjoint. Use the first positive excursion of Leen's adjacent canonical chain, whose initial odd offset is one. After the first-step departure, the absolute count gap on direction moves is a simple symmetric walk S starting from one and killed at zero. Opposite parities change this gap by a fair sign and keep the sum of counts minus elapsed time fixed. Equal parities leave the gap fixed and change this centered sum by a fair sign. The past determines which kind occurs. Two independent stacks of fair signs generate the direction walk and a holding-step walk V, stopping their use at the first tie. If j direction moves follow the initial departure through physical time u, then before that tie the gap and centered sum equal `S_j` and `V_(u−1−j)`. [Canonical excursion and fresh bits](../../../../sources/leen-2026-synchronization-rates.md)

Put `v=floor((1/2−δ)u)` for a small fixed δ>0. By the reflection formula for the killed walk, the probability of survival to v and `S_v/√u` in any fixed positive-width neighborhood of b₂−b₁ contained in (0,∞) is at least a fixed multiple of `u^(−1/2)`. In detail, at a reachable height s the mass is `P(B_v=s−1)·2s/(v+s+1)` for a symmetric walk B from zero. There are order √u eligible heights in the chosen interval and each binomial atom is of order `1/√u` there, with constants depending on the interval. Independently, `V_v/√u` lies near b₁+b₂ with fixed positive probability. Choose both neighborhoods with room inside the relevant count windows. By the maximal inequality, each stack’s next `ceil(3δu)+4` partial sums stay within that room with positive probability when δ is small enough. From the resulting positive height bounded below by a fixed multiple of √u, reflection gives a further fixed positive probability of surviving through direction index u. Thus the whole construction has probability at least a fixed multiple of `u^(−1/2)`.

Let K be the first direction index at zero and τ_j the physical clock of the jth direction landing. Leen’s *Maximal prefix clock* proposition bounds the unconditional probability of `K>u` together with `max_(j≤u)|τ_j−2j|>δu/2` by `o(u^(−1/2))`. Subtract this error. At physical time u both the direction index and `u−1−j` lie inside the interval where the two stacks were constrained. Adding and subtracting the gap and centered sum proves (1). The conclusion uses only u binary digits, so its Haar probability equals the residue fraction. [Maximal physical clock](../../../../sources/leen-2026-late-synchronization.md)

### Several probes with distinct target clocks

Fix an integer m>2ℓ/θ. Choose constants D,P>0 below. For either sign s∈{−1,+1}, put `u=floor(ck)` with 0<c<1/10 to be fixed and set the integer formal counts

    a_i = round(u/2 + s(P+iD)√k),    1 ≤ i ≤ m.

For large k they lie strictly between 0 and u. Choose Q uniformly from `[2^(k−u),2^(k−u+1))∩ℕ`. Independently of Q choose Z_i uniformly in `[0,3^(a_i))∩ℤ` and start the probe `X_i=3^(a_i)Q+Z_i` at global clock u. Each X_i is uniform on the whole octave `[Y_i,2Y_i)`, for `Y_i=3^(a_i)2^(k−u)`. It requires no trajectory before u. Its formal count records the slope in Q.

The one-orbit slab has probability at least θ for every probe. On that event its global first visit lies within W√k of the following center, for one absolute W and all large k:

    u + γ log₂Y_i = γk + sγα(P+iD)√k + O(1).

Indeed 1−γ+γα/2=0, and `ln X_i−ln Y_i` is bounded. For any fixed c,P,D,m, `log₂Y_i≤k+O(√k)`, so W may be chosen before these constants. Choose D large enough that successive centers differ by more than `(2W+H+1)√k`, and P large enough to put every selected clock on the requested side of `γk±H√k`. At the end take B large enough to contain all these finitely many windows. Through global clock k every probe stays above `Y_i/2^(k−u)=3^(a_i)>z`.

Let L count probes whose target clocks fall in their own windows and partition them by their global first visit time modulo ℓ, with counts L_r. Then `Σ_r L_r(L_r−1)≥L²/ℓ−L`. Since `EL≥mθ`, Jensen’s inequality shows that a uniformly random pair of different indices qualify in the same residue class with probability at least `s₀=θ²/(2ℓ)`. Their paths share Q, and this argument uses only the one-probe marginals.

### Copying two probe futures onto a genuine surviving pair

For the two selected indices choose p uniformly among lower u-bit residues for which the sorted odd counts of p,p+1 fall within ε√k of the two sorted a values, with ε>0 small. Make this choice independently of Q and the Z values once the indices are fixed. By (1) this filter has ordinary residue probability at least `d/√u` for all large k, with a common d>0 for the finitely many choices and both signs. Here `u∼ck`; reducing the interior radius absorbs all rounding. The exceptional endpoint `p=2^u−1` has counts u and zero and cannot qualify. The actual adjacent starts are `2^u Q+p` and `2^u Q+p+1`. Match each to the probe with the nearer formal count.

An actual state at u has the form `3^b Q+y`, where b is its true u-count and `y=T^u(p)` or `T^u(p+1)`. In particular `0≤y≤2·3^u`, by the affine iteration or the elementary step bound. In either matched pair the count gap h is at most `ε√k+1`. In slope order the larger-slope state is 3^h times the smaller-slope state plus a signed integer e, with `|e|≤4·3^(2u)`. Given p, the Z values and the indices, the smaller-slope state has an odd affine dependence on Q. Its remaining k−u binary digits therefore run once through all residues.

The uniform canonical pair estimate, applied for the next `J=k−u` clocks, bounds failure to reach the same state at equal clock by

    C(1+h+√log(1+|e|))/√J ≤ C′(ε+√c)+o(1).

For the first inequality, compare the larger-slope arm to the pure multiple 3^h times the smaller using Leen’s signed translate estimate. Strip the smaller seed’s initial power of two and join consecutive odd multiples in the ladder from x to 3^h x using h more translate comparisons. The stripped valuation exceeds J/2 on at most `O(2^(−J/2))` of the residues. On each other valuation the odd part is uniform on the remaining odd residues, and each link costs `O(1/√J)`. Success gives equality of the two physical states at the common clock J. [Full finite-residue proof of the canonical estimate](../pure-tripling-replacement-for-adjacent-survivors.md)

Apply this estimate to each matched pair. Choose ε and c small enough that their combined failure costs less than s₀/4 for large k. The genuine adjacent arms also keep distinct total counts at k outside an event of probability at most `4 exp(−c₁D²)`. Their counts at u differ by at least `(D−2ε)√k−2`, and their individual increments on the fresh cells are binomial with parameters k−u and 1/2. A marginal tail and union bound suffice. Enlarge the initial D to make this error less than s₀/4. These choices depend only on z,H,ℓ and the absolute estimates. All failure bounds apply before conditioning on the target visits.

On the intersection, both genuine arms have different counted labels at k and have the respective probe states at that clock. Before u the real arms are at least `2^(k−u)`; from u through k they are at least `3^b`. For all large k both bounds exceed z. Their subsequent first times at z therefore equal the probes’ first times with their original global clocks. They obey the specified windows, separation and congruence.

For each pair of indices the auxiliary adjacent root has the ordinary shell law conditioned solely on its own lower-residue filter. Some index pair has conditional success probability at least s₀/2 because the average does. Its unconditioned probability is at least `ds₀/(2√u)`. In the ordinary shell, a pair which already had an asynchronous contact through k yet still has different counted labels at k has probability `O(exp(−c₂k))`. Subtract this error after returning to the ordinary law. Finally `P(A_k)∼κ/√k` with κ>0, so division leaves a positive lower bound, uniform in k. Take the smaller bound over the two signs. [Shell comparison and its survival input](../pure-tripling-replacement-for-adjacent-survivors.md)

### Genuine synchronization can coexist with permanent counted nonmerger

In the target-one, even-phase case, write t and t+Δ for the two first visits and p and p′ for their corresponding first-visit odd counts, in that order. Here Δ is even, `Δ≥H√k`, and both clocks are at most 12k for all large k. For each initial value v, with first visit time j and odd count a, iterating the exact logarithmic step identity gives

    0 = ln(v) + a ln(3) − j ln(2) + E(v),
    E(v) = Σ ln(1+1/(3w)),

where the sum ranges over its odd departing states w before the first 1. These states are distinct, since an earlier repetition would prevent any later first visit to 1. Thus `0≤E(v)≤(1+ln(12k))/3`, by summing reciprocals of distinct positive integers. The two seeds differ by one, so subtracting gives `p′−p=Δ log₃2+O(log k)`. At the later first visit both states equal 1. The earlier arm has meanwhile accumulated exactly Δ/2 additional odd departures along the 1,2 cycle. Their count difference there is

    Δ(log₃2−1/2)+O(log k),

which is positive for large k. It persists forever after that meeting. A counted merger at any earlier clock would also have persisted, so the two trajectories never realize a counted merger. The lower bound just proved on A_k provides ordinary shell mass at least a constant times `1/√k` for this behavior. The opposite bound follows from Leen’s `O(1/√k)` probability of surviving counted fusion through k. This proves the sharp order for **permanent** counted nonmerger among the actual positive integer pairs, even with the lower bound restricted to pairs eventually equal at all sufficiently late clocks. A complete shell inside `[1,X]` gives a lower bound of order `X/√ln X`. Summing the shell upper bounds gives the same order for the number of such exceptions below every sufficiently large X. Nikzad, Frinkle and Bagherzadeh give stronger reciprocal-sum bounds and adjacent count identities. The elementary harmonic bound above suffices here. [Prior work on Collatz residues and operation counts](https://hexagonmath.org/2611.00033v1)

## Finite exploration

The [standard-library exploration](explore_paired_target_clocks.py) records the two actual first clocks at 1, 5 and 85 on complete small shells and deterministic stratified samples of larger shells. It uses the finite center `floor(4.81884k)` and separation `ceil(√k)`. At rank 16, 40,295 of the 65,536 adjacent pairs are disjoint through 16. Of those, 40,128 both first visit 1 through 192 and 72 still have no common state there. For first visits to 1, 6,107 pairs meet the early two-clock and separation tests and 5,992 meet the late tests. In the stratified rank-1,024 sample, all 292 survivors among 1,024 pairs both first reach 1 through 6,144, with 24 early separated pairs, 17 late separated pairs, and a median first-clock difference of 103. These separation counts use all phases. Of the 40,128 paired first visits at rank 16, 5,151 pairs had merged with equal counts by the later visit, 17,217 had synchronized with a permanent count difference, and 17,760 occupied opposite phases of the cycle. The corresponding sample counts at rank 1,024 were 132, 80 and 80. The receipt reports remaining deadlines separately by arm and includes the four controls. [Generated receipt](explore_paired_target_clocks.json)

## Remarks

For `3|z`, reaching z requires starting from a multiple of three: an odd step gives a unit, and halving preserves divisibility by three. Two consecutive starts therefore cannot both visit such a z. For each of the controls `3x+D` with D equal to 5, 7, 13 or 61, divisibility by D is invariant and neighbors on opposite sides never meet. The proof above uses the positive `3x+1` pair excursion and its positive-density target inputs. It gives no decay estimate for the fraction of adjacent survivors still disjoint at 12k. Novelty undetermined.
