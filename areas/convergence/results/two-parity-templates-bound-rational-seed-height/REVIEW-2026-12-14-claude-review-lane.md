# Review of two-parity-templates-bound-rational-seed-height, 2026-12-14: HOLDS WITH CORRECTIONS

- **Verdict.** HOLDS WITH CORRECTIONS (wording only). I found no mathematical error and no gap. (7), (8), (1),
  (5), lemma (6) and the two corollaries (interruptions, late error) are proved as stated, with the stated
  constants. The three corrections below are MINOR: they change no statement, constant or proof step.
- **Reviewer.** Claude review lane (Fable 5.2; independent subagent; directed by Santiago Armstrong). I did not
  write this node and took no part in its authoring session (OpenAI Codex, GPT-6). I saw only the committed
  files. I read the certificate before writing my own scripts; they share no code and no test data with it.
- **Version reviewed.** Commit `52dd60b`. Blobs: `README.md` `5ea54ea63a2f`, `check_automatic_prefix.py`
  `eb874a7af6fc`, `check_automatic_prefix.json` `ff45c098045d`.
- **Scope.** The whole node: frontmatter claim, Statement, every step of the Proof, the Remarks that carry
  mathematics, the certificate and its receipt, the controls. The map is the unabsorbed shortcut map `T_d` of
  `3x+d`, `d` positive and odd, on rationals with odd denominator; every count is on the shortcut clock.

## What I checked

1. **Claim against proof.** The frontmatter claim is (7), then (8), then a pointer to (1) and (5). Quantifiers
   agree with the proofs (every `p`, `d`, rational seed with odd denominator, pair of distinct words of equal
   odd count, order, `0 <= h < p`, `N`; nothing asymptotic). (7), (8) carry the repeat alternative; (1), (5) need
   none. Nothing external is used; nothing is claimed about convergence, boundedness or the absence of cycles.
2. **Affine prefix, (2), (3).** `0 <= c_W <= 3^p - 2^p`; a cylinder is the one class `x = -d c_W / 3^s` modulo
   `2^p`, so distinct words of equal weight have constants distinct modulo `2^p` (more than is used). (2):
   numerator at most `M (2M|u| + 2dM v)`, denominator at most `d M^2 v`. (3): re-derived a second way
   (`rho_i = q rho_(i+1) + t_i`); it holds when `a`, `b` are half-integers, `|2A/D|_2 <= M/2`, and it is sharp.
3. **(7), first case.** A nonzero kernel vector exists (rank at most 15, 16 unknowns); its entries are minors
   of a `0, +-1` matrix, so at most `15!`; `E != 0`. `|a_m| <= 8 * 15! < 2^44` gives `v_2(a_m) <= 43 < p`, so
   `a_m q^m` dominates; the perturbation `B^-510` is below `2^-44 B^-m` for `m <= 508`; the cleared numerator
   is at most `16 * 15! * H(R) J^7`; `2^(15p) / (3^(9p) (3/2)^p) = (2^16/3^10)^p`; the constant is `2^46`.
4. **(7), second case.** For `8 <= n <= 501` the coefficient of index `n + b <= 508` has no `C` term and reads
   `E_b g_n + ... + E_7 g_(n+b-7) = 0`: `g_n` is a function of the seven previous signs. 129 histories, 128
   values: `i < j <= 136`, periodicity from `i` through 501, `e floor((502-i)/e) >= 503 - j >= 367`. Each copy
   multiplies `u` by `3^(q_W)/2^(ep)`; `u = 0` gives `T^(ep)(z) = z`; otherwise `2^(367p) <= (d+1) 3^(128p) H(z)`,
   `H(z) <= (d+1)(3/2)^(136p) H(x)`, and `2^503/3^264 > 2^16/3^10` since `2^487 > 3^254`. The split is complete.
5. **(8).** `g_(hL+i) = g_(hL) g_i`; the two coarse words are distinct with equal odd count; `r <= L - 1` and
   `513 L <= N` leave room for 512 coarse blocks; the alignment `p r` is below the coarse width; `L > N/1026`.
   The proof gives `p N gamma < 1026 log(...)` for `N >= 513`, which is stronger than (8).
6. **(1).** `F(z) = (1 - z) F(z^2)`; `(1+z)F - 1 + 2z^2 = 2z^6 + ...`; (4) needs `B^(N-2-6L) >= 2`, and
   `N - 2 - 6L >= 2`; numerator at most `5 H(r) J^(3L-1)`; `6 log B - 3 log J >= 3p log(4/3)`; `L > (N-4)/12`;
   `(4/3)^31 > 3^8`. The offset 35 is the best this argument gives.
7. **(6) and (5).** (6) is a statement about the 11 signs `t_h, ..., t_(h+10)`; the reduction to slices of two
   adjacent aligned 32-blocks is correct. Coefficient sum of `C`, `E` at most 9; `N - 2 - r - mL >= 3`;
   `7 log B - 4 log J - p log(3/2) >= p log(256/243)`; `eta > 1/440`; `2 log 3 / eta = 927.5 < 1396`.
8. **Corollaries.** Interruptions: `log(3/2)/eta = 171.2 <= 220`, and `i -> 221 i + C + 1` iterated `f + 1`
   times from 0 gives `(C+1)(221^(f+1) - 1)/220`. Late error: the pulled-back point has odd denominator,
   follows the prescribed prefix (an inverse odd step `(2z-d)/3` is odd), and has height at most `(2d+1) 3^h H(x)`.
9. **Certificate.** From the repository root, `python3 <script>` and `python3 -O <script>` exit 0 (Python
   3.9.6 and 3.12; also 3.10 and 3.13 with `-O`), in about 1 s, and print the committed receipt byte for byte.
   There is no `assert`; every check goes through `require`, which raises; seven one-line mutants of a copy
   (wrong orders, a wrong gain, a wrong copy count, a narrower range in (6), a false final bound) all exit 1
   under `-O`. It tests what the README says: (6) exhaustively (128 slices, 94 distinct, 12 triples); exact
   valuations for (4) on 300 seeds and for (6) at `q^L` on 80; the pullback on 120; five 512-block samples
   of (7) (`m = 15, 15, 508`; period 2; a fixed point). `tools/check.py`: 656 nodes, 0 errors, 0 warnings.
10. **Controls.** The proof never uses `d = 1` or positivity, so the question is whether the conclusions are
    harmless on actual cycles. They are. (7): on the 251 points of the cycles of `3x+5`, `3x+7`, `3x+13`,
    `3x+61` (seeds up to 20000), of the negative `3x+1` cycles through -5 and -17 and of the cycle (1, 2), with
    `U` a power of the cycle word of length `p >= 400` and order `U^512`, the displayed bound is false on 58
    points and the repeat alternative holds on all 251: the alternative is what protects (7), and (8) is
    stated for nonrepeating segments. (The word of the fixed point -1 is constant; it has no second template.)
    (1), (5): a Thue-Morse coding of two distinct words of equal length is not eventually periodic, so no
    cycle follows it forever; on these cycles the longest rooted match is `N = 5`. On 544 rational cycles
    whose parity word is a Thue-Morse prefix (integer cycles of `3x+d'`; common factors up to 301 bits) (1)
    holds with a factor at least 6.7 in the logarithm.

## How

My scripts: standard library only (Python 3.9.6), exact arithmetic, nothing imported from the repository, kept outside it.

| Script | Content | Result |
|---|---|---|
| `t1_constants.py` | every constant and exponent identity of the README | all hold |
| `t2_affine.py` | all words with `p <= 12`: size and distinctness of `c_W`; cylinders built bit by bit from the definition against the closed form, `d` in {1, 3, 5, 7, 13, 61, 999}, `p <= 8`; height growth on 1,180,000 (seed, step count) pairs, rational seeds of both signs | no failure; largest `H(T^n x) / ((d+1)(3/2)^n H(x))` is 0.941 |
| `t3_rooted_tm.py` | (2), (3), `D_L`, (4), the numerator bound and (1) on 28,400 seeds: 71 word pairs (all with `p <= 4`, three longer), `d` in {1, 5, 7, 13, 61}, 16 lengths including the limit cases `N = 6L + 4`; seeds are the smallest-height rationals of the cylinder (lattice reduction) and two integers | no failure; (3) is an equality on 14,148 seeds; smallest `5 H(r) J^(3L) / (2 B^(6L))` is 44 |
| `t3b_all_seeds.py` | (1) and (5) for every rational seed of a cylinder at once: a certified shortest vector `b_1` of the lattice `u = x_0 v mod 2^n` gives `H(x) >= norm(b_1)/sqrt 2` | (1) on 4,686 cylinders, `36 <= N <= 256`, with a factor at least 5.58 in the logarithm; (5) on 144 cylinders, `p` = 2 and 3, `1401 <= N <= 3000`, nine phases |
| `t4_phase.py` | (6) for every phase `h < 2^17` from the series itself; then the alignment, `F_(hL)(q) = D_L F_h(q^L)`, the valuation `p L m + 1`, the numerator bound, `H(R) >= B^(7L)/(5 J^(4L))` and (5) on 16,200 seeds, 18 phases up to `2^20 + 5` | a witness for every phase, `m` = 7, 8, 9, 10 in proportion 9 : 1 : 1 : 1; degree 3 is needed (1,366 of the first 4,096 phases have no witness of degree 2); smallest `5 H(R) J^(4L) / B^(7L)` is 88 |
| `t5_two_templates.py` | (7). A: all `2^15` initial sign patterns, every kernel vector made of leftmost pivots and one further column, and the forced continuation of each. B: first case on orbits (exact valuation, numerator bound, the chain with its true constants). C: second case on orbits | A: 37,832 vectors, `E != 0`, largest coefficient 36; 5,800 can vanish through degree 508, all with `e <= 18`, `j <= 26` and at least 486 covered positions; the others break by index 21. B: 10,760 exact valuations for `p <= 6`; 117 for `p` in {48, 49, 53, 64} with 512 blocks and `m` in {15..19, 388..390, 464..466, 505, 508}. C: 60 forced sequences; divisibility and size on 185 seeds, exact return on 370 periodic seeds |
| `t6_controls.py` | item 10 | as stated there |
| `t7_pullback_gtm.py` | late-error pullback on 6,000 seeds (any clock `h`, damaged prefix); index arithmetic and block structure of (8) on 300 random directives | no failure; in fact `H(x') <= (d+1) 3^h H(x)` |

## What I did not check

- **Relation to earlier work.** I did not open the links (two files of Sodelin, the rStation papers 103, 104,
  173 and 236, Bugeaud and Yao). The attributions and the description of Bugeaud and Yao's remark are
  unverified, and novelty is not assessed. No step of the proof uses any of them.
- **The range where (7) and (8) say something.** (7) is non-trivial only for `p >= 333`
  (`50 log 2 / gamma = 332.5`) and (8) only for `p (N - 513) > 3.4 * 10^5`, out of numerical reach. The numerics
  confirm every step of their proofs, not their conclusions; those rest on the written argument, which I
  re-derived. For (1) and (5) the conclusions themselves were confirmed on the sampled cylinders (`t3b`).
- **Lean.** There is none for this node.

## Findings

No ERROR and no GAP.

1. **MINOR (README, "Arbitrary order of two blocks", first case).** "The height before alignment satisfies
   `H(y) <= (d+1)(3/2)^p H(x)`." `y = T_d^h(x)` is the state after the `h` alignment steps, and the estimate
   behind the bound is given only later, under "Starting at an arbitrary phase" (it is used again for `H(z)`
   in the second case). The bound is correct. Proposed text: "The aligned state `y = T_d^h(x)` satisfies
   `H(y) <= (d+1)(3/2)^h H(x) <= (d+1)(3/2)^p H(x)`, because every step obeys `|T_d(z)| + d <= (3/2)(|z| + d)`
   and every iterate has a denominator dividing the original odd denominator."
2. **MINOR (certificate, `check_source`, lines 86 and 88).** `while 12 * scale <= count - 8:` and
   `require(6 * scale <= count - 8, ...)` take the largest dyadic `L <= (N-8)/6`; the README says "choose the
   largest dyadic `L <= (N-4)/6`". The two rules agree on the three tested lengths 32, 72, 120 (`L` = 4, 8, 16)
   and differ at `N` = 16, 28, 52, 100 (README 2, 4, 8, 16; script 1, 2, 4, 8), so the certificate never runs
   the README's rule at its limit `N = 6L + 4`. Proposed: `count - 4` in both lines. A copy with that change
   reproduces the committed receipt byte for byte, and a copy run on the lengths 16, 28, 52, 100 also passes.
3. **MINOR (README, notation).** Several letters have two or more meanings inside the Proof: `b` (in
   `c_i = a + b t_i` and in `r`; least index of a nonzero coefficient of `E`; quotient in `h = 32b + j`), `a`
   (half sum; rank), `u` (motif; numerator of `x`; exponent in `E`; the quantity `(3^(q_W) - 2^(ep)) z + d c_W`),
   `h` (alignment steps; "numerator of absolute value `h`"; phase of `F_h`; clock of the late error), `C`
   (polynomial; constant of the interruption bound). Each use is defined where it occurs and nothing is wrong,
   but the second case of (7) uses the index `b` and the quantity `u` a few lines after `R`, which is built
   from the other `b`. Suggested: `beta` for the least index, `rho` for the rank, `w` for the centred
   quantity, `K` for the interruption constant, `tau` for the late-error clock.

## Remarks

1. **Slack, none of it needed.** The proofs give `2^46` in (7), `p N` in place of `p (N - 513)` in (8) for
   `N >= 513`, `10` and `932` in place of `32` and `1400` in (5), and `(d+1) 3^h` in the late-error bound. The
   coefficient bound `15!` is far from the truth (36 in part A, for kernel vectors built from leftmost pivots).
2. **Certificate and (7).** The certificate exercises (7) on five samples and does not prove it, as the README
   says. It replays the alignment bits only; the 512 blocks are guaranteed by the pullback (my script replays
   them). Its check of (3) is one unit weaker than (3), correctly: the `N`-term truncation is itself off by `B^-N`.
3. **Structure.** The node holds several separable results ((7) with (8); (1); (6) with (5); two corollaries).
   The earlier works are cited by URL, with no `sources/` node; they are not inputs, so `assumes` is rightly empty.
