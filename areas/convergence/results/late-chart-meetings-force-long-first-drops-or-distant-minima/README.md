---
id: late-chart-meetings-force-long-first-drops-or-distant-minima
kind: result
title: Late meetings on the fixed progression force long first drops or distant orbit minima
status: written
claim: >
  For the positive 3x+1 shortcut, condition on both neighboring edges at a start
  88 modulo 128 in binary rank j missing on independent clocks through j. If the
  conditional mass of eventual meetings that miss through 12j exceeds every constant
  times (log j)^(-B) along a subsequence, some low starts have exceptionally long
  finite first drops or two distinct forward minima in one component have exceptionally
  long finite meeting delays. On the basin of 1 only the first alternative is possible.
  A finite weighted bound prices the candidate starting values on the actual conditioned law.
authors:
  - Codex research team (GPT-6, directed by Santiago Armstrong)
created: 2026-12-01
depends_on: [one-progression-tests-the-adjacent-meeting-rate, both-surviving-arms-reach-small-values, subdiffusive-windows-for-adjacent-meeting-deadlines]
assumes: [leen-2026-synchronization-rates, leen-2026-late-synchronization, shaik-2026-polylogarithmic-descent, weaver-2026-first-landing-power-bounds]
certificates: [check_record_drops.py]
evidence: [check_record_drops.json, explore_chart_minima.py, explore_chart_minima.cpp, explore_chart_minima.json]
tags: [convergence, shortcut, first-passage, adjacent-orbits, coalescence]
---

# Late meetings on the fixed progression force long first drops or distant orbit minima

Use the positive shortcut T(2v)=v, T(2v+1)=3v+2. Write M(x,y) for the least max(s,t) with T^s(x)=T^t(y), allowing time zero and taking infinity when the orbits are disjoint. Orbits are in the same component precisely when M is finite. Choose w uniformly from [2^j,2^(j+1)) with w≡88 modulo 128. Write P* for the law conditional on both neighboring edges of (w,w+1,w+2) having M>j. Let F mean both edges have M>12j. The two outer trajectories coincide at clock four. Write t_j for P*(F and the three orbits belong to one component), and t_j(1) for P*(F and the three orbits visit 1).

For a positive integer m write σ(m) for the first positive time T^t(m)<m, with value infinity if there is none. When σ(m) is finite let P↓(m) be the largest value from m through the step before that first drop. Fix a positive moment exponent a from (3) of the [conditioned two-arm landing theorem](../both-surviving-arms-reach-small-values/README.md).

## What a slow finite tail would force

For every B>0, if limsup (log j)^B t_j(1)=∞, there are starts m→∞ that visit 1, with finite first drops, for which

    log σ(m) / m^(a/B) → ∞.                                             (1)

Their pre-drop peaks satisfy P↓(m)≥c σ(m)^(1/θ) for some absolute 0<θ<1. In particular, any bound log(2+σ(m))=O(m^(a/B)) restricted to the starts m>1 that actually visit 1 implies t_j(1)=O((log j)^(−B)).

If instead limsup (log j)^B t_j=∞ over all finite meetings, then either (1) holds on starts with a finite first drop, or there are distinct z,z′ in the same component with σ(z)=σ(z′)=∞, max(z,z′)→∞ and

    log M(z,z′) / max(z,z′)^(a/B) → ∞.                                 (2)

The second alternative concerns the minimum of each individual **forward** orbit. Two starts in the same component can have different forward minima before their paths join. On any fixed finite list of periodic components, z and z′ are bounded by the largest cycle minimum on the list. Their finite meeting times then range over a fixed finite set, so only the long first-drop alternative can persist there. Permanently disjoint arms contribute to neither t_j nor t_j(1).

## Strict records after first entrance

Use w and w+1 as the two arms. Their ordinary rank-j edge survives through j whenever the double survival occurs. Fixing the progression costs 128 in the ordinary shell probability. Its early double-survival probability within the progression and the ordinary early single-edge survival probability are both asymptotic to κ/√j, κ>0. Thus the conditional probability of an event of the two arms is at most a fixed constant times its probability on ordinary early survivors. [Progression normalization](../one-progression-tests-the-adjacent-meeting-rate/README.md)

By the cited moment bound, for any integer R≥2, except on P*-mass ≤C₀ R^(−a), each arm has visited [1,R] by clock 6j. On this event let y_i be its **first** such site and z_i the minimum over the entire forward orbit of y_i. The well-ordering of the positive integers gives a finite first visit to z_i even on an unbounded orbit.

Starting at y_i, successive strict record values form a decreasing list ending at z_i. The time from y_i to z_i is the sum of the finite σ(m) over its nonterminal records m. There are at most R−1 such m. Each is also the **first** site in [1,m] on the original arm. The same first-entrance identity holds for z_i, including the case z_i=y_i.

If either arm spends more than 2j steps getting from y_i to z_i, some such m has σ(m)>2j/R. Otherwise both z_i are reached by 8j. On F, a meeting M(z₀,z₁)≤4j would then put a true meeting of the left edge within both budgets 12j. Thus on a finite late meeting the z_i are distinct, each has infinite first-drop time, and 4j<M(z₀,z₁)<∞. On the basin of 1 both z_i equal 1, leaving only the slow first drop.

Take ranks where (log j)^B t tends to infinity, using t=t_j(1) or t=t_j respectively. Set R=max(2,ceil((2C₀/t)^(1/a))). The exceptional mass is at most t/2, so an actual late meeting supplies one of the alternatives. Moreover R^(a/B)=o(log j) and log(2j/R)=(1−o(1))log j. A slow m≤R therefore gives (1). A slow pair z,z′≤R similarly gives (2). At least one alternative occurs on an infinite subsequence, and bounded starts or pairs cannot realize diverging finite times. The σ(m) sites before a finite first drop are distinct, since a repetition would prevent the drop. The [single-orbit sparsity bound](../subdiffusive-windows-for-adjacent-meeting-deadlines/README.md) counts at most C H^θ distinct sites in [1,H]. Take H=P↓(m) to obtain the peak bound. The same estimate bounds the number of strict records below R on one orbit by C R^θ. Consequently, if σ(m)≤K m^d for all m>1 that visit 1, with fixed K and d≥0, the time from any such first R-landing to 1 is at most C K R^(d+θ). Choosing R=floor(c j^(1/(d+θ))) with sufficiently small fixed c leaves at most 2j steps for this descent and gives t_j(1)=O(j^(−a/(d+θ))) by the all-R moment bound.

## A bound from finite tests

Fix ν with 0<ν<gη, where g and η are the positive exponents in (2) of the two-arm landing theorem. For all sufficiently large j and integers 2≤R≤j, the following sets need only bounded orbit segments.

- Let S contain m=2,…,R for which the trace through floor(2j/R) neither drops below m nor repeats a site.
- Form a graph on 1,…,R. Join distinct x,y if their [0,4j] traces are disjoint, neither trace drops below its own start, and at least one trace has no repetition. Two disjoint traces that both close onto cycles have disjoint entire futures.
- Give vertex m weight m^(−ν), write W(S) for the sum of these weights, and let V be the minimum total weight of a vertex cover of the graph. Isolated vertices require no payment.

Then, with constants independent of R and j,

    t_j(1) ≤ C₀ R^(−a) + Cν W(S),
    t_j    ≤ C₀ R^(−a) + Cν [W(S)+V].                                  (3)

Indeed the necessary finite first-drop site above belongs to S, and the necessary finite distant pair is an edge. Pay for either endpoint using the original first entrance to [1,m] landing *at m*. For m≥2 the two-arm landing theorem with cutoff m and singleton {m} bounds the conditional probability on ordinary survivors by C exp(C√log m)(1/m+m^(−g))^η ≤ Cν m^(−ν). Use the progression normalization above. For m=1 the bound is trivial. The union bound over S and a vertex cover proves (3); no independence of the landings is required. There is a second, single-site bound for all components. Choose H≥R so any one orbit contains at most 6j distinct values in [1,H]. One can always take H=6j. For all sufficiently large j one can take H=floor(c j^(1/θ)) with a sufficiently small absolute c>0 by the orbit-sparsity bound. Let U be the m≤R whose orbit exceeds H before dropping below m or repeating a value. This test terminates after at most H−m+1 steps because each site in [m,H] can be visited only once before the test decides. Then

    t_j ≤ C₀ R^(−a) + Cν min(W(S)+V, W(U)).                             (4)

After the two first R-landings, a finite late meeting requires M(y₀,y₁)>6j. Take a minimizing common state with its first visit on each arm. One of those visits is after 6j, so that path has 6j+1 distinct sites through 6j. It must exceed H. The least site m from its R-landing to just before its first exit above H is an original first landing at m. From m until the exit the path has no lower value or repetition, proving m∈U. Its cost is the same singleton bound. The finite tests may retain sites that never produce an actual late pair. No estimate of their total weight as j grows is assumed.

## Finite examples

The [certificate](check_record_drops.py) replays w=7,906,648 at rank 22. Both edges first meet at 20 at independent-clock deadline 285, after 12j=264. With the smallest R reached by both representative arms by 6j, namely 26,471, their first landings occur at clocks 18 and 116. Starting from 26,471 the first strict drop takes 72 steps, reaches a pre-drop peak of 5,501,708 and is followed eventually by a visit to 1. This example illustrates the deterministic decomposition at a cutoff above j; (3) uses R≤j.

At j=1,024 and R=64 the finite first-drop screen retains exactly 27, 31, 47 and 63, and the low-pair graph has no edges. At j=16,384 and R=256 both screens are empty. Taking H=6j, the single-site upper-exit screen U is empty in both cases, even though four first-drop candidates remain in the first. These are finite screens for low starts, without enumeration of the much larger shells at the indicated j.

For each of 3x+5, 3x+7, 3x+13 and 3x+61 the certificate also proves two distinct starting values are each their own entire forward minimum yet belong to the same component. Following each orbit to its first repeated site certifies both minima and the exact independent-clock meeting. The positive-map probability inputs to (1)–(4) are specific to 3x+1. [Finite receipt](check_record_drops.json)

## Complete progression check

The optional [exploration](explore_chart_minima.py) scans **every** w≡88 mod 128 on the integer shells j=20,24,26,28 for each d=1,5,7,13,61, with R=j⁴. All maps use T_d(2v)=v, T_d(2v+1)=3v+(3+d)/2 on the same raw starts (w,w+1,w+2). The two outer states coincide at clock four for this residue on 3x+1; each control scan follows all three of its own actual paths.

For each 12j double miss, classify each edge in this order. Distinct terminal cycles certify permanent separation. For a finite meeting, record a **late entry** if either first [1,R] visit is after 6j or absent. Otherwise record a **long descent** if either arm takes more than 2j additional steps after first entrance to reach its own global minimum. The remaining finite case has **different minima** reached within budget. Categories are retained as ordered left/right pairs.

| d | Starts at j=28 | Both edges miss by j | Both miss by 12j | Both edges permanently separated |
|---:|---:|---:|---:|---:|
| 1 | 2,097,152 | 1,246,415 | 383 | 0 |
| 5 | 2,097,152 | 2,097,152 | 1,211,775 | 1,211,599 |
| 7 | 2,097,152 | 2,097,152 | 300,869 | 299,594 |
| 13 | 2,097,152 | 2,097,152 | 1,135,302 | 1,134,986 |
| 61 | 2,097,152 | 2,097,152 | 136,162 | 135,645 |

At j=28 the positive map has 322 double misses with **late entry on both edges**, and 61 with **long descent on both edges**. All 383 eventually meet. The [complete receipt](explore_chart_minima.json) records the ordered categories and a first witness for each occupied cell, including control cases where just one edge is permanently separated.

Run `python3 -O areas/convergence/results/late-chart-meetings-force-long-first-drops-or-distant-minima/explore_chart_minima.py` from the repository root. It builds the [C++17 scan](explore_chart_minima.cpp) in a temporary directory and regenerates the receipt. Every path must repeat a site before the step limit and every shortcut update must fit its checked integer arithmetic. The least site on the repeated cycle identifies the component, and the least site on the whole path identifies the individual forward minimum. The minimum, over all shared sites, of the larger of the two first-arrival clocks gives the true meeting deadline. The independent Python implementation replays every reported witness with unbounded integer arithmetic and recomputes every cell on the complete j=20 shell. These additional finite counts are exploration, outside the per-change certificate.
