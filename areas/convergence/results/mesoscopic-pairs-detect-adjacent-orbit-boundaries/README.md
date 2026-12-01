---
id: mesoscopic-pairs-detect-adjacent-orbit-boundaries
kind: result
title: Comparing surviving adjacent orbits with two independent local starts
status: written
claim: >
  For the positive 3x+1 shortcut map, take an anchor uniform in the k-bit dyadic
  shell and two independent uniform offsets below 2^u, where u tends to infinity
  and u/k tends to zero. Their actual endpoints at step k differ with probability
  comparable to sqrt(u/k). Conditional on distinctness, every symmetric event of
  their joint future has probability tending to zero exactly when it does for
  adjacent starts conditioned to have disjoint traces through k. This identifies
  the same vanishing criterion for finite meeting windows and local component variance.
  At u=floor(k^b), 0<b<1, a power saving transfers in either direction.
authors:
  - Codex research team (GPT-6, directed by Santiago Armstrong)
depends_on: [both-surviving-arms-reach-small-values, pure-tripling-replacement-for-adjacent-survivors]
assumes: [leen-2026-synchronization-rates, leen-2026-late-synchronization, shaik-2026-polylogarithmic-descent]
created: 2026-12-01
evidence: [explore_mesoscopic_five_fork.py, explore_mesoscopic_five_fork.json]
tags: [adjacent-orbits, coalescence, conditioning, shortcut]
---

# Comparing surviving adjacent orbits with two independent local starts

Use the positive shortcut map `T(2x)=x`, `T(2x+1)=3x+2`. Draw `n` uniformly from `I_k=[2^k,2^(k+1))∩ℕ`. Let `A_k` mean that the traces of `n,n+1` through time `k` are disjoint, with independent clocks. Draw `L₀,L₁` independently and uniformly from `0,…,N−1` where `N=2^u`, independently of `n`.

For any symmetric test `E(x,y)` of two integers that vanishes at `x=y`, let `Q_k(E)` be its probability on `T^k(n),T^k(n+1)` conditional on `A_k`. Let `m(E)` be its unconditioned probability on `T^k(n+L₀),T^k(n+L₁)`, and `d=m(x≠y)`. Tests may depend on `k,u` and either entire future trajectory.

## Statement

For every integer sequence `u→∞`, `u/k→0`, with `w=sqrt(u/k)`,

    d ≍ w,                Q_k(E)→0  ⇔  m(E)/d→0.                            (1)

The equivalence is uniform over sequences of tests. There are absolute `D₀,C,c,θ>0`, with `D₀` an integer, and `p>1` such that whenever `u` is sufficiently large and `D₀u≤k/4`, putting

    R = w^(2p−1) + u^(−1/2) + sqrt(k)(2^(u−k)+exp(−ck)),

we have `Q_k(E)≤C(m(E)/w+R)^θ` and `m(E)/w≤C(Q_k(E)+R)^θ`. Thus if `u=floor(k^b)` for any fixed `0<b<1`, a negative-power upper bound on one conditional probability gives a negative-power upper bound on the other. The exponent can change. The conditioning on the right is solely on different integer endpoints at time `k`. The statement concerns positive `3x+1` and makes no assumption on its global orbits.

**A finite meeting test.** Consider two traces with both clocks running from `0` through `12k`. For the adjacent pair, let `r_k(12)` be their miss probability given `A_k`. For the two local starts let `r_(k,u)` be their miss probability conditional on distinct step-`k` endpoints. Then `r_k(12)→0` if and only if `r_(k,u)→0`, and at `u=floor(k^b)` power savings transfer in either direction. Both of these true-window probabilities differ by `o(1)` from the respective conditional probabilities of **never** sharing a state. The latter comparison has no power rate in this argument.

**A component test.** Let `C` be a fixed union of components, where two integers are in the same component if their forward traces eventually meet. Write `V_k(C)=P_k(exactly one of n,n+1 is in C)` and `X_n=|C∩[n,n+N)|/N`. Each orbit stays in its component. Given `n`, the two local starts are independent. Hence for the test of different membership,

    Q_k(E)=V_k(C)/P_k(A_k),                  m(E)=2 E[X_n(1−X_n)].

Since `P_k(A_k)≍1/sqrt(k)`, (1) gives `V_k(C)=o(1/sqrt(k))` if and only if `E[X_n(1−X_n)]=o(sqrt(u/k))`. This holds at every prescribed scale above. By the finite-core lemma it suffices to check this variance bound separately for each fixed component to obtain `r_k(12)→0`. For a set `C` of natural density `δ`, the two-arm marginal bound in the finite-core lemma also gives a quantitative upper bound `limsup E[X_n(1−X_n)]/w ≤ C₁ min(δ,1−δ)^b` for some absolute `b>0`. Indeed a crossing requires at least one endpoint of the minority color, the two ordinary shell frequencies of that color tend to `min(δ,1−δ)`, and the Hölder inequality in (1) transfers the resulting adjacent bound. This does not give the required little-o for a fixed component with density strictly between zero and one.

## An adjacent pair with counts on opposite sides of the mean

For all sufficiently large `u`, uniformly over `2≤K≤c₀ sqrt(log u)` for an absolute `c₀>0`, at least `c exp(−C K²)2^u/sqrt(u)` of the `u`-bit origins `m` have odd counts through `u` for `m,m+1` on opposite sides of `u/2±4K sqrt(u)`, with both inside `u/2±20K sqrt(u)`.

Use the first positive excursion of Leen's canonical adjacent chain, which departs immediately from odd offset one. After departure the count gap on its direction steps is a simple symmetric walk `S` from one killed at zero. Let `κ` be its lifetime in direction steps. While the gap is positive the past determines whether the next pair has different parities (a direction step) or equal parities (a hold). A direction step changes the gap by a fair sign and contributes zero to the centered sum of counts `o₀+o₁−time`. A hold leaves the gap fixed and contributes a fair sign to the centered sum. Generate the two kinds of signs by consuming the next unused entry of two independent fair stacks. This preserves the six canonical row probabilities because the choice of stack is predictable. Departure contributes zero to the centered sum. [Canonical pair and fresh bit](../../../../sources/leen-2026-synchronization-rates.md)

Take `v=floor(u/8)`. For each reachable height `z>0`, reflection gives `P(κ>v,S_v=z)=P(B_v=z−1)2z/(v+z+1)` for a symmetric walk `B` from zero. Sum over eligible heights from `13K sqrt(u)` to `(13K+1)sqrt(u)`. There are at least `c sqrt(u)` such heights and Stirling bounds the atom below by `c exp(−C K²)/sqrt(u)` uniformly in this range, since `|z−1|≤v/2`. Thus this entrance has mass at least `c exp(−C K²)/sqrt(u)`. Independently require the future direction increments to have maximal absolute partial sum less than `K sqrt(u)` through the next `u−v` steps, and the holding stack through `u` steps to have the same bound. Each costs at most `1/K²` in failure probability by the maximal inequality for independent centered signs. The resulting direction walk survives past `u` and stays between `12K sqrt(u)` and `16K sqrt(u)` from direction time `v` through `u`.

It remains to put the large gap at the physical clock `u`. For the physical landing clocks `τ_j`, we claim `P(κ>u,τ_v>u)≤C u^(−3/4)`. Indeed `τ_j=1+j+∑_{i<j}H_i`, where `H_i` counts holds after landing at positive level `S_i`. Put `e_s=v₂(3^s−1)`. Conditional on each landing, Leen's *Holding law*, equation `clk:holding-law`, gives `E H_i≤e_(S_i)+1` and `Var H_i≤2`: the wait is either deterministic below `e_s` or `e_s` plus a geometric variable of mean one. The centered holds summed up to `v∧κ` are martingale differences in the landing filtration with total second moment at most `2v`. [Leen's exact holding law](../../../../sources/leen-2026-synchronization-rates.md)

The levels satisfy `e_s=1` for odd `s`, `e_(2j)=3+v₂(j)`. Hence `∑_{s=1}^h(e_s−5/2)=O(log(2+h))`, by `∑_{j=1}^r v₂(j)=r−s₂(r)` with `s₂` the binary digit sum. Let `f(s)=e_s−5/2`, `g(0)=g(1)=0`, and `g(s+1)−g(s)=2∑_{i=1}^s f(i)`. For the killed direction walk `Pg−g=f` at positive levels, and `|g(s)|≤C s log(2+s)`. Therefore `g(S_(j∧κ))−g(1)−∑_{i<j∧κ}f(S_i)` is a martingale in its walk filtration. Through `v` its increments are bounded by `C log(v+2)`, so its second moment is `O(v log²(v+2))`. Gambler's ruin excludes maximum height above `u^(3/4)` before death with probability `O(u^(−3/4))`. Chebyshev bounds each martingale's absolute value at the stopped index `v∧κ` by `u/10` outside probability `O(log²u/u)`. On `κ>u`, off these exceptions,

    τ_v ≤ 1+(1+5/2+1)v + u/5 + O(u^(3/4) log u) < u.

This proves the claim. Take `c₀` small enough that the clock error is at most half the forced-event mass `c exp(−C K²)/sqrt(u)`. The direction index at physical time `u` lies between `v` and `u`. The gap is in the stated band and `|o₀+o₁−u|≤K sqrt(u)`. Adding and subtracting the gap proves the bracket. The bracket itself uses only `u` binary digits, so its Haar mass gives the exact residue fraction. Leen's stronger clock comparison to `2j` has a pointwise `o(1/sqrt(u))` error for the unit departure. The one-sided estimate above provides the polynomial error used for growing `K`. [Leen's maximal prefix clock](../../../../sources/leen-2026-late-synchronization.md)

## Comparing the joint endpoint laws

Write `W_t` for the adjacent pair's failure of counted merger by `t`, where a counted label consists of the endpoint and its accumulated odd count. This label persists on merger. The residue event `W_t` has probability comparable to `(1+t)^(−1/2)`, `A_k⊆W_t` for `t≤k`, and `P(W_k∖A_k)=O(exp(−ck))`. [Adjacent shell comparison](../pure-tripling-replacement-for-adjacent-survivors.md)

The construction has two directions. In each, add two auxiliary arms to the two parents and let `s=D₀u`, `s≤k/4`, with `D₀` a large fixed integer. Suppose the two auxiliaries have odd counts strictly below and above both parent counts at `s`. At an independent uniform time `t∈[ceil(3k/4),k]` consider the following exceptions: three or more labels remain, or some pair has attained a tie in counts at or after `s` and still has unequal labels at `t` (the tie is by `t`). Off these exceptions, distinct parent states at `k` imply that the two auxiliaries cover opposite parent labels at `t`: otherwise the other parent's count would be simultaneously greater and less than their common count. Both equalities persist to `k`.

We use the [four-arm estimates and entrance conditions](../both-surviving-arms-reach-small-values/README.md). At `s` one needs a count span whose `r`th moments are `O_r((K sqrt(u))^r)` for every fixed `r≥2`, and a bounded `α`-moment of each normalized offset `U=|y−3^h x|/3^h`, with `h` the nonnegative count difference in the indicated order. Conditional on the entrance prefix and auxiliary choices the remaining root bits are fresh. The moment above one for each of the four triples gives probability `O((K²u/k)^p)` for three or more labels, for a fixed `p>1`. At a pair's first count tie the raw signed offset has a bounded `α`-moment. From that tie a pair with offset `c` has survival over `j` steps bounded by `C sqrt(1+log(1+|c|))/sqrt(1+j)`. Averaging over `t` gives `O(1/sqrt(k))` for the second exception. The estimates are taken under the input law indicated below, before imposing the bracket at `s` or distinctness at `k`. [Pair return and survival estimates](../../../../sources/leen-2026-synchronization-rates.md)

In both constructions the required moments follow by the same entrance argument. Counts specified at the sampling prefix of length `a` are within `O(K sqrt(u))` of its center, where `a=u−1` or `u`; ordinary counts have binomial tails, and original adjacent counts conditioned on `W_a` have subgaussian tails at scale `sqrt(u)` by the backward-block argument in the four-arm proof. Conditional on the prefix and choices, each arm's later increments through `s` are marginally fresh binomial increments. For the normalized offsets write `T^s(n+j)=3^o(n+j)/2^s+b`. The intercept `b` has bounded ordinary `α`-moment and its inherited moment contracts by `ρ=(1+3^α)/2^(1+α)<1` per fresh step. Relative to ordinary independent offsets the entire law used to estimate an individual arm costs at most `C exp(CK²) sqrt(u)` (including `W_a` when required). The inherited intercept is thus bounded after multiplication by `ρ^(s−a)`. The displacement term costs `O(exp(CK²) sqrt(u) 2^(αu)ρ^s)`, uniformly for `|j−j′|≤2^u`. Taking `D₀` large makes this uniformly bounded, since `K²≤c₀² log u`. Thus the four-arm entrance proof applies with its parameter `B=K²u` and absolute constants: the boundary rewards depend on the bounded normalized-offset moment, and each count-span moment costs at most `C_r B^(r/2)`. Indeed for `o≤o′` the signed normalized offset is `3^o(j′−j)/2^s+b′/3^(o′−o)−b`.

**From adjacent parents to local auxiliaries.** At `a=u−1` choose two offsets independently conditional on `n mod 2^a`, each uniform in `[0,N/2)` among those with counts in `a/2−[3K,4K]sqrt(a)` and `a/2+[3K,4K]sqrt(a)`, respectively. The costs relative to uniform offsets are at most `C exp(CK²)` by binomial atom counts. Use the entrance law conditional on `W_a`. The probability `P(G|W_a)` of failing the strict bracket at `s` is at most `C exp(−cK²)`, by the original conditional tail and the fresh binomial tails, taking a fixed fraction of `K sqrt(a)` for each increment. Constants `c,C` absorb the fixed `D₀`.

To charge `G` at the correct scale, given the length-`s` prefix the original parents have remaining distinct-state probability at most `C(1+h+sqrt(log(2+U)))/sqrt(k)`. This is the pure-tripling proof's uniform remaining-time bound for `x,3^h x+d` with `d=3^h U` in absolute value: its argument makes the two *actual* endpoints equal upon success and uses only uniform future bits and an odd root slope. Use `log(1+|d|)≤h log 3+log(1+U)`. The numerator has second moment `O(u)` on `W_a`, since it uses the two original arms, whose law is unaffected by the choices. Cauchy–Schwarz and `P(W_a)/P(A_k)≪sqrt(k/u)` now give `P(G|A_k)≤C exp(−c′K²)`. For the other two exceptions the same probability ratio gives `O(K^(2p) w^(2p−1)+u^(−1/2))`.

For any fixed prospective auxiliary pair `x,y` of **initial** integers the inverse interval of anchors has length at most `N/2`. It contains at most `(N/2)P(W_a)` admissible residues. Each selected pair has conditional probability at most `C exp(CK²)/(N/2)²`. In the ordinary two-offset experiment the triangular multiplicity is `N−|x−y|≥N/2` wherever the selected pair can lie, apart from a shell-edge truncation. Discard selected anchors within `2N` of either endpoint of `I_k`, with raw cost `O(N/2^k)`, so that all the comparison anchors lie in the shell. Summing over pairs carrying `E` and dividing by `P(A_k)` yields

    Q_k(E) ≤ C exp(−cK²) + C exp(CK²) m(E)/w
             + C exp(CK²) R.                      (2)

**From local parents to adjacent auxiliaries.** Start with the two ordinary independent uniform offsets. Given the anchor's low `u` bits, choose one auxiliary offset `J∈[0,N)` uniformly among those for which `m=n+J,m+1` satisfies the adjacent count bracket. This changes the auxiliary density by at most `C exp(CK²)sqrt(u)` relative to ordinary uniform `J`, and leaves the parents' law intact. The parents' centered counts through `u` have binomial tails. The bracket margin `4K sqrt(u)` and each arm's fresh increments imply `P(G)≤C exp(−cK²)`, where `G` again denotes failed strict ordering at `s`. Conditional on the warm prefix and all choices, apply the same remaining distinct-state bound to the **original local parents**. Its numerator has second moment `O(u)`, independent of `K`, because the parents retain their ordinary law. Thus `P(G and distinct parents at k)≤C w exp(−c′K²)`. The other exceptions divided by `w` again cost `O(K^(2p) w^(2p−1)+u^(−1/2))`.

For an ordinary uniform `J`, a test of the adjacent pair `n+J,n+J+1` costs at most its ordinary shell probability plus `N/2^k` by averaging translated intervals. The ordinary adjacent test costs at most `P(A_k)Q_k(E)+O(exp(−ck))`, because it vanishes on the diagonal and `W_k∖A_k` is exponentially small. Multiply by the auxiliary-density bound and divide by `w` to get

    m(E)/w ≤ C exp(−cK²) + C exp(CK²) Q_k(E)
             + C exp(CK²) R.             (3)

Apply (2) to `x≠y` with fixed large `K`; here `Q_k=1` and the error vanishes. This gives `d≥c w` eventually. The upper bound `d≤Cw` follows from Leen's signed-translate tail for each fixed difference `L₁−L₀`, of size at most `2^u`, since the first shifted shell gives one complete binary period modulo `2^k`. A zero difference has no distinct endpoints. For either inequality write `z` for the opposite quantity plus `R`. For small `z` take `K²=b₀ log(1/z)` with `b₀>0` small enough that `c b₀` and `1−C b₀` are positive and `K≤c₀ sqrt(log u)`. The latter follows from `z≥u^(−1/2)`. Equations (2) and (3) give the stated powers with an absolute `θ>0`. For larger `z` use `Q_k≤1` and `m(E)/w≤d/w≤C`.

## Comparing the full meeting windows

Use the indicator `E_k(x,y)` that the traces from the two time-`k` endpoints through `11k` further steps are disjoint. In either experiment, replacing the full rectangle `[0,12k]²` by this suffix rectangle changes conditional probability by `O_D(k^(−D))` for each fixed `D>0`. The adjacent case is the common-rectangle conclusion of *Ordinary first landings preserve two-clock meetings up to any prescribed power error* (`ordinary-first-landings-preserve-meeting-rectangles`). Here is its two-cutoff argument for both ensembles.

Fix `D`. An ordinary shell seed visits `[1,k^A]` by `5k` except with probability `O_D(k^(−D−2))` for sufficiently large fixed `A`, by the timed polylogarithmic descent theorem (`γ<5`). Every fixed shift below `N+1` changes this probability by at most `(N+1)/2^k`. For each individual shifted seed the first `k` parities are uniform. Except on exponentially small mass all its values through `k` exceed `exp(c₁ k)` for an absolute `c₁>0`: by a binomial union bound the odd counts satisfy `o_i≥i/2−δk`, and `T^i(v)≥2^k 3^(o_i)2^(−i)` for `0≤i≤k`, with small fixed `δ`. [Timed descent, Corollary 1.2](../../../../sources/shaik-2026-polylogarithmic-descent.md)

Form `Z={T^j(y):y≤k^A, 0≤j≤12k}` of polynomial size, with positive integral `y`. On the high-prefix event and for any specified `i≤k`, state `z∈Z` and odd count `o≤i`, multiplication of the odd corrections gives `z=v 3^o 2^(−i) exp(e)`, `0≤e≤k exp(−c₁k)`. For fixed `i,z,o` the admissible seeds `v` therefore lie in an interval of length `O(2^k k exp(−c₁k))` if it meets the translated shell (`v≤3·2^k`). Its probability is `O(k exp(−c₁k)+2^(−k))` for every fixed offset. Summation over `i,z,o` and both arms still costs exponentially small mass. Every state at clocks `5k,…,12k` belongs to `Z` on the descent event. Therefore if a full-window contact `(i,j)` has either clock below `k`, both clocks are below `5k`. Advancing both by `k−min(i,j)` gives a contact in `[k,6k]²`. Conditioning costs at most `C sqrt(k)` for the adjacent law and `C/w≤C sqrt(k)` for the local law in the stated regime. This proves the error and the power transfer for the true finite misses.

Finally let `D_∞` mean the two trajectories never share a value. Under `A_k`, `Q_k(E_k∖D_∞)→0` because both arms reach `[1,R₀]` within `[k,6k]` with probability at least `1−C R₀^(−a)`. At fixed `R₀` all eventually meeting pairs in this finite interval have a finite maximum joining deadline `H_(R₀)`. Such a pair gives a suffix contact by `12k` when `H_(R₀)≤6k`. Let `k` grow and then `R₀` grow. The difference test is symmetric and vanishes on the diagonal, so (1) gives the same vanishing under the local distinct-endpoint law. [Two-arm minimum and finite-core lemma](../both-surviving-arms-reach-small-values/README.md)

## Finite exploration

The [standard-library exploration](explore_mesoscopic_five_fork.py) samples the two uniforms from separate fixed SHAKE256 streams and uses the same anchor for the adjacent comparison. Its symmetric test detects whether exactly one time-`k` endpoint subsequently visits 5. This is a transient distinction in the ordinary positive map. In each of 18 cells (six shells and three offset widths) it samples 8,192 anchors with finite integer trajectories, recording any unresolved label. All labels resolved. At `k=4096,u=64`, the test held on 180 of 3,227 local pairs with distinct endpoints and 75 of 1,338 adjacent pairs disjoint through `k`. In this cell all adjacent pairs with different endpoints also had disjoint traces through `k`. These are fixed-seed sample counts; they impose no bound on a nontrivial orbit component. [Generated receipt](explore_mesoscopic_five_fork.json)

## Scope

The comparison concerns two actual endpoint histories read without ordering the arms. It allows integer clocks on each orbit to vary independently in the finite meeting test. The two local offsets are independent conditional on their shared anchor. Their time-`k` states generally are dependent. The upper single-translate tail, prescribed count-gap couplings and fixed-branch distinction estimates do not identify the two probability laws in (1). Novelty undetermined. [Growing blocks and selected references](https://rstation.ai/problems/collatz/papers/124) · [Fixed affine branches](https://rstation.ai/problems/collatz/papers/212)

The pair dynamics and the clock estimate used here concern the positive `3x+1` map. Divisibility by `D` is preserved by the `3x+D` controls for `D=5,7,13,61`; the statement asserts no comparison or global absorption for those maps.
