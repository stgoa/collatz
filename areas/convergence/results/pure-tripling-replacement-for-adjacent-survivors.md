---
id: pure-tripling-replacement-for-adjacent-survivors
kind: result
title: A power of three replaces one arm of a surviving adjacent pair
status: written
claim: >
  For n uniform in [2^k,2^(k+1)) under the positive 3x+1 shortcut map and any
  deadline s≤k, a rule using binary residues through time s finds a time t, actual ordered
  states x,y of n,n+1 at t, and h=O(s^(2/3)) such that 3^h x and y have equal states
  and equal additional odd-input counts by time s, except with probability O(exp(−c s^(1/3))).
  The same stretched-exponential order holds conditional on the two original traces being
  disjoint through k, uniformly for 1≤s≤k/2 and large k. Thus each fixed D>0 permits
  s=O_D((log k)^3), h=O_D((log k)^2), and conditional failure probability O_D(k^(−D)).
  On success the replacement preserves both first landing values and global times for
  every threshold below 2^(k−s).
authors:
  - Codex research team (GPT-6, directed by Santiago Armstrong)
assumes: [leen-2026-synchronization-rates]
created: 2026-11-30
tags: [adjacent-orbits, coalescence, conditioning, shortcut, tripling]
---

# A power of three replaces one arm of a surviving adjacent pair

## Statement

Let `T` be the raw positive `3x+1` shortcut map. Its even branch is `x/2` and its odd branch is `(3x+1)/2`. Write `o_j(z)` for the number of odd inputs among `z,T(z),...,T^(j−1)(z)`, including `o_0(z)=0`. Two seeds have a *counted merger by j* when `T^j` and `o_j` agree for the two seeds. Equality then persists at every later common time.

For integers `1≤s≤k`, choose `n` uniformly from the `2^k` integers of `I_k=[2^k,2^(k+1))`. Let `A_k` mean that `T^i(n)≠T^j(n+1)` for all `0≤i,j≤k`. At time `t`, order the two original states by their odd-input counts through `t`, putting the original `n` arm first at a tie. Write `x,y` for those states and `h` for the nonnegative difference of the counts.

There are absolute constants `c,C>0` and a rule testing successive disjoint time blocks before `s`. Except on a set of probability at most `C exp(−c s^(1/3))`, the rule selects a block `[t,e]` with `h≤s^(2/3)` and

```
(T^(e−t)(y), o_(e−t)(y)) = (T^(e−t)(3^h x), o_(e−t)(3^h x)).
```

The decision is made from `n mod 2^e` at the end of the first qualifying block. From original time `e` onward, the ordered original trajectories and the trajectories started at time `t` from `(x,3^h x)` coincide arm by arm. Thus any comparison between the two trajectories at two times both at least `e` is preserved.

Uniformly for `1≤s≤k/2` and sufficiently large `k`, the conditional failure probability given `A_k` is at most `C′ exp(−c′ s^(1/3))` for absolute positive constants. In particular any fixed confidence level can be achieved with a deadline independent of `k`. Every fixed `D>0` admits a deadline `s=O_D((log k)^3)` at which this succeeds conditional on `A_k` with probability at least `1−O_D(k^(−D))` as `k→∞`. Its exponent satisfies `1≤h=O_D((log k)^2)` on success. In the original, unconditioned shell law, fixing a successful terminal residue still leaves all `k−e` higher binary digits free. Conditioning on `A_k` can change their law.

For any threshold `Y<2^(k−s)`, the successful replacement preserves the first value at most `Y` on each arm and its original clock time. This holds jointly for all such thresholds and all observation deadlines, with a cemetery value for a missed landing. If a replacement arm lands at its local step `j`, its original time is `t+j`. Restore the original arm order using the recorded orientation. In particular the conclusion applies to `Y=k^A` for every fixed `A>0`, uniformly for `s≤k/2` and all sufficiently large `k`.

## Proof

**One trial on a complete set of residues.** On fixing `n mod 2^t`, each original branch word through `t` is fixed. For either original seed `v`, one has `T^t(v)=3^a v/2^t+B_t(v)` where `a=o_t(v)` and the nonnegative intercept `B_t(v)` depends only on the word. Consequently `y=3^h x+d` with signed integer `d` fixed on the residue, since the coefficients of `n` cancel. The orientation and `h` are also fixed there.

For a trial of length `L≥1` with `t+L≤k`, write `n=r+2^t q`. As `n` ranges over its residue in the shell, `q` covers a complete period modulo `2^L` equally often. The state `x` is an affine function of `q` with odd slope `3^a`, also when its original seed is `n+1`. Thus `3^h x` is uniform modulo `2^L`, and the compared pair is a uniform residue and its fixed translate by `d`. By Leen's exact cylinder and balanced-merger dictionary (Lemmas 2.2–2.3) and uniform translate bound (Theorem 2.11), the conditional failure probability for their counted merger by `L` is at most

```
K sqrt((1+log(1+|d|))/L).
```

Here both compared seeds start with zero additional odd counts. The equality test depends only on `n mod 2^(t+L)` by the same cylinder dictionary. These results include every signed integer `d`, with one absolute constant `K`. [Leen source node](../../../sources/leen-2026-synchronization-rates.md) · [Author's primary TeX](https://zenodo.org/api/records/23268751/files/collatz-synchronization-rates.tex/content)

**Bounds on trial starts.** Put `U=|d|/3^h`. If `a= min(o_t(n),o_t(n+1))`, direct subtraction of the two affine formulas, using that the original seeds differ by one, gives

```
U ≤ 3^a/2^t + B_t(n) + B_t(n+1).
```

Each single seed has independent fair shortcut parity bits through time `k` in the unconditioned shell. Indeed, on every parity prefix the state is affine with odd slope in the remaining binary quotient, so the next bit is fair. This holds separately for `n+1` even at the upper endpoint of the translated shell. With `ρ=(1+√3)/(2√2)<1`, we have `E sqrt(3^a/2^t)≤ρ^t` by majorizing `a` by `o_t(n)`. For either seed `v`, the next parity bit `b` is independent of its prefix intercept. The recursion `B_(t+1)=3^b B_t/2+b/2`, starting with `B_0=0`, therefore gives `E sqrt(B_(t+1)) ≤ ρ E sqrt(B_t)+1` by subadditivity. Hence `sup_(t≤k) E sqrt(U) ≤ C_0` for an absolute constant.

Put `H=s^(2/3)`. At every deterministic start `0≤t≤s` the probability of `U>exp(H)` is at most `C_0 exp(−H/2)`. If `h>H`, at least one original odd count differs from `t/2` by more than `H/2`. Each count is binomial, so for `1≤t≤s` the probability is at most `4 exp(−H²/(2t))≤4 exp(−s^(1/3)/2)`; at `t=0` it is zero. Both guards use only the prefix at the trial start. When they hold, `1+log(1+|d|)≤C_1 H` with absolute `C_1`.

**Successive trials.** Set `m=floor(ε s^(1/3))` and `L=floor(s/m)` for a sufficiently small absolute `ε>0` and sufficiently large `s`. Use the blocks `[jL,(j+1)L]` for `0≤j<m`, continuing the original trajectories regardless of earlier test outcomes. Here `L≥H/(2ε)`. At each start satisfying both guards, the single-trial bound is at most `K sqrt(2 C_1 ε)≤1/2` on choosing `ε` small enough. Accept the first guarded trial with a counted merger. A block fails to qualify if a guard fails or the test fails.

The probability that any of the `m` starts violates a guard is at most `m(C_0 exp(−H/2)+4 exp(−s^(1/3)/2))`. The probability that every start satisfies the guards and every test fails is at most `2^(−m)`: condition at each successive start, where all previous guards and tests are already measurable, and multiply the conditional upper bounds. Their sum is `O(exp(−c s^(1/3)))` for some absolute `c>0`. Enlarging the prefactor includes bounded `s`, where the rule may simply report failure. The block end determines its terminal residue decision. If the accepted exponent were zero, the counted merger would make the original trajectories meet by `e≤k`. Thus on `A_k` each accepted exponent is positive.

**The conditioning mass.** Write `W_k` for failure of counted merger of the original pair by time `k`. We show `Pr(A_k) ~ κ/√k`. For either original seed `v`, its shortcut parities through `k` are uniformly distributed binary bits on `I_k`. This follows by successively reducing the input modulo powers of two, since the numerator slope on each fixed prefix is odd. The translated interval for `n+1` has the same property. Fix a small constant `η>0`. Except on a set of probability at most `4k exp(−2η²k)`, both seeds satisfy `|o_i(v)−i/2|≤ηk` throughout `0≤i≤k`. For each `i≥1` this is the binomial exponential bound from `E exp(λ(o_i−i/2))=(cosh(λ/2))^i≤exp(iλ²/8)` and the union bound.

On this event every prefix state is at least `3^((1/2−η)k)`. In fact `T^i(v)≥v·3^(o_i(v))/2^i` and the exponent `k log 2−i(log 2−(log 3)/2)−ηk log 3` is smallest at `i=k`. Multiplication of the odd-step corrections shows that

```
0 ≤ log(T^i(v)/v) − o_i(v) log 3 + i log 2 ≤ k 3^(−(1/2−η)k).
```

Suppose two prefixes meet. Put `a=i−j`, `b=o_i(n)−o_j(n+1)`, `z=b log 3−a log 2`. Comparing the two logarithms gives `|z|≤2^(−k)+2k 3^(−(1/2−η)k)`, and the count bounds give `|b−a/2|≤2ηk`. Since `g=log 2−(log 3)/2>0`, we obtain `g|a|≤2ηk log 3+|z|` and `|b|≤|a|/2+2ηk`. If `z≠0`, the numerator and denominator of `exp(z)` are distinct positive integers at most `2^|a| 3^|b|`; the mean value theorem for `log` yields `|z|≥1/(2^|a| 3^|b|)`. The displayed bounds give `|a| log 2+|b| log 3 ≤ Cηk+o(1)` with `C` independent of `η`. Choose `η` small enough that `Cη < (1/2−η) log 3` and `Cη < log 2`. For large `k` this lower bound contradicts the exponentially smaller upper bound on `|z|`. Therefore `z=0`, and unique factorization gives `a=b=0`. Every meeting on the good event is counted. It follows that `Pr(W_k \ A_k)` is exponentially small. Theorem A in the same Leen source gives `Pr(W_k) ~ κ/√k` with `0<κ<∞`, using the exact cylinder count on this shell. Because `A_k⊆W_k`, this proves the conditioning mass.

**Prefix probabilities under survival.** For an arbitrary `0≤t≤k/2`, fix a residue of `n mod 2^t` and use its oriented states `x,y=3^h x+d`. Write `L=k−t`. Except with probability at most `K sqrt((1+log(1+|d|))/L)` on this residue, `y` and `3^h x` agree after another `L` steps by the single-trial estimate.

To compare `x` with `3^h x`, put `v=v_2(x)` and `u=x/2^v`. Since `x` is uniform modulo `2^L`, the probability that `v>floor(L/2)` is at most `2^(−floor(L/2))`. On the complement, for each fixed `v` the root `u` is uniform among odd residues modulo `2^(L−v)`. Each `a_j=3^j u`, `1≤j≤h`, has the same marginal property. Apply the translate bound with gap one and `L−v` steps to each pair `a_j,a_j+1`, multiplying the bound by two for the restriction to odd residues. Their failure probabilities are each `O(L^(−1/2))`. For `h=0` no such pair is needed.

For odd `u`, the identity `T(3^(j−1)u)=T(a_j+1)` shows that counted merger of `a_j,a_j+1` by `L−v≥1` implies equality of the endpoints from `3^(j−1)u` and `3^j u` at that same time. When every link succeeds, transitivity gives `T^(L−v)(u)=T^(L−v)(3^h u)`. Restoring the initial `v` halvings gives `T^L(x)=T^L(3^h x)`. If the first comparison also succeeds, the two original arms meet at time `k`. A union bound therefore yields

```
Pr(A_k | n mod 2^t) ≤ C (1+h+sqrt(log(1+|d|))) / sqrt(k−t).
```

This bound is uniform on every time-`t` residue. Indeed `h≤t` and `log(1+|d|)=O(1+t)` since the intercept recursion gives `B_t≤(3/2)^t−1`, hence `|d|≤3^t·3(3/2)^t`. Together with `Pr(A_k) ~ κ/√k` it follows that any event `E` determined by `n mod 2^t` satisfies

```
Pr(E | A_k) ≤ C′(1+t) Pr(E)              (t≤k/2, k sufficiently large).
```

Apply this to the event that the rule with deadline `s` fails. The factor `1+s` is absorbed by decreasing the constant in the stretched-exponential exponent. Taking `s=ceil(b_D (log k)^3)` for sufficiently large `b_D` proves the power-precision claim. All fair-residue estimates precede the conditioning on `A_k`.

**First landings and the selected law.** Each shortcut step takes a positive integer to a value at least half as large. Thus the original arms remain at least `2^(k−s)` through global time `s`. The synthetic arm starts at time `t` from `3^h x≥x≥2^(k−t)`, so it too stays at least `2^(k−s)` through `s`. No compared arm has yet landed at or below `Y` by the successful block end. The aligned true suffixes prove the first-landing statement, including the case in which an arm never reaches the threshold.

More precisely, an accepted residue `r mod 2^e` with `0≤r<2^e` has unconditioned mass `2^(−e)`. These first-acceptance residues are disjoint even when their lengths differ. Within one such residue the original seed has the form `n=r+2^e q` with `2^(k−e)≤q<2^(k−e+1)` uniform. Under `A_k`, the residue receives mass `Pr(A_k, n≡r mod 2^e)/Pr(A_k)`, and within it only lifts satisfying `A_k` are counted, with equal weights. This is the sampling law of the surrogate, obtained from the same `n`. Assigning a separate failure symbol to unsuccessful blocks at the deadline yields joint landing-record laws at total variation distance at most the conditional failure probability.

## Remarks

The rule can select seeds with different probabilities. It gives no distributional identification of `(x,3^h x)` with an unconditioned multiplicative pair. The suffix comparison leaves open the probability that the two original traces remain disjoint through a later linear deadline such as `12k`. The fixed-translate estimate is specific to `3x+1`: under the `3x+d` controls with `d=5,7,13,61`, divisibility by `d` is preserved at each shortcut step and adjacent inputs can differ in divisibility. Lyapunov Weaver's Lemma 2, equation (6), already supplies the all-prefix upper bound for the stronger event of counted nonmerger. Theorems 5 and 7 there compare higher trajectories under survival at diffusive deadlines for an initially positive, prescribed count gap. The present construction starts from the two actual adjacent integers, selects its positive exponent and start by successive trials, and controls the loss under disjointness of their integer traces. Novelty undetermined. [Synchronization of growing Collatz blocks and selected references](https://rstation.ai/problems/collatz/papers/124)
