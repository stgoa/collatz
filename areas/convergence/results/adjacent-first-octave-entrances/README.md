---
id: adjacent-first-octave-entrances
kind: result
title: The first octave entrances of surviving neighbors have a discrete ratio law
status: written
claim: >
  On positive 3x+1 shortcut pairs truly disjoint through binary rank k, take
  the first positive-time entrances of their even and odd seeds to [1,2^k].
  The log ratio of the landing values has an atomic limiting distribution.
  For its mass within ε of zero, the logarithm is −I times the shortest
  return clock admitting a gain that close to one, up to a logarithmic
  error in that clock. The same leading exponent holds on explicitly
  permanently separated populations of the four 3x+d controls.
authors:
  - Codex research team (GPT-6, directed by Santiago Armstrong)
created: 2026-12-01
depends_on: [pure-tripling-replacement-for-adjacent-survivors]
assumes: [leen-2026-synchronization-rates, borgatta-2026-physical-inverse-cuts]
certificates: [check_first_cut.py]
evidence: [check_first_cut.json]
tags: [convergence, shortcut, first-passage, adjacent-orbits, preimages]
---

# The first octave entrances of surviving neighbors have a discrete ratio law

Use T(2u)=u and T(2u+1)=3u+2. For H=2^k take n uniform in the integers [H,2H). The event A_k means that the traces of n,n+1 have no common value at any two clocks in [0,k]. Let e be the even seed and w the odd seed. Write X=e/2 for the even arm's first positive-time entrance to [1,H]. Let τ be the corresponding clock on w and Y=T^τ(w) its landing. Assign a cemetery value when τ is infinite. Logs are natural.

The first upward crossing above H in a physical inverse tree rooted below H has an even endpoint: the next forward step is at or below H, whereas an odd positive shortcut step increases the value. Thus sets of first inverse crossings in (H,2H] from two roots have **no adjacent members across the two sets** even when both sets are large. Such single-tree cuts occur in the [physical inverse-cut theorem](../../../../sources/borgatta-2026-physical-inverse-cuts.md). For adjacent seeds the odd side instead has a genuine excursion above H. Its landing relative to the other arm can be described on the original integer shell.

## Statement

Given A_k, Z=ln(Y/X) converges weakly, as k→∞, to a probability measure μ with no cemetery mass. It gives full mass to

    z(a,t) = a ln 3 − (t−1) ln 2,       t≥2, 1≤a≤t.

It has no atom at zero, and zero belongs to its closed support. For ε>0 sufficiently small put

    d(ε) = min{t≥2 : some 1≤a≤t has |z(a,t)|<ε},
    p₀ = ln 2 / ln 3,                  I = p₀ ln(2p₀) + (1−p₀) ln(2(1−p₀)).

Then

    ln μ((−ε,ε)) = −I d(ε) + O(log(2+d(ε))).                          (1)

Here d(ε) is finite by rational approximation to ln3/ln2 and tends to infinity because 2 and 3 have no positive common power. The intervals are open even when one endpoint is an atom.

There is also a finite-rank assertion for an identified return word's **counts**. Fix ε₀>0 sufficiently small. Uniformly for t large, |z(a,t)|≤ε₀ and t≤c k with some absolute c>0,

    P(τ=t, precisely a odd steps on w through t | A_k)
                    = exp(−t D(a/t || 1/2) + O(log t)),                (2)

where D(p||1/2)=p ln(2p)+(1−p)ln(2(1−p)). On this event |Z−z(a,t)|≤C(1+t)/2^k. This estimate keeps the finite arrival clocks and avoids identifying a shrinking physical interval with a limiting atom on its boundary.

## The limit from finite prefixes

Let W_k denote survival of the usual counted pair through k, where fusion requires equal states and equal cumulative odd counts at the same clock. Use the [shell and uniform prefix comparisons](../pure-tripling-replacement-for-adjacent-survivors.md). They give P(A_k)∼κ/√k, exponentially small P(W_k outside A_k), and P(E|A_k)≤C(1+t)P(E) for a t-bit event E, t≤k/2.

For a t-bit prefix P of n let h(P) be its canonical pair's harmonic capacity, zero at counted fusion, and h₀ the initial capacity. The [scalar harmonic theorem](../../../../sources/leen-2026-synchronization-rates.md) gives the fixed-state counted survival coefficient 2h(P)/√π. It also gives h(P) at least the absolute count gap. In the limit on A_k, the joint law of P and x=X/H is its ordinary prefix probability 2^(−t) reweighted by h(P)/h₀ times uniform density 2 on [1/2,1]. To see this for a fixed dyadic mantissa cell, fix the corresponding s leading bits of n. The low k−s bits still give a complete period, so W_(k−s) on this cell has exactly the unrestricted low-bit law. The difference W_(k−s) outside W_k on P has mass o(1/√k) by the two fixed-state asymptotics. Changes of a single endpoint in switching from n/(2H) to X/H are negligible. Approximate any fixed real interval by dyadic cells.

Let a_i count the first i odd steps on w as prescribed by P, and set z_i=a_i ln3−(i−1)ln2, including z_0=ln2. Define

    J(P) = {x∈[1/2,1] : x exp(z_i)>1 for 0≤i<t, x exp(z_t)≤1}.

For each fixed prefix, T^i(w)/H approaches x exp(z_i) uniformly in the shell as k increases, by the affine formula. The finitely many threshold endpoints have zero mantissa measure. Therefore

    μ = Σ_(t≥2) Σ_(t-bit P) 2^(−t) [h(P)/h₀] · 2|J(P)| · δ_(z_t).    (3)

There is no missing mass in (3). If τ>t for t≤k/2, T^t(w)>H and the affine upper bound T^t(w)≤3^a(w/2^t+1) forces a≥(t ln2−O(1))/ln3. Either original arm has fair t-bit parity words, so the count-only exception has ordinary mass O(exp(−ct)). The uniform prefix comparison bounds its mass conditional on A_k by C(1+t)exp(−ct). Let first k, then t, increase. Each (a,t) gives a distinct gain by uniqueness of the prime exponents. On an actual first return the log displacement differs from z(a,t) by the initial log error |ln(w/(2X))|=O(1/H) and the sum of log(1+1/(3v)) over odd pre-landing values v>H, giving the error in (2).

## Upper and lower bounds for each near-zero gain

At most 2 binom(t,a) prefixes can contribute to a given (a,t). Each parity word determines the odd input residue, with n=w or w−1. The uniform survivor-prefix upper bound therefore gives the upper estimate in (2) by the binomial bound. It also bounds each term at this gain in (3) after summing the prefixes.

For the lower estimate use n=w (odd), so n+1 is the even arm. On the t parity digits of w choose independent Bernoulli(p) digits with p=a/t. Here p ranges over a compact subinterval of (1/2,1). First require L=ceil(C log t) initial odds. This costs p^L and forces n≡−1 mod 2^L, so the other arm has L initial evens. The signed count lead of w is now L.

At every further step, whether the two parities differ is already determined by the earlier digits: the two affine forms have odd slopes in the same fresh binary parameter. At a mismatch the signed lead goes up with probability p and down with probability 1−p. At a match it stays fixed. Thus ((1−p)/p)^lead stopped on reaching lead 8 is a nonnegative martingale. The conditional probability of hitting 8 before t is at most ((1−p)/p)^(L−8)≤t^(−4) for sufficiently large C.

Require a final even digit and exactly a−L odds in the middle N=t−L−1 positions. Conditional on the initial odds, the requested middle count has probability ≥c/√t. Indeed it is within O(log t) of Np, and Stirling's bounds apply uniformly in this compact p range. At fixed total require the middle partial counts to lie on or above their linear interpolation. This costs at most a factor N: rotate any word after a minimum of its centered cumulative sums. At least one rotation in each cyclic orbit qualifies, also for words with a shorter period. Including the last even, these requirements have probability ≥c t^(−3/2). Removing the event of losing the count lead still leaves this order.

The log gains during the middle word are bounded below by the straight line joining ln2+L ln(3/2) to z(a,t)+ln2. The initial odds increase the starting gain ln2. For |z(a,t)|≤ε₀ every mantissa x∈[0.7,0.8] therefore stays strictly above the cut until the last step and crosses at t. In the finite shell the same conclusion holds for a closed dyadic subinterval in its interior and all t≤c k. Indeed the homogeneous path w 3^(a_i)/2^i stays above H with a fixed margin before t, so the relative correction accumulated by the final state is at most exp(t/(3H)); also w/(2X)=1+O(1/H). The same fixed margins decide the final crossing. Restoring fair bits on words of exact total a costs the common factor exp(−tD(p||1/2)). Including p^L leaves an ordinary good-prefix mass of at least t^(−C) exp(−tD).

These prefixes carry genuine survivor mass. In (3) the ending lead exceeds 8, giving a uniformly positive harmonic weight. For (2) take for example the five leading mantissa bits that put n/(2H) in [23/32,47/64). This fixes five bits after the leading binary 1. After each t-bit prefix at least k−5−t lower bits are still independent. At mismatches use successive independent fair signs, padding the sign stack with unused independent signs through k moves. Requiring that the walk starting from the ending lead stay strictly above 5 for all k moves costs at least c/√k by elementary simple-walk reflection. At most five deterministic final clocks remain and cannot erase the positive gap. All earlier clocks after the initial odds also had positive gap, so W_k occurs. Subtract P(W_k outside A_k) only after summing the good prefixes. This is exponentially small in k, whereas t^(−C)exp(−tD)/√k is larger for sufficiently small fixed c and large k. Division by P(A_k) proves (2).

Equation (3) now gives the corresponding bounds for the atom at z(a,t). For |z(a,t)|≤ε₀ one has p=p₀+O(1/t), so tD(p||1/2)=tI+O(1). At t=d(ε) this gives the required lower bound. For ε small each t allows at most one a, and the sum of t^C exp(−tI) for t≥d(ε) gives the upper bound in (1).

## Permanent splits in the controls

For d=5,7,13,61 use T_d(v)=v/2 for even v and (3v+d)/2 for odd v. Condition on d dividing n. These actual adjacent paths are permanently distinct because divisibility by d is preserved on each orbit. Conditioning on this fixed odd congruence leaves every finite binary prefix and real mantissa cell asymptotically uniform by the Chinese remainder theorem. The parity map on finite binary words is still bijective, since each affine slope in the next unread bit is odd.

The gain and crossing intervals in (3) are unchanged; each prefix now has ordinary weight instead of the harmonic factor. The additive correction along a first-return word is O_d((1+t)/H) in log. The same binomial upper estimate and the same chord argument give (1) with the identical I and d(ε). The count-lead guard is unnecessary because the entire control cohort is permanently separated. This identifies the limitation of the geometric test: the sharp near-diagonal rarity is compatible with a certified split into different components. On positive 3x+1 the theorem is for the genuine k-survivor population; the conditional rate on its possibly permanently separated subset is unknown.

The [certificate](check_first_cut.py) verifies complete shell cohorts, signed first-cut affine identities, and the cyclic word bound through length 12. The [receipt](check_first_cut.json) reports the closest observed gains and actual landing pairs; it explicitly counts returns still undecided at its finite horizon. These checks illustrate the written asymptotic proof. The result studies the first halving of the physical height, distinct from genuine equality of the two trajectories or first entrance into a fixed low set. Novelty undetermined.
