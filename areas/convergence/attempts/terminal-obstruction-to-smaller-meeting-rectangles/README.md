---
id: terminal-obstruction-to-smaller-meeting-rectangles
kind: attempt
title: A late-window miss with no smaller adjacent pair covering its clock comparisons
status: written
claim: >
  For the positive raw 3x+1 shortcut, the adjacent pair starting at 26623 has
  disjoint traces on [14,168]. No adjacent pair from a smaller binary shell can
  represent it by two possibly exchanged arm alignments and cover every pair of
  child clocks in [d,12d] by a common forward shift. One parent terminal state
  occurs on no eligible child's tail at or after 12d. All four 3x+D controls
  have positive-density families of permanently disjoint parents admitting
  such representations.
authors:
  - Codex research team (GPT-6, directed by Santiago Armstrong)
created: 2026-11-30
depends_on: [summable-defect-intershell-meeting-inequality]
certificates: [check_fork_terminal.py]
evidence: [check_fork_terminal.json]
tags: [convergence, adjacent-orbits, coalescence, counterexample]
---

# A late-window miss with no smaller adjacent pair covering its clock comparisons

## Idea

Let `T(x)=x/2` on even positive integers and `T(x)=(3x+1)/2` on odd
ones. In the binary shell `I_k=[2^k,2^(k+1))`, let `F_k` consist of
lower seeds `n` for which the two sets of states from `n,n+1` at clocks
`k,...,12k` are disjoint. Use independent clocks on the two arms and
include both endpoints. The [intershell estimate](../../results/summable-defect-intershell-meeting-inequality.md)
allows exceptional parents. We tested whether every `n∈F_k` admits a
smaller adjacent representative if the two alignments may use different clocks.

## What happened

Take a proposed child `w∈I_d` with `0≤d<k`. Number the parent arms 0
and 1; order the child arms `w,w+1` to match, allowing exchange.
Put `B=12k`. On arm `a`, suppose the parent state at time
`i_a∈[k,B]` equals its matched child state at `j_a≥0`. Advancing
together gives the child interval `[j_a,U_a]`, where `U_a=j_a+B−i_a`.

For any `r_0,r_1∈[d,12d]` we want a common integer shift `s≥0` such
that `r_a+s∈[j_a,U_a]` on both arms. The necessary and sufficient conditions
for covering this entire rectangle of child clocks are

    U_0 ≥ 12d,         U_1 ≥ 12d,
    U_0 − j_1 ≥ 11d,   U_1 − j_0 ≥ 11d.

Indeed the lower bound on `s` is `max(0,j_0−r_0,j_1−r_1)` and the
upper bound is `min(U_0−r_0,U_1−r_1)`. Comparing them for every
coordinate gives the displayed inequalities; `j_a≤U_a` already holds.
Any equality of the child states at `r_0,r_1` would survive its common
shift, giving a meeting inside the parent windows. Thus `n∈F_k` and a
covering representation imply `w∈F_d`.

## Why it fails

The parent starting at **26,623**, in shell 14, has disjoint traces on
`[14,168]`. Its terminal states are 3,077 and 1. A covering alignment
would place 3,077 on one child arm at time `U_a≥12d`.

The [certificate](check_fork_terminal.py) checks all 16,383 lower seeds
in shells 0 through 13. Exactly 21 are in their respective `F_d`. For
each such child it traces both arms from their states at clock `12d`
through their first repeat. The resulting union contains 23 states and
omits 3,077. All repeated states belong to the verified cycle through 1
and 2 on these finite orbits. Both arm orders are covered by the union.
[Exact receipt](check_fork_terminal.json)

This excludes a representative for this one parent. It leaves open the
size and summability of the exceptional set across large shells.

## What survives

The terminal test provides a necessary condition for the proposed search.
The rectangle conditions also distinguish existence of a representative
from actual progress towards a meeting. Each raw control `T_D`, with odd
step `(3x+D)/2` and the same even step, has a positive-density family of
permanently disjoint pairs with a covering representative. Divisibility
by `D` is preserved in both directions for the four values below.

* For `D=2^a−3` with `a=3,4,6` (respectively `D=5,13,61`), take
  `u=23+32q`, `n=2^a D u` and `w=3D u`, with `q≥0`. After
  `a` parent steps the states are `D u` and `3D u+1=w+1`.
  The original shortcut paths from 23 and 69 both reach 20 at clock five,
  with three and two odd steps respectively. On adding `32q` and
  `96q` to their starting states, the five parity bits stay fixed
  and both endpoints increase by `27q`. Since `T_D(Dx)=D T(x)`,
  the two armwise matches hold at all parent clocks at least `a+5`,
  with child clock smaller by `a`. The child shell
  `d∈{k−a+1,k−a+2}` satisfies `d<k` and `12d≤12k−a`.
  Choose `i_0=i_1=k` and both child clocks `k−a` for large `k`.
  The two cross differences are `11k`. On both pairs exactly one
  starting value is divisible by `D`. These parents form one
  progression of modulus `2^(a+5)D`.

* For `D=7`, take `u=2+8q`, `n=1792u+20`, `w=567u+20`, with
  `q≥0`. Traversing `20→10→5→11→20` twice has four odd inputs,
  so `T_7^8(n)=w`. The other parent state is
  `T_7^8(n+1)=7(81u+2)`, since `T^8(3)=2` with four odd inputs,
  and `w+1=7(81u+3)`. As `81u+2≡4 mod 8`, the two unscaled
  adjacent paths meet at clock three. The paths from 4 and 5 reach
  2 with one odd input each, and adding a multiple of 8 preserves
  their three parities. Thus at parent clock `k≥11` both arms match
  at child clock `k−8`. For large `n` we have `n/4<w<n/2`, so
  `d<k`, `12d≤12k−8`, and the two cross differences are `11k`.
  Exactly one member of each pair is divisible by 7. The parents
  form one progression of modulus 14,336.

These controls concern existence of a representation. A bound on the
mass carried by child failures after the available extra clocks is a
separate quantitative question. Novelty undetermined.
