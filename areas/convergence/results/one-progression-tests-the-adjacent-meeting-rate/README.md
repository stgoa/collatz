---
id: one-progression-tests-the-adjacent-meeting-rate
kind: result
title: A single live progression detects decay at the original adjacent meeting deadline
status: written
claim: >
  For the positive 3x+1 shortcut on binary rank k, the genuine conditional
  miss probability at 12k tends to zero if and only if it does so on the
  single progression of starts 88 modulo 128, conditioning there on both
  adjacent edges of the three consecutive starts missing through k and
  testing both at 12k. Existence of a positive power rate is equivalent as
  well, with a possible loss of exponent. A sufficiently strong polynomial
  rate on this one progression gives summability of the full raw misses.
authors:
  - Codex research team (GPT-6, directed by Santiago Armstrong)
created: 2026-12-01
depends_on: [both-surviving-arms-reach-small-values, early-tripling-tests-for-surviving-adjacent-orbits, local-reversal-of-adjacent-meeting-failures, pure-tripling-replacement-for-adjacent-survivors, subdiffusive-windows-for-adjacent-meeting-deadlines, finite-mean-first-triple-merger]
assumes: [lean-assurance-lab-2026-affine-branch-separation, leen-2026-synchronization-rates, leen-2026-late-synchronization, shaik-2026-polylogarithmic-descent, weaver-2026-first-landing-power-bounds, leen-2026-brownian-collatz-orbits]
certificates: [check_fixed_progression.py]
evidence: [check_fixed_progression.json]
tags: [convergence, shortcut, adjacent-orbits, coalescence, first-passage]
---

# A single live progression detects decay at the original adjacent meeting deadline

Write T(2v)=v, T(2v+1)=3v+2 on the positive integers, including
1→2→1. Write M(x,y) for the least max(i,j) over nonnegative clocks
with T^i(x)=T^j(y), or infinity. Let I_k=[2^k,2^(k+1)) on the
integers. Under the uniform shell law let A_k={M(n,n+1)>k} and
F_k={M(n,n+1)>12k}. Put r_k=P(F_k)/P(A_k).

Let w be uniform among the starts in I_j with w≡88 mod 128. Call the
event that both pairs (w,w+1),(w+1,w+2) have M>h a double miss at h.
Write b_j for its probability at h=12j and r*_j for its probability
at 12j conditional on a double miss at j. All three clocks on the
trajectories are native shortcut clocks. Each tested edge permits
different arrival times on its two arms.

## Statement

For some fixed p>1, c>0 and C<∞ and for every fixed K,D>0, one has,
for all sufficiently large k and integers 1≤m≤K log k,

    P(F_k) ≤ C(1+m)exp(−cm)/√k + C(1+m)^(3+2p) k^(−p)
             + exp(C(1+m)) [max_{k−C(1+m)≤j<k} b_j + O_D(k^(−D))].    (1)

The constants outside the last error are independent of K and D.
Only integer j are included; constants may be increased throughout.
The logarithm in this bound is natural. The first two terms control
the transfer, even when the two orbits never meet.

* r_k→0 if and only if r*_k→0.
* There exists δ>0 with r_k=O(k^(−δ)) if and only if there exists
  δ*>0 with r*_k=O(k^(−δ*)). The proof need not preserve the exponent.
* There is a finite D* such that b_j=O(j^(−D*)) implies Σ_k P(F_k)<∞.
  In fact under this premise r_k=O(k^(−1/2−ε)) for some ε>0.

In fact some fixed 0<ω<1 and ε>0 give a direct comparison. Put
S_k=max_(k/2≤j<k) exp(−(k−j)) r*_j. Then

    r_k ≤ C S_k^ω + C k^(−1/2−ε).                                       (2)

Consequently Σ_j (r*_j)^ω/√j<∞ suffices for the original summability
target, allowing sparse exceptional ranks. For any desired global
logarithmic saving O((log k)^(−D)), some finite local saving
O((log j)^(−E)) suffices.

The same equivalences and sufficient condition hold if one tests just
(w,w+1) on **any fixed live binary residue** of w. Live means that at
the depth of the prescribed residue the two affine endpoint formulas
are distinct, including the carry if w+1 crosses the end of the
residue block. The comparison constants may depend on that residue.
If the formulas already agree, every completion has met by that
fixed depth and the test has no distinguishing power.

For the displayed progression, writing w=128u+88 gives at clock 7

    (T^7(w), T^7(w+1), T^7(w+2)) = (27u+20, 27u+19, 27u+20)

with all three odd counts equal to 3. Both outer arms already coincide
at clock 4. For example the unconditioned sufficient hypothesis of
a saving b_j=O(j^(−1/2−δ*)) for any δ*>0 concerns just one adjacent
pair on this ternary progression, with local endpoint 12j−7 and the
actual separate arrival times. The initial-clock removal in this
description is justified below.

## Proof

**Controlling a comparison by one prescribed translation.** Use the
prescribed-class translation construction of the
[affine branch separation paper](../../../../sources/lean-assurance-lab-2026-affine-branch-separation.md),
sections “A translation on a prescribed class” and “Charging the
translations to integer completions.” In that construction the two
current formal endpoints have the form x,3^h x+d after ordering their
slopes. The values are integer affine functions with odd power-of-three
slopes in a common unread binary quotient. A block either follows
both ordinary paths, or permits adding 1 to one selected arm on a
single binary subresidue of the prescribed class, then follows
ordinary steps. Track identities through any reordering. At most one
translation occurs per block. A successful comparison has equal
affine endpoints and effective counts at the same global clock.
The paths manipulated by this construction are auxiliary paths.

For clarity, the source estimate used here is the following. There are
fixed L,λ>0, an additive constant A₀, and θ<1 such that every block
consumes at most L digits and the probability of still being live
after m blocks from state (h,d) is at most

    C θ^m (A₀ + exp(λh) + sqrt(|d|/3^h)).

It follows by iterating the source's stopped one-block inequality for
this weight, which holds at every state. The prescribed input
translation is +1; the only required property of the chosen pair of
affine forms is that they are distinct. When their slopes are equal
and offsets differ, finitely many fresh bits force a disparity in
odd counts; the signed count difference is a martingale, so some
continuation preserves nonzero disparity to any longer fixed block.
This argument also works with a carry in w+1. On the displayed
progression there is an explicit word: for w≡88 mod 256 the count
on w+1 exceeds that on w after eight steps by one. The height
drift construction in the source may choose longer blocks. It only
uses translations within the advertised progression.

**Leaving enough time for every smaller shell.** Choose a fixed large
integer B and first run the original n,n+1 in the ordinary dynamics
for b=Bm clocks. Conditional on their first b low input bits, all
remaining bits up to clock k on the shell are free. Choose η>0 small
compared with −log θ and λ. Apart from raw probability Ce^(−c m), all
of the following hold at b:

    max(T^b(n),T^b(n+1)) ≤ 2^(k−b/7+C₀),
    h ≤ ηm,               sqrt(|d|/3^h) ≤ exp(ηm).

Here B is fixed before η and constants may depend on both. For the
first inequality use parity counts O_b(v) through b, each marginal
binomial with b trials. The affine formula gives
T^b(v)≤3^(O_b(v))(v/2^b+1); the accumulated additive intercept is
at most 3^(O_b(v)) by summing its geometrically divided contributions.
Since 1−(log₂3)/2>1/7, a fixed upper deviation in O_b(v)/b gives
exponentially small cost. The maxima can be bounded for *every*
completion of each good prefix using v≤2^(k+1). For the gap use the
two marginal binomial tails about b/2 at distance ηm/2. For the
offset the source's one-step estimate contracts the expected square
root of the normalized absolute offset by a factor strictly below
one plus an additive constant. Starting from (0,1), its mean remains
bounded, giving the stated exponential tail by Markov's inequality.

Run m control blocks from this state, padding ordinarily to deterministic
global time T₀=b+Lm. With η sufficiently small the exceptional fraction
for a bad starting prefix or a failure to fuse is O(e^(−c m)).
These tests are read on the low T₀ bits, using the prefix-only height
bound just described. The [uniform survival-prefix estimate](../pure-tripling-replacement-for-adjacent-survivors.md)
bounds the fraction also in A_k by C(1+m)e^(−cm)/√k as T₀≤k/2.
This is where the early-survivor normalization enters the control cost.

If a translation first uses the value w at global time t, let j be
its binary rank. Halving is the fastest possible decrease, and the
translation increases its argument. Conversely each ordinary step
is at most a doubling and each block inserts at most one addition.
After b the maximum encountered is at most
2^(Lm)(2^(k−b/7+C₀)+m+1). For fixed K and m≤K log k, the additive
m+1 can be absorbed into a fixed factor for large k. Thus

    k−C(1+m) ≤ j,        j ≤ k−b/7+Lm+C₁,        t≤b+Lm.

Choose B so large that (12/7−1)B>13L+12C₁+12. The constants C₀,C₁
can be taken absolute here. Then every used translation satisfies

    j<k,                         t+12j ≤ 12k.                          (3)

The first ordinary segment has paid for the entire time shift.
Under the chosen range the exposed inputs still cover whole binary
periods wherever the proof uses fresh bits.

**Keeping the physical trajectories.** On each fixed prefix of length
T₀ retain two initial vertices, the actual paths from n and n+1.
Whenever the controller changes w to w+1 at time t, keep the
unchanged path from w as the old vertex's future and add one vertex
whose future starts at w+1 at that global time. Join them by an
edge. The two final active vertices on a successful control follow
the same ordinary path at all times after fusion. Connect them by
a last edge. These edges contain a chain joining the original two
vertices. There are at most m+2 vertices. Give a new vertex its
predecessor's effective count at launch.

At global time s=floor(k/8) the retained vertices have at most two
distinct counted labels except on raw probability

    C(1+m)^(3+2p) k^(−p).                                               (4)

Here are the uniformity details. At T₀ a vertex is 3^a Q+d₀ with
a≤T₀, for the fresh quotient Q; evaluating at Q=0 yields
|d₀|≤exp(C(1+T₀)) by the ordinary step bounds and the at most m
unit changes. The normalized pair offsets are at most exp(C(1+T₀)).
Run g=C₂(1+T₀) further ordinary clocks from all vertices. For any
pair and fixed 0<α<1 the ordinary bound for |d/3^h|^α contracts its
mean by ρ=(1+3^α)/2^(1+α)<1 plus an additive constant. This follows
from the one-step inequality used by the translation source at
α=1/2, or its identical α-power argument. Take C₂ sufficiently large
to get bounded α-moments for every pair, uniformly on the original
prefix. The count span is still bounded by C(1+m).

Apply the averaged entrance proof in
[local reversal of adjacent failures](../local-reversal-of-adjacent-meeting-failures.md)
to each triple after these fresh bits. For precision, its proof first
uses the three bounded normalized offset moments to bound the exponential
moments of boundary departures, moments of time spent at count ties,
and moments of the number of strict sectors. If the entrance span has
all fixed r-moments O_r(H^r), its squared stopped-gap estimate gives
E G²=O(1+H²). Its initial sector has p₁-moment O(1+H^(2p₁))
for a fixed p₁>1; the later sectors are bounded by Hölder with a
smaller gap power as in that proof. Reducing to its fixed p>1 gives
remaining first-merger p-moment O((1+H)^(2p)). Here H=C(1+m);
all spans have this deterministic bound. This use of the averaged
proof avoids any unspecified growth of the triple constant with the
initial offsets. At least s/2 fresh steps remain for large k.
Markov's inequality and a union over the triples give (3).
The comparison is valid on the genuine integer shell: equality of
effective counts makes the remaining slopes equal, so the event
through s is measurable in the first s binary digits.

On F_k the two original paths belong to different labels at s, since
even equal endpoints would contradict F_k. Outside (4)'s exception
and successful control, some translation edge in the chain joins
the two different labels. The last edge cannot do so. The two
unmodified trajectories of this one translation, started at w,w+1,
therefore reproduce the two original states at s and their full indexed
futures, up to swapping. In particular they have no contact with both
global clocks in [s,12k]. This uses a single edge between the classes
and requires no addition of asynchronous time lags along the chain.

**Counting the crossing translation.** By (3), the original miss
forces the local traces from w,w+1 to miss on [j,12j]²: both aligned
clocks lie in [s,12k], since t+j≥s for large k. For the displayed
progression the same is true of w+1,w+2, since w,w+2 coincide from
local clock 4. Outside an ordinary rank-j fraction O_D(j^(−D)), a
local adjacent pair missing on [j,12j]² also truly misses on [0,12j]².
This is the [comparison of the two lower clocks](../subdiffusive-windows-for-adjacent-meeting-deadlines/README.md).
It applies with any D on its own early-surviving population. If a pair
meets by j, advancing a meeting by j ordinary steps already puts
both clocks in [j,2j]. This yields the asserted raw error without
conditioning on a chosen translation. The shifted edge w+1 stays
in I_j on the displayed residue for all large j. Thus the charged
translation contributes a true double miss at its own exact 12j,
or one of two ordinary exceptional starts. For the general live
residue only the edge w,w+1 is needed.

Each prescribed prefix of length T₀ identifies at most m translation
checkpoints. Its input at a given checkpoint is strictly increasing
affine in the free integer quotient. An individual eligible w is
therefore charged at most once on that prefix and checkpoint. Sum
over at most 2^T₀ prefixes and O(1+m) possible ranks j. The number
of bad inputs in a rank is bounded by 2^j(b_j+O_D(j^(−D))); since
j<k the conversion to ordinary parent probability costs at most one
additional factor. Together with the first two exceptions this proves
(1), enlarging C. In particular, selection by the control is never
treated as uniform on its target progression.

**Rates and normalization.** On the displayed progression the
probability of early double survival is asymptotic to κ/√j with the
ordinary adjacent coefficient κ>0. Indeed after seven steps the two
remaining consecutive states have equal grades and their base has
odd coefficient 27 in the remaining j−7 bits. Counted survival
is exactly the full binary-period adjacent test for j−7 steps.
The two original adjacent genuine early tests differ from their
counted tests only on exponentially small mass, even upon restriction
to the prescribed fixed residue. They have identical counted tests
from step seven. The same argument on any live residue of depth d
gives a positive coefficient at its fixed canonical pair state by
Leen's “Harmonic capacity and conditioned histories.”
[Early genuine tests](../pure-tripling-replacement-for-adjacent-survivors.md)
· [Fixed-state coefficient](../../../../sources/leen-2026-synchronization-rates.md)

Deleting those seven initial clocks on the displayed progression
changes its true 12j test only on O_D(j^(−D)): any full contact on
either edge is available on [j,12j]² off the same lower-clock error.
All such witnesses lie after the seventh step and the two outer
states then agree. Thus b_j can be replaced, to arbitrary polynomial
precision, by the ordinary miss for (27u+19,27u+20) through 12j−7,
u uniform in I_(j−7). This formulation keeps both remaining clocks.
The [three-path parity law](../early-tripling-tests-for-surviving-adjacent-orbits/README.md)
gives the corresponding two-edge reduction on the full shell.

If r*_j→0 then b_j=o(j^(−1/2)). Fix m in (1), take large k,
then send m to infinity, to get r_k→0. If b_j=O(j^(−1/2−δ*)),
use m=floor(ε log k) with Cε<δ*/2 and D large. Dividing by
P(A_k)∼κ/√k gives a positive power saving in every term. Conversely
the local double miss is a subset of the ordinary left-edge miss
under a fixed-density restriction, so vanishing and powers of r_k
pass to r*_k. For summability first choose K so cK>1, put
m=floor(K log k), then take D and D* large enough that D−CK and
D*−CK exceed two. All raw terms in (1) are O(k^(−1−ε)) for some
ε>0, because p>1. No estimate on b_j of the required strength is
established here.

For (2), divide (1) by P(A_k) and use b_j≤C r*_j/√j. In its local
window r*_j≤exp(C(1+m))S_k. After enlarging constants the normalized
terms involving m are bounded by C exp(−c₁m)+C exp(C₁m)S_k,
in addition to the normalized triple and lower-clock errors.
Fix ε<(p−1)/3, choose K with c₁K>1/2+2ε and then D large enough
to absorb exp(C₁K log k). The last two errors are O(k^(−1/2−ε)).
For 0<S_k<1 choose m up to integer rounding between 1 and K log k by
taking the smaller of K log k and a log(1/S_k), for a>0 with aC₁<1.
The first exponential is at most C(k^(−c₁K)+S_k^(ac₁)), the second
at most C S_k^(1−aC₁). The endpoints S_k=0 and S_k bounded away
from zero follow by taking the maximum m and by bounded probabilities,
respectively. This proves (2) for sufficiently small ω>0. Replace
the maximum in S_k^ω by the sum; for each j the reverse sum of
exp(−ω(k−j))/√k over k>j is O(1/√j). The raw summability comparison
follows because P(A_k) is comparable to 1/√k. For the logarithmic
claim, j≥k/2 in S_k, so take E≥D/ω.

## A test involving only two fixed predecessor sets

Write P(a) for the positive integers whose forward shortcut orbit
visits a, including a itself. Then r_k→0 is also equivalent to
the following arithmetic assertion. For every two fixed positive
integers a,b whose forward orbits share no value,

    #{u∈I_t : 27u+19∈P(a) and 27u+20∈P(b)} = o(2^t/√t).                (5)

The assumptions on a,b concern their entire orbits. Two branches
such as 5 and 85 that later meet at 8 do not qualify as a disjoint
pair. Equation (5) asks for improvement over the available
O(2^t/√t) upper bound for these linked predecessor counts.

Indeed a completion counted in (5) gives permanently disjoint paths
on both chart edges, as the outers coincide. Conversely suppose the
normalized double-miss fraction on the chart has positive limsup.
The [finite-versus-permanent comparison and minimum-height moment](../both-surviving-arms-reach-small-values/README.md)
apply to each original sibling edge. Restricting its ordinary
rank-j start to the chart costs at most 128 in raw probability.
Since the early chart mass is comparable to 1/√j, the finite late
misses on either single edge have conditional chart mass o(1).
A positive normalized limsup thus survives on completions where
the two tails are permanently disjoint. The same source gives, for
some ν>0, an ordinary fraction O(R^(−ν)/√j) of early survivors
where either arm fails to visit [1,R] during [j,6j]. Choose a fixed
R large enough that this does not consume the positive limsup after
the chart restriction. Some fixed ordered pair of actual visited
sites a,b≤R then accounts for an ordinary chart proportion ≥c/√j
on a subsequence. These sites have disjoint forward orbits. For
large j their visits are after the first seven global steps, when
the live states are 27u+19,27u+20 and u is uniform in I_(j−7).
This contradicts (5), proving the equivalence. There is no uniform
qualitative rate assumed over fixed a,b in this argument.

## Reproduction and controls

The [certificate](check_fixed_progression.py) checks the affine states,
the local count change on the controller's subresidue, true early and
late double misses on complete progression slices, and the retained
12j−7 test. Its [receipt](check_fixed_progression.json) records the
tested ranks and four additive controls. At rank 20, all 5,180 early
double survivors on this progression meet by 240. An individually
selected rank-39 witness shows why this finite observation cannot
be extrapolated: for w=942237069144 the outer and middle first sites
at or below 1521 are 1246 and 842, with respectively 28 and 10 steps
left before 468. The two genuine first meeting deadlines are both 519.
The certificate checks the two full rectangles directly.

For d=5,7,13,61, divisibility
by d is invariant under the positive 3x+d shortcut. Within
w=128u+88, the condition d dividing the middle w+1 has relative
frequency tending to 1/d and prevents both genuine meetings forever.
The comparison uses specific positive 3x+1 merger and passage laws.
Novelty undetermined.
