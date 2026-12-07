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
  positive constant. Among genuine double survivors the limiting
  lower target fraction is uniform over all fixed binary histories
  where the outer counted paths have merged and the middle is distinct,
  even after also specifying any fixed number of leading binary digits.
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

The same two timed populations occur on **every fixed binary history**
of v on which the two outer counted labels have merged and the middle
one remains different. Conditional on that history and on genuine
double survival through k, the lower limit of the fraction exhibiting
each population is at least one positive constant depending only on
z,H,ℓ. The infimum over fixed histories is taken *after* the lower
limit over k. Any fixed number of leading digits of the real mantissa
v/2^(k−1) can also be specified, with the same lower bound. The onset
can depend on both specifications.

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

**Every fixed outer merger.** Fix v modulo 2^r, with r fixed as k
increases. At original clock r+1 the high integer q ranges over the
whole octave I_(k−r−1). Suppose the outer labels coincide and the
middle label differs. In increasing order of effective odd count, the
two remaining values are X and Y=3^h X+d, where h≥0, d is an integer,
and X has odd slope 3^a in q. Ties can be oriented arbitrarily.
The pair state w=(h,d) is different from (0,0).

Under the fresh binary law counted fusion is almost sure from each
fixed integer state. The only live immediate predecessor is s=(1,1).
Indeed, from a tie, equal parities apply the same injective branch to
both sites, and opposite parities produce different grades. Shrinking
a gap of one to zero needs the lower-count arm odd and the other even;
the new offset is (d−1)/2. Hence the first-hit words for s (including
the empty word at s) are disjoint and have total probability one.
Keep finitely many of them of total probability at least 1/2.

At their ends prescribe X≡12 modulo 16, which costs exactly 1/16
since X has odd slope in the remaining binary root. Writing X=16t+12,
the next four steps send X,3X+1 to 9t+8,9t+7 respectively. The
counts added are two and one, so the effective grades now agree.
Each of the selected continuations therefore gives consecutive
starts 3^b Q+C,3^b Q+C+1 at some fixed original clock m, with the
new Q uniform on I_(k−m). This follows by writing the preceding
binary root as 16Q+p at the guard: t has the former slope of X in Q.
The constant C is nonnegative. At high root Q=0 the original affine
forms start nonnegative and iteration preserves nonnegativity; the
value X≡12 modulo 16 at the guard is therefore at least 12.

The preceding target proof has one common asymptotic lower constant
for all these *fixed* consecutive progressions. Replace 27 by 3^b,
19 by C, 7 by m, and J by k−m. Multiplication by 3^b still permutes
the complete binary residue. Use probes with exponents a_i+b, so
their clock centers gain only the fixed shift m−γm+γαb; select the
original slabs with an additional fixed √k margin. The logarithm of
the affine offset is O(u)+O_(m,b,C)(1), with the coefficient of u
absolute. The deterministic pre-target bounds use the nonnegative
intercepts as before. Thus the target-slab,
two-count and coupling constants can be chosen before the progression;
only the minimum rank changes. The transfer of both genuine tests and
of the uncounted-meeting comparison back to this fixed history costs
at most a fixed density factor in the exceptional probabilities. For
the late exact equality, the identical outer tails now start at fixed
clock r+1, and a preceding common value would still exceed 2^(k−r−1).
Sum the lower bounds on the retained finite family, whose total measure
is at least 1/32 in the original history.

For the normalization, the number of remaining clocks to k is precisely
k−r−1. Thus the unconditioned Q octave gives a full period of the
six-row counted-pair process started at w. Its survival probability is
asymptotic to 2Φ(w)/√(πk), where Φ(w)=h+E_w N and N counts the
departures from grade zero with odd offset before absorption. For both
original edges together the error in replacing genuine by counted
survival, given the fixed history, is O(2^(r+1)exp(−c k)). This
four-step construction gives a lower conditional fraction c/Φ(w).
Indeed in the limiting law of fixed histories conditioned on
counted survival, the probability of ever reaching s is exactly
Φ(s)/Φ(w). Each finite first-hit word has its original probability
multiplied by this ratio under the harmonic change of measure, and
their original probabilities sum to one. A method requiring that
return cannot give a fixed conditional lower bound as Φ(w) grows.
This calculation concerns the limiting history law; the positive
integer inequalities above used only a finite collection of words.
[Leen, harmonic capacity and conditioned histories](../../../../sources/leen-2026-synchronization-rates.md)

**A lower fraction independent of the fixed history.** Keep the
positive-grade excursion which lasts through k, either the current
one or one started by a later departure from zero. Consider first a
fixed prefix at absolute clock m with gap h>0. Write u=floor(c₀(k−m)).
In the count filter above impose positive gap at every step through u.
Its mass has lower limit at least c₁h after multiplication by √u, with
the same c₁ for all fixed prefixes. Here are the clock details.

Until the first tie, feed the opposed parities from one stack of
independent fair signs and the equal parities from another. The former
give a simple symmetric walk S from h killed at zero; the latter give
the walk for the sum of the two counts minus elapsed time. The past
decides which stack to use. At direction index floor((1/2−δ)u) the
killed-walk mass in any fixed positive-width bin about the desired
positive gap, measured in units of √u, is asymptotic to a positive
constant times h/√u. This follows from reflection: its binomial
mass at a reachable b is the difference of the atoms at b−h and b+h.
For b/√u in a compact positive interval, their ratio differs from one
by a constant times hb/u for every fixed h and all sufficiently large
u, by the product formula. The independent second stack occupies
the required sum bin with fixed positive probability. As in the
two-count proof above, narrow the bins and take δ small: with fixed
positive probability both stacks stay in them across the next 3δu
indices, and S survives to direction index u.

The physical clock of the j-th direction is 2j+o(u) on this construction
up to discarded unconditioned probability o(u^(−1/2)), where the
meaning of o(u) is an error smaller than any fixed δu. To apply the
maximal prefix clock proposition, start it at the preceding odd-offset
departure of the actual adjacent edge whose remaining labels these
are. That departure, the elapsed time, and all directions seen before
the present fixed prefix are known. Survival for u further directions
implies survival past the original direction index u. Use the
proposition through 2u indices and condition its exceptional event
on the fixed prefix, at a fixed probability cost. Subtracting the
elapsed clock and indices shifts the estimate only by fixed terms,
including any part of an unfinished hold. This proves the count-filter
bound at physical time u. Fixed initial grades simply shift the two
counts by constants. Although the proof uses full auxiliary stacks,
the positive-gap and count filter at physical u itself is read from
the first u fresh binary digits.
[Two-stack count filter](../surviving-adjacent-orbits-visit-one-prescribed-target/README.md) · [Leen, maximal prefix clock](../../../../sources/leen-2026-late-synchronization.md)

Use the probes with formal exponents matching the two *effective*
counts (initial grade plus new count). Their centers change by at
most fixed constants, and each real intercept has logarithmic size
O(u)+O_prefix(1). Apply maximal binomial bounds to the centered
increments of each true count from u through k before imposing target
visits. They give the same loss at most 4 exp(−c₂A²), now excluding
a tie at any remaining clock, since the two selected effective counts
start this part separated by at least (A−2ε)√k−O(1).
Thus this one positive excursion supplies lower limit at least c h
for √k times the probability of the stated target event with no
further tie through k. The slab, target-copying and error constants
are common to every fixed prefix; the required rank can vary.

Apply this construction to the initial positive excursion when h>0
and also to each possible finite history ending just after a subsequent
zero-level departure, where the new gap is one. In any finite list of
these histories their selected populations are disjoint once k exceeds
all their lengths: each designated excursion persists through k, so
a later departure on the same path is impossible. The sum of the
unconditioned weights of all the departure histories is E_w N.
Take the lower limit on each finite list, then increase the lists.
The resulting lower bound for √k times the probability given the
original history is c(h+E_w N)=cΦ(w). Division by its genuine double
survival asymptotic proves the history-independent conditional bound.

**Leading digits as well as the trajectory history.** Also prescribe
a fixed dyadic cell [a,b)⊆[1,2) of width 2^(−s) for v/2^(k−1).
After any of the fixed histories used above and u new digits, the
remaining root Q ranges over exactly [a 2^j,b 2^j) on the integers,
j=k−m−u. Indeed the discarded lower digits occupy less than one unit
in this quotient. For j≥s the endpoints are integers and the block is
a complete period of length 2^(j−s).

Each probe now fills [aY_i,bY_i) exactly. The fixed-target law gives
natural density h_z(Φ_G(1)−Φ_G(−1)) to the set of starts whose first
target clocks lie within one standard deviation of their own drift
centers, with Φ_G the standard normal distribution function. Subtract
the counting functions at bY_i and aY_i and divide by (b−a)Y_i:
the limiting fraction is the same for *each fixed cell*, with no
factor depending on its width. The centers differ from γ log₂Y_i by
O(1), which fits the earlier slabs. The p filter uses only low bits
and keeps its original mass. Use the Q period for both matched pairs
and the maximal count bounds up to global clock k−s. The matches
persist, and the protected gap of order √k at k−s cannot disappear
in s further steps. The deterministic lower bounds through k still
use Q≥2^j. The probabilities of fixed finite departure histories are
unchanged by fixing the top digits. This gives the same lower target
constants within the cell.
[Leen, natural-density clock law for each fixed target](../../../../sources/leen-2026-brownian-collatz-orbits.md)

To check normalization on this cell, at any fixed residual chart w
starting at m, survival through k−s is read from exactly k−m−s low
digits and is independent of the cell. Before restricting the
mantissa, counted survival to k−s and to k differs by o(k^(−1/2))
by the fixed-state asymptotic at these two clocks. Conditioning the
error on the fixed cell costs at most 2^s, and the genuine tests
have the same exponentially small errors as before with this extra
fixed factor. Consequently, given an initial live outer-merger chart
and genuine double survival, the limiting law of the remaining
low-digit history and the mantissa is the harmonic conditioned
history law times Lebesgue measure on [1,2]. This follows first on
products of fixed cylinders by the two survival asymptotics, which
determine the product probability measure.

For instance, take any subsequential joint limit that also records
the mark “all three visit 5.” On every such positive-mass product
of cylinders the mark has conditional probability at least c₅; its
complement has probability at least c₈₅ since 85 and 5 flow to 8
on different branches and neither orbit visits the other. The
mantissa has no atoms at cell boundaries. Conditional expectation
convergence on the increasing finite-digit sigma fields preserves
both bounds given the entire limiting low-digit history and real
mantissa together. Thus every fixed finite-digit binary predictor
of the mark has limiting error at least min(c₅,c₈₅) along that
subsequence.

## Finite checks and scope

At rank 20 two explicit left starts are 1,049,176 and 1,051,224.
Their three first clocks at 1 are respectively (82,90,82) and
(109,117,109); the two adjacent first meeting bounds are (84,84) and
(111,111). The certificate iterates the literal paths and compares
all pairs of visited sites. It also checks the four-step return from
the only state immediately preceding fusion. Under each control 3x+d with
d=5,7,13,61 the same cylinder has a subprogression with d dividing
the middle seed 128b+89, while neither neighbor is divisible. Those
triples can never meet on either edge. The seven-step formulas and
the target estimates above use d=1. Novelty undetermined.
[Literal certificate](check_double_target.py) · [Generated receipt](check_double_target.json)
