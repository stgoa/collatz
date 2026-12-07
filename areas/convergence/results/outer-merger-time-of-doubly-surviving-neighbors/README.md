---
id: outer-merger-time-of-doubly-surviving-neighbors
kind: result
title: The outer merger time under double adjacent survival has a limiting law
status: written
claim: >
  For the positive 3x+1 shortcut, sample v of binary rank k−1 and condition
  on both adjacent edges of (2v,2v+1,2v+2) having disjoint traces through
  k. The first counted merger of the two outer paths, truncated at k,
  has uniformly integrable moments of order p−1/2 whenever the first
  merger of the associated fixed triple has finite moment p>1.
  The truncated true two-clock outer contact has the same limiting distribution after aligning the clocks. Its first-merger residues converge in total variation to an explicit
  countable law. The raw probabilities of true double misses through 12k
  whose outers have still not merged by step 1+floor(k^(1/(2p−1)))
  have finite sum over k.
authors:
  - Codex research team (GPT-6, directed by Santiago Armstrong)
created: 2026-12-01
depends_on: [finite-mean-first-triple-merger, early-tripling-tests-for-surviving-adjacent-orbits, pure-tripling-replacement-for-adjacent-survivors]
assumes: [leen-2026-synchronization-rates, leen-2026-late-synchronization]
evidence: [explore_outer_merger.py, explore_outer_merger.json]
tags: [convergence, shortcut, coalescence, adjacent-orbits]
---

# The outer merger time under double adjacent survival has a limiting law

For the positive shortcut let T(2v)=v and T(2v+1)=3v+2. Use the whole
orbit, including 1→2→1. Draw v uniformly on I_(k−1)=[2^(k−1),2^k)
on the integers, and set N_i=2v+i for i=0,1,2. A counted merger means
equal endpoint and equal cumulative odd-input count at the same time.
A genuine contact allows different times. Write E_k for the event that
both pairs (N_0,N_1) and (N_1,N_2) have disjoint traces through k.
Write F_k for the same test through 12k, so F_k⊆E_k.

After the first global step the triple is (v,3v+2,v+1), with initial
counts (0,1,0). Denote its first counted merger of any two arms by σ and
its first counted merger of the outer two by τ, measured **after** this
step, with infinity allowed. At global time 1+τ the outer arms coincide
and share their whole subsequent indexed trajectory. In estimates on
the octave we only need to observe τ before k. For a single Haar binary
root the [triple moment](../finite-mean-first-triple-merger/README.md)
gives Eσ^p<∞ for some p>1. Fix any such p and put q=p−1/2.

## Statement

1. The conditional laws of min(τ,k)^q given E_k are uniformly integrable.
   In particular, uniformly in k for the truncated variable,
   P(min(τ,k)>s | E_k)=o(s^(−q)) as s→∞. The same moment assertion
   holds for the genuine two-clock outer first contact capped at k.
   Its capped global clock and min(1+τ,k) agree except on conditional
   probability O(exp(−c k)).
2. Stop revealing the low binary digits of v at the **first** counted
   merger. Retain a residue only if exactly the two outers then coincide.
   These finite residues form a prefix-free countable family. On E_k
   output the residue if the stop occurred by k−1, or a cemetery symbol
   otherwise. The law converges in total variation to a probability on
   these residues. A residue e of length t receives mass

       w(e) = 2^(−t) · 2 c(z_e)/κ,

   where z_e is the remaining middle-versus-outer canonical pair state,
   c(z)=lim_{m→∞} √m P_z(no counted merger through m), and κ=c(0,1).
   Every listed residue has positive mass. Consequently r_k(12)→0 if
   and only if P(F_k | E_k,e)→0 on **every fixed** first-outer-merger
   residue. This qualitative equivalence needs no common rate over e.
3. Put β=1/(2p−1)<1. Then

       Σ_k P(F_k, τ>floor(k^β)) < ∞.                                    (1)

   In fact (1) still holds with E_k in place of F_k. In the original
   weighted summability question it therefore suffices to count F_k on
   the residues already fused by global clock 1+floor(k^β). On these
   residues both outer sites and clocks at their first visits below any
   H<2^(k−1−floor(k^β)) agree whenever the visits occur. In particular
   this includes any fixed polynomial H for all large k. The previous
   [joint low-record test](../early-tripling-tests-for-surviving-adjacent-orbits/README.md)
   gives a summable error for using the two remaining clocks on the
   middle and one outer arm.

## Conditioning at a fixed binary depth

Work first on one Haar v, and write G_s={σ>s}. After s bits all three
endpoints have odd slopes in the same remaining binary coordinate.
Whether any two counted labels agree is known at that depth since
equality of counts cancels the slopes. Uniform integers of rank k−1
give exactly the same prefix distribution through k−1 bits.

On E_k a merger involving the middle is impossible up to k−1 after the
first step. Thus E_k∩{τ>s}⊆G_s there. Use the original left edge
(N_0,N_1) on the residue N_0 mod 2^(1+s), and let D_s be its **signed
difference of effective counts** after the first step and s more.
Each next increment has conditional mean zero and magnitude at most
one, since each arm has a fair next parity conditional on all revealed
bits. The pair's other parameter is the oriented integer offset d_s
in y=3^|D_s| x+d_s. Deterministically log(2+|d_s|)≤C(1+s):
on v=r+2^s u the intercepts are T^s(r), T^s(3r+2),
where 0≤r<2^s, hence each is O(3^(s+1)) and |D_s|≤1+s.

Let U=sup_{j≤σ}|D_j| for the fixed Haar triple. By the
[uniform prefix bound](../pure-tripling-replacement-for-adjacent-survivors.md)
for genuine left-edge survival, for s+1≤k/2,

    P(E_k,τ>s) ≤ C/√k · E[(1+√s+U) 1_(σ>s)].                            (2)

Fixing the low s bits of v is exactly fixing these s+1 bits of N_0.
The remaining bits in the octave are uniform. All expectations on the
right can therefore use the same Haar sample, without conditioning its
future on E_k. For s≥floor(k/2)−1 and s<k use instead
P(E_k,τ>s)≤P(σ>floor(k/2)−1).

Here E U^(2p)<∞. For completeness stop the martingale at σ∧N and let
V_N be the maximum absolute displacement from its initial value. After
it first exceeds λ≥2 its overshoot is at most one. Given that prefix,
the chance of a further displacement of size λ−1 in at most
floor(δ²λ²) steps is at most 2 exp(−c/δ²). Indeed for a mean-zero
increment X in [−1,1], convexity gives E exp(aX)≤cosh(a)≤exp(a²/2).
Stopping the resulting exponential supermartingale at the first
crossing and optimizing a proves the two-sided bound, also for a
stopped process. It follows that

    P(V_N>2λ) ≤ P(√(σ∧N)>δλ) + 2 exp(−c/δ²) P(V_N>λ).

Integrate against (2p)λ^(2p−1) and choose δ small enough to absorb the
last term after rescaling. The contribution of λ<2 is bounded. Thus
E V_N^(2p)≤C_p(1+Eσ^p) uniformly in N. Monotone convergence and the
bounded initial value give the assertion for U.

For the two even outer starts, *every* contact with both clocks at most k
is counted off a raw exponentially small set. The logarithm comparison
in the [early genuine-contact proof](../pure-tripling-replacement-for-adjacent-survivors.md)
applies unchanged with initial logarithmic ratio log((2v+2)/(2v))≤2^(1−k).
Each outer marginal has the same binomial prefix deviation bound up to a
factor two for parity and an endpoint of mass O(2^(−k)). All lower
bounds on the two positive trajectories still apply since they start
at ≥2^k. Thus the identical gap estimate for
(o_i−o_j)log 3−(i−j)log 2 forces i=j and equal counts simultaneously
at every contact in the whole early rectangle. Divide by P(E_k) and
absorb its polynomial cost into the exponential. This also permits
using the capped genuine clock in the following moment estimate.

## The endpoint moment and the summable tail

The [early double-survival law](../early-tripling-tests-for-surviving-adjacent-orbits/README.md)
gives P(E_k)∼κ/(2√k). Divide (2) by this lower bound. Integrating with
the weight q s^(q−1) over s≥S up to k/2−2 bounds the corresponding
conditional moment tail by a constant times

    E[1_(σ>S−2) ((1+σ)^p + (1+U)(1+σ)^q)].

The same bound includes the boundary term S^q P(min(τ,k)>S | E_k)
when S is in this range, by S^q≤(1+σ)^q on σ>S. Rounding real s costs
only fixed constants. The displayed integrand is integrable by Hölder
with exponents 2p and 2p/(2p−1). It tends to zero after truncation.
The interval above k/2−2, including its boundary contribution, costs
at most C k^p P(σ>floor(k/2)−2)=o(1) as k→∞ since Eσ^p<∞.
The finitely many small k have bounded truncated variables. This proves
uniform integrability and the tail assertion.

For (1), insert s=floor(k^β) into (2), valid for all large k. For each
Haar trajectory the contributing k satisfy k≤C(1+σ)^(1/β). Summing
k^(−1/2)(1+k^(β/2)+U) up to this bound costs at most

    C[(1+σ)^p + (1+U)(1+σ)^q],

because 1/(2β)=q. The same integrable majorant proves the endpoint
summability in (1). This step uses the shared Haar triple for the
prefix bounds. Summing just the individual power upper bounds at this
cutoff would leave a harmonic series. On the fused residues the lower
bound for all earlier sites follows from deterministic halving at
each step and N_i≥2^k.

At an outer-first residue e of length t, write V_e=1+h_e+√log(2+|d_e|)
for the complexity of the remaining pair. On the Haar sample,
E[1_(outer first) V_e^(2p)]<∞, by the bounds for U and log(2+|d_t|)
at t=σ. Even when τ≤floor(k^β), the residues with
V_e>k^(1/(4p−2)) contribute a finite sum of genuine double misses.
Indeed for σ+1≤k/2 the prefix bound costs C V_e/√k. For each V_e the
sum only includes k<V_e^(4p−2), giving at most C V_e^(2p) after
summation. When σ+1>k/2 use the raw triple tail at floor(k/2)−2.

There is a rate criterion allowing growth of constants from one residue
to another. Suppose that for some a≥0, δ>0 and common K, the true late
probability given each retained residue of length t satisfies

    P(F_k | e) ≤ K(1+t)^a k^(−1/2−δ)        whenever t+1≤k/2.

For every 0<θ≤1 such that (1−θ)/2+aθ≤p, interpolation with the prefix
upper bound C V_e/√k gives a raw total O(k^(−1/2−θδ)+k^(−p)).
Indeed the two bounds give their weighted geometric mean on each
residue. The expectation of V_e^(1−θ)(1+σ)^(aθ) is finite by Hölder
and the two moments above. Prefixes still unresolved at k/2−2 cost
O(k^(−p)); a first middle merger excludes E_k. Consequently the
conditional rate for r_k(12) would be O(k^(−min(θδ,p−1/2))).
Every finite a admits some positive θ. This is a sufficient condition
on the unresolved two-arm problem.

## The distribution on first-merger residues

On a retained residue of length t, both remaining edges have exactly
the same counted test from t onward. Their surviving pair has integer
canonical offset and nonzero state z_e. Conditional on the prefix, its
lower-count endpoint is affine with an odd slope in the uniform high
bits. The remaining k−1−t steps cover a complete binary period. The
two true early tests differ from their counted tests on total raw
mass O(exp(−c k)) by the genuine-versus-counted estimate for each
ordinary adjacent edge (restriction to either parity costs at most
two). For each *fixed* residue, the harmonic capacity theorem thus gives

    √k P(E_k and e) → 2^(−t) c(z_e).

The coefficient is positive at each live state. In Leen's notation
c(h,d)=(2/√π)(h+E_(h,d) M), where M counts subsequent departures from
zero count gap and is unrelated to the two-clock first contact.
See the theorem “Harmonic capacity and conditioned histories” in the
[primary source](../../../../sources/leen-2026-synchronization-rates.md).
Divide by P(E_k). Positive limiting weights on finite families and
the uniform tail bound prove total variation convergence with no mass
at the cemetery symbol.

For example the earliest possible outer counted merger is at global
clock four and occupies v=8b+4. The outer pair after the first step is
v,v+1; substitution of v mod 8 into its first three shortcut steps
yields a counted merger only for residue 4, with none earlier. At
global four the outer and middle sites are 3b+2 and 27b+17,
with counts 1 and 3 respectively, so z_e=(2,−1). The limiting
probability of a genuine outer first contact at clock four, conditional
on E_k, is c(2,−1)/(4κ). This is one atom of the infinite law.

One can also compute the limiting weight of any fixed binary prefix u,
even before the first merger. At its end let z_L,z_R,z_C be the
canonical states on the left, right and outer pairs of the effective
triple. Its unnormalized limiting coefficient is

    lim √k P(E_k and u) = 2^(−length(u)) [c(z_L)+c(z_R)−c(z_C)]/2.

Indeed the triple on that fixed prefix has a common Haar binary
coordinate, integer intercepts and finite count span. Its residual
first-merger tail is O_u(k^(−p₀)) for some p₀>1 if all three labels
are still distinct. After a merger the number of two adjacent unequal
labels equals the outer inequality plus twice the double inequality.
Apply the fixed-state coefficient separately to the three pairs and
use the same genuine-versus-counted error. When a pair is absorbed put
c(0,0)=0. On each retained residue the two middle pair coefficients
are equal and the outer coefficient is zero, as above.

For the qualitative implication, decompose P(F_k | E_k) over these
residues and the cemetery. Every finite family has fixed positive
limiting weights, and its complement has arbitrarily small conditional
mass for a sufficiently large family. This proves that P(F_k | E_k)→0
is equivalent to the asserted decay on each fixed residue. The
[parity identity](../early-tripling-tests-for-surviving-adjacent-orbits/README.md)
identifies this with r_k(12)→0, and identifies Σ_k P(F_k)<∞ with the
original summability target. It leaves the late middle-versus-outer
miss on already fused residues open.

## Integer checks and additive controls

The [exact enumeration](explore_outer_merger.py) tests genuine
asynchronous contacts on the original three paths and records the
full capped outer counted-merger histogram on double survivors.
It independently classifies the finite prefix family. See the
[generated receipt](explore_outer_merger.json). At rank 18 there are 53,362 genuine double survivors. Of these, 14,958
have counted outer fusion at global clock 4, and 27,905 still have no
counted outer fusion through 18. The asymptotic tail control is not a
small finite-rank error estimate.

For every d=5,7,13,61 a counted outer merger is impossible under the
3x+d shortcut. Modulo d the endpoint after j steps is the initial value
times 3^o/2^j, where o is its odd count. At equal counts this unit
cannot cancel the difference of two between the outer seeds. A
fraction tending to 1/d of all triples has d dividing 2v+1, in which
case the middle can never genuinely meet either outer. Thus the
conditional outer-merger conclusion detects a real distinction from
all four controls. Novelty undetermined.
