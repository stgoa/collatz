---
id: weighted-ordinary-decoder-boundary-forces-convergence
kind: result
title: A weighted ordinary single-integer test suffices for convergence
status: written
claim: >
  For the positive 3x+1 shortcut, let j=floor(log2 u), q_j be the binary
  modulus in the single-integer decoder, and P(u)=ceil(u/3^(u mod q_j)).
  All positive integers reach 1 if and only if the ordinary rank-j fractions
  of permanently disjoint pairs (u,P(u)), divided by q_j, are summable.
  The same summability of the finite decoded miss fractions is sufficient.
  In particular an O((log j)^(-2-epsilon)) finite miss rate suffices for every
  epsilon>0. These implications do not establish a rate for the finite test.
authors:
  - Codex arithmetic lane (GPT-6, directed by Santiago Armstrong)
created: 2026-12-01
depends_on: [one-integer-encodes-a-late-adjacent-meeting-test, lau-density-formal-replay]
assumes: [leen-2026-synchronization-rates, lau-2026-positive-density]
tags: [convergence, adjacent-orbits, invariant-colorings, ternary, compactness]
---

# A weighted ordinary single-integer test suffices for convergence

Let T be the positive shortcut, T(2n)=n and T(2n+1)=3n+2. Write
I_j=[2^j,2^(j+1))∩ℤ. For j≥1 put s=bitlength(j) and let q_j be the
largest power of two at most max(1,⌊4j/(s·bitlength(s))⌋). For u∈I_j put

    P(u)=ceil(u/3^(u mod q_j)),    F(j)=max(12j,floor(j²/s⁴)).

Write M(x,y) for the least max(i,l) with T^i(x)=T^l(y), with independent
nonnegative clocks and infinity for disjoint orbits. All proportions here
are **ordinary** counts divided by 2^j. In particular put

    d_j=P_{I_j}(M(u,P(u))=∞),     b_j=P_{I_j}(M(u,P(u))>F(j)).

## Statement

All positive integers reach 1 if and only if Σ_j d_j/q_j is finite.
Consequently Σ_j b_j/q_j<∞ is sufficient for convergence. Since
q_j is comparable to j/(log j log log j) at large j, it suffices that
b_j=O((log j)^(−2−ε)) for any fixed ε>0. Sparse exceptional ranks are
allowed by the series. The argument uses no upper bound on the original
conditional adjacent-pair miss rate. The [decoded pair and its finite
test](one-integer-encodes-a-late-adjacent-meeting-test/README.md) specify
an ordinary experiment to which the criterion applies.

We prove a statement about any binary coloring H of the positive
integers satisfying H(Tu)=H(u). Define a_j=P_{I_j}(H(u)≠H(P(u))).
We show that Σ a_j/q_j<∞ forces H constant. For H equal to the
indicator of eventually visiting 1, a_j≤d_j≤b_j. If all orbits visit
1 then every d_j vanishes.

## One step between logarithmic octaves

Write α=log₂3. For a real r≥1 define the profile
f_r(x)=H(⌊2^(r+x)⌋), 0≤x<1, with ordinary Lebesgue measure in x.
Set j=⌊r⌋ and q=min(q_j,q_(j+1)). At large ranks the two moduli differ
by at most an absolute factor. Choose an integer G uniformly in
[q/2,q), independently of x. We claim

    E_G ||f_r−f_(r−αG)||₁ ≤ C(a_j+a_(j+1)+j^(−1/3)).               (1)

For n=⌊2^(r+x)⌋ let J=⌊log₂ n⌋, so J∈{j,j+1}. Replace the low bits by G:

    n′=q_J floor(n/q_J)+G.

The whole binary block is within I_J because q_J divides 2^J. Each n
in that shell has x-measure O(2^(−J)), including partial endpoint
cells. For fixed n and integer displacement v there is at most one G
giving n′=n+v, with |v|<q_J. The integrated cost of replacing H(n)
by H(n′) is at most

    (C/q) Σ_{J=j,j+1} Σ_{|v|<q_J} P_{I_J}(H(n)≠H(n+v)).

For v=0 the cost vanishes. At other signed v, counted fusion by J
steps makes the colors agree. Leen's Theorem 2.11 bounds its failure
by C√((1+log(1+|v|))/J). The event is a union of binary cylinders
modulo 2^J and I_J is one full period. In the present range both
starts are positive. The displayed sum is O(√(log j/j)). The same
input at v=1 gives ordinary adjacent disagreement O(J^(−1/2)).
[Signed-gap estimate and binary realization](../../../sources/leen-2026-synchronization-rates.md)

A given possible n′∈I_J gets mass at most (C 2^(−J)) q_J·(2/q):
there are q_J original integers in its block and only its own value
of G works. Thus the additional cost of passing from H(n′) to
H(P(n′)) is O(a_j+a_(j+1)). Here n′ mod q_J=G. For large j,
3^G>2 max(q_j,q_(j+1)). Hence P(n′)=ceil(n′/3^G) differs by at
most two from z=⌊2^(r+x−αG)⌋. At fixed G this last z ranges over an
ordinary logarithmic octave of rank comparable to j, since G=o(j).
Testing the at most four neighboring edges of z costs O(j^(−1/2))
by the adjacent bound just proved, without restricting z by any
resampling event. Adding the three costs proves (1).

## How often a decreasing rank walk visits one shell

From r walk to r−αG using fresh independent choices at each step,
stopping on first dropping below K. For large K the steps from
integer rank i have size between c q_i and C q_i. In particular the
terminal real rank belongs to [K/2,K]. For any integer j the expected
number of visits to [j,j+1) **after the initial rank** is O(1/q_j),
uniformly in the starting rank. Indeed a possible preceding real
rank lies in [j+c′q_j,j+C′q_j] for absolute constants, enlarged by
one if necessary. To see this, first q_i=o(i) makes i comparable
to j, then q_i comparable to q_j by its explicit formula. Any walk
can visit that whole predecessor interval O(1) times, because every
decrement from it is at least c″q_j. At any one of those visits,
at most one value of G can put the next rank in [j,j+1), since α>1.
Conditioning on the walk up to each candidate visit proves the bound.

Put e_j=a_j+a_(j+1)+j^(−1/3). If Σ a_j/q_j<∞, the comparability of
neighboring q's implies Σ e_j/q_j<∞. Since Σ 1/q_j diverges, there is
a sequence of integer ranks k_l→∞ with e_(k_l)→0. For a walk started
at k_l≥K, sum its profile changes using (1), conditioning at each
departure. The expected total is at most

    C e_(k_l) + C Σ_{j≥K−1} e_j/q_j.                                 (2)

The first term pays for the initial rank, which the occupation estimate
excludes. For any tolerance choose K so the series tail is small,
then take l large. Some realized walk costs no more than (2). Thus
f_(k_l) lies within that tolerance of the family of terminal profiles
f_u, K/2≤u≤K. This family is compact in L¹: it consists of translates
of a fixed function with finitely many jumps on the bounded interval
involved, depending continuously on u in L¹. This gives total
boundedness of the sequence and a subsequence converging in L¹.

## Invariant colors on a limiting octave

On any bounded interval of logarithmic heights moving to infinity,
the integrated difference between H(⌊2^t⌋) and H(⌊2^(t+1)⌋) tends
to zero. Indeed the latter index is 2n or 2n+1 for n=⌊2^t⌋;
H(2n)=H(n) and the cost of the inspected edge tends to zero. The same
holds for translation by α: the tripled index is 3n, 3n+1 or 3n+2,
and H(3n+2)=H(2n+1). Move along at most two adjacent edges to 3n+2,
then one from 2n+1 to 2n. Each edge is counted with bounded
multiplicity and the logarithmic octave gives mass O(2^(−j)) per
site in I_j. Thus the ordinary adjacent bound applies throughout.

Fold translation by α back into [0,1) with at most two unit shifts.
Any L¹ limit along the preceding sequence is invariant under rotation
by α modulo one. The irrationality of log₂3 and the Fourier
coefficients of the limit force it to be constant almost everywhere.
The L¹ limit of these binary profiles is itself binary.

If both colors occur, each contains an odd target coprime to three:
strip powers of two, and if the resulting odd target is divisible by
three, take its shortcut step and remove powers of two again. Lau's
theorem gives a positive lower density of odd ordinary predecessors
for each such target. Every odd target visit survives the shortcut.
For each odd predecessor below 2^k take its unique power-of-two
multiple in I_k. These starts retain the color and have distinct odd
parts. Both colors therefore occupy proportions bounded away from zero
on every sufficiently large I_k, also in the logarithmic profile.
This contradicts the constant binary limit. [Lau's predecessor theorem
and replay](lau-density-formal-replay/README.md) · [External source](../../../sources/lau-2026-positive-density.md)

## The visit to 5 as a control on the positive map

Let H₅(n) indicate an eventual visit to 5, and let a_j(5) be its ordinary
decoded disagreement fraction. Then Σ a_j(5)/q_j diverges. To apply the
same proof, charge a counted merger before time J that fails to preserve
H₅ to a visit to 5 by one of its arms before that merger. For all the
signed shifts used above, their initial values v are at least 2^(J−1)
for large J. If T^t(v)=5 at t≤J, the affine lower bound
5≥v·3^(o_t)/2^t gives t≥J−3 and o_t≤2. Thus o_J≤5. In each complete
J-bit period the proportion of these words is at most
2^(−J)Σ_(i=0)^5 binom(J,i), also after a fixed translation of the
starting interval. This extra charge is summable in (2). For the
rotation argument all inspected states exceed the single defect 5.
The odd target 5 supplies the positive color, while 85 supplies the
other color: it maps to 128 and then 8,4,2,1 along the halving chain,
and the future of 5 itself cannot visit 85. Lau's odd-predecessor
lifting again gives positive proportions of both colors.

Thus the finite fork label has a divergent boundary even on the
positive map. For example P(3)=1: the first arm visits 5 and then
8,4,2, while the second starts at 1 and reaches 2 in one step.
The decoded pair genuinely meets.

For each of the four odd control addends 5, 7, 13 and 61, the divisibility
color has a positive limiting disagreement fraction under the same
decoder, as computed in its defining result. Its weighted series
diverges. The signed-gap synchronization input here concerns 3x+1.
Novelty undetermined.
