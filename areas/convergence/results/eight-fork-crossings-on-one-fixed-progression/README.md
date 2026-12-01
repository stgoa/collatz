---
id: eight-fork-crossings-on-one-fixed-progression
kind: result
title: Opposite visit-to-five histories on a fixed progression reach the survivor scale up to logarithms
status: written
claim: >
  For the positive 3x+1 shortcut and uniform u in the binary shell of rank j−7,
  the probability that 27u+19 and 27u+20 have different eventual visit-to-five
  indicators is O(1/√j) and has infinite limsup after multiplication by
  √j (log j)^B for some fixed finite B. On the original triple beginning at 128u+88, the two adjacent meeting deadlines are identical
  on this event. Every finite first common site is 8. Among genuine double
  survivors through j this gives the same logarithmic lower scale for the
  combined fraction of opposite-tag first meetings at 8 by 12j and
  opposite-tag double misses through 12j.
authors:
  - Codex research team (GPT-6, directed by Santiago Armstrong)
created: 2026-12-01
depends_on: [logarithmic-saving-on-adjacent-survivors-forces-convergence, pure-tripling-replacement-for-adjacent-survivors]
assumes: [lean-assurance-lab-2026-affine-branch-separation, leen-2026-synchronization-rates]
certificates: [check_eight_fork.py]
evidence: [check_eight_fork.json]
tags: [convergence, shortcut, adjacent-orbits, coalescence, first-passage]
---

# Opposite visit-to-five histories on a fixed progression reach the survivor scale up to logarithms

Use the positive shortcut map T(2v)=v and T(2v+1)=3v+2, with the cycle 1→2→1. The tag f(x) is 1 if some iterate of x equals 5, and 0 otherwise. A tag of 0 includes orbits that never reach 1. Let I_k be the integers in [2^k,2^(k+1)). Define M(x,y) as the smallest max(i,l) with T^i(x)=T^l(y), allowing arbitrary nonnegative clocks and assigning infinity when the orbits never meet.

For j≥7 take u uniform on I_(j−7) and put w=128u+88. Set

    V*_j = P(f(27u+19) ≠ f(27u+20)).

For some finite B>0,

    V*_j = O(j^(−1/2)),                 limsup_j √j (log j)^B V*_j = ∞.     (1)

Use natural logarithms. On this progression write E_j for both adjacent pairs of the triple w,w+1,w+2 missing through clock j. On E_j let P_j be the conditional probability of opposite tags and both adjacent pairs first meeting at 8 by 12j. Let Q_j be the conditional probability of opposite tags and both pairs still missing at 12j. Then

    limsup_j (log j)^B (P_j+Q_j) = ∞.                                      (2)

On every opposite-tag row the two native deadlines agree, including infinity. When finite they are the larger of the two first visits to 8. This separates an observed first meeting from a true finite-deadline miss. Either term in (2) could carry the lower bound.

## Passing tag differences to the fixed progression

For a uniform n in I_k put V_k=P(f(n)≠f(n+1)) and A_k={M(n,n+1)>k}. The [unrestricted visit-to-five lower bound](../logarithmic-saving-on-adjacent-survivors-forces-convergence/README.md) gives some finite B₀ with limsup √k (log k)^B₀ V_k=∞. The same result bounds the probability of a visit to 5 through k by O(k² 2^(−k)) on either arm. Indeed a visit at clock i≤k requires i≥k−log₂5 and at most one odd input, since T^i(x)≥3^a x/2^i for a prior odd inputs. There are O(k) such parity words per eligible clock, each with at most one preimage of 5. A genuine early contact of differently tagged paths requires that at least one already passed 5. Hence V_k can be restricted to A_k at this cost.

Use the [prescribed-translation construction](../../../../sources/lean-assurance-lab-2026-affine-branch-separation.md), sections “A translation on a prescribed class” and “Charging the translations to integer completions.” Run its two controlled arms from the actual adjacent seeds n,n+1, initial affine state (0,1). The stopped-weight contraction proved in that source is uniform in the initial state up to its finite starting weight. Each block makes at most one change, adding 1 at an input w on a fixed refinement of w≡88 mod 128. The construction applies because the two seven-step affine branches are distinct, as computed below. It uses at most a fixed L bits per block, and its failure to fuse in m blocks has raw probability at most C exp(−cm). This failure is a decision on the first Lm bits on padding shorter histories. For Lm≤k/2, the [uniform early-survival bound on a prescribed prefix](../pure-tripling-replacement-for-adjacent-survivors.md) restricts that error to C(1+m)exp(−cm)/√k on A_k.

Every input on the controlled paths through Lm steps is at least 2^(k−Lm), since translations only increase it. Thus all ordinary steps preserve f for the choices of m below. If the control fuses and the original tags differ, at least one translation w→w+1 changed f. This implication uses ordinary invariance above 5 and equality at the final two states. It requires no probabilistic independence between the selected translations or their tags.

Put j=floor(log₂ w). Every translated w has |j−k|≤C(1+m), because an ordinary step at most doubles a positive state and each translation adds one. Each fixed Lm-bit input prefix and selected checkpoint gives a strictly increasing affine function of its unread integer quotient. A single eligible w has at most one preimage per prefix and checkpoint. At large ranks the first seven physical steps of w and w+1 stay above 5, so their differing tags are exactly those counted by V*_j. Charging all prefixes, checkpoints and possible j gives, for m=O(log k),

    √k V_k ≤ C(1+m)exp(−cm) + exp(C(1+m)) max_{|j−k|≤C(1+m)} √j V*_j
             + O(k³ 2^(−k)).                                               (3)

The shell-volume conversion 2^(j−k) is included in the exponential. The fixed-density residue restriction and √(k/j) cost at most fixed factors.

Choose K so cK>B₀+2 and take m=ceil(K log log k). If the quantities √j (log j)^B V*_j were eventually bounded for B>B₀+CK+2, (3) would contradict the unrestricted limsup. This proves the lower assertion of (1). For its upper bound, a disagreement surviving the early-visit exception requires A_j on the left original edge. Restricting the ordinary probability P(A_j)=O(j^(−1/2)) to the fixed progression costs at most 128.

## The two first meetings at 8

For w=128u+88 the three true states at clock seven are (27u+20,27u+19,27u+20), all with three odd steps. The outer states already agree with equal counts at clock four. For j large all three prefixes through seven are greater than 8, so their tags coincide with the corresponding reduced tags, and the outer arms have identical first-8 clocks.

Consider any two starts greater than 8 with different tags. If they share a state, that state must be reached after the tagged arm's first visit to 5. Otherwise both paths would visit 5 from the shared state. The only possible common states therefore lie in 8→4→2→1→2. Any path from above 8 first entering {1,2,4,8} does so at 8: outside this set there are no other positive one-step predecessors of 1, 2 or 4. Both paths visit 8 before any later common value. The arm visiting 5 enters 8 from 5, and the other from 16, the only two positive predecessors of 8. Their least genuine deadline is therefore the maximum of their first-8 clocks. If they never meet, this maximum is infinity as well. Applying the argument to each adjacent edge proves the simultaneous dichotomy, including the possibility that just one of the two tag classes ever reaches 8.

The denominator P(E_j) is asymptotic to κ/√j with κ>0. Indeed after seven steps there is one consecutive pair in the remaining j−7 fresh binary digits with odd slope 27 and equal initial grades. Counted survival (different states or different accumulated odd counts at every common clock) has precisely the unrestricted adjacent complete-period law. On both original edges the difference from genuine early survival is exponentially rare on the full shell and remains so on a fixed residue. These are the scalar and shell estimates in the [early-survival comparison](../pure-tripling-replacement-for-adjacent-survivors.md). On opposite tags the probability of meeting through j is O(j²2^(−j)) by the elementary visit-to-5 bound above, again restricted to a fixed residue. Consequently P(E_j)(P_j+Q_j)=V*_j+O(j²2^(−j)), proving (2).

## Finite checks and scope

The [certificate](check_eight_fork.py) evaluates both actual deadlines on complete positive progression slices and verifies the first-8 arrival sites and their predecessors independently of the tag test. A positive tag is certified by a visit to 5 and a negative tag by reaching the 1-cycle first. In the complete rank-20 slice all 538 opposite-tag rows among 5,180 early double survivors first meet at 8 by 240. A separate selected rank-24 example, w=18,151,640, has first-8 clocks (308,107,308). Both edges genuinely miss through 288 and then meet at 308. See the [receipt](check_eight_fork.json). For each control d=5,7,13,61 the receipt also counts examples in which the middle seed reaches 5d and its neighbors can never enter the multiples of d under the 3x+d shortcut. These are permanent genuine misses certified by divisibility.

The unrestricted theorem used in (3) concerns the average over all adjacent seeds. The branch-separation source gives infinitely many differing completions on each prescribed pair of distinct branches, with a lower scale X/(log X)^C up to height X. Here the fixed progression attains the stronger lower scale X/[√(log X)(log log X)^B] along a subsequence, by (1) and the dyadic shell count. The bounds use the stated external inputs. Novelty beyond the cited comparisons is undetermined.
