---
id: first-uncounted-meetings-track-the-later-entrance
kind: result
title: First uncounted meetings track the later entrance below a polynomial height
status: written
claim: >
  On positive shortcut 3x+1 adjacent dyadic-shell survivors, consider finite earliest
  asynchronous meeting deadlines attained by a witness with unequal times or odd counts.
  At each coordinatewise minimal such meeting the two arrival clocks track their own
  first entrances below a fixed polynomial height to within logarithmically many steps,
  outside conditional probability tending to zero. The first meeting deadlines have
  positive mass on either side of the drift clock on the
  square-root scale, diffuse subsequential distributions, and a power-small probability
  in every shorter power-scale window, uniformly in its center. At every fixed linear
  deadline above drift, finite misses have conditional probability tending to zero.
authors:
  - Codex research team (GPT-6, directed by Santiago Armstrong)
depends_on: [both-surviving-arms-reach-small-values, one-surviving-arm-reaches-small-values, subdiffusive-windows-for-adjacent-meeting-deadlines, surviving-adjacent-orbits-visit-one-prescribed-target]
assumes: [bugeaud-2022-two-logarithms, leen-2026-brownian-collatz-orbits, weaver-2026-first-landing-power-bounds]
created: 2026-12-01
evidence: [explore_first_meeting_clocks.py, explore_first_meeting_clocks.json]
tags: [convergence, shortcut, coalescence, first-passage, conditioning]
---

# First uncounted meetings track the later entrance below a polynomial height

## Statement

Use the positive shortcut map `T(2x)=x`, `T(2x+1)=3x+2`. Choose n uniformly on `[2^k,2^(k+1))∩ℕ`, set `v₀=n`, `v₁=n+1`, and let M be the least `max(i,j)` over all nonnegative clocks with `T^i(v₀)=T^j(v₁)`. Set `M=∞` if the paths never meet. Write `P_A` for probability conditional on `A={M>k}`. A counted witness has `i=j` and equal accumulated odd-input counts. Let E be the event that M is finite and **some witness attaining M is uncounted**. This allows a tie among minimizing witnesses. A pair which meets but never has a counted witness belongs to E.

Put `γ=2 ln(2)/ln(4/3)` and `X=(M−γk)/√k`. The following statements concern true integer first meeting deadlines.

1. Fix a sufficiently large absolute b and let t_i be the first clock with `T^(t_i)(v_i)≤floor(k^b)`, assigning infinity to a failed crossing. Call a contact `(i,j)` coordinatewise minimal if there is no different contact `(i′,j′)` with `i′≤i` and `j′≤j`. On E there exists a coordinatewise minimal uncounted contact attaining M. For a fixed C, outside `P_A`-mass tending to zero on E, the two entrance clocks are finite and **every** such contact satisfies `|i−t₀|+|j−t₁|≤C log k`. In particular, `|M−max(t₀,t₁)|≤C log k` there.
2. For every fixed `H>0` there exist `B>H` and `p>0` such that for all sufficiently large k, each of `E∩{−B≤X≤−H}` and `E∩{H≤X≤B}` has `P_A`-mass at least p. In particular, at any deadline `floor(γk+x√k)` with fixed real x both a genuine meeting and a genuine miss have conditional probabilities bounded away from zero.
3. For `0≤β<1/2` and fixed `L>0`, there is `δ>0` such that uniformly over all finite real centers t,

       P_A(E and |M−t|≤L k^β) = O(k^(−δ)).

   The bound also holds for a prescribed center `t=t_k(y₀,y₁)` computed from the two first landing sites at or below `R=floor(k^ε)`, for any fixed `0<ε<1/2−β`.
4. The measures `μ_k(J)=P_A(E and X∈J)` are tight on the real line. Every subsequential weak limit μ obeys `μ(S)≤C G(S)^η` on Borel sets, where G is a fixed centered Gaussian law of variance `2(ln 3)² ln(2)/(ln(4/3))³`, and `C,η>0` are independent of the limit. Thus these nonzero limiting measures have no atoms. Their corresponding distribution functions differ uniformly by `o(1)` from those of `(max(t₀,t₁)−γk)/√k` restricted to the **same uncounted event E**. Division by `P_A(E)` gives corresponding conclusions conditional on E, since statement 2 provides a uniform positive denominator. No unique limiting distribution is asserted.

For **all** finite meetings, including those whose only minimizing witnesses are counted, `P_A(M<∞ and M>γk+h(k)√k)→0` if `h(k)→∞`. In particular, at each fixed `C′>γ`, `P_A(M>floor(C′k))=P_A(M=∞)+o(1)`. These clocks have the same limiting difference from permanent separation as the `12k` deadline, even when that permanent-separation probability varies with k.

There is a uniformly positive drop in the actual miss probability across the drift clock. For any `h(k)→∞`, the difference between the miss probabilities at `γk−h(k)√k` and `γk+h(k)√k` is at least `P_A(E)−o(1)` by tightness. One may take `h(k)=o(√k)`, so the two deadlines have the same limiting coefficient γ when divided by k.

## Proof

### An unequal meeting requires a low state

For `i,j≤12k`, multiply the shortcut factors up to a contact. If both paths stayed above H through their respective arrival clocks, subtracting their two logarithmic identities gives

    |a ln 3 − d ln 2| ≤ ln(1+1/n) + 4k/H,

where a is the difference of the odd counts, and `d=i−j`. For an uncounted witness `(a,d)≠(0,0)`. Unique factorization and the lower bound for logarithms of the fixed algebraic numbers 2,3 give a lower bound `(12k)^(−K)` for some absolute K at all large k. A zero coefficient causes no difficulty. Choosing `H=floor(k^b)` with `b>K+2` forces one participating arm to have crossed H no later than its witness clock. This is the deterministic polynomial-height argument for early adjacent meetings. [Lower bound for two logarithms](../../../../sources/bugeaud-2022-two-logarithms.md)

### Moving a witness to the two small landings

Choose `2≤R≤H`. Write λ_i for the first entrance at or below R, y_i for its site, and `O_R=⋃_(y≤R) Orb(y)` for the union of the complete forward orbits. On a common good event the following hold on both arms:

    k < t_i ≤ λ_i ≤ t_i+C₀ log k,    t_i=γk+O_b(√(k log k)),
    every state before t_i is outside O_R.

For fixed R the conditional cost is at most `e(R)+o_k(1)` with `e(R)→0` as R grows. For `R=floor(k^ε)`, the cost is `O(k^(−δ₀))` for a positive δ₀ by increasing b if necessary. Here C₀ is uniform in R for fixed b. Indeed the certified stages between successive squared thresholds cost `O(log H)`, with conditional failure bounded by `C exp(C√log R) R^(−gη)+o(1)` for fixed R and with a power saving at polynomial R. The high first entrance estimates control t_i. Each complete orbit occupies `O(H^(1−s))` sites below H for some s>0, including any periodic tail. Thus `O_R` occupies `O(R H^(1−s))` sites there. The first-H landing estimate excludes those sites on both arms with the indicated cost for b sufficiently large. Forward invariance then excludes every earlier state from `O_R`. These bounds are the ordinary two-threshold, conditional marginal and orbit-avoidance estimates of the linked proofs. [Timed stages](../one-surviving-arm-reaches-small-values/README.md) · [Conditional marginal theorem](../both-surviving-arms-reach-small-values/README.md) · [Orbit avoidance](../subdiffusive-windows-for-adjacent-meeting-deadlines/README.md)

Let M_R be the least global deadline of a contact with both clocks at least λ_i on their own arms. If `E` holds and `M≤12k`, choose an uncounted minimizing witness. An arm has already crossed H. If its witness clock is before its R-entrance, advance both paths until this arm reaches R, using at most C₀ log k more steps. The common value is now at most R, so the other arm too has crossed R. If the witness clock on this arm already follows its R-entrance, the common state belongs to `O_R`. The other arm has therefore crossed H and needs at most C₀ log k more steps to enter R if it has not already done so. Advancing both by that amount gives

    max(t₀,t₁) ≤ max(λ₀,λ₁) ≤ M_R ≤ M+C₀ log k.                          (1)

Conversely, for fixed R let D_R be the largest **finite** M(x,y) among x,y≤R, now using local clocks from x,y. It is a finite constant without any assertion about disjoint pairs in that finite box. Every pair with a finite meeting still has meeting suffixes after any two finite starting clocks. Consequently on the good event,

    M ≤ M_R ≤ max(λ₀,λ₁)+D_R ≤ max(t₀,t₁)+C₀ log k+D_R                  (2)

for **every** pair with `M<∞`. For fixed R the right side is below 12k eventually and `D_R≤log k` eventually. Thus (1) applies wherever E holds on this good event.

For the two individual arrival clocks, reduce an uncounted minimizing contact coordinatewise until it is minimal. Its deadline still equals M. A counted contact at that deadline would have coordinates `(M,M)`, so it cannot strictly dominate the original contact. The resulting contact is uncounted. Fix any such minimal contact and denote its coordinates by `s₀,s₁`. The proof of (1) advanced it at most `C₀ log k` steps until both paths were past their own R-entrances. Hence `s_i≥λ_i−C₀ log k` separately. Whenever `s_i≤λ_i` the matching upper bound is immediate.

If both arrivals follow their R-entrances, the local pair `(s₀−λ₀,s₁−λ₁)` is coordinatewise minimal for the two low sites. For two fixed sites there are finitely many such pairs: ordering them by their distinct first coordinates forces their second coordinates to decrease strictly. Their two coordinates thus have a finite common upper bound over all pairs of sites at most R. In the remaining case, let one arm have already visited a low site y by its arrival at the common state w. The other arm still has a visit to a site z at most R ahead of it. Consequently w lies on a trajectory segment from y to z with both endpoints at most R. For fixed R the set of all such states is finite. Each of the finitely many starting sites y either has a last return to `[1,R]`, or repeats a low site and has a finite orbit. Minimality makes the first arm's arrival its first visit to w, so the elapsed time from y to w is bounded by a constant depending only on R. Together these cases give `s_i≤λ_i+O_R(1)` for each arm, uniformly over all the indicated minimal contacts. Since `λ_i−t_i≤C₀ log k`, first letting k grow and then R grow proves statement 1 with a fixed C. It also gives `|(s₀−s₁)−(t₀−t₁)|≤C log k` on the same event.

### Gaussian domination and budgets above drift

For fixed R, Leen’s *Invariant sets* theorem with A equal to all integers gives the natural-density Gaussian first-entrance law for the shortcut clock λ to `[1,R]`, of total mass `h_R≤1` for those that enter. Subtract cumulative counts at the endpoints of a dyadic shell. Centering by γk and scaling by √k gives the law `h_R G` for this finite subprobability; the endpoint shift of n+1 changes mass by at most `2^(−k)`. For fixed R a pre-k visit has exponentially small shell mass, even after conditioning on A. Indeed at a visit by clock j≤k the inequality `T^j v≥2^(k−j)3^(o_j)` forces `j≥k−log₂R` and at most `log₃R` odd steps, a binomial prefix exception. Thus finite-clock tests for λ may be read from the true time-k state, adding k to the future clock. The conditional single-arm domination in the linked theorem raises its ordinary mass to a fixed positive power η, with an absolute multiplicative constant. [First-entrance Gaussian law](../../../../sources/leen-2026-brownian-collatz-orbits.md) · [Single-arm domination under A](../both-surviving-arms-reach-small-values/README.md)

If M lies in an interval on E, inequalities (1)–(2) put `max(λ₀,λ₁)` in its enlargement by `C₀ log k+D_R` at either end. At fixed R this enlargement has vanishing normalized width. One arm realizes the maximum, so for a finite union S of bounded intervals the limit superior of `μ_k(S)` is at most `2C G(S)^η+e(R)`. The same argument on the two tails proves tightness after R tends to infinity, since the Gaussian tails vanish. On the upper tail (2) applies even without E, yielding the stated conclusion for all finite meetings. These arguments allow finite margin enlargement before passage to the limit, since the Gaussian gives zero mass to fixed endpoints. Approximate real open sets by increasing finite unions of intervals and then use outer regularity of G to obtain the asserted domination for all Borel sets in each weak limit. Statement 1 and tightness with atomless subsequential limits imply the uniform difference of the two weighted distribution functions in statement 4. Indeed replacing a clock by another within `C log k` changes an interval threshold only within a normalized window tending to zero, and tightness with atomless limits makes the maximal mass of such windows vanish.

### Positive first-meeting mass on both sides

Apply the prescribed-target result to z=1 and equal phase modulo two with separation and margin H+1. In its proof the two resulting subsets, one on each side of γk, have positive conditional mass bounded below, both arms reach 1 in the prescribed windows, and no pair ever has a counted merger. Thus both subsets lie in E. For fixed R take enough of this mass on the preceding good event by choosing `e(R)` small. From an R-landing that eventually reaches 1, the additional clock to the first 1 is at most a finite constant depending on R, by maximizing over just those sites ≤R that reach 1. The first clock to 1 is therefore between λ_i and λ_i plus this constant on each selected arm. Equations (1)–(2) put M within `O_R(log k)` of the larger of the two first visits to 1. This is `o(√k)` and absorbs the spare unit in the prescribed margins, proving statement 2. [Positive joint first visits and permanent counted nonmerger](../surviving-adjacent-orbits-visit-one-prescribed-target/README.md)

On these subsets the two arrival clocks of every coordinatewise minimal minimizing contact differ by at least `H√k`. In fact write u₀,u₁ for the two first visits to 1. Minimality makes s₀,s₁ first visits to the common point w. Every w they can visit lies on both first-1 prefixes: after reaching 1 each path stays on `{1,2}`, and every starting value greater than two reaches 2 immediately before its first 1. Determinism then gives `u₀−s₀=u₁−s₁`, the first hitting time of 1 from w. Thus `s₀−s₁=u₀−u₁` exactly, despite permanent equality at equal clocks from the later visit to 1 onward.

### A power bound for shorter windows

Now use polynomial `R=floor(k^ε)` and choose b as above. No bound on D_R is needed here. For `M≤12k` on E, (1) puts M_R within C₀ log k of M outside `O(k^(−δ₀))`. After the two small landings, each pair of sites has at most two undominated contact-clock pairs: paths share a first vertex before cycling, or their two entrance vertices on a common cycle suffice. Thus a finite M_R equals some `λ_i+f(y_i)` with at most 2R choices of integer-valued f for that arm, allowing infinity. An arbitrary center depending on both landing sites can be subtracted inside f once the opposite site is specified. The one-arm small-window estimate in the linked proof bounds the probability after conditioning by a constant times

    (R (L k^β + C₀ log k + 1)/√k + k^(−D))^η + O(exp(−c k)),

for each arm and every fixed D>0. This has a power saving because `ε+β<1/2`. For encounters with `M>12k`, floor the prescribed center from below by `(γ+1)k`. Any window covering such an M is unaffected by this change for large k, and the already established arbitrary-late-center estimate applies. This proves statement 3 for the observable M on E. [Post-landing contact pairs and the one-arm window estimate](../subdiffusive-windows-for-adjacent-meeting-deadlines/README.md)

## Finite exploration

The [exploration](explore_first_meeting_clocks.py) inspects both arrival clocks and their odd counts at the actual minimizing deadline through `12k`, including ties. In the complete rank-16 shell, 35,071 of 40,295 survivors had a finite uncounted minimizing witness by `12k`. There were 13,155 early and 19,187 late deadlines, measured at least four steps from `floor(4.81884k)`. Among the qualifying pairs with both first visits to 1 recorded, the 10th, 50th and 90th percentiles of the later first visit minus M were 3, 6 and 46 steps. In the deterministic rank-1,024 sample, 160 of 292 survivors qualified, with 29 early deadlines and 116 late deadlines at a margin of 32 steps. The corresponding percentile gaps were 3, 6 and 60 steps. The receipt also compares M with the later entrance below `k²`; the proof chooses a sufficiently large exponent without assigning it the value two. The driver includes all four control maps. [Generated receipt](explore_first_meeting_clocks.json)

## Remarks

For the controls `3x+D`, D equal to 5, 7, 13 or 61, divisibility by D is invariant and opposite classes can never meet. The argument uses positive `3x+1` entrance laws and keeps permanent nonmeetings separate. It does not bound their conditional mass. Novelty undetermined.
