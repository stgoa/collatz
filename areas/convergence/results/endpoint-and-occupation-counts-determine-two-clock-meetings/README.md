---
id: endpoint-and-occupation-counts-determine-two-clock-meetings
kind: result
title: One-arm endpoint and occupation counts determine a two-clock meeting probability
status: written
claim: >
  For two independent draws from a common starting law of a deterministic map,
  the full finite-deadline meeting probability is given exactly by the distribution
  of one arm's endpoint, its visited-site probabilities and a correction involving
  cyclic endpoints. On high positive shortcut 3x+1 starts in the basin of 1, stopping
  at first 1 preserves the entire visited set and removes the correction. On actual
  power-width windows the two first-1 times alone can give different meeting verdicts.
authors:
  - Codex research team (GPT-6, directed by Santiago Armstrong)
created: 2026-12-01
depends_on: [ordinary-power-width-pairs-test-adjacent-survival]
assumes: []
certificates: [check_endpoint_occupation.py]
evidence: [check_endpoint_occupation.json, explore_root_clock_predictions.cpp, explore_root_clock_predictions.py, explore_root_clock_predictions.json]
tags: [convergence, coalescence, shortcut, adjacent-orbits, finite-computation]
---

# One-arm endpoint and occupation counts determine a two-clock meeting probability

For a deterministic map T on a countable space, draw X,Y independently from the same probability measure µ. Let L≥0 be an integer. A genuine meeting by L means T^i(X)=T^j(Y) for some 0≤i,j≤L. Write b for its miss probability. For a single start X put E=T^L(X) and S={T^i(X):0≤i≤L}. Define

    q_v = P(E=v),    a_v = P(v∈S),    J_vw = P(E=v and w∈S).

Each a_v records whether the arm visited v at least once. Multiplicity of visits is irrelevant. All three distributions refer to one draw under µ.

## Exact identity

    1−b = 2 Σ_v q_v a_v − Σ_v q_v² − Σ_(v≠w) J_vw J_wv.                (1)

A positive summand in the last term requires v,w on the same directed cycle of length at most 2L. The formula also holds for paths stopped at a start-dependent finite time no greater than L, using the resulting endpoints and visited sets on both sides.

Indeed, advance any meeting witness by the smaller of the two remaining time budgets. At least one endpoint lies on the other trace. Conversely either endpoint membership is a meeting. Each membership event has probability Σ_v q_v a_v. Both hold with endpoints v,w precisely when the first draw ends at v after visiting w and the second ends at w after visiting v. Independence gives J_vw J_wv. At v=w this equals q_v². For distinct endpoints these two visits give paths v→w and w→v of positive lengths at most L, proving the cycle assertion. The sums are finite or absolutely convergent by their event interpretations.

For the positive shortcut T(2u)=u, T(2u+1)=3u+2, any start x>2 whose orbit reaches 1 has already visited 2 before its first 1. All its subsequent states are 1 and 2. Stopping at first 1 or L, whichever comes first, therefore preserves S exactly. On this basin every stopped path is simple and follows the directed tree toward 1. With µ supported on such high starts, use the stopped endpoint to obtain

    1−b = Σ_v q_v(2a_v−q_v).                                             (2)

In particular a physical window consisting entirely of such starts has an exact meeting probability from two one-arm marginals. The more general formula (1) works on any unclassified window. A fixed cycle can contribute to (1) even when every pair in the window meets.

For the [ordinary power-width experiment](../ordinary-power-width-pairs-test-adjacent-survival/README.md), µ is uniform on one interval [n,n+W). Apply (1) **conditional on n**, then average the resulting b over the dyadic shell of n. Multiplying endpoint and occupation probabilities that were first averaged over different windows would change the experiment. Any upper bound for this exact ordinary miss expression transfers with the rate and hypotheses of the cited comparison. The identity itself assumes no convergence or probability estimate for positive Collatz orbits.

## Which information a root clock loses

In the positive 1-basin, suppose the later of the two first-1 clocks is τ_x>L+1, with τ_y≤τ_x. Put z=T^L(x). A meeting by L occurs exactly when y ever visits z. Indeed z is still more than one step from 1. Any meeting through L on x is before x's visits to 2 and 1 and so before y's visits to that cycle. From a meeting the remaining first-1 clocks of the two arms agree. Advancing the x-arm to L then advances y to L−τ_x+τ_y≤L and hits z. Conversely any visit of y to z has precisely that clock and yields a true meeting. Thus the tested site is the actual residual state of the slower arm.

For a concrete failure of a clocks-only rule take rank k=14, deadline L=168, and the window of 128 starts beginning at x=23,529. This same x has first-1 time 178 and T^168(x)=35. Two candidate partners to its right both have first-1 time 21. They give different true decisions.

| Partner | First common state | Clocks from x and partner | Meets by 168 |
|---:|---:|---:|:---|
| 23,552 | 92 | 165, 8 | Yes |
| 23,616 | 20 | 172, 15 | No |

The [certificate](check_endpoint_occupation.py) also exhausts all rank-14 anchors and ordered offsets with exactly one arm still short of 1 at the deadline. Among 744,284 such trials, 180,650 miss. Group the trials by their two root clocks and the side of the slower start. Summing the smaller of the two verdict counts in each group gives exactly **456 unavoidable errors** for the best rule using those features on this finite population. Even when the rule also sees the anchor and the identity of the slow start, its minimum is **278**. This calculation permits a different prediction in every group. It makes no asymptotic classification claim. [Certificate receipt](check_endpoint_occupation.json)

## Complete finite populations

For k=8 the certificate exhausts every anchor in [2^k,2^(k+1)) and every ordered offset pair below 2^floor(k/2), on the positive shortcut and on T_d(x)=(3x+d)/2 at odd x for d=5,7,13,61 with the same even rule. The integer counts from (1) agree with direct trace intersection at every anchor. For the positive-map population it checks that stopping at 1 preserves all those verdicts. For a separate cyclic control draw uniformly from {1,4,2} on the actual 3x+5 cycle 1→4→2→1. At L=2 all nine ordered pairs meet, and the distinct-endpoint correction counts six of them.

The optional [root-clock diagnostic](explore_root_clock_predictions.py) uses the [native first-cycle and meeting queries](../ordinary-power-width-pairs-test-adjacent-survival/explore_ordinary_pair_misses.cpp). Here the root of each verified periodic component is the least site on its cycle, which may differ from the least site on a given arm. The cutoff is exactly 12k on both native clocks and each ordered offset pair has its actual anchor multiplicity. Among the positive rank-26 trials, 2,475,511,045,908 of the 2,476,019,048,142 genuine misses had exactly one arm still short of 1, with 508,002,234 misses involving two slow arms. Of all 4,405,776,830,501 ordered trials with at least one slow arm, only those 2,476,019,048,142 missed. The receipt also keeps the remaining root time in dyadic ranges and reports the clock-only classification error within each complete population. At this rank even a rule trained on the two exact first-root times and side makes at least 611,295,777,544 errors among the 4,401,256,915,018 one-slow trials. Different components are excluded from this diagnostic and counted separately in the underlying census. [Exploration receipt](explore_root_clock_predictions.json)

Run the certificate with Python 3.10 or later, optionally with `-O`. Running the diagnostic driver invokes a C++17 compiler (Clang or GCC) and writes its own compact receipt. The proofs of (1) and (2) are elementary. Novelty of the abstract identity is undetermined.
