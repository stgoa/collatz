---
id: one-vertex-change-preserves-landings-and-forces-unbounded-excess
kind: result
title: Changing one successor preserves joint first landings and forces unbounded excess meeting time
status: written
claim: >
  Change just the positive shortcut successor of 5 from 8 to 5. For every
  adjacent starting pair, its joint paths through the first individual
  visits to [1,H] agree exactly with the original 3x+1 paths for H≥5,
  including under first-k-survivor conditioning for every k≥6.
  Nevertheless the modified map's conditional mean square-root upper
  excess, capped at 3 floor(k/7)+1 on independent-clock misses of [k,12k]
  in shell [2^k,2^(k+1)), is unbounded. A single modified successor can
  also be chosen beyond any prescribed finite set of tested inputs.
authors:
  - Codex research team (GPT-6, directed by Santiago Armstrong)
created: 2026-11-30
depends_on: [shell-misses-force-a-square-root-excess-time-tail]
assumes: [lean-assurance-lab-2026-affine-branch-separation, lau-2026-positive-density, shaik-2026-polylogarithmic-descent]
tags: [convergence, adjacent-orbits, coalescence, first-passage, counterexample]
---

# Changing one successor preserves joint first landings and forces unbounded excess meeting time

Let `T` be the positive shortcut map, halving even inputs and sending odd
`v` to `(3v+1)/2`. Put `S(5)=5` and `S(v)=T(v)` elsewhere. Up to and
including the first visit to `[1,H]` for any `H≥5`, a path uses the same
successors under both maps. This includes paths that never enter. For the
two arms starting at `n,n+1` the ordered records of all values, first
entry times and landing values therefore agree pointwise. In particular
their joint laws agree for every polynomial threshold `H=floor(k^B)`
with fixed `B>0` and all sufficiently large shell indices `k`.
If both starts exceed `H≥10`, each first landing is greater than
`H/2`. During the next `floor(log₂(H/10))` steps its states exceed
5 by the halving lower bound, so those additional observations agree too.
Shaik's polylogarithmic first-passage estimates through such growing
thresholds apply on exactly the same successful starts.
[Shaik, Proposition 6.4](../../../sources/shaik-2026-polylogarithmic-descent.md)

Use independent arm clocks. In `I_k=[2^k,2^(k+1))∩ℤ` with uniform law
`P_k`, let `A_k^S` mean disjoint traces on `[0,k]` and `F_k^S` disjoint
traces on `[k,12k]`. On `F_k^S` let `Δ` be the least upper extension
giving a meeting on `[k,12k+Δ]`, possibly infinite. Set
`X=min(Δ,3 floor(k/7)+1)`. Then

    limsup_(k→∞, P_k(F_k^S)>0) E_k[√X | F_k^S] = ∞.

## Permanently disjoint boundaries

Write `h(v)=1` when the original path ever visits 5, and zero otherwise.
The function is invariant on every `S` edge. Its adjacent disagreement
fraction `V_k=P_k(h(n)≠h(n+1))` is nonsummable. Indeed its only defective
`T` edge is `5→8`. The odd predecessors of 5 and 85 have positive lower
natural densities and opposite labels, since `85→128→64→32→16→8→4→2→1`
and the path from 5 never reaches 85. The finite-defect sibling theorem
therefore gives nonsummable disagreement between `2n,2n+1` in the parent
shells. Each such sibling fraction for `I_(k−1)` is at most `2V_k`.
This coloring, its two density witnesses and its use for paths stopped
at first landing are due to lean_assurance_lab. Under `S` the two labels
remain different for all future clocks, so `P_k(F_k^S)≥V_k`.
[Sibling theorem and visit-to-five application](../../../sources/lean-assurance-lab-2026-affine-branch-separation.md) · [Fixed-target density theorem](../../../sources/lau-2026-positive-density.md)

## Transfer of the excess estimate

Use the original `T` selector and its mass comparison for arbitrary
subsets of the smaller shells in the [excess-time theorem](shell-misses-force-a-square-root-excess-time-tail/README.md).
Two checks allow its finite tail inequality to be applied to `S`.

1. Suppose an arm starts at `v∈[2^k,2^(k+1)]` and reaches 5 at time
   `j<k` under `T`. If there were `e` odd inputs, positivity of the
   additive terms gives `5≥3^e v/2^j≥2·3^e`, so `e=0`.
   For `k≥2` the only possible start is `v=5·2^(k−2)`. Discard at most
   two adjacent pairs, of mass `2^(1−k)`. On every remaining pair the
   trajectories through clock `k` agree with `T`. Thus an `S` miss
   belongs to `A_k^T`, since a meeting by `k` advances under `S` into
   the two windows `[k,2k]`.
2. On a successful return its child starts `w,w+1` lie above or at
   `2^d`, where `d=k−m`, `m≥1`. The alignment has `4m≤t≤9m`.
   Through local time `k−t≤d−3m` each child arm stays at least
   `2^(3m)≥8`, because every step is at least a halving.
   Thus the two time-`k` parent states and the time-`k−t` child states
   still agree under `S` in their matched order. Determinism thereafter
   gives the same implication from a parent miss to a child miss on
   `[d−3m,12d+3m]`, since that interval shifted by `t` lies in
   `[k,12k]`.

The original selection law bounds every prescribed set of child integers,
including the padded misses for `S`. All trials and analytic estimates
are for the original selector. Its total defect over the shells grows by
at most `Σ 2^(1−k)+O(1)`, uniformly in the chosen initial trial time.
Consequently the finite tail inequality of the linked theorem holds with
`S_N=Σ_(k≤N)P_k(F_k^S)` and `T_N(L)=Σ_(k≤N)P_k(F_k^S and X>L)`:

    S_N ≤ C √L (1+T_N(L))  for all N and integers L≥L₀.

As `S_N→∞`, the same square-root tail summation gives
`Σ_(k≤N) E_k[1_(F_k^S)√X]/S_N ≥ c log(2+S_N)−C`.
In particular the conditional square-root means are unbounded.

The first-landing records even have the same law **conditional on
disjointness through clock k**. In fact `A_k^S=A_k^T` for `k≥6`.
Only the neighbors of the exceptional `v=5·2^r`, `r=k−2`, need a check.
The last two states on the path from `v` change from 8,4 to 5,5.
For `0≤j≤r` its neighbors have respective states

    T^j(v−1) = 5·2^(r−j)3^j − 1,
    T^j(v+1) = 5·2^(r−j)3^ceil(j/2) + T^j(1).

The first identity follows by taking odd steps up to `r`, and the second
by following the parities of the cycle from 1. Both states are at least
`5·3^(r/2)−1`. Even two further halvings leave a value greater than 8
for `r≥4`. Thus neither neighbor visits a changed state through `k`,
and every prefix intersection has the same truth value for both maps.

## Scope

One can put the changed vertex beyond every input inspected in a
prescribed finite computation. Choose `a=(4^j−1)/3>5` beyond those
inputs with `3∤j`, and set its successor to itself. This odd `a` is
prime to three since `4^j≡1+3j mod 9`. Its original path goes from
`a` to `2^(2j−1)` and then to 1 by halving. The predecessors of `a`
and 5 now supply the opposite colors for the very same sibling theorem.
At parent clock `l<k` a hit of `a` requires `k−log₂a≤l<k` and at most
`floor(log₃a)` odd inputs. Each parity word yields at most one start,
by its positive affine slope. Thus the discarded parent fraction is
`O_a(2^(−k)(1+k)^floor(log₃a))`, still summable. In the excess
inequality the shifts satisfy `3m≥L`, so taking `2^L>a` keeps all
selected child prefixes above the changed vertex. For each fixed `a`
the conclusion holds, and joint stopped records agree at every `H≥a`.

For the modified map, `P_k(A_k^S)=O(k^(−1/2))` by the original
early-survival bound and the parent exception above. Nonsummability of
the permanently disjoint fractions rules out a conditional full-miss
bound `O(k^(−δ))` with `δ>1/2`. The range `0<δ≤1/2` remains undecided.
The result concerns the information lost by stopping the paths. A bound
on the actual excess for the unmodified `3x+1` still requires information
about their continuations.

For the four raw controls `3x+D`, `D=5,7,13,61`, a pair with exactly
one arm divisible by `D` is permanently disjoint, since both 2 and 3
are units modulo `D`. These controls already force unbounded conditional
square-root means by residue classes. The one-successor example above
also preserves the original joint growing-threshold observations.
Novelty undetermined.

## A finite detour with the original components

A different one-edge modification separates a finite deadline from eventual
disjointness. For each integer `L≥100`, send 5 to `2^L` and use the
original shortcut map at every other input. Every altered path that reaches
5 descends along the powers of two to 8 and follows the original tail.
The eventual-meeting classes are thus identical, and so are the two
ordered paths through individual first entrance into `[1,H]` for `H≥5`.

From 400 and 401 the original traces up to their first common value are

    400,200,100,50,25,38,19,29,44,22,11,17,26,13,20,10,5,8
    401,602,301,452,226,113,170,85,128,64,32,16,8.

The original least common deadline is 17, with arrival clocks `(17,12)`.
Under the modification, the first arm reaches `2^L` at clock 17. The
largest power of two anywhere on the second path is 128, reached at
clock 8, since everything after 8 follows `4,2,1,2,…`. No state on the
first arm through 5 lies on that second path. Their new first common
value is therefore 128 at clocks `(L+10,8)`. At shell rank 8, both maps
select this pair as disjoint through 8. The modified pair misses the
deadline `12·8=96` and eventually meets. Varying `L` varies the map.
To place such a finite detour beyond all inputs in a specified finite
calculation, use the `a` above and send it to `2^L` for `L>2j−1`.
The powers of two then reach its genuine successor `2^(2j−1)`, with the
same component preservation and pointwise stopped paths for `H≥a`.
