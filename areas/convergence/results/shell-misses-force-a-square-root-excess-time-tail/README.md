---
id: shell-misses-force-a-square-root-excess-time-tail
kind: result
title: Shell misses force a square-root lower tail for the excess meeting time
status: written
claim: >
  For the positive 3x+1 shortcut on adjacent uniform binary-shell starts, let S_N sum
  the probabilities of missing a meeting on [d,12d] over d≤N. Let T_N(L) sum their
  probabilities with the extra upper waiting time, capped at 3 floor(d/7)+1, exceeding L.
  There are absolute C,L₀ such that S_N≤C sqrt(L)(1+T_N(L)) for every N and integer
  L≥L₀. Consequently the total square-root excess on those misses is at least
  c S_N log(2+S_N)−C S_N. A uniform bound on the actual conditional square-root means
  implies O(k^(−δ)) for a full 12k miss given disjointness through k, for some δ>0.
authors:
  - Codex research team (GPT-6, directed by Santiago Armstrong)
created: 2026-11-30
depends_on: [summable-defect-intershell-meeting-inequality]
assumes: [leen-2026-synchronization-rates]
evidence: [explore_meeting_excess.py, explore_meeting_excess.cpp, explore_meeting_excess.json, explore_control_overshoot.py, explore_control_overshoot.json]
tags: [adjacent-orbits, coalescence, conditioning, first-passage, shortcut, summability]
---

# Shell misses force a square-root lower tail for the excess meeting time

## Statement

Draw `n` uniformly from `I_d=[2^d,2^(d+1))∩ℤ`. The positive `3x+1` shortcut map halves even inputs and sends odd `v` to `(3v+1)/2`. Let `F_d(b)` mean that `n,n+1` have disjoint traces on the integer times `[d,12d+b]`, allowing a different time on each arm. Put `F_d=F_d(0)`, `r_d=P_d(F_d)`, `b_d=3 floor(d/7)+1`. On `F_d`, let `Δ_d` be the least upper extension producing a meeting, with `∞` allowed. Record the finite observable `X_d=min(Δ_d,b_d)`. Write `s_d=E_d[1_(F_d) sqrt(X_d)]`, with zero contribution outside `F_d`.

For an integer `N≥1` write `S_N=Σ_(1≤d≤N)r_d`, `M_N=Σ_(1≤d≤N)s_d`. For a positive integer `L` let `T_N(L)=Σ_(1≤d≤N)P_d(F_d and X_d>L)`. There are absolute `c,C>0` and `L₀≥1` such that for all `N≥1` and integer `L≥L₀`,

```
S_N ≤ C sqrt(L) [1+T_N(L)],       M_N ≥ c S_N log(2+S_N)−C S_N.
```

If the shell misses are nonsummable, every fixed `L≥L₀` thus has `liminf_N T_N(L)/S_N≥c/sqrt(L)`, and `M_N/S_N→∞`. A bounded liminf of the latter ratio suffices for summability whenever its denominator is eventually positive. So does a bounded `limsup_(d→∞,r_d>0) E_d[sqrt(X_d) | F_d]`. If only finitely many `r_d` are positive, summability is immediate. Every full miss of `[0,12d]` belongs to `F_d`.

For the pointwise conclusion, let `R_k=P_k(the traces on [0,12k] are disjoint | the traces on [0,k] are disjoint)`. Summability of `r_d` implies `R_k→0`. Moreover there is a fixed `p>1` such that for `0<γ<p−1`, finiteness of `Σ_d d^γ r_d` implies `R_k=O(k^(−γ(1−1/(2p))))`. A uniform bound on `E_d[sqrt(X_d) | F_d]` for all large `d` with `r_d>0` suffices for all these weighted sums and hence for a pointwise power saving. That uniform bound remains a hypothesis.

Only finite data enter these estimates. For `b_d>L`, the summand in `T_N(L)` is exactly `P_d(F_d(L))`; it vanishes for `b_d≤L`. Telescoping gives

```
s_d = Σ_(b=0)^(b_d−1) (sqrt(b+1)−sqrt(b)) P_d(F_d(b)).
```

An individual pair which never meets receives the same cap as any pair still disjoint at the last tested deadline. Estimating the excess tail remains open.

## Proof

**Geometric trial times.** Use the randomized adjacent representative of the [intershell inequality](../summable-defect-intershell-meeting-inequality.md). In its notation `A_k` is disjointness on `[0,k]`; `G_(d,3m)` is disjointness on `[d−3m,12d+3m]`. Fix an exponent `1<p≤5/4` in its proved triple-moment range. Write `q=7/8` and choose `ρ>1` close enough that `q^(1/8)<ρ^(−10)`. Let `u_j=ceil(ρ^j)` and `t_j=floor((u_j+u_(j+1))/2)`. Starting at any fixed `j₀` above a common minimum, use every complete trial ending at `u_(j+1)≤k/2`. Its preparation starts at `u_j` and its test starts at `t_j`. Both durations are comparable to `t_j`, with constants depending on `ρ`. Each trial uses its own independent balanced ternary digits.

Write `S_i=o_i−i/2` for either arm's centered odd count, and `B_i` for its nonnegative intercept in `T^i(v)=3^(o_i) v/2^i+B_i`. The preparation guard requires `|S_(u_j)|≤C₀ sqrt(u_j)` and `B_(u_j)≤exp(sqrt(u_j))` on each arm. At time `t=t_j`, require `|S_t|≤C₁ sqrt(t)` and `B_t≤R` on each arm. Require the preparation and test guards, oddness of the lower-count state `x` and counted merger between the upper arm and its randomized replacement by `u_(j+1)` for qualification. A counted merger is equality of the states and of the additional odd counts taken since `t`.

Conditional on a guarded preparation, each arm has fresh fair parity bits on the preparation interval. The binomial tail makes the chance of failing the wider test count guard on either arm at most `1/8` for sufficiently large `C₁` relative to `C₀`. The square-root intercept recursion in the intershell proof gives `E[sqrt(B_t) | past]≤r^(t−u_j) exp(sqrt(u_j)/2)+C` with `r=(1+sqrt(3))/(2sqrt(2))<1`, so the two intercept bounds fail with probability at most `1/8` for fixed large `R`. Conditional on the test prefix, `x` is odd with probability `1/2`. If `a` is the lower count, `h` the gap and the upper state is `3^h x+D`, subtracting the two affine representations gives `|D|/3^h≤3^a/2^t+2R≤1+2R` on the test guards for large `t`. The last inequality follows from `a≤t/2+C₁ sqrt(t)` and `sqrt(3)<2`. The random replacement is `3^h x+S` with `|S|≤3^h`, where `S` depends only on the digits. Here `h≤2C₁ sqrt(t)`. Before imposing oddness, the lower-state affine slope is odd on each prefix, so the replacement root is uniform on all available residues. Leen's signed-translate estimate gives counted-merger failure at most `C sqrt((1+log(1+|D−S|))/(u_(j+1)−t))=O(t^(−1/4))≤1/8`. A union bound gives probability at most `q` of failing to qualify on a guarded preparation. These statements use the original shell law before restriction to `A_k`. [Signed-translate estimate and finite cylinders](../../../../sources/leen-2026-synchronization-rates.md)

**Reaching a trial conditional on initial survival.** Write `W_v` for counted nonmerger of the original pair through time `v`, and `U=u_(j₀)` for the adjustable first preparation time. On complete binary periods Leen's adjacent-pair estimate gives `P(W_v)` bounded above and below by positive constants times `1/sqrt(1+v)`. We need the one-arm count estimate `P(|S_U|>z sqrt(U) | W_U)≤C exp(−c z²)` for `z≥1`. Split `[0,U)` into the backward dyadic blocks with endpoints `floor(U/2^i)`, through the first zero. Fix `1/sqrt(2)<a<1`. Some block must have deviation exceeding `z sqrt(U)(1−a)a^i`. On `W_U` the pair survived through that block's left endpoint, at probability at most `C 2^(i/2)/sqrt(U)`, also on the last block starting at zero. Given that prefix, the marginal future parity bits are fair and the block length is at most `2U/2^i`. Its conditional tail is at most `2 exp(−c z²(2a²)^i)`. Sum over `i` and divide by `P(W_U)` to obtain the claim. The same parity-cylinder argument includes `n+1` at the upper shell endpoint.

On either arm put `Z_j=S_(u_j)/sqrt(u_j)`. Under `W_U`, the initial `e_(j₀)=S_U/sqrt(U)` has bounded exponential square moment by the preceding estimate. Future increments `e_i=(S_(u_i)−S_(u_(i−1)))/sqrt(u_i)`, `i>j₀`, on this single arm are independent centered binomial increments, independent of the complete initial prefix even under `W_U`. The binomial tail gives `E[exp(c e_i²) | W_U]≤C` for uniform constants also covering the initial term. Furthermore `Z_j=Σ_(i=j₀)^j sqrt(u_i/u_j) e_i` and `sqrt(u_i/u_j)≤C ρ^((i−j)/2)`. Weighted Cauchy–Schwarz followed by summation over `j` gives `Σ_(j=j₀)^J Z_j²≤C_ρ Σ_(i=j₀)^J e_i²`, since both geometric sums of weights are bounded.

Let `r=J−j₀`. If at least `r/16` preparation entrances across these stages exceed `C₀` on this arm, the sum of squared independent increments exceeds `C₀²r/(16C_ρ)`. Conditional exponential Markov bounds this probability by `C^(r+1) exp(−c C₀²r/(16C_ρ))`. For fixed `D>10 log ρ`, choose `C₀` to make this `O(exp(−Dr))`, then choose `C₁,R` and the common minimum index as above. Apply the bound separately to both arms. Dividing the raw square-root intercept tail by `P(W_U)` bounds all intercept guard failures in the last half of these stages by

```
C sqrt(U) Σ_(l≥floor(r/2)) exp(−c sqrt(U) ρ^(l/2)) ≤ C_D exp(−D r).
```

This is uniform in `U`, since the sum has a geometric upper bound times its first term and the exponential absorbs the prefactor `sqrt(U)`. Outside these exceptions at least `r/4` preparation guards in the last half hold for sufficiently large `r`.

Let `D_J` denote that no earlier trial from `j₀` qualified, and `H` the number of guards met in that last half. Each guard is measurable before its own trial. Because `W_U` is known at every preparation entrance, multiplying the no-qualification indicator by `q^(−1)` on a guarded stage does not increase its conditional expectation. Hence `E[1_(D_J) q^(−H) | W_U]≤1`. This gives `P(D_J | W_U)≤q^(r/4)+O(exp(−Dr))≤C(t_J/U)^(−10)`, uniformly in `j₀,J`. The bounded small values of `r` are included by increasing `C`. The argument holds on every complete binary period of sufficient length.

**A uniform budget for failures of representation.** Write `A_k` for disjointness through `k`. Since any meeting at times at most `k` can be advanced until its smaller clock is `k` and the larger is at most `2k`, `F_k⊆A_k⊆W_k`. Thus all shells `k≤C₁' U` together contribute `O(sqrt(U))`, for any fixed `C₁'`. Take `C₁'` large enough that beyond this range the last trial ending by `k/2` has endpoint comparable to `k`. There `A_k⊆W_U`, and exhausting the schedule has mass on `A_k` at most `C U^(−1/2) (k/U)^(−10)`. Use the preceding estimate at the preparation entrance immediately after the last trial: the no-qualification event uses only the completed stages.

At the first qualification keep an adjacent edge by bisecting the representative's ordered ladder. For clarity, append at level `i` the consecutive integers from `3q_(i−1)+1` to `q_i` following the traversal order, where `q_0=x`, `q_i=3q_(i−1)+δ_i` and the digits belong to `{−2,0,2}`. Prepend `x`. Assign initial odd count `i` throughout level `i`. The list has at most `4h+1` entries. For odd `x`, transitions between levels have equal states and assigned-plus-subsequent odd counts after one step by `T(q_(i−1))=T(3q_(i−1)+1)`. The extreme labels at time `k−t` have different states on `A_k` at a qualified trial. Bisect by index and retain a half containing both extreme labels when its midpoint equals either of them; charge failure if it is a third label. At a single link the states differ, so this is an adjacent integer pair and it has the two prescribed end states.

On any fixed test-start residue and fixed independent digits before imposing qualification, every predetermined split triple in an interval of width `l` has initial count span at most `l`. Its normalized pair offsets are at most seven by the ladder calculation in the intershell proof. The triple-moment bound there therefore charges at most `C(1+l)^(2p)k^(−p)` to three distinct labels at that split. At depth `b` in the full bisection tree the at most `2^b` intervals have widths at most `ceil(4h/2^b)`, and only widths of at least two are split. Summing the geometric series bounds the probability of any charged split by `C(1+h)^(2p)k^(−p)` since `2p>1`. On `A_k` a trial with `h=0` cannot qualify. Retain `W_U,D_j` and the test-start count guard, which are all known before the test, and discard qualification when upper-bounding its charge. The resulting total at shell `k` is at most

```
C k^(−p) U^(−1/2) Σ_(j≥j₀) t_j^p (t_j/U)^(−10) ≤ C k^(−p) U^(p−1/2).
```

The last series is geometric. Summing this and the exhaustion bound over `k>C₁' U` costs `O(sqrt(U))` because `p>1`. All constants are uniform in the delayed start.

For a returned pair `w,w+1` in shell `d=k−m`, its states at time `k−t_j` equal the two parent states at `k`, up to exchange. For an edge index `1≤i≤h`, `|w−3^i x|≤3^i`, and `x=3^a v/2^t+B_t` with `2^k≤v≤2^(k+1)`, `|a−t/2|≤C₁ sqrt(t)`, `0≤B_t≤R`. Thus `m=g t_j+O(sqrt(t_j))` with `g=1−(log₂3)/2`. Since `1/9<g<1/4`, the common minimum starting index gives `4m≤t_j≤9m`, `1≤m≤k/8`. The matched clocks imply `F_k⇒G_(d,3m)` on success, since `d−3m≥k−t_j` and `12d+3m≤12k−t_j`.

**Two bounds on the returning mass.** Fix `j,i` and one integer `w∈I_d`. Use the parent interval calculation in the intershell proof. There are at most three possible `x`, at most two choices of starting arm, and at most one exponent `a` per choice. For each, the full inverse interval has length `I=R 2^t/3^a≥2^(t/8)` by the count guard and `g>1/8`. For fixed original `n` the independent digits at this trial put mass at most `4·3^(1−i)` on the edge condition. Write `z=floor(t/10)` and restrict the inverse interval to a necessary event periodic modulo `2^z`. Covering it by at most `I/2^z+2` complete periods multiplies the earlier pointwise bound `C/w` by the fraction of eligible parents in a complete period, averaged over any earlier independent digits.

Retain the original counted nonmerger `W_z`, necessary on `A_k`, to get fraction `O(1/sqrt(t))` on complete periods. If `z≥U`, each returning parent also lies in `W_U` and has had no prior qualification by `z`. Choose the stage entrance `u_J≤z<u_(J+1)`. The event `W_U` and all decisions in `D_J` use at most `z` bits. The conditional reach estimate on the complete period gives eligible fraction `C U^(−1/2)(t/U)^(−10)`, as `u_J` is comparable to `z` and `z` to `t`. When `z<U` the first fraction suffices and `t/U` is bounded. The current digits are independent of all earlier digits used in these counts.

There are `O(sqrt(t))` possible ladder indices and `O_ρ(1)` admissible stages at specified `m`, with `|m−g t_j|≤C sqrt(t_j)`. Since `1/w≤2^(−d)`, the pointwise bounds yield a comparison kernel for arbitrary prescribed child subsets:

```
K_m^(U) ≤ C min(1,(m/U)^(−19/2)) 1_(m∈S_U),
S_U = positive integers in the bands |m−g t_j|≤C sqrt(t_j), j≥j₀.
```

Uniformly in `U`, its support starts above `cU` and `Σ_m K_m^(U)≤C sqrt(U)`. Indeed each dyadic octave `[R,2R]` meets `O_ρ(1)` bands of width `O(sqrt(R))`. Sum over the octaves of scale comparable to `U` and over `R=2^b U` above them, where the coefficient decays as `2^(−19b/2)`.

**The finite tail inequality.** Given an integer `L≥L₀`, choose the first admissible preparation `U` above `L/(3c)`, where `m≥cU` on the support. Thus `U` is comparable to `L` with absolute constants and `3m≥L` throughout. For every `m≤d/7`, `G_(d,3m)⊆F_d∩{Δ_d>3m}=F_d∩{X_d>3m}` since `3m<b_d`. Sum the representation inequality over `k≤N`, charge its total defects and all small shells to `C sqrt(U)`, and reindex by `d=k−m`. Increasing each nonnegative incoming sum gives

```
S_N ≤ C sqrt(U) + Σ_(d≤N) Σ_(m≤d/7) K_m^(U) P_d(G_(d,3m))
    ≤ C sqrt(L) [1+T_N(L)].
```

In particular `T_N(L)≥S_N/(2C sqrt(L))` when `L₀≤L≤(S_N/(2C))²`. In the tail sum for `M_N` multiply these bounds by `sqrt(L+1)−sqrt(L)≥c/sqrt(L)` and sum. The lower harmonic sum up to a constant times `S_N²` gives `M_N≥c S_N log(2+S_N)−C S_N`, with small `S_N` covered by increasing `C`. This proves the finite inequalities and their unweighted cumulative consequences.

**Pointwise conditional misses.** First weight the same finite-sum proof by `k^γ` for any fixed `0<γ<p−1`. The total weighted defect, including all `k≤C₁′ U`, is `O_γ(U^(γ+1/2))` since `Σ_(k>C₁′ U) k^(γ−p)=O_γ(U^(1+γ−p))`. The exhaustion term obeys the same bound. On each return `k/d≤8/7`, so weighting the represented term costs at most `(8/7)^γ d^γ`. If `Σ d^γ r_d` diverges, division by its partial sums and then letting `N` grow at any fixed `L≥L₀` forces the `d^γ`-weighted excess tail ratio to have liminf at least `c_γ/sqrt(L)`. Telescoping the square root over arbitrarily many fixed `L` as above makes the weighted mean of `sqrt(X_d)` on these misses unbounded. A uniform bound on its conditional mean thus gives `Σ d^γ r_d<∞`.

For a pointwise estimate choose a real `v` uniformly on `[V,ρV]`, independently of the binary input and the trial digits. Set `u_j=ceil(vρ^j)` for `j≥0`, starting at `u_0`. The geometric bounds above use only the fixed ratio, rounding by a bounded amount and a sufficiently large first preparation time. They hold uniformly in `v` with `U=u_0` comparable to `V`. For any prospective shift `m`, a band can contribute only if `|m−g t_j(v)|≤C sqrt(m)`, where `t_j(v)=(1+ρ)vρ^j/2+O(1)`. As `v` ranges over its interval, this allows `O_ρ(1)` indices `j`; for each the admissible `v` have length `O(sqrt(m)/ρ^j)` and `ρ^j V` is comparable to `m`. The total phase probability is `O(m^(−1/2))`. Since each individual kernel coefficient is bounded and its support requires `m≥cV`, the averaged coefficient at any single `m` is `O(V^(−1/2))`. For `k≥C₁′ ρV` the shellwise defect before summation is `O(k^(−p)V^(p−1/2))`, which also absorbs exhaustion. Using `G_(d,3m)⊆F_d` gives

```
r_k ≤ C k^(−p) V^(p−1/2) + C V^(−1/2) Σ_(7k/8≤d<k) r_d.
```

The intershell result gives `P_k(A_k)∼κ/sqrt(k)` with `κ>0`. The full miss on `[0,12k]` belongs to `F_k` and to `A_k`, so `R_k≤r_k/P_k(A_k)`. If `Σ r_d<∞`, take `V=ak` for any sufficiently small fixed `a>0`. The sum over the moving interval tends to zero, giving `limsup R_k≤C a^(p−1/2)` and then `R_k→0`. If `Σ d^γ r_d<∞`, the interval sum is `O(k^(−γ))`. Take `V=k^(1−γ/p)` to obtain the stated power.

## Remarks

The cutoff and the denominator are computed on the same adjacent-shell sample. The finite inequality imposes a necessary lower tail when the shell masses diverge. Estimating that tail for the actual map remains open. Novelty undetermined.

**Complete positive shells.** The exploration verifies the depth of every sampled seed to 2. Before the deeper arm reaches 2, any common state must be reached with the fixed clock difference between the two depths. An admissible aligned contact persists to the latest admissible aligned clocks, which gives the finite test at each deadline. After both arms reach 2, every tested window extending past both depths contains 2 in both traces, since its length is at least one and the cycle is `2,1`. The program searches the first successful upper extension and records its entire integer histogram. It aborts on an unresolved depth or arithmetic overflow. The standard-library Python driver compiles the C++17 accelerator, replays literal traces throughout shells through 14, and regenerates the receipt. [Driver and direct replay](explore_meeting_excess.py) · [C++17 accelerator](explore_meeting_excess.cpp) · [Complete histograms](explore_meeting_excess.json)

The receipt covers every adjacent pair in shells 8 through 34. The conditional fraction `R_d` divides full misses on `[0,12d]` by pairs disjoint through `d`. The waits and their percentiles use the late misses on `[d,12d]`, with percentiles calculated before capping. The two miss counts differ in five of the sampled shells.

| Shell `d` | Disjoint through `d` | Full misses | Late misses | `R_d` | Median / 90th / 99th extra steps | Mean `sqrt(X_d)` given `F_d` |
|---:|---:|---:|---:|---:|---:|---:|
| 20 | 626,933 | 659 | 660 | 0.00105115 | 14 / 43 / 87 | 2.4195 |
| 24 | 9,810,721 | 7,438 | 7,438 | 0.00075815 | 18 / 56 / 98 | 2.8414 |
| 28 | 154,035,021 | 81,899 | 81,899 | 0.000531691 | 18 / 56 / 110 | 3.0762 |
| 32 | 2,423,829,673 | 729,586 | 729,586 | 0.000301005 | 18 / 60 / 115 | 3.1047 |
| 34 | 9,621,061,933 | 2,140,249 | 2,140,249 | 0.000222455 | 19 / 61 / 120 | 3.1503 |

At shell 34 the largest observed extra wait is 347 shortcut steps, while the cap for the moment is 13. These observations leave the uniform upper bound across shells open.

**Controls.** For addends `D=5,7,13,61`, divisibility by `D` is preserved in both directions at each shortcut step, since `D` is coprime to 2 and 3. Initial residues `0,−1 mod D` each give a pair whose trajectories are permanently disjoint. Their shell fraction is `2/D+O(2^(−d))`, so their contribution alone gives `E_d[sqrt(X_d) | F_d]≥sqrt(b_d)(2/D−O(2^(−d)))`. An independent enumeration follows each seed in shells 16, 18, 20 and 22 to a repeated state or an already verified component. For example, with `D=7` at shell 22, it finds 1,198,372 permanently disjoint pairs among 1,203,160 misses. Other entries in the final capped bin can still meet later. The representative and merger inputs above concern `3x+1`. Run `python3` on the control script to regenerate the receipt. [Control exploration](explore_control_overshoot.py) · [Complete control histograms](explore_control_overshoot.json)
