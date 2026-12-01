---
id: more-frequent-decoding-of-surviving-adjacent-orbits
kind: result
title: More frequent single-integer tests of surviving adjacent Collatz orbits
status: written
claim: >
  For the positive 3x+1 shortcut and uniform rank-k neighbors conditioned on
  disjoint traces through k, bound their true 12k miss probability by ordinary
  fractions of misses for the fixed decoder P(u)=ceil(u/3^(u mod q_j)). At
  ranks j comparable to w between B_D sqrt(k)(log k)^(3/2)log log k and k/4,
  the multiplier on the mean ordinary failure fraction is O_D(sqrt(k w)/log
  log k), plus an O_D(k^(-D)) exceptional probability. This includes a
  near-quadratic ordinary deadline at the smaller w and the linear ordinary
  deadline 12j at w=floor(k/4). For the latter, ordinary O(j^(-1-epsilon))
  implies conditional O(k^(-epsilon)/log log k). With a different modulus of
  order sqrt(j log j) log log j, ordinary linear-time decay of exponent above
  one half suffices for a conditional power. The ordinary rates are open.
authors:
  - Codex research team (GPT-6, directed by Santiago Armstrong)
created: 2026-12-01
evidence: [explore_wider_decoder.py, explore_wider_decoder.json]
depends_on: [one-integer-encodes-a-late-adjacent-meeting-test, time-at-small-count-gaps-before-adjacent-descent, common-clock-restart-before-adjacent-descent, pure-tripling-replacement-for-adjacent-survivors]
assumes: [leen-2026-synchronization-rates]
tags: [convergence, shortcut, adjacent-orbits, coalescence, ternary]
---

# More frequent single-integer tests of surviving adjacent Collatz orbits

For the positive shortcut `T(2x)=x`, `T(2x+1)=3x+2`, let `M(x,y)` be the least `max(i,l)` with `T^i x=T^l y`, or infinity. Continue through cycles. Write `I_k=[2^k,2^(k+1))∩ℤ` and draw `n` uniformly there. Set `A={M(n,n+1)>k}`, `E={M(n,n+1)>12k}` and `r_k=P(E|A)`.

Keep the [single-integer decoder](../one-integer-encodes-a-late-adjacent-meeting-test/README.md). For `u∈I_j` let `s=bitlength(j)`, define `q_j` as the largest power of two at most `max(1,floor(4j/(s·bitlength(s))))`, and put `g(u)=u mod q_j`, `P(u)=ceil(u/3^g(u))`. For a nonnegative integer deadline `F(j)` let `b_j(F)=P_(u uniform in I_j)(M(u,P(u))>F(j))`.

## Statement

Put `γ=1/(1−(log₂3)/2)` and let `log` denote the natural logarithm. For each fixed `D>0`, for all large k choose any integer

    ceil(B_D sqrt(k)(log k)^(3/2)log log k) ≤ w ≤ floor(k/4).

Let `J` be the w successive clocks starting at `floor(γk)−2w`. Define `Jrank` to consist of the nonnegative integer ranks between `w/γ−C_D sqrt(k log k)` and `2w/γ+C_D sqrt(k log k)`, enlarging the fixed constant to cover integer rounding. This interval has order w ranks. For every `F` with `max_(j in Jrank) F(j) ≤ 6k`,

    r_k ≤ C_D k^(−D) + C_D sqrt(k/w)/(log log k) · Σ_(j in Jrank) b_j(F).      (1)

Except on conditional probability `O_D(k^(−D))`, each true miss in E has at least `c_D sqrt(w log k) log log k` distinct clocks t in J at which its actual upper site U and lower site x have the following property. Starting at these sites, the single decoded integer P(U) joins x at the same local clock by `O_D(w/log k)` steps. Each such U therefore misses P(U) through F(j). No law of the selected U is assumed in (1).

* At the smallest stated w take `F(j)=max(12j,floor(j²/bitlength(j)^4))`, and write `b_j=b_j(F)`. For any fixed `a≥0`, an ordinary bound `b_j=O(j^(−a))` gives, apart from `O_D(k^(−D))`,

      r_k = O_D(k^(3/4−a/2) (log k)^(3/4−3a/2) (log log k)^(−1/2−a)).

  At `a=3/2` this already tends to zero. At `a=5/2` the bound is `O(k^(−1/2)(log k)^(−3)(log log k)^(−3))`. More generally `Σ_j j^(3/2)b_j/((log j)^3(log log j)^3)<∞` suffices for `Σ_k r_k/sqrt(k)<∞`.

* At `w=floor(k/4)` take `F(j)=12j` and write `b_j=b_j(F)`. If `b_j=O(j^(−a))` for fixed `a≥0`, the bound is `O_D(k^(1−a)/log log k+k^(−D))`. In particular `a=1` gives a vanishing conditional miss fraction. Here `Σ_j sqrt(j)b_j/log log j<∞` suffices for `Σ_k r_k/sqrt(k)<∞`. For example `b_j=O(j^(−3/2)/(log j·(log log j)^ε))` suffices for each `ε>0`.

There is a sharper linear-clock consequence for a **different ordinary test**. At `j≥16` let `q'_j` be the smallest power of two at least `sqrt(j log j) log log j`, set `P'(u)=ceil(u/3^(u mod q'_j))`, and use `q'_j=1` at smaller ranks. Write `b'_j=P_(I_j)(M(u,P'(u))>12j)`. At `w=floor(k/4)`,

    r_k ≤ C_D k^(−D) + C_D k^(−1/2)(log k)^(3/2) log log k · Σ_(j in Jrank) b'_j.    (2)

Thus any ordinary power exponent greater than `1/2` gives a conditional power saving, and `Σ_j (log j)^(3/2) log log j · b'_j<∞` suffices for `Σ_k r_k/sqrt(k)<∞`. Any ordinary power exponent greater than one implies this series condition.

## Proof

**A finite comparison at the actual sites.** The [restart](../common-clock-restart-before-adjacent-descent/README.md) and [gap occupation](../time-at-small-count-gaps-before-adjacent-descent/README.md) estimates give the following properties together outside conditional probability `O_D(k^(−D))`. Throughout J both sites have log₂ height `k−t/γ+O_D(sqrt(k log k))`, count gap `h≤C_D sqrt(k log k)`, and global intercepts in `[0,k^B]` in their respective affine representations `3^a 2^(−t)(n+i)+I`, `i=0,1`. In particular their ranks lie in Jrank and their heights are at least `2^(cw)` for a fixed `c>0`. At a single clock the upper site has conditional good mass at most `k^K/U` for a fixed K depending on D. When h is positive the higher-count site is larger, and the two sites are `x,U=3^h x+d` with `|d/3^h|≤k^B` after enlarging B.

Take the first full comparison block of `ell=floor(c₀ w)` clocks in J, with a sufficiently small fixed `c₀>0`. Put `H=floor(iota_D sqrt(w/log k))` with `iota_D>0` sufficiently small. On E the pair is live, meaning that states and counts have not both become equal. The time at gap ≤2H in this block is less than `ell/4`, by its `O_D(H² log k+log² k)` bound.

Fix the starting gap h, the integer `x−floor(U/3^h)`, the upper octave `[V,2V)`, and `U mod 3^h`. Ties are ordered as in the occupation proof. For each such choice, x ranges through an interval of at most `V/3^h+1` consecutive sites. Any compatible octave has `V/3^h≥c 2^(cw)` by its lower-site bound. We will additionally fix `x mod 3^L`, where `L=O(sqrt(w/log k))` is specified below. Each resulting class still fits inside `O(V/(3^(h+L)2^ell))` complete binary periods of its free integer, with the endpoint cost absorbed because `3^L=2^o(w)` and `c₀` is small. Both scalar slopes in this free integer are odd. Summing the period counts over both ternary remainders cancels `3^(h+L)`. The good-site cap above and the polynomially many gaps, octaves and integer shifts therefore convert any uniform `ell`-bit conditional failure bound p into `O(k^K p)` actual conditional mass, increasing K once. The new ternary residue fixes the residues modulo `3^L` of both current arms along every subsequently exposed binary prefix, since 2 is invertible there. This comparison counts the original integers after their first k bits have been consumed. [Exact binary periods](../../../../sources/leen-2026-synchronization-rates.md)

**Many useful codes in a reservation.** Set `Q=max_(j in Jrank) q_j`, `m=log₂ Q`. All these powers of two are comparable to `w/(log k log log k)` and divide Q. Put `qmin=min_(j in Jrank) q_j`. With sufficiently large `B_D`, the actual upper bound on h is below `qmin/2`. At the next live scalar clock with `2H≤h≤qmin/2` and `|d/3^h|≤k^B`, reserve `b=floor(c₁ H²)` steps and then continue searching. The positive constant `c₁` can be made arbitrarily small, independently of k. Use only complete reservations. On every good path in E at least `N=floor(c₂w/b)` reservations are reached for a fixed `c₂>0`, by the occupation bound and the one incomplete terminal space. Let `L=floor(epsilon sqrt(b))` with a sufficiently small fixed `epsilon>0`, and put `p=(L+1)/Q`.

In a reservation track its two named arms until their signed count gap leaves `[H,3qmin/4]`. Their gap is a martingale with increments of magnitude at most one, because each named arm has marginally fair parity given the joint prefix. The maximal Azuma bound shows that the probability of stopping in these b steps can be made less than `1/10` by reducing `c₁`, uniformly over guarded entrances. Here `qmin/H→∞`. Before stopping write `z=d/3^h`; with lower and upper parities e,f and `h'=h+f−e` its recurrence is `z'=(3^e/2)z−e/2+f/(2·3^h')`. Start an upper-intercept bound `I*` at `k^B` and iterate `I*'=3^f I*/2+f/2`. For fixed `0<alpha<1`, the leading factor in either conditional alpha moment is `(1+3^alpha)/2^(1+alpha)<1`, with bounded additive error. Dropping paths when they stop preserves the upper moment recurrence. After `C_B log k` steps the surviving moments of both variables are bounded. More explicitly these estimates also hold with the band `[3H/2,2qmin/3]` for the starting history through the beginning of a fixed word, since its endpoints remain separated from the starting h by at least `H/2` and `qmin/6`.

Thus at each clock v in the middle quarter of the reservation, with probability at least an absolute constant on its starting history, the current orientation is safe, `−0.4<z<−0.1` and `I*≤M₀` for an absolute `M₀`. Indeed a fixed number of clocks earlier, both variables are bounded on a fixed positive mass of paths still inside the narrower band. Force a fixed word of lower evens followed by one odd and one even. This sends z close to `−1/4`, keeps the wider band safe throughout the word, and increases the intercept by at most a fixed factor and constant. On an actual good path `I*` bounds its true upper intercept and `x=ceil(U/3^h)` at this test clock.

Ask for `U mod Q` in the consecutive interval `[h,h+L]`, which is below qmin. This tag has probability p on the test history, since the current upper slope in unread bits is odd. On the actual path it gives `g(U)=h+d₀` with `0≤d₀≤L`. The elementary ceiling identity now reads

    P(U)=ceil(x/3^d₀)=S,       x=3^d₀ S+e₀,       −3^d₀<e₀≤0.

Here `e₀` is known in the scalar trial because the ternary residue was fixed. Conditional on the entire m-bit tag word, run these two arms forward m steps. The parities of both are fixed on this cylinder, including those of S because `3^d₀` is odd. Their new slope ratio, in increasing order, is `3^h'` with `h'≤d₀+m`. Their new signed integer offset c satisfies `log(2+|c|)≤C(d₀+m+1)`: insert the preceding exact affine identity into the two m-step formulas, cancel the slopes and use that each m-step real affine intercept is at most `(3/2)^m`. In the remaining free binary input the smaller-slope root still has odd slope, including after division by `3^d₀` because its original slope contains `3^L`.

The [pure-tripling comparison](../pure-tripling-replacement-for-adjacent-survivors.md) for a uniform scalar pair `y,3^v y+c` gives a binary certificate of synchronous state equality by n steps except with probability `O((1+v+sqrt(log(2+|c|)))/sqrt(n))`. Its chain uses true same-clock equalities and signed-translate certificates. Apply it with `n=floor(b/4)`, after the m fixed bits. With epsilon small the conditional probability of success is at least `1/2`. Count a **useful clock** only when this certificate succeeds. Take the middle quarter, for instance clocks from `ceil(b/4)` to `floor(b/2)`. All certificates used there are decided before the reservation ends. Each eligible v is useful with probability at least `c₃p`.

Let Z count useful clocks in the reservation. In a joint probability for two clocks one may drop both equality certificates and the sign and intercept tests. For lag `1≤l<m`, condition on the first past and its exact tagged residue. Until leaving the band the upper arm is the same named arm; restrict to the safe tests in this reservation. The first residue fixes the next l steps and the second h. The coefficient on the still free integer at the second upper state has two-adic valuation `m−l`, so at most `1+(L+1)/2^(m−l)` choices out of `2^l` meet its tag interval. This gives a joint upper bound `p(p+2^(−l))`. For `l≥m`, conditioning at the second clock gives `p²`. Consequently `E Z≥c₄ bp` and `E Z²≤C(bp+(bp)²)`. Uniformly for the stated w, `bp→∞`: it is comparable, with fixed constants, to `sqrt(w) log log k/sqrt(log k)`. The second moment gives a fixed positive conditional chance of `Z≥c₅bp`. Its constants are uniform for all sufficiently small fixed `c₁`, for all sufficiently large k depending on that choice.

Successive conditioning bounds the chance of reaching N reservations with fewer than `c₆N` such successes by `exp(−c₇N)`. This follows by multiplying the conditional bounds on the exponential of minus the success indicator, counting an unreached reservation as an automatic success in the tail estimate. With `N` at least a fixed multiple of `log k/(c₁ iota_D²)`, first choose `c₁` to absorb the polynomial counting cost and `k^(−D)`. Distinct successful reservations now supply at least `c_D w p`, hence `c_D sqrt(w log k) log log k`, useful actual clocks on each retained member of E. If U and S meet through F(j), shift that witness forward equally until its S clock reaches the certified S–x equality time. This costs at most `b` clocks, so the actual U and x meet by `F(j)+b<12k−t` since `t<γk<5k`, `F(j)≤6k` and `b=o(k)`. This proves the asserted genuine ordinary failure at each charged clock.

**Pricing and endpoints.** At a useful actual clock the upper global intercept lies in `[0,M₀]`. For fixed t and U, each choice of original arm gives at most two feasible integer odd counts a in `U=3^a v/2^t+I`. For each a all eligible original n lie in an interval of length `O(2^k/U)`. Enclose it in complete periods of length `2^floor(k/2)`. This is permissible throughout the linear window too: `log₂ U≤2w/γ+O_D(sqrt(k log k))<k/8` for large k since `w≤k/4` and `γ>4`. Each period has only `O(2^floor(k/2)/sqrt(k))` counted survivors to that clock, a necessary condition for A, while `P(A)` is comparable to `1/sqrt(k)`. Thus the good conditional mass per fixed upper site is `O(1/U)` as in the [single-integer test](../one-integer-encodes-a-late-adjacent-meeting-test/README.md). For fixed rank j and t we may charge at most `C b_j(F)`. Each j allows `O_D(sqrt(k log k))` clocks by the height envelope. Dividing by `c_D sqrt(w log k) log log k` charged clocks proves (1).

At the smaller w, `j` is comparable to `sqrt(k)(log k)^(3/2)log log k`, so the specified near-quadratic `F(j)=o(k)`. At the linear w all eligible `j<k/8`, giving `12j<6k` as required. Substitution gives the pointwise powers. For the two series take `D=2`, multiply (1) by `1/sqrt(k)` and sum in reverse order. Each term for fixed j has coefficient `O(1/(sqrt(j) log log j))`. At the smaller w only `O(j²/((log j)^3(log log j)^2))` ranks k can contribute; at the linear w the number is `O(j)`. This gives the stated weights.

For (2) replace the moduli in the linear window by `q'_j`. Their minimum again exceeds twice `C_D sqrt(k log k)` for every fixed D once k is sufficiently large, and their maximum is `Q'=O(sqrt(k log k) log log k)`. The tag and certificate proof applies with `p=(L+1)/Q'`, `bp→∞`, and supplies `c_D w sqrt(b)/Q'` useful clocks. The fixed-rank clock count stays `O_D(sqrt(k log k))`. Their ratio is `O_D(k^(−1/2)(log k)^(3/2) log log k)`, proving (2). Each fixed j again occurs for only `O(j)` ranks k comparable to j, which proves its weighted-series consequence. The divisibility control count also applies to `q'_j`, since its powers of two grow to infinity with `q'_j=o(j)`.

## Finite comparisons and controls

The [ordinary census](explore_wider_decoder.py) compares P and P′ on the same integers through the inclusive deadline 12j. The three complete positive `3x+1` shells at ranks 16–18 contain 458,752 starts. At rank 18, 20 starts missed only for P, 28 only for P′, and 85 for both. Of the 113 misses for P′, both arms visited `[1,18]` by step 216 in 13 cases. Only the upper arm was late in 99, and only its decoded companion was late in one. [Generated counts for each shell](explore_wider_decoder.json)

The script also checks six previously selected genuine adjacent 12k misses, looking at clocks 2k through 4k with both actual sites above k. Three sources have a clock where the code exceeds the count gap and the decoded companion catches the lower orbit within `floor(k/4)` steps. For `n=1664738096058304168984575`, at rank 80 and clock 289, the upper site is `5488366391836011711037709064443`, the actual lower site is 3496 and the count gap is 57. The code 59 gives `P′(U)=389`. Both 389 and 3496 reach 47 in exactly 11 steps. The traces of U and 389 through the remaining `960−289−11=660` steps are disjoint. This verifies the widened-depth mechanism on a selected example; the selection does not estimate its population frequency.

For the positive control maps `3x+d`, `d=5,7,13,61`, opposite divisibility by d yields permanently disjoint decoded orbits. On the complete rank-16 shell the P′ pairs with opposite labels number 17,718, 13,348, 7,660 and 1,546, respectively. Their positive limiting ordinary fractions follow by the divisibility count in the [original comparison](../one-integer-encodes-a-late-adjacent-meeting-test/README.md). The asymptotic transfer uses counted survival and its physical-clock estimates for the positive `3x+1` map. Novelty undetermined.
