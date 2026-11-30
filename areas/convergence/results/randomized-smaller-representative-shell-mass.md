---
id: randomized-smaller-representative-shell-mass
kind: result
title: A randomized smaller adjacent representative has bounded mass on arbitrary lower-shell sets
status: written
claim: >
  For the raw positive 3x+1 shortcut, sample n uniformly in [2^k,2^(k+1)).
  For any fixed epsilon>0 a randomized rule on pairs surviving through k produces
  a smaller adjacent representative sharing both future trajectories, with conditional
  failure O_epsilon(k^(-1/2+epsilon)). Its shell index lies between k−s and k−s/32,
  where s=O_epsilon((log k)^3). Under the unconditioned shell and auxiliary randomness,
  the mass of any one returned integer w is O_epsilon(sqrt(log k)/w). For arbitrary
  lower-shell sets the total returned mass is at most O_epsilon((log k)^(7/2)) times
  the largest uniform probability of those sets on the relevant shells. The smaller
  pair's disjointness test extends floor(s/8) steps earlier and later than its shell window.
authors:
  - Codex research team (GPT-6, directed by Santiago Armstrong)
created: 2026-11-30
depends_on: [smaller-adjacent-representative-after-one-binary-shell, pure-tripling-replacement-for-adjacent-survivors]
assumes: [leen-2026-synchronization-rates, leen-2026-late-synchronization]
tags: [adjacent-orbits, coalescence, multiplicity, recursion, shortcut]
---

# A randomized smaller adjacent representative has bounded mass on arbitrary lower-shell sets

## Statement

Use the positive shortcut map `T(n)=n/2` for even inputs and `(3n+1)/2` for odd inputs. Let `P_k` sample one integer uniformly in `I_k=[2^k,2^(k+1))`, with independent auxiliary digits as specified below. Write `A_k` for disjointness of the state sets of `n,n+1` at times in `[0,k]`, and `F_k` for disjointness at times in `[k,12k]`. Disjointness permits different times on the two trajectories. The same notation with index `d` uses the shell `I_d`. All times are integer and logarithms are natural unless marked otherwise.

Fix `0<ε<1/2`. For sufficiently large `k` take `s=ceil(b_ε (log k)^3)` with a sufficiently large constant. The rule returns an integer `w` or a failure symbol. On `A_k` its failure probability is `O_ε(k^(−1/2+ε))`. Off `A_k` it returns the failure symbol. On success, writing `d=floor(log₂ w)` and `b=floor(s/8)`, the rule gives a time `s/4≤t≤3s/4` and an ordering with

```
k−s ≤ d ≤ k−s/32,                 t+[d−b,12d+b] ⊆ [k,12k],
{T^(k−t)(w), T^(k−t)(w+1)} = {T^k(n), T^k(n+1)}.
```

Write `G_(d,b)` for disjointness of the two child state sets at times `d−b,d−b+1,...,12d+b`. In particular `n∈F_k` implies `w∈G_(d,b)⊆F_d` on success. For the unconditioned mass `μ_k(w)=P_k(the rule returns w)` we have

```
μ_k(w) ≤ C_ε sqrt(log k) / w.
```

Consequently any sets `E_d⊆I_d` in the indicated shell range satisfy

```
P_k(success and w∈E_d in its shell)
 ≤ C_ε sqrt(log k) Σ_d P_d(E_d)
 ≤ C'_ε (log k)^(7/2) max_d P_d(E_d).
```

The corresponding law under `A_k` divides these probabilities by `P_k(A_k)∼κ/√k`. In particular, putting `f_d=P_d(F_d|A_d)` and `g_(d,b)=P_d(G_(d,b)|A_d)`, the implication gives

```
f_k ≤ C_ε k^(−1/2+ε) + C'_ε sqrt(log k) Σ_d g_(d,b)
    ≤ C_ε k^(−1/2+ε) + C''_ε (log k)^(7/2) max_d g_(d,b).
```

Here `F_k⊆A_k` by advancing both clocks of any meeting through `k` until one reaches `k`. This puts both in `[k,2k]`.

## Proof

**Constructing a family.** At a test time `t`, let `x,y` be the actual states in order of increasing cumulative odd-input count, putting the original `n` first at a tie. On the initial residue modulo `2^t` the count gap `h≥0` and integer `D=y−3^h x` are fixed. Draw independent digits `δ_i` uniformly from `{−2,0,2}`, also independently of this residue. Put `q_0=x`, `q_i=3q_(i−1)+δ_i=3^i x+S_i`. The `3^i` possible values of `S_i` are precisely the even integers from `−3^i+1` to `3^i−1`, each once: after division by two these are the balanced ternary representations on `i` digits. All `q_i` are odd when `x` is odd.

To connect `q_(i−1)` to `q_i`, place all consecutive integers between `3q_(i−1)+1` and `q_i` in the family, with formal initial odd count `i`. Include `x` with formal count zero. The first integer named in this segment has the same endpoint after one step as `q_(i−1)`. At that time its formal count also agrees, since it was even and `q_(i−1)` was odd. At positive times the concatenated segments therefore connect the two outer paths by true adjacent-integer edges and identifications of equal labels. Each segment has at most three edges and each possible smaller endpoint is `3^i x+3 S_(i−1)+b` for `b∈{−2,−1,0,1}`.

**Uniform three-path estimate.** Fix the digits and the initial residue at time `t`. Every member at formal count `i` is `3^i x+S_i+b'` with `|b'|≤3`. For two members at counts `i≤j` the normalized offset, namely the absolute offset in their affine relation divided by `3^(j−i)`, is at most 7: the digits after index `i` have normalized contribution at most one and the endpoint corrections contribute at most six. This includes two members of equal initial count. The base `x` is uniform modulo `2^(k−t)` before imposing its oddness, by the odd-slope cylinder calculation in the [pure-tripling result](pure-tripling-replacement-for-adjacent-survivors.md).

The three-path moment proof in the [smaller-representative result](smaller-adjacent-representative-after-one-binary-shell/README.md) therefore gives, uniformly over each such triple and every fixed `1/2<p<1`, probability at most `C_p(1+h)^(2p)(k−t)^(−p)` for three distinct labels at the remaining deadline. To check the extension from zero offsets, a positive-gap pair enters gap zero with expected raw `α`-moment bounded by `7^α+b_∞` for fixed `0<α<1` by Leen's raw-return bound. A zero-gap pair starts with offset at most seven. Thus the same uniform exponential departure moment and finite expected tie-step budget apply. The initial strict sector, when present, has both gaps at most `h`. An initial tie is covered by the tie-step budget and the strict intervals charged to later departures. A duplicate starting label may simply be omitted. The common driver still has odd affine slopes `3^(i+o_m)` on every revealed prefix. These are all the changes in the moment proof; its sector estimate and Hölder bounds then apply verbatim. Counted equality is constant on full binary cylinders since equal labels have equal slopes. Restricting the common root to odd residues costs at most a factor two. A union over `O((1+h)^3)` triples bounds the probability of at least three surviving labels by `C_p(1+h)^(3+2p)k^(−p)` for `t≤k/2`. [Raw return and boundary rewards](../../../sources/leen-2026-synchronization-rates.md) · [Three-path sectors and exponential departure moments](../../../sources/leen-2026-late-synchronization.md)

**Trials with a bounded intercept.** Write `H=s^(2/3)`. Fix a small absolute `e_0>0`, take `m=floor(e_0 s^(1/3))` and `L=floor(s/(6m))`. Start at `ceil(s/4)` and use `m` consecutive periods, each consisting of a length-`L` preparation followed by a length-`L` test. Thus test starts `t` are spaced by `2L`, lie in `[s/4,3s/4]`, and all tests end before `s`. On either original word of length `a`, write its state as `3^q v/2^a+B_a`, where `v` is its initial seed, `q` its odd count, and `B_a≥0` its intercept.

At each preparation entrance require both intercepts to be at most `exp(H)`. At each test start require both odd counts to lie within `H` of `t/2` and `|D|/3^h≤exp(H)`. On the unconditioned shell, failure of any of these guards at any scheduled time has probability `O(exp(−c s^(1/3)))`: the single-arm count cap follows from the binomial tail, and both intercepts and the normalized offset have bounded square-root moment as proved in the pure-tripling result. In particular `h≤2H` on guarded tests.

Given the past at a guarded preparation entrance, each arm separately sees fresh fair bits over the preparation. Its intercept recursion gives `E[sqrt(B_t)|past]≤ρ^L exp(H/2)+C`, where `ρ=(1+√3)/(2√2)<1`. Since `L≥H/(12e_0)`, choose `e_0` small enough to bound this expectation by an absolute constant. Fix an absolute `R≥1` large enough that either intercept exceeding `R` at the test start has conditional probability at most `1/8`. The test requires both intercepts to be at most `R` and also requires `x` odd. The probability of even `x` given its start residue is one half, since its next bit is fair there.

Finally the test requires `q_h` and `y` to counted-merge by its end, comparing additional odd counts from this start. Given a guarded test-start residue and its digits, `q_h=3^h x+S_h` is uniform modulo `2^L`, and the compared translate has signed offset `D−S_h`. Its logarithmic size is `O(H)` because `|D|≤3^h exp(H)` and `|S_h|≤3^h`. Leen's uniform translate bound thus makes the test-merger failure probability at most `1/4` by further decreasing `e_0`. This bound precedes the oddness restriction. A union bound now gives conditional probability at most `1/8+1/2+1/4=7/8` for failing these three test conditions while passing all ordinary guards, given the guarded preparation entrance. No independence between these failures is used.

Take the first qualifying test. The probability of no qualification is at most `(7/8)^m+O(exp(−c s^(1/3)))`, by successive conditioning and the separate probability bound on ordinary guard violations. This failure is determined by `s` initial bits and auxiliary digits. The prefix bound `P_k(E|A_k)≤C(1+s)P_k(E)` applies by fixing the independent auxiliary digits first. Thus the conditional cost is `O(exp(−c' s^(1/3)))`. For the selected family, the event of three or more surviving labels costs at most `C_p m(1+2H)^(3+2p)k^(1/2−p)` under `A_k`, by dropping test acceptance, conditioning only at the deterministic test start and on its independent digits, applying the family estimate and dividing by `P_k(A_k)∼κ/√k`. Choosing `p>1−ε/2` and then `b_ε` large gives total conditional cost `O_ε(k^(−1/2+ε))`.

**Extracting the endpoints and locating their shell.** On `A_k` and a successful test, `x,q_h` have the two distinct actual endpoints at local step `k−t`. With at most two formal labels, some adjacent edge of the concatenated family has those two endpoints. Select the first such edge in increasing segment order and increasing integer order within each segment, and return its smaller endpoint `w`. The test-start oddness ensures the equal-label identifications used in concatenation. If there is no qualifying test or more than two labels, report failure; likewise off `A_k`.

For an edge of index `1≤i≤h` we have `|w−3^i x|≤3^i`, and `x≥2^(k−t)`. In particular `w≥x` for large `k`. The higher original odd count is at most `t/2+H`. Since the lower-arm intercept is at most `R`, we get `w≤(n+1)3^(t/2+H)/2^t+3^h(R+1)`. As `H=o(t)` and `1−(log₂3)/2>1/8`, this gives `w≤2^(k−t/8)` for large `k`. Thus `k−t≤d≤k−t/8` and the shell bounds follow. More precisely, the lower arm has odd count `a≥t/2−H`, so `w≥x≥2^(k−t)3^a` gives `d−(k−t)≥(t/2−H)log₂3−1≥t/2` for large `k`. The upper bound gives `12k−t−12d≥t/2`. As `t/2≥s/8`, both ends of the child observation window can be extended by `b`. The unordered endpoint equality persists along corresponding tails.

**Controlling the mass at a specified integer.** Fix a test start `t`, segment index `i`, and positive integer `w` in the allowed shells. Given `n`, the probability that `w` can be a smaller endpoint of that segment is at most `4·3^(1−i)`, from the uniform law of `S_(i−1)` and the four possible values of `b`. In retaining such candidates we may discard the selection conditions except for the deterministic requirements on the source and its start. This calculation uses the digits drawn for this test before any selection. There are at most three integer possibilities for `x`, since `|x−w/3^i|≤1`.

For a fixed such `x`, either initial seed `v=n,n+1` satisfies `x=3^a v/2^t+B_t`, with `0≤B_t≤R` and `2^k≤v≤2^(k+1)`. The possible values of `3^a` lie in a positive interval of endpoint ratio at most `2x/(x−R)<3` for large `k`, so there is at most one exponent. The admissible integers `v` lie in an interval of length `R 2^t/3^a≤R 2^(k+1)/(x−R)`. On the count guard `a≤t/2+H`, this full inverse interval has length `I=R 2^t/3^a≥2^(t/8)` for sufficiently large `k`, as `H=o(t)`. Put `z=floor(t/10)`. The parents of a returned `w` belong to `A_k`, hence cannot have equal endpoints and equal odd counts by time `z`. This latter nonmerger is periodic in the original `n` modulo `2^z`, and the fraction of its residues is `O(1/√z)` by Leen's adjacent tail and cylinder dictionary. Cover the full inverse interval for `n` (translated by minus one when `v=n+1`) by at most `I/2^z+2` complete periods. Since `I≥2^z`, it contains at most `C I/√t` eligible integers. Intersecting it with the original shell only decreases that number. There are therefore at most `C R 2^k/(x√t)` eligible parents, allowing both arms. Multiplying their fraction in the shell by the digit probability gives mass `O(R/(w√t))` at this fixed `t,i`. [Adjacent tail and exact cylinders](../../../sources/leen-2026-synchronization-rates.md)

It remains to count the possible times for the specified `w`. The lower arm has `|a−t/2|≤H`. The bounded intercept, `|w−3^i x|≤3^i`, and `2^k≤v≤2^(k+1)` imply
```
|d−(k−g t+i log₂3)| ≤ C(H+1),       g=1−(log₂3)/2>0.
```
Since `i≤2H` and the times are spaced by `2L≥H/(6e_0)`, at most an absolute number of times qualify for a given `d`, uniformly in `k`. Summing over those times and the `O(H)` indices gives `μ_k(w)≤C H/(w√s)=C s^(1/6)/w` because `t≥s/4` and `R` is absolute. Summing this over prescribed subsets of each shell proves both mass estimates. Finally `P_d(A_d)/P_k(A_k)` is bounded on the indicated lower-shell range because `s=o(k)`. Applying the bound with `E_d=G_(d,b)`, and charging the conditional failure probability, proves the displayed inequality for `f_k`.

## Scope

The bound concerns the actual randomized return law and holds for arbitrary subsets, including sets chosen in advance to contain every exceptional child in a lower shell. The logarithmic factor in the comparison leaves open whether disjointness through `12k` becomes polynomially rarer after conditioning on survival through `k`. For the control maps `3x+d` with `d=5,7,13,61`, divisibility by `d` persists under each step, and the bridge that identifies the successors of odd `q` and even `3q+1` uses `d=1`. Novelty undetermined.
