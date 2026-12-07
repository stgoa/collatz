---
id: time-at-small-count-gaps-before-adjacent-descent
kind: result
title: Surviving integer pairs spend little time at small odd-count gaps before descent
status: written
claim: >
  For the positive 3x+1 shortcut, choose a rank-k adjacent integer pair conditional
  on disjoint full traces through k. In the w clocks between gamma k−2w and
  gamma k−w, with B_D sqrt(k log k)≤w≤k/2, the number of clocks before
  counted merger at which the two odd-input counts differ by at most H is at most
  C_D (H² log k + log² k), outside probability O_D(k^(−D)), for each prescribed
  integer H≥0. Choosing a uniform clock in this window bounds the contribution
  of these small-gap pairs to the true 12k miss probability by the same count
  divided by w plus O_D(k^(−D)). Outside the same order of exceptional mass
  each true miss has a clock there with L−1=floor((U−1)/3^h) exactly for
  its actual smaller and larger values L,U, h of order at least sqrt(w/log k),
  and a positive normalized difference L−U/3^h of order log(k)/w. The upper
  value U alone then lists at most O_D(log k) possible exact lower values.
authors:
  - Codex research team (GPT-6, directed by Santiago Armstrong)
depends_on: [common-clock-restart-before-adjacent-descent]
assumes: [leen-2026-synchronization-rates, leen-2026-late-synchronization]
created: 2026-12-01
evidence: [explore_gap_occupation.py, explore_gap_occupation.json]
tags: [convergence, shortcut, coalescence, conditioning, occupation]
---

# Surviving integer pairs spend little time at small odd-count gaps before descent

## Statement

Choose n uniformly from the integers in `[2^k,2^(k+1))`. The two arms start at n and n+1 and follow the positive shortcut T, continuing through cycles. Let `A_k` mean their traces through k are disjoint, with a separate clock on each arm. Let `P_A` denote conditioning on A_k, and let E be disjointness through 12k. Write `h_t=|o_t(n)−o_t(n+1)|` for the absolute difference of the numbers of odd departures by the common clock t. A time is *live* until the two arms first have the same value and odd count at equal clock. Let `γ=2 ln 2/ln(4/3)`.

For each fixed D>0 there are positive constants B_D,C_D such that the following hold for all large k, every integer `B_D√(k log k)≤w≤k/2`, and each integer H≥0. Put `J=[floor(γk)−2w,floor(γk)−w)∩ℤ`. Under P_A, except with probability at most `C_D k^(−D)`,

    #{t∈J : t is live and h_t≤H} ≤ C_D (H² log k + log² k).                  (1)

For T₀ chosen uniformly in J independently of the pair this gives

    P_A(E and h_(T₀)≤H) ≤ (C_D/w)(H² log k + log² k) + C_D k^(−D).           (2)

In particular at `w=ceil(B_D√(k log k))` every `H=floor(k^(1/4−ε))`, `0<ε<1/4`, gives a power saving in this part of the actual miss probability. A pathwise consequence is that, outside the same exceptional probability, every missed pair has some t∈J with count gap at least `c_D√(w/log k)`: apply (1) at a sufficiently small fixed multiple of that threshold. There is a stronger choice of the clock. Except with `P_A`-probability `O_D(k^(−D))`, every pair in E has a common clock t∈J at which its two actual states L<U and true count gap h satisfy

    h≥c_D√(w/log k),    c_D log(k)/w ≤ L−U/3^h ≤ C_D log(k)/w,
    L−1=floor((U−1)/3^h).                                                  (3)

Thus L−1 is obtained by removing exactly h base-three digits of U−1. At least `floor(log₃(w/(C_D log k)))` of the leading removed digits are twos, enlarging C_D if needed. Moreover the upper state U alone lists at most `C_D log k` candidates for L: test only the digit positions ending such a run in U−1. The statement includes the probability cost of a longer list. The trajectories at this clock are the original integer trajectories. A causal search can use the first time in J satisfying the displayed tests, and disjointness through 12k is then tested on the exact remaining interval [0,12k−t] of both arms by the common-restart theorem. The contribution of E from the small gaps at an independently sampled clock obeys (2); bounding its contribution from the exact parents in (3) remains open.

## Proof

**Candidate pairs at a common clock.** The common restart proof applies uniformly over J outside `O_D(k^(−D))`. Here are the precise features we need. On that event both states at every t∈J have logarithm to base two between c₀w and c₁w for absolute c₀>0 and some c₁ with `c₁w<k−c₀k`. The affine intercept on each arm satisfies

    T^t(v)=3^a 2^(−t) v + I,       a=o_t(v),       0≤I≤k^B,

for some B depending on D. The root slopes have ratio `3^h_t`. Order the states by increasing cumulative count, calling them x,z. The intercept formulas give `|z/3^h_t−x|≤k^B` after enlarging B: the extra term from the two successive starting integers is `3^min(a₀,a₁)/2^t≤O(1)` in this size range. When h_t>0 the numerical order agrees for large k. At a count tie put the numerically smaller state first. Thus with U the larger numerical state, the smaller has the form

    x=floor(U/3^h)+b,     h=h_t,     |b|≤2k^B.                                (4)

These assertions follow from the common-trajectory estimates down to the low cutoff, including the simultaneous affine-intercept bound. Equivalently one can take the union of the per-clock exceptions using error exponent D+2. [Common-clock restart and its affine estimates](../common-clock-restart-before-adjacent-descent/README.md)

For fixed t and fixed upper site z, choose which original arm attains z. Its value formula pins the integer a to at most two choices: as v traverses the original octave, `3^a 2^(−t)v` must lie in `[z−k^B,z]`, whose endpoint ratio tends to one uniformly. Each a puts v in an interval of length `O(2^k k^B/z)`. Counting integer endpoints, and dividing by `P(A_k)≍1/√k`, bounds the good upper-site probability under P_A by `k^{B₁}/z` for a fixed B₁. The translated octave for n+1 obeys the same estimate. This pointwise bound allows arbitrary dependence between b,h and the future path at z.

Partition J into a bounded number of consecutive blocks, each of length at most `ℓ=floor(c₀w/4)`. Consider the integer time at a block start. Fix h,b from (4) and an upper octave `V≤U<2V`, V a power of two. For each remainder `r=U mod 3^h` write

    U=3^h x+d,        d=r−3^h b,        |d/3^h|≤2k^B+1.

As U varies at fixed r, x runs consecutively through an interval of length at most `V/3^h+1`. If the octave can contain a genuine good candidate, `V/3^h≥c 2^(c₀w)` by its lower-site bound and (4). An event decided by ℓ future scalar bits, having Haar probability at most p for *each* initial pair (h,d) in this class, therefore has at most `C(V/3^h)p` candidate inputs per remainder. Indeed each full period of length 2^ℓ contains exactly `2^ℓ p_(h,d)` such inputs, and the interval is covered by at most `V/(3^h2^ℓ)+2` complete periods. The underlying finite cylinder fact holds for the counted-pair kernel with initial labels separated by h: the successive canonical base parities are fresh and their first ℓ values biject the ℓ-bit input residues. [Exact cylinder and pair kernel](../../../../sources/leen-2026-synchronization-rates.md)

Summing over r cancels `3^h`; multiplying by the good-site cap `k^{B₁}/V` costs only a power of k. A union over the possible `h≤t=O(k)`, integers `|b|≤2k^B`, O(k) octaves and the bounded number of blocks still costs only a fixed power of k. This transfers sufficiently small Haar probabilities to the actual paired law. It does not sample new binary digits of the original integer after time k.

**Haar occupation in one block.** Start the scalar pair at any (h,d) above, in the orientation `y=3^h x+d`. Before absorption let M count all departures from count gap zero. For h=0, Leen's exponential departure bound gives `E exp(λM)≤C(1+|d|^α)` with fixed `0<α<1, λ>0`. For h>0, the raw offset Δ at the first zero obeys `E|Δ|^α≤C+|d/3^h|^α`. Apply the departure bound there. Thus in every case `E exp(λM)≤k^{B₂}` with fixed B₂. For any desired F, a sufficiently large multiple of log k bounds M except with probability `O(k^(−F))`. The finite-block excess of departures is an ℓ-bit event and inherits the same tail. [Raw return moments](../../../../sources/leen-2026-synchronization-rates.md) · [Exponential moments of all departures](../../../../sources/leen-2026-late-synchronization.md)

For H≥1 let Z denote the number of physical steps at levels 1 through H during one positive excursion, stopped on its first return to zero. This may start anywhere in the positive half-line. The direction walk has expected visits `2 min(s,j)` to j before killing from s; the conditional mean physical steps per visit is at most `2+v₂(3^j−1)`, uniformly in the offset, including an initial holding segment. Hence `sup E Z ≤ C H²`. Indeed the valuation is one for odd j, and for `j=2i` it is `3+v₂(i)`; summing `v₂(i)` up to H costs O(H). [Holding and return estimates](../../../../sources/leen-2026-synchronization-rates.md)

Stop successively after accumulating `ceil(2CH²)+1` more occupied steps before zero. At any such stopping time the same mean bound applies to the remaining excursion, so Markov's inequality and the strong Markov property halve the tail at each stop. Thus `sup E exp(cZ/H²)≤C′` for absolute positive constants. Count at most N excursions, assigning zero to nonexistent ones after absorption and including any unfinished endpoint excursion by its complete eventual length. Conditioning at each actual excursion entrance gives `E exp(cΣ Z_i/H²)≤(C′)^N`, also for an initial unfinished positive excursion. Choose `N=C_F log k+2` above the departure bound. Then the finite-block event of spending more than `C_F′H² log k` steps at positive levels through H before absorption has probability `O(k^(−F))`. Truncating at the block end preserves the bound and makes the tested event a finite cylinder. For H=0 this positive occupation vanishes.

Apply the candidate count with F sufficiently large. On each retained actual block there are `O_D(log k)` zero-gap departures and `O_D(H² log k)` occupied positive steps. An unmerged pair entering zero gap has distinct integer values with difference d₀, where `|d₀|≤2k^B` throughout J on the actual good event. While d₀ is even, both parities agree and its two-adic valuation drops by exactly one per step. At an odd difference the next step leaves zero. Thus each run of live tied clocks, including either boundary run of a block, lasts `O_D(log k)`; their number is at most one plus the number of departures. This proves (1). On E every clock in J is live. Averaging (1) gives (2). This gives the pathwise large-gap assertion.

**Selecting an exact ternary parent.** Use the first full block of length `ℓ=floor(c₀w/4)` and put `H₀=floor(ι√(w/log k))`. Take ι>0 sufficiently small for (1) with threshold 2H₀ to make the total number of live clocks in J at that gap or below less than ℓ/4. On E all clocks are live. Within the block search for the first time with `h≥2H₀` and with normalized offset `z=(U−3^hL)/3^h` bounded by `2k^B+1` in absolute value. This guard holds on the good actual event. At each such time reserve `b₀=floor(H₀/2)` steps, then search again. Use only complete reservations. Apart from the final incomplete space, on E more than half of the block is either available for starting these reservations or is spent in them. Thus at least `c w/b₀` reservations are possible, or a desired clock has already been found.

Here is the success bound for *one* reservation in the Haar pair comparison, conditional on its starting prefix. The lower-count arm stays fixed in that orientation since the gap changes by at most one per step. Its parities e are independent fair bits throughout the reservation. Writing o for the other arm's current parity and `h'=h+o−e`, the unreduced scalar recurrence is

    z' = (3^e/2) z + (o 3^(−h')−e)/2.

For fixed `0<α<1`, `χ=(1+3^α)/2^(1+α)<1`; fractional subadditivity and fairness give `E|z_i|^α≤χ^i |z_0|^α+C`. After `C_B log k` steps this is bounded by an absolute constant. Uniformly at every subsequent location u with room for a fixed preceding word, there is a fixed positive probability that `|z_u|≤1/8`. Indeed with probability at least one half the offset is bounded by an absolute M immediately before this word. A sufficiently long fixed sequence of lower-even steps contracts it to the desired interval since `h≥H₀` throughout and the additive correction per even step is at most `3^(−H₀)/2`.

Let `r=floor(log₂(w/(K_D log k)))` for a large fixed K_D. Look just after such a location u for the lower parity word consisting of one odd and then r evens. It has conditional probability `p=2^(−r−1)`. On this word the odd sends z into `[−0.8,−0.2]`, and the subsequent evens multiply that value by `2^(−r)` up to an error at most `3^(−H₀)`. Since `H₀≫log k`, the normalized difference `L−U/3^h=−z` at the end is positive and between fixed positive multiples of `2^(−r)`. This implies the size bounds in (3). It also gives `0<3^h L−U<3^h/2`, proving the stated exact floor identity. The remainder of U−1 modulo `3^h` equals `3^h−(3^h L−U+1)`, giving the leading twos.

There are order b₀ eligible word starts after the initial `C_B log k` steps and before the last r steps. Let Y count those with `|z_u|≤1/8` and the specified ensuing word. Then `E Y≥c b₀p` and `E Y²≤b₀p+b₀²p²` up to absolute factors. Indeed two occurrences of the raw word cannot overlap, while disjoint occurrences have joint raw probability `p²`; this upper bound discards both offset conditions. Cauchy–Schwarz gives a probability at least `c b₀p` of success for large k, since `b₀p=o(1)`. Guards and search times are measurable from the scalar past. Requiring at least `floor(cw/b₀)` valid reservations, all of which fail, has Haar probability at most `exp(−c′wp)` by successive conditioning. Stopping the search at the end of the single block makes this an ℓ-bit event. Choose K_D so the exponential beats the polynomial cost of the candidate transfer and `k^(−D)`. This proves (3) for the actual integer source. The burn and the word precede the selected clock; its two exact remaining deadlines require no padding.


**Counting the candidate lower states from U.** Put `s=floor(log₃(w/(C_D log k)))` with the constant in (3). In a word of j independent uniform ternary digits let N count endpoints of length-s runs of twos, permitting overlaps. For some absolute λ>0,

    E exp(λN) ≤ exp(C j·3^(−s)).

To see this, write the exponential as the product of `1+a I_i`, where `a=e^λ−1<1` and I_i indicates such a run ending at i. In a product term, group its selected endpoints into clusters with consecutive spacings less than s. Each cluster head contributes `a3^(−s)`. Extending the cluster by any spacing g between 1 and s−1 requires g additional twos and contributes `a3^(−g)`; summed over choices this is at most a/2. For m clusters there are at most `j^m/m!` choices of their increasing head positions. Summing over arbitrary extensions overcounts the possible selections and contributes at most `(1−a/2)^(−m)`. The exponential bound follows by summing in m.

For an upper octave [V,2V) in the good range, enclose U−1 in `[0,3^j)` with `2V≤3^j<6V`; use j digits padded with leading zeros. Here j=O(w), so the exponential moment is at most a fixed power of k. Thus only `O_F(V k^(−F))` sites in that octave have more than `C_{D,F} log k` endpoints. The good-site cap and a union over clocks in J and octaves allow any desired inverse-power exceptional mass by choosing F large. At every retained selected U, all possible h in (3) lie among these endpoints because L grows exponentially in w, and the exact lower value for each h is `1+floor((U−1)/3^h)`.

## Finite exploration and controls

The [standard-library exploration](explore_gap_occupation.py) computes genuine disjointness on complete small shells and deterministic samples of larger shells. At rank 16 exactly 72 of 40,295 original survivors miss through 192. Across clocks 59 through 67 those 72 pairs spend zero clocks at count gap at most two, and 20 clocks at gap at most four. A positive-gap exact shifted parent occurs in this window for 67 of the 72 pairs; six realize at least one leading two and three realize at least two. These finite window tests use the observation convention in the script, without substituting values for the asymptotic constants. The controls use the same observation windows and the raw positive shortcuts with additive terms 5, 7, 13 and 61. Their persistent divisibility classes allow permanent component separation. The argument above uses the 3x+1 survivor, return and departure estimates. [Generated receipt](explore_gap_occupation.json)

Novelty undetermined.
