---
id: local-reversal-of-adjacent-meeting-failures
kind: result
title: Adjacent pairs that miss can be paired locally with their exact reversals
status: written
claim: >
  For positive 3x+1 shortcut starts n,n+1 in a complete shell of index k, consider
  the pairs whose two traces are disjoint on [k,12k]. They can be matched in
  disjoint pairs of starts separated by O(sqrt(k) log²(2+k)), with the two time-k
  endpoints and preceding odd counts exchanged exactly. The unpaired fraction
  of the whole shell is summable in k. The ordered time-k record law on missed
  pairs differs from its reversal by O(k^(−1−η)) in unconditioned mass for some η>0.
authors:
  - Codex research team (GPT-6, directed by Santiago Armstrong)
created: 2026-11-30
depends_on: [finite-mean-first-triple-merger]
assumes: [leen-2026-synchronization-rates, leen-2026-late-synchronization]
tags: [coalescence, shortcut, adjacent-orbits, summability, orientation]
---

# Adjacent pairs that miss can be paired locally with their exact reversals

## Statement

Let `T` halve an even positive integer and send an odd `v` to `(3v+1)/2`. Write `X(v)=(T^k(v),o_k(v))`, where `o_k` counts odd inputs in the first `k` steps. A start `n` belongs to `F_k` if the traces of `n,n+1` have no common value at any two times from `k` through `12k` inclusive. Set `I_k=[2^k,2^(k+1))∩ℤ`. All error fractions below are normalized by the full shell size `2^k`.

There are absolute `p>1` and `C` such that for every dyadic integer `2≤H≤2^k` the starts in `F_k∩I_k` admit a disjoint matching. Each matched pair `n,m` satisfies

```
0<|m−n|<H,             X(n)=X(m+1),        X(n+1)=X(m).
```

At most the following fraction of the shell remains unmatched:

```
C [ k^(−p) + sqrt(log(2+H))/(H sqrt(k)) + H/2^k ].
```

Taking `H` to be the next power of two above `sqrt(k) log²(2+k)` makes these fractions summable. Increasing `H` instead to order `k^(p+1)` shows that the subprobability law of `(X(n),X(n+1))` restricted to `F_k` differs from its swapped law by `O(k^(−p))` in total variation. All post-`k` records agree in exchanged order on matched pairs. For example, the set of smaller shell indices admitting a child whose two paths embed into the two parent traces after `k` is identical whenever the criterion permits exchanging the parent arms.

## Proof

**Three translates at growing separation.** For three fixed integer translates of one uniform binary root, let `σ` be the first counted merger of any two, started with count zero. If the translates span an interval of diameter `D≥1`, then

```
E σ^p ≤ C (1+log(2+D))^p.
```

Here and below `log` denotes the natural logarithm. We give the dependence on `D` because the constant for a bounded initial normalized offset in the [affine triple theorem](finite-mean-first-triple-merger/README.md) cannot simply be used at a growing offset. Choose a fixed `0<α<1`, and reveal the first `B=ceil(C₀ log(2+D))` bits for sufficiently large `C₀`. In the formula `T^B(v)=3^a v/2^B+b`, each marginal odd count `a` is binomial `(B,1/2)`. The nonnegative intercept obeys the recursion `b'=(3^e b+e)/2` with the next marginal parity `e` fair given the prefix. Hence `E b^α` is uniformly bounded by the geometric recursion with factor `ρ=(1+3^α)/2^(1+α)<1`, by strict concavity. For starts with shifts `c_i,c_j` in increasing order of their revealed counts `a_i≤a_j`, the signed canonical offset divided by `3^(a_j−a_i)` is

```
U = 3^(a_i)(c_j−c_i)/2^B + b_j/3^(a_j−a_i) − b_i.
```

Consequently `E max_pairs |U|^α≤C(1+D^α ρ^B)≤C`. Bounding selected arms by the sum over the three original arms justifies this calculation after sorting. The count span `h=max a_i−min a_i` satisfies `E(1+h)^r≤C_r(1+B)^(r/2)` for each fixed `r>0`, by the binomial tail for each of the three counts.

Given this prefix the common remaining binary coordinate is fresh. We record how the linked triple proof averages over its random entrance states. For each pair the conditional raw-offset `α`-moment at first return to equal counts is at most `|U|^α+C`. At a zero-gap start the offset already has absolute value `|U|`. From this entry the scalar boundary rewards and exponential departure estimate are linear in one plus its `α`-power. Averaging first gives a uniformly bounded exponential moment for each pair's departure count, and a uniformly bounded expectation for the sum of raw-return `α`-powers. Thus the number `J` of later strict sectors and the time spent at count ties have bounded moments of every fixed order by the logarithmic coast estimate in the triple proof. These are unconditional estimates. [Raw-return and boundary rewards](../../../sources/leen-2026-synchronization-rates.md) · [Exponential departure estimate](../../../sources/leen-2026-late-synchronization.md)

For clarity, let `σ'` be the first merger from the revealed state, `u_N=E min(σ',N)` and `G_N` one plus the maximum pair gap before that stop, including the stop. The squared martingale maximal estimate in the triple proof now gives `E G_N²≤C(1+B+u_N)`, since `E h²≤CB`. Its initial strict sector has mean at most `C E(1+h)^2`. The sum of later conditional sector costs has bound `C E[J(1+G_N)^(3/2)]`. Hölder gives `u_N≤C(1+B)+C(1+B+u_N)^(3/4)`. Absorption of the sublinear power and monotone convergence give `E G²≤C(1+B)` up to the full merger.

Use the same intermediate exponents as in the triple proof. For some `p₁>1` the initial sector has `p₁`-moment at most `C E(1+h)^(2p₁)≤C(1+B)^p₁`; the sum of later sector `p₁`-moments is at most `C E[J(1+G)^b]≤C(1+B)^(b/2)` for fixed `b<2`. With `p=(1+p₁)/2`, the deterministic inequality for a sum of `J+1` durations and Hölder with exponents `p₁/p` and its conjugate bound the `p`-moment of total sector time by `C(1+B)^p`. Adding tie time and the initial `B` steps proves the displayed estimate. No independence between `h` and the offsets has been assumed.

For uniform `n∈I_k` the chance that three specified translates of diameter `D` still have three distinct counted labels after `k` steps is therefore at most `C((1+log(2+D))/k)^p` by Markov's inequality. This event depends only on the `k` input bits: on each residue cylinder equal counts give equal slopes, so endpoint equality at equal counts is constant there. The bound applies to the actual integer labels on the entire shell, including translated inputs beyond the upper endpoint.

**Cancellation within a block of edges.** A symmetric mark on two labels records whether their future state sets for the next `11k` steps are disjoint. The mark is zero on the diagonal. In the real vector space with one coordinate per unordered pair of different labels, let `v(x,y)` be zero for an unmarked pair, and plus or minus the corresponding unit vector for a marked pair, using any fixed total ordering of the labels to assign opposite signs to the two orientations. In a consecutive block of `H` edges the minimum number of unpaired marked edges is exactly the `ℓ¹` norm of the sum of their vectors: pair as many opposite copies in each coordinate as the two counts allow.

Bisect the block recursively into two equal subintervals. At an interval with left, middle and right labels `x,y,z`, the sum of its two chord vectors minus its own chord vector is `v(x,y)+v(y,z)−v(x,z)`. It vanishes if any two labels coincide. Its norm is at most three otherwise. Telescoping over the tree bounds the unpaired count by the indicator of a marked root chord plus three times the number of three-label splits. Every pairing stays inside the block.

Choose the origin of the blocks uniformly modulo `H` and retain blocks lying entirely in the shell of edge starts. The two incomplete end blocks cost fewer than `2H` edges. For length `2j` with dyadic `j<H`, any fixed integer starts such a node with probability at most `1/(2j)` over the grid origin. Its labels have translates `0,j,2j`. Summing over origins and shell starts, the expected fraction charged at this level is at most `C(1+log(2+2j))^p/(j k^p)`. The sum over dyadic `j` is `O(k^(−p))`. Each fixed integer starts a retained root with probability at most `1/H`. A marked root between starts at distance `H` requires counted nonmerger through `k`, of shell probability at most `C sqrt(log(2+H)/k)` by Leen's uniform signed-translate bound. Thus the expected unmatched fraction has the asserted bound. Some grid origin attains it. Swapping the two vertices of every matched pair of starts gives the total-variation corollary. [Leen's uniform translate bound](../../../sources/leen-2026-synchronization-rates.md)

## Scope

The same cancellation applies to any symmetric, diagonal-vanishing mark on the two time-`k` labels; exact matching then also preserves every symmetric selection depending on their futures. The estimate controls orientation. Any number of locally reversed pairs can remain in `F_k`, and their total mass can exceed the unmatched error. A bound on the total probability of missing through `12k` remains open. The scalar and triple estimates use `3x+1` and give no assertion for `3x+d` at `d=5,7,13,61`. Novelty undetermined.
