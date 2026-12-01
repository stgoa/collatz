---
id: double-surviving-neighbors-reach-a-prescribed-target
kind: result
title: A positive share of adjacent double misses reach the same prescribed target
status: written
claim: >
  Under the positive 3x+1 shortcut, a fraction asymptotic to κ/(2√k) of
  triples (2v,2v+1,2v+2) with v uniform of rank k−1 miss on both adjacent
  edges through k, where κ is the single-edge survival constant. A fixed
  positive share of these double survivors visits any prescribed target
  coprime to three on all three arms before the descent clock minus H√k.
  Another fixed share still misses on both edges after the descent clock
  plus H√k and subsequently meets on both by 12k. Here H is any fixed
  positive constant. The late share is obtained within the basin of 1.
authors:
  - Codex research team (GPT-6, directed by Santiago Armstrong)
created: 2026-12-01
depends_on: [surviving-adjacent-orbits-visit-one-prescribed-target, first-uncounted-meetings-track-the-later-entrance, pure-tripling-replacement-for-adjacent-survivors, finite-mean-first-triple-merger]
assumes: [leen-2026-synchronization-rates, leen-2026-late-synchronization, lau-2026-positive-density, leen-2026-brownian-collatz-orbits]
certificates: [check_double_target.py]
tags: [convergence, shortcut, adjacent-orbits, coalescence, first-passage]
---

# A positive share of adjacent double misses reach the same prescribed target

Let T(2v)=v, T(2v+1)=3v+2, continuing around 1→2→1. Draw v uniformly on
the integers of [2^(k−1),2^k), and put N_i=2v+i for i=0,1,2. Let M_i
be the least max(a,b) over contacts T^a(N_i)=T^b(N_(i+1)), allowing
independent nonnegative clocks and assigning infinity if there is no
contact. Write B_k(h)=P(M_0>h,M_1>h), α=log₂3 and γ=1/(1−α/2).

## Statement

Fix H>0. If κ is the single-edge early survival constant, then

    B_k(k) ∼ κ/(2√k).

For each fixed positive z coprime to three and integer ℓ≥1, there are
c>0 and D>H such that each of the two windows

    [γk−D√k, γk−H√k],       [γk+H√k, γk+D√k]

contains *all three first visits* to z on a set of probability at least
c/√k among all v, for every sufficiently large k. On both sets the two
adjacent edges genuinely miss through k. The two outer first clocks are
equal, and the middle differs from them by at least H√k and is congruent
to them modulo ℓ.

In particular, each of the differences

    B_k(k)−B_k(floor(γk−H√k)),       B_k(floor(γk+H√k))−B_k(12k)

is at least c_H/√k for all sufficiently large k. For the second
difference the two edges first meet at exactly the same clock bound on
the exhibited population. Both differences can be attained within
the basin of 1 by pairs that never meet at equal time *and* equal
cumulative odd count. Thus limsup B_k(12k)/B_k(k)<1. Whether this
ratio tends to zero remains open.

## Proof

**Size of the early population.** Let A_j be the probability that a
uniform rank-j adjacent pair genuinely misses through j. The cited scalar
law gives A_j∼κ/√j. Replacing its true miss test with inequality of the
two counted labels (state, odd count) at j costs O(exp(−cj)) in that
ordinary octave. Apply this to the left and right edges at k and to
(v,v+1) at k−1. Restricting a rank-k start to either parity costs at
most two. After the first step the three forms v,3v+2,v+1 have initial
grades 0,1,0. With probability 1−O(k^(−p)) for a fixed p>1, at least
two counted labels coincide at k−1 by the affine triple moment.
This event is read from k−1 binary digits, a full period on the v
octave. With at most two labels, the exclusive-or of the two adjacent
inequalities equals the outer inequality. The sum of the adjacent
indicators is their exclusive-or plus twice their product. Averaging
therefore gives 2A_k=A_(k−1)+2B_k(k)+O(k^(−p)), as required.
[Scalar survival and the genuine test](../pure-tripling-replacement-for-adjacent-survivors.md) · [Triple moment](../finite-mean-first-triple-merger/README.md)

**An exact reduction in seven steps.** Restrict to v=64b+44. This has
probability 1/64, with b uniform on the complete octave I_J of rank
J=k−7. The first three columns, read at successive common clocks, are

| Clock | Left | Middle | Right |
|---:|---:|---:|---:|
| 0 | 128b+88 | 128b+89 | 128b+90 |
| 1 | 64b+44 | 192b+134 | 64b+45 |
| 2 | 32b+22 | 96b+67 | 96b+68 |
| 3 | 16b+11 | 144b+101 | 48b+34 |
| 4 | 24b+17 | 216b+152 | 24b+17 |
| 7 | 27b+20 | 27b+19 | 27b+20 |

The counts at 4 are (1,3,1). The next departure words on the outer and
middle arms are respectively 101 and 000, so all counts equal 3 at 7.
The remaining pair is n=27b+19,n+1. Its lower seed runs on one ternary
progression.

**Prescribed visits on this progression.** We give the changes of
variables in the two-probe fixed-target argument, since a one-arm clock
law on arbitrary progressions would require separate justification.
Choose u=floor(c₀J) with c₀>0 small. Write b=2^u Q+p. The low p is
uniform on all 2^u residues, independently of Q uniform on I_(J−u).
The first u counts of n,n+1 depend on 27p+19 modulo 2^u, an exact
permutation. The two-count lower bound thus applies unchanged: the
sorted counts occupy any two prescribed, separated diffusive windows
with probability at least c₁/√u.
[Two-count bound and target construction](../surviving-adjacent-orbits-visit-one-prescribed-target/README.md)

For each sign choose m fixed exponents
a_i=round(u/2±(P+iA)√k), 1≤i≤m. At global clock 7+u start probes
X_i=3^(a_i+3)Q+Z_i, with Z_i independently uniform in
[0,3^(a_i+3)) on the integers. Each probe is exactly uniform on the
whole octave with lower endpoint Y_i=3^(a_i+3)2^(J−u). The natural-density
target clock law gives probability at least θ_z>0 in a slab of width
O(√k) about the global center

    7+u+γ log₂Y_i = γk ± γα(P+iA)√k + O(1).

Take m>2ℓ/θ_z, A large enough to separate the slabs by H√k, and P
large enough to put them on the desired side of γk±H√k. If L probes
qualify and L_r count them by clock residue modulo ℓ, then
Σ_r L_r(L_r−1)≥L²/ℓ−L. Since EL≥mθ_z, two uniformly chosen distinct
indices qualify with the same clock residue with probability at least
s₀=θ_z²/(2ℓ). This uses only marginal slab masses.
[Natural-density fixed-target clock law](../../../../sources/leen-2026-brownian-collatz-orbits.md) · [Positive target density](../../../../sources/lau-2026-positive-density.md)

Given the two indices, choose p in the two-count filter of radius ε√k
about their sorted a values, independently of Q and the probe residues.
The filter costs at most the reciprocal of its lower mass c₁/√u, with
constants allowed to depend on the fixed exponents' window parameters.
The real state from n+e, e=0,1, at absolute clock 7+u is

    3^(o_e+3) Q + T^u(27p+19+e),

where o_e is its u-count. This expression handles carries in 27p+19+e.
Its intercept is O(3^u) by T(x)+1≤3(x+1)/2. Match each real arm to
the probe with nearer count. Their slope ratio is 3^h with
h≤ε√k+1, and their signed affine offset has logarithmic size O(u).
With p and the probe residues fixed, Q still ranges over a full
J−u-bit period. The scalar comparison bounds the failure of each
match by global k by C(ε+√c₀)+o(1). The two real counts at k remain
different except with probability at most 4 exp(−c₂ A²), by applying
the binomial tails separately to their J−u fresh inputs. Enlarge A,
then take ε,c₀ small so the total cost is below s₀/2. These estimates
precede conditioning on any successful visit.
[Finite-residue comparison for odd slopes](../pure-tripling-replacement-for-adjacent-survivors.md)

Through clock 7+u all real values are at least 2^(k−7−u). During the
remaining steps up to k each real value is at least 3^(o_e+3) and
each probe value at least 3^(a_i+3), by the lower bound on Q. All
these exceed z on the selected words for large k. The matches at k
therefore copy the *first* visits, including their true clocks. For
some index pair the conditional probability of success on its filter
is at least s₀/2. Restoring its mass gives at least c₁s₀/(2√u) in
the b octave. The distinct true counts at k imply counted survival on
both original edges. Each starts on a fixed residue modulo 128 of
I_k, so the counted-versus-genuine exception there costs at most
128 times the ordinary exponentially small mass. Remove these two
exceptions and multiply by the original 1/64.

**The late true meetings.** For z=1, ℓ=2, let Δ≥H√k be the difference
of first-1 clocks on either edge. At the later visit the states agree.
Subtracting the two exact logarithmic trajectory identities gives a
difference of first-visit odd counts Δ log₃2+O(log k): preceding sites
are distinct, and the sum of their reciprocal corrections is O(log k).
The early visitor used Δ/2 extra odds on the cycle. Hence its count
at synchronization differs from the other's by a nonzero amount for
large k. It stays different forever and no earlier counted merger was
possible.

On these basin-1 pairs the true first meeting bound differs from the
later first-1 clock by o(√k) in conditional probability among ordinary
rank-k survivors. Indeed the uncounted-meeting theorem locates the
meeting within O(log k) of the later polynomial entrance. The same proof
puts the two first clocks at any sufficiently large *fixed* R within
O(log k) of those entrances outside conditional mass e(R)+o(1), with
e(R)→0. From a site ≤R that reaches 1 the remaining time is at most
a finite constant depending on R. First take k large and then R large.
Returning to unconditional probability and applying this comparison
to both original adjacent edges costs o(1/√k) for any fixed diffusive
margin. Use the late first-visit construction with H+1. Both edges
then genuinely miss past γk+H√k and reach 1 by 12k. A minimizing
witness cannot use an outer clock before 4: its common state would
be at least 2^(k−3), requiring at least k−3 further steps to reach 1
on either arm. Both first clocks are γk+O(√k) whereas the meeting
bound is γk+O(√k). With the two outer paths identical from clock 4,
each minimizer is available on both edges, giving equal deadlines.
The first displayed drop follows directly from the early visits.
[Tracking genuine uncounted meetings](../first-uncounted-meetings-track-the-later-entrance/README.md)

## Finite checks and scope

At rank 20 two explicit left starts are 1,049,176 and 1,051,224.
Their three first clocks at 1 are respectively (82,90,82) and
(109,117,109); the two adjacent first meeting bounds are (84,84) and
(111,111). The certificate iterates the literal paths and compares
all pairs of visited sites. Under each control 3x+d with
d=5,7,13,61 the same cylinder has a subprogression with d dividing
the middle seed 128b+89, while neither neighbor is divisible. Those
triples can never meet on either edge. The seven-step formulas and
the target estimates above use d=1. Novelty undetermined.
[Literal certificate](check_double_target.py) · [Generated receipt](check_double_target.json)
