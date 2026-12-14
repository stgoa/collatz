---
id: near-circuit-five-mismatch-finiteness
kind: result
title: Only finitely many near-circuit 3x+1 cycles have a rotation with at most five mismatches
status: written
claim: >
  Raw odd-only 3x+1 clock. Assume EXT-1 and Evertse's theorem on vanishing sums of integers with
  small parts outside a fixed set of primes (Corollary 1, with S_0 = {2, 3} and three or four terms).
  Call a nontrivial positive odd integer cycle of period m a (1/50)-near-circuit if it has a letter K
  whose complementary total excess satisfies sum_(i != giant) (w_i - 1) <= m/50. Then: (a) for every
  (1/50)-near-circuit of period m >= 2^22 and every nonidentity rotation H with s mismatches,
  2 <= s <= 5, either the size constraints are contradictory (which holds for s = 2 and whenever no
  small mismatch precedes the shifted giant position) or some consecutive paired-quotient relation
  (U_k) or (V_k) of that rotation has parts coprime to 6 whose product is below its largest term by a
  factor 2^(-m/40); (b) consequently, only finitely many (1/50)-near-circuits of 3x+1 admit a
  nonidentity rotation with at most five mismatches, of any rotation order. The linear step is an
  exact rational Farkas certificate over all 10 order types for 2 <= s <= 5. The finiteness
  conclusion is ineffective and excludes no particular cycle. For 3x+d the general-rotation quotient
  identities and addend-free size bounds hold, while the minimum-height bound uses d = 1 and is not
  transferred. Novelty undetermined.
authors:
  - Gemini cycles lane (directed by Santiago Armstrong)
created: 2026-12-14
assumes: [musson-collatz-gap-all, evertse-1984-sums-of-s-units]
certificates: [check_near_circuit_finiteness.py]
evidence:
  - "check_near_circuit_finiteness.json: exact constants (V1), 10 exact rational Farkas certificates for 2 <= s <= 5 (V2), and 2318 general-rotation quotient relations across 116 rotations of 37 actual 3x+d control cycles (V3)"
tags: [cycles, circuits, rotation-distance, s-units, subspace-theorem, linear-programming, exact-certificates, finiteness, ineffective, frontier]
---

# Only finitely many near-circuit 3x+1 cycles have a rotation with at most five mismatches

## Statement

Use the raw odd-only map `x -> (3x + 1)/2^v_2(3x + 1)` on positive odd integers. A nontrivial cycle
of primitive period `m >= 2` has states `x_0, ..., x_(m-1)` and letters `w_0, ..., w_(m-1)` indexed
modulo `m`, with `2^(w_j) x_(j+1) = 3 x_j + 1`. Throughout, `alpha = log_2 3`.

Call a cycle a **`(1/50)`-near-circuit** if there is a position (after cyclic rotation, position
`m - 1`) with letter `K = w_(m-1)` such that the remaining letters satisfy

```
sum_(j=0)^(m-2) (w_j - 1) <= m/50.
```

The number of non-1 letters is not bounded.

**Theorem.** Assume [EXT-1](../../../../sources/musson-collatz-gap-all.md) and
[Evertse's theorem](../../../../sources/evertse-1984-sums-of-s-units.md) (Corollary 1 for
`S_0 = {2, 3}` and `n in {2, 3}`).

1. **(Local law)** Let `m >= 2^22`, and suppose a `(1/50)`-near-circuit of period `m` has a
   nonidentity rotation `H` (`1 <= H <= m - 1`) whose valuation word differs from the original in
   `s` positions with `2 <= s <= 5`. After replacing `H` by `m - H` if needed so that
   `1 <= H <= m/2`, partition the cycle at the `s` mismatch positions into `s` blocks of lengths
   `B_k >= 1` and common 2-adic totals `s_k >= B_k`, with paired quotients
   `g_k = (y_k - x_k)/2^(s_k)` and consecutive relations `(U_k)`, `(V_k)` as in Section 2 below.
   Then some relation `R` among `(U_k)`, `(V_k)` (`0 <= k < s`) satisfies

   ```
   P_3(R) <= 2^(-m/40) T(R)        or        P_4(R) <= 2^(-m/40) max(T(R), 2^(p_k) xi),
   ```

   where `T(R) = max(3^(B_k) |g_k|, 2^c |g_(k+1)|)`, `P_3(R) = |g_k| |g_(k+1)| (2^(p_k) - 1) xi`,
   and `P_4(R) = |g_k| |g_(k+1)| xi^2`. In particular, no `(1/50)`-near-circuit of period `m >= 2^22`
   has `s = 2` (or any `2 <= s <= 5` with no mismatch strictly before position `m - 1 - H`).

2. **(Finiteness)** Only finitely many nontrivial positive odd integer cycles of the `3x+1` map
   are `(1/50)`-near-circuits admitting a nonidentity rotation with at most five mismatches, of any
   rotation order `M = m/gcd(H, m)`.

**What this closes.** This hardens all four gaps listed in the heuristic node
[`near-circuit-rotation-forced-relation`](../near-circuit-rotation-forced-relation/README.md)
(rigorous height bounds with perturbation `eps = 1/50`, general-rotation consecutive quotient
identities, exact rational Farkas certificates for all 10 order types of `2 <= s <= 5`, and the
general-rotation Evertse finiteness step). It advances the `s = 5` case of
[`rotation-distance-finite-exceptions`](../../questions/rotation-distance-finite-exceptions.md) to
all near-circuits at every rotation order.

**Scope.** The finiteness statement is ineffective: it gives no upper bound on `m` or on the number
of exceptional cycles, and excludes no individual cycle. It does not treat cycles whose non-giant
excess exceeds `m/50`, nor rotations with `s >= 6` mismatches. Novelty is undetermined.

## Proof

### 1. Heights and giant mismatches

Rotate the cycle so the giant letter `K = w_(m-1)` sits at position `m - 1`, and put
`eps = 1/50`, `E = sum_(j=0)^(m-1) w_j`, and `tau = E - m alpha`. Let `M = min_j x_j` be the
minimum state and `ell = log_2 M`.

- **Minimum bounds.** The certificate verifies directly that every odd integer `3 <= n < 2^17`
  reaches a smaller odd integer under odd-only `3x+1` (V1). Since the cycle is nontrivial,
  `M >= 2^17`. Each step satisfies `2^(w_j) = 3 (1 + 1/(3 x_j))`, so
  `tau = sum_(j=0)^(m-1) log_2(1 + 1/(3 x_j)) < m/(2M) <= m/2^18`.
  Applying EXT-1 to `(m, E)` gives `1 - 3^m/2^E >= 1/(2^172 m^341)`. Since
  `1 - 3^m/2^E < -ln(3^m/2^E) = sum_(j=0)^(m-1) ln(1 + 1/(3 x_j)) < m/(3M)`, we obtain
  `M < 2^172 m^342 / 3`, hence `ell < 172 + 342 log_2 m`. For `m >= 2^22`, `(172 + 342 log_2 m)/m`
  is decreasing and (V1) verifies `(172 + 342*22)/2^22 + 2^(-18) < 1/400 =: eta`.
  Thus `(ell + tau)/m < eta = 1/400`.

- **Height bounds.** For any `0 <= j <= m - 1`, let `S_j = sum_(i=0)^(j-1) w_i`. By the
  near-circuit hypothesis, `j <= S_j <= j + eps m`. From the product of the first `j` step
  equations,
  `log_2 x_j - log_2 x_0 = j alpha - S_j + sum_(i=0)^(j-1) log_2(1 + 1/(3 x_i))`,
  where the final sum lies in `[0, tau]`. Hence

  ```
  (alpha - 1) j - eps m  <=  log_2 x_j - log_2 x_0  <=  (alpha - 1) j + tau.                (1)
  ```

  Taking `j` at a minimum `x_j = M` gives `ell - log_2 x_0 >= -eps m`, so
  `ell <= log_2 x_0 <= ell + eps m`. Substituting this into (1) gives, for every `0 <= j <= m - 1`:

  ```
  0  <=  log_2 x_j  <=  (alpha - 1) j + eps m + ell + tau  <  (alpha - 1) j + (eps + eta) m.  (2)
  ```

- **Giant letter and forced mismatches.** Since `E = m alpha + tau` and
  `sum_(j=0)^(m-2) (w_j - 1) in [0, eps m]`,
  `m (alpha - 1) - eps m <= K - 1 <= m (alpha - 1) + tau`.
  Every other letter satisfies `1 <= w_j <= 1 + eps m`. Because
  `alpha - 1 - 2 eps > 0.54 > 0`, `K > w_j` strictly for every `j != m - 1`.
  Now let `H` be a nonidentity rotation with `s` mismatches (`2 <= s <= 5`; `s = 1` is impossible
  for any primitive word). Replacing `H` by `m - H` preserves the mismatch count, so assume
  `1 <= H <= m/2` and set `h = H/m in (0, 1/2]`. Write `w'_j = w_((j+H) mod m)` and
  `x'_j = x_((j+H) mod m)`. The positions `m - 1` and `m - 1 - H` are distinct (as `1 <= H <= m/2`)
  and are both guaranteed mismatches:
  - at `m - 1`: `w_(m-1) = K > w'_(m-1) = w_(H-1)`, with difference
    `p_K = K - w_(H-1) in [(alpha - 1 - 2 eps) m, (alpha - 1 + eta) m]`;
  - at `m - 1 - H`: `w'_(m-1-H) = K > w_(m-1-H)`, with difference
    `p_P = K - w_(m-1-H) in [(alpha - 1 - 2 eps) m, (alpha - 1 + eta) m]`.
  At each of the `s - 2` remaining ("small") mismatches, both letters are non-giant, so their
  absolute difference satisfies `1 <= p_k <= eps m`.

### 2. General-rotation quotient relations

Let the `s` mismatch positions in `{0, ..., m - 1}` be `j_0 < j_1 < ... < j_(s-1) = m - 1`, and
put `j_(-1) = -1`. For `0 <= k < s`, block `k` spans positions `j_(k-1) + 1, ..., j_k` of length
`B_k = j_k - j_(k-1) >= 1`, with `sum_(k=0)^(s-1) B_k = m`. On block `k`, the unprimed and primed
words share the same prefix `u_k` of length `B_k - 1` and differ only at `j_k`, where
`kappa_k = min(w_(j_k), w'_(j_k)) >= 1`, `nu_k = w_(j_k) - kappa_k`, `nu'_k = w'_(j_k) - kappa_k`
(one is `0`, the other is `p_k >= 1`). Put `s_k = sum(u_k) + kappa_k >= B_k`.

Let `x_k = x_((j_(k-1)+1) mod m)` and `y_k = x'_((j_(k-1)+1) mod m)` be the states at the start of
block `k`, with indices `k` read modulo `s` (so `x_s = x_0`, `y_s = y_0`). Because the two copies of
block `k` share all letters except the last, they have the same intercept `C_k`:

```
2^(s_k + nu_k) x_(k+1) = 3^(B_k) x_k + C_k,        2^(s_k + nu'_k) y_(k+1) = 3^(B_k) y_k + C_k.
```

Subtracting gives `3^(B_k) (y_k - x_k) = 2^(s_k) (2^(nu'_k) y_(k+1) - 2^(nu_k) x_(k+1))`. Since
`gcd(2, 3) = 1`, `g_k := (y_k - x_k)/2^(s_k)` is an integer, and

```
3^(B_k) g_k = 2^(nu'_k) y_(k+1) - 2^(nu_k) x_(k+1).
```

If `g_k = 0`, then `y_k = x_k`, so the orbit is `H`-periodic and `w' = w` everywhere, contradicting
`s >= 2`. Hence `g_k != 0` for all `k`. Substituting `y_(k+1) = x_(k+1) + 2^(s_(k+1)) g_(k+1)` or
`x_(k+1) = y_(k+1) - 2^(s_(k+1)) g_(k+1)` yields the `2s` exact relations (`k` modulo `s`):

```
(U_k)   3^(B_k) g_k = (2^(nu'_k) - 2^(nu_k)) x_(k+1) + 2^(nu'_k + s_(k+1)) g_(k+1),
(V_k)   3^(B_k) g_k = (2^(nu'_k) - 2^(nu_k)) y_(k+1) + 2^(nu_k  + s_(k+1)) g_(k+1).         (3)
```

Furthermore, since `x_k, y_k >= 1`, `2^(s_k) |g_k| = |y_k - x_k| < max(x_k, y_k)`.

### 3. Linear relaxation and exact Farkas certificates

Normalise all lengths and logarithms by `m`: set `t_k = (j_k + 1)/m` for `0 <= k < s` (so
`t_(s-1) = 1`, `t_p = 1 - h` at the shifted giant mismatch `j_p = m - 1 - H`, and `b_k = B_k/m = t_k - t_(k-1)`
with `t_(-1) = 0`), and `G_k = (log_2 |g_k|)/m >= 0`. An *order type* is determined by the number
`below in {0, ..., s - 2}` of small mismatches strictly before `1 - h`.

Fix the verified rational bracket `alpha_lo = 158496/100000 < alpha < 158497/100000 = alpha_hi`
(V1). By (2), for every cut `k` the upper-bound pair `(Z_hi(x_(k+1)), Z_hi(y_(k+1)))` on
`(log_2 x_(k+1), log_2 y_(k+1))/m` is linear in `(h, t_1, ..., t_(s-2))`:
- after `K` (`t = 1`): `(eps + eta, (alpha_hi - 1) h + eps + eta)`;
- after `P` (`t = 1 - h`): `((alpha_hi - 1)(1 - h) + eps + eta, eps + eta)`;
- after a small cut at `t < 1 - h`: `((alpha_hi - 1) t + eps + eta, (alpha_hi - 1)(t + h) + eps + eta)`;
- after a small cut at `t > 1 - h`: `((alpha_hi - 1) t + eps + eta, (alpha_hi - 1)(t + h - 1) + eps + eta)`.

Notice that in every case the larger of the two upper bounds is fixed purely by the order type
(no sign split is needed). Define `Gbar_k = max(Z_hi(x_k), Z_hi(y_k)) - b_k`. Since
`s_k >= B_k` and `2^(s_k) |g_k| < max(x_k, y_k)`, we have `0 <= G_k <= Gbar_k`, which forces the
size row `Gbar_k >= 0`.

Suppose for contradiction that **every** relation `R` among `(U_k)`, `(V_k)` fails to achieve
`delta = 1/40` spare bits per unit of `m`, i.e. `log_2(T(R)/P_3(R))/m <= delta` and
`log_2(max(T(R), 2^(p_k) xi)/P_4(R))/m <= delta`. Using `s_(k+1) >= B_(k+1)`, `2^(p_k) - 1 < 2^(p_k)`,
and the fact that every margin `log_2(main/cost)/m` has nonpositive coefficients on `G_k` and
`G_(k+1)` (so replacing `G_k <= Gbar_k`, `G_(k+1) <= Gbar_(k+1)` only lowers the margin), each
relation yields five valid linear inequalities in `(h, t_1, ..., t_(s-2))`:
- `alpha_lo b_k - Gbar_(k+1) - p_hi(k) - Z_hi(xi) <= delta`,
- `c_lo(k) + b_(k+1) - Gbar_k - p_hi(k) - Z_hi(xi) <= delta`,
- `alpha_lo b_k - Gbar_(k+1) - 2 Z_hi(xi) <= delta`,
- `c_lo(k) + b_(k+1) - Gbar_k - 2 Z_hi(xi) <= delta`,
- `p_lo(k) - Gbar_k - Gbar_(k+1) - Z_hi(xi) <= delta`,

where `p_lo(k) = alpha_lo - 1 - 2 eps`, `p_hi(k) = alpha_hi - 1 + eta` at `K` and `P` (with
`c_lo(k)` equal to `p_lo(k)` on the side carrying `nu_k` or `nu'_k` equal to `p_k`, and `0` on the
other), and `p_lo(k) = 0`, `p_hi(k) = eps`, `c_lo(k) = 0` at small mismatches.

For all 10 order types covering `2 <= s <= 5`, the certificate `check_near_circuit_finiteness.py`
(V2) verifies in exact rational arithmetic (`fractions.Fraction`) a nonnegative Farkas multiplier
vector `y >= 0` (at most 5 active rows per type) with `y^T A = 0` and `y^T b < 0`:
- For `below = 0` (`s = 2, 3, 4, 5`), the two size rows `h <= 1/2` and `Gbar_0 >= 0` alone are
  contradictory (`y^T b = -37003/516994 < 0`).
- For all remaining 6 order types (`(3, 1)`, `(4, 1)`, `(4, 2)`, `(5, 1)`, `(5, 2)`, `(5, 3)`),
  the augmented system at `delta = 1/40` is infeasible (`y^T b < 0`).

This proves part 1.

### 4. Finiteness via Evertse's theorem

Let a `(1/50)`-near-circuit of period `m >= 2^22` admit a rotation with `2 <= s <= 5` mismatches,
and let `R` be the forced relation from part 1:

```
3^(B_k) g_k - 2^c g_(k+1) = +-(2^(p_k) - 1) xi,
```

with `B_k >= 1`, `c >= s_(k+1) >= 1`, `p_k >= 1`, `g_k != 0`, `g_(k+1) != 0`, and `xi` a cycle
state (positive, odd, coprime to 3).

- **Height ceiling.** From `M < 2^(0.002 m)` and `(3/2)^m (1 + 1/(3M))^m < 2^(0.586 m)`, every
  state satisfies `x_i < 2^m`, every letter satisfies `w_i <= m + 1` (hence `p_k < 2m`), and
  `|g_k| < 2^m`. Therefore `3^(B_k) |g_k| < 6^m < 2^(3m)`,
  `2^c |g_(k+1)| <= 2^(p_k) |y_(k+1) - x_(k+1)| < 2^(2m+1) < 2^(3m)`, and
  `2^(p_k) xi < 2^(2m+1) < 2^(3m)`. Every term of `R` (in 3-term or 4-term form) has absolute value
  strictly below `2^(3m)`.
- **Three-term case (`P_3(R) <= 2^(-m/40) T(R)`).** Put `X_0 = 3^(B_k) g_k`,
  `X_1 = -2^c g_(k+1)`, `X_2 = -+(2^(p_k) - 1) xi`. All three are nonzero, so no proper subsum
  vanishes. Let `D = gcd(X_0, X_1, X_2)`; since `X_2` is odd, `D = 3^j D'` with `gcd(D', 6) = 1`.
  Since `gcd(xi, 3) = 1`, `3^j | 2^(p_k) - 1`, so `v_3(2^(p_k) - 1) <= 1 + v_3(p_k)` gives
  `3^j <= 3 p_k < 6m`. Writing `[u]` for the part of `|u|` coprime to 6 and
  `H = max_i |X_i/D| < 2^(3m)`,
  `[X_0/D] [X_1/D] [X_2/D] <= P_3(R)/(D')^3 <= 3^j 2^(-m/40) (T(R)/D) < 6m 2^(-m/40) H`.
  By V1, `6m < 2^(m/80)` for all `m >= 2^22`, so the product is below `2^(-m/80) H`.
- **Four-term case (`P_4(R) <= 2^(-m/40) max(T(R), 2^(p_k) xi)`).** Split `X_2` into
  `Y_2 = -2^(nu'_k) xi` and `Y_3 = +2^(nu_k) xi`. No proper subsum vanishes: `Y_2 + Y_3 != 0`
  since `p_k >= 1`, so `X_0 + X_1 != 0`; and `X_0 + Y_2 != 0`, `X_0 + Y_3 != 0` because `B_k >= 1`
  and `gcd(xi, 3) = 1`. The gcd `D` of the four terms divides `xi`, so `gcd(D, 6) = 1` and
  `[X_0/D] [X_1/D] [Y_2/D] [Y_3/D] <= P_4(R)/D^4 <= 2^(-m/40) H < 2^(-m/80) H`.

In both cases the product of parts coprime to 6 is at least 1 and strictly below `2^(-m/80) H`, so
`H > 2^(m/80)`. Combining with `H < 2^(3m)` gives `2^(-m/80) < H^(-1/240)`, hence

```
product_i |Z_i| |Z_i|_2 |Z_i|_3  <  H^(239/240)
```

for a primitive vanishing sum of 3 or 4 integers with no vanishing proper subsum. By Corollary 1 of
[Evertse (1984)](../../../../sources/evertse-1984-sums-of-s-units.md) (`S_0 = {2, 3}`, `c = 1`,
`d = 239/240`, `n in {2, 3}`), only finitely many such tuples arise, so `H <= H*` is bounded and
`m < 80 log_2 H*`. Together with `m < 2^22`, only finitely many periods `m` occur. Each period `m`
has finitely many positive valuation words of total `< 2m` (as `2^E = prod (3 + 1/x_i) < 4^m`),
and each word determines at most one cycle. This proves part 2.

## Certificates

`check_near_circuit_finiteness.py` (standard library only; verified under `python3 -O`) checks:
- **V1:** exact descent of all odd `3 <= n < 2^17`, the rational bracket on `log_2 3`, the error
  budget `eta = 1/400` at `m = 2^22`, and `6m < 2^(m/80)`.
- **V2:** all 10 exact rational Farkas certificates (`2 <= s <= 5`, `eps = 1/50`, `eta = 1/400`,
  `delta = 1/40`).
- **V3:** the general-rotation identities `(U_k)`, `(V_k)` and addend-free size bounds on 2,318
  relations across 116 rotations of 37 actual cycles of `3x+d` (`d in {5, 7, 13, 19, 23, 25, 35, 37, 47, 61}`).

## Remarks

- **Controls.** The general-rotation algebraic identities and quotient size bounds hold for every
  odd `d` (replayed in V3 on `3x+5`, `3x+7`, `3x+13`, `3x+61` and six other odd addends). The
  proof does not transfer to `3x+d` because the height upper bound `log_2 M < m/500` relies on
  EXT-1 with `d = 1` (`1 - 3^m/2^E < m/(3M)`).
- **Remaining half of `s = 5` finiteness.** Closing the `s = 5` case of
  [`rotation-distance-finite-exceptions`](../../questions/rotation-distance-finite-exceptions.md)
  now reduces to showing that every cycle of period `m >= m_0` with a 5-mismatch rotation is a
  `(1/50)`-near-circuit (or ruling out non-near-circuit 5-mismatch structures by size constraints
  across multiples of the rotation).
- **Tightening `eps`.** The certificate uses `eps = 1/50` with `delta = 1/40` spare bits; the
  underlying LPs remain forced up to `eps = 1/40` with smaller spare-bit margin.

## History

- 2026-12-14: proved and certified by the Gemini cycles lane, hardening the heuristic target of
  [`near-circuit-rotation-forced-relation`](../near-circuit-rotation-forced-relation/README.md) with
  exact rational Farkas certificates and general-rotation Evertse finiteness.
