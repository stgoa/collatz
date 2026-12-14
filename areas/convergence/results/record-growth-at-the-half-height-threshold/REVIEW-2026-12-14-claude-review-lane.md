# Review of record-growth-at-the-half-height-threshold, 2026-12-14: HOLDS

- **Verdict.** HOLDS. No ERROR, no GAP: every sentence of the claim and of the Statement is proved by the Proof
  section, with the quantifiers as stated. Two MINOR wording points and four remarks change no statement.
- **Reviewer.** Claude review lane (Fable 5.2; independent subagent; directed by Santiago Armstrong). I took no
  part in the authoring session (Codex, GPT-6). I wrote my scripts after reading the certificate.
- **Version reviewed.** Commit `bb0286d`; blobs `README.md` `fbe673ec3311`, script `91afc7b70090`, receipt
  `63d1e600e6a5`.
- **Scope.** The whole node: claim, Statement, the four proof sections, certificate, receipt, external input,
  controls. Odd-only map and clock throughout (`t`, `g`, `q`, `n` count odd steps); no shortcut clock anywhere.

## What I checked

1. **Claim and scope.** The claim is a compressed copy of the Statement and asserts nothing beyond it. It concerns
   one fixed unbounded positive orbit (hypothetical) or finite segments, never all orbits, all cycles or the
   conjecture. `D <= 2` is a limsup; the `t^(1/(A+2))` and `t^(1/3)` bounds need the eventual `M_t/x_t <= 2`; the
   node keeps them apart. `x_t <= t^B` infinitely often forces `D > 2`, hence `x_t < (1/2 - eps) M_t` infinitely
   often. `x_t >= (2/3) M_t` eventually gives `D <= 3/2`, `q = 2`, gain `>= 9/8`, since
   `f_1 = 0.585 >= 1 - d = 0.415 > f_2 = 0.170` (also checked by hand on the letter cases 1; 2, 1; others).
2. **First return.** `log2(x_(t+j)/y) = j lam - S_j + eta_j`, `eta_j > 0`, `eta_j -> 0` for fixed `j`. No new high
   through `q` forces `floor(q lam) - S_q <= -1`, so the drawdown at `t+q` exceeds `D 2^delta`,
   `delta = (1 - d - f_q)/2`, once `eta_q < delta`: against the limsup. At the first new high `g <= q`,
   `eta_g < 1 - f_g` forces `S_g <= floor(g lam)`: gain above `f_g`, and `f_g >= 1 - d > f_q` for `g < q`. The
   interval inequality follows from `f_g/g >= f_q/q`, with constant `2 f_q + log2 D + o(1) <= 3`.
3. **Sharpness.** `e_1 = 2`, interior letters `lam + f_(j-1) - f_j` in `{1, 2}`, last letter 1 since
   `f_q = f_(q-1) + lam - 2`; `q = 1` gives `(1)`; intermediate heights `f_j - 1` lie in `[-d, 0)`. Backwards:
   `C = 3^j C_1 + 2^(S_1) C_2`, so integrality of the full inverse gives that of each partial one; inverses are odd
   since `2^e y - 1` is; `v_3(4^(3^i) - 1) = i + 1`, so 4 has order `3^k` modulo `3^(k+1)`. The corrections are
   positive and vanish as `m` grows, so record dates are fixed and the drawdown is `< D_0` even if `f_j = 1 - d`.
4. **Octave lemma.** `F_H` increases, jumps up by `log2((6+2/H)/(6+1/H))` at integers, is right-continuous and
   commutes with `+1`; so `F_H^j([0,1))` lies in an interval of length 1, `floor(F_H^j)` has one cut, and there are
   at most `k+1` internal words of length `k`. `S_k + 1 > k lam`. Two odd starts with one word differ by a
   multiple of `2^(S_k+1) > 3^k >= H`. Hence `m - k + 1 <= k + 1`. Valid for every real `H > 1`.
5. **Growth under the eventual bound.** The sites of a record gap lie in `[H, 2H)`, `H` their minimum (`2H > y`
   by parity), so `g <= 2 ceil(log_3 y) + 1`; `eta_g <= 2g/(3 y ln 2)`. Once `eta_g < ||g lam||` the integer part
   of the gain cannot be negative, so the gain is at least `||g lam||`; then `O(s^(A+1))` gaps of length `O(s)` up
   to log height `s`. Elementary variant: `||g lam|| >= 1/Q - g/Q^2 >= 1/(2Q)` for `g <= Q/2`; `O(Q^2)` steps to
   pass `Q^2`, then `O(Q^2)` records of gap `<= Q/2` up to `exp(bQ)`: `t = O(Q^3)` (`b = 1/4` works for `Q >= 54`).
6. **Counting.** Words of width below 1 are the `k+1` mechanical words, and the compactness argument is correct
   (bounded letters; at most one phase at 0; either endpoint equals a one-sided shift of the intercept). In the
   band `2^(S_m+1) >= 3^m/(1+delta_k) >= 54 H` exceeds the width `< 2H`; letters are at most 3, so there are at
   most `3^k (k+1)^(m/k)` words of length `m` and at most `m + 3^k (k+1)^(m/k)` steps; summing over `O(log M_t)`
   geometric intervals, `t <<_k M_t^(a_k) + log^2 M_t`, `a_k = log(k+1)/(k log 3) -> 0`, `M_t <= (2+eta) x_t`.
7. **Stalled highs.** `M_(t+k) >= (1+eta) M_t` eventually would give `x_(t+jk) >= (1+eta)^j x_t/(2+o(1)) >= 2 x_t`.
   So windows with `M_(t+2n) < (1+1/n) M_t` occur arbitrarily late; the diagonal limit satisfies
   `u_(j+1) = u_j + lam - e_j` in `[0,1]`; density of the phases gives width exactly 1, so the ratios tend to 2;
   phase 0 occurs at most once, as `u = 0` (lower coding) or `u = 1` (upper coding).
8. **External input.** Only [`bugeaud-2022-two-logarithms`](../../../../sources/bugeaud-2022-two-logarithms.md),
   only for the existence of one exponent `A`. I read the statement in the linked PDF (p. 2): Theorem 1.1, (1.2)
   is `log|Lambda| >= -c_1^n h*(alpha_1)...h*(alpha_n) log B` for nonzero `Lambda`, `B = max(3, |b_i|)`. With
   `(3, 2)`, `(g, -p)`, `B <= 3g` it gives `||g lam|| >= a g^(-K)`. "For every `A` such that ..." needs no input.
   The source node's "What we use" records the positive cycle form only; a dated line there would record this use.
9. **Certificate.** `check_record_returns.py` exits 0 with and without `-O`, with and without `--check`, under
   Python 3.9.6, 3.10.17, 3.12.10, 3.13.11 (16 runs, under 1 s each), and reproduces the receipt byte for byte. No
   `assert`, standard library only, no wall-clock data. It tests what the README says: `q`, the block and the
   least first gain by exhaustive search over homogeneous paths for six caps (three at threshold equality);
   record dates and drawdown on integer paths; the octave bound for odd starts below 6000. Five mutations of a
   scratch copy (`k` for `2k`, cap lowered 1%, strict gain, horizon `q - 1`, altered receipt) exit 1.

## How

My scripts (standard library, exact integers, one process, under 25 s each) are kept outside the repository.

| Script | Content | Result |
|---|---|---|
| `t1_first_return.py` | every odd `3 <= y < 10^6` taken as a current high, 15 caps `D_0` from 1 to 199/100 (`q` = 1, 2, 7, 12, 53): first event among "new high" and "drawdown above `D_0`" | always within `q` steps; every new high at gap `g` has gain `> 2^(f_g) >= 2^(f_q)`. Only exceptions: `y = 9` (cap 13/10) and `y = 33` (cap 7/4) stay inside the cap for `q` steps (small `y`; the lemma is asymptotic). Gaps seen: 1, 2, 4, 6, 7, 9, 11 |
| `t2_sharpness.py` | the extremal words rebuilt from `floor(j lam)` and realised backwards from `(4^m - 1)/3`, `m` found by 3-adic lifting; nine caps from 1 to 19/10; up to 12 blocks (`q = 1`), 6 (`q = 2`), 2 (`q = 7`), 1 (`q = 12`); two `m` each | 46 segments, starts of 68 to 13,701,093 bits: exact letters, new highs exactly at the multiples of `q`, `M_i/x_i <= D_0`, next odd state 1, total gain between `2^(b f_q)` and `2^(b f_q) (1 + 10^-12)` |
| `t3_octave.py` | octave bound on every prefix from every odd start below `3*10^6`; the three steps of its proof for every integer `H <= 3000`; gap bound for every odd `y < 3*10^6` | 1,987,917 prefixes, longest 15 steps, no violation, largest steps/`ceil(log_3 min)` = 9/7 (bound 2); receipt values 3963 and 9 reproduced at 6000; at most `j+1` words of length `j`, `2^(S_j+1) > 3^j`, distinct sites have distinct `k`-words; longest gap stay 16 sites at `y = 2581153` (bound 29); every new high has gain `> 2^(f_g)` |
| `t4_words.py` | all internal words of `[H, 2H)` by exact enumeration (residue class and interval of starts) for 400 random `H` of 8 to 133 bits; words of width `< 1`, `k <= 13`; words of `k`-step integer segments with ratio `<= 2(1+delta_k)` at heights `10^12`, `10^20`, `3^60`, `k` = 2, 3, 5, 8, 11 | at most `i+1` words of each length `i`, one start per word at length `k`, longest word 86 steps, never above `2k`; exactly `k+1` words of width `< 1`, equal to the mechanical list; with `1+delta_k = 2^(gamma_k/2)` only the `k+1` list words occur; with `2^(1.5 gamma_k)` 1, 3, 1, 6, 12 other words occur |
| `t5_dioph.py` | convergents `P/Q` of `lam` (120 digits); `2Q dist(g lam, Z)` for `1 <= g <= Q/2` | `Q^2 abs(lam - P/Q) < 1` for 20 convergents; minimum `>= 1.60` for the 12 denominators from 2 to 190537 |
| `t6_band.py` | bands `[H, 2(1+delta_k)H]`, `k` = 4, 11, 20, 120 random `H` of 24 to 119 bits, exact enumeration | every word of length `ceil(log_3 H)+4` has one start, its `k`-blocks are in the list, the count bound holds |

**Controls.** The conclusions about the fixed orbit are conditional on unboundedness, which no control has
(cycles of `3x+5`, `3x+7`, `3x+13`, `3x+61`; negative cycles through -1, -5, -17): nothing is excluded there. The
proofs use nothing specific to `d = 1` and hold for every `3x+d`, `d > 0`. The only unconditional statement that
restricts cycles is the octave bound: a cycle inside one octave with minimum `L` has period at most
`2 ceil(log_3 L) + 1`. The 194 actual cycles inside one octave found for `d < 400` coprime to 6 (seeds below 600)
satisfy it, smallest slack 3 (`3x+23`, cycle `7, 11`); no prefix violates the bound for `d` = 5, 7, 13, 61 (starts
below 300000). Positivity is used twice: `eta_j > 0` (on negative orbits the gain bound holds only up to `o(1)`)
and the upward jump of `F_H` (downward for `d < 0`: the lift is not monotone; no violation found on `3x-1`).

## Findings

No ERROR. No GAP.

1. **MINOR (frontmatter claim, wording).** "The lower rate f_q/q in bits per odd step is attained in the limit on
   arbitrarily long finite segments satisfying the same drawdown bound and then reaching 1." True, but it drops
   what the Statement says: any cap `D_0`, high measured from the segment start, limit in the height, segments
   of other orbits. Proposed: "The rate f_q/q bits per odd step cannot be improved on finite data. For every cap
   D_0 in [1,2), with q defined from D_0, and every b>=1 there are orbit segments of bq odd steps at arbitrarily
   large heights with M_i/x_i<=D_0 (high measured from the segment start), new highs exactly at the multiples of
   q, total gain tending to b f_q bits as the height grows, and next odd state 1." Likewise "late windows have no
   uniform doubling time" could read "for every L there are arbitrarily late t with x_(t+L)<2x_t".
2. **MINOR (notation).** Four symbols have two meanings in the Proof: `eta` (the correction `eta_j`; the slack in
   "Choose $\eta>0$ sufficiently small that $(2+\eta)(1+\eta)\le2(1+\delta_k)$" and in "some fixed $k,\eta>0$"),
   `b` (number of blocks; "a small absolute $b>0$"), `m` (integer part in `F_H(m+u)`; exponent in `(4^m-1)/3`;
   number of internal steps; `m = ceil(log_3 H)+4`), `Y` (next record; left end of `[Y,(1+\eta)Y)`). Each is defined
   where used, so nothing is wrong. Suggested: `theta` (slack), `beta` (constant), `n` (lift), `Z` (intervals).

## Remarks

1. **The octave lemma** is finite and unconditional and is what the certificate tests, but it is in neither the
   claim nor the Statement; it could be stated there or be a node of its own. Its spacing step is statement 1 of
   [`divergent-orbit-itinerary-complexity`](../divergent-orbit-itinerary-complexity/README.md); the cycle
   counterpart is [`narrow-cycles-are-mechanical`](../../../cycles/results/narrow-cycles-are-mechanical/README.md).
2. **The list lemma can be made explicit.** A height difference `n lam - p` of absolute value at least 1 is at
   least `1 + ||n lam||`, so a non-mechanical word has width at least `1 + gamma_k`, `gamma_k` the least `||j lam||`
   for `j <= k`; any `delta_k` with `log2(1+delta_k) < gamma_k` works above `k/(3 ln 2 (gamma_k - log2(1+delta_k)))`.
3. **Certificate coverage.** A hit of 1 is tested for one block and `q <= 7` only, the octave bound below 6000
   only. The gap bound, the list lemma, the band count and the Diophantine steps are not in it (the README does
   not say they are). CI calls the script without `--check`: it rewrites the receipt (same bytes), not compares.
4. **README Remarks.** "A trajectory may cross below half its running high and still escape" means that this
   argument does not exclude it; no escaping trajectory is known. Suggested: "Nothing here excludes an escaping
   trajectory that crosses below half its running high."

## What I could not check

- **The asymptotic statements on data.** No unbounded orbit is known, so the growth bounds and the mechanical
  limit rest on the written argument, which I re-derived line by line; the scripts test its finite steps.
- **The proof of the external theorem.** I compared the statement only (the source is `cited`).
- **The paper cited in the Remarks.** I saw a machine summary of the linked page only (title "The order of odd
  Collatz states within a factor of two"; Theorem 1 on octaves and critical division words); it agrees with the
  Remark, which is context and not an input.
- **Novelty** was not assessed. **Lean:** none. `tools/check.py` passes (656 nodes, 0 errors, 0 warnings);
  `tools/build_map.py` was not run (it writes `MAP.md`).
