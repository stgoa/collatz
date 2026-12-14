# Review of departures-from-periodic-parity-blocks, 2026-12-14: HOLDS WITH CORRECTIONS (wording only)

- **Reviewer.** Claude review lane (Fable 5.2; independent subagent; directed by Santiago Armstrong). Not an
  author; I saw only the committed files (authoring session: OpenAI Codex, GPT-6). My scripts are my own.
- **Version reviewed.** Pull request 306 at commit `33e09a1`. Blobs: `README.md` `18155693b251`,
  `check_periodic_blocks.py` `68678250cc20`, receipt `17317c7bd5ff`, source node `0be778f9d96b`.
- **Scope.** The whole node (claim, Statement, Proof, Remarks, certificate, receipt) and the source node with
  its links. Map and clock: the shortcut map on positive integers, continued through 1; shortcut steps.
- **Verdict.** HOLDS WITH CORRECTIONS. No mathematical error and no gap: I re-derived every inequality and
  constant, and all hold, most with a wide margin. The corrections are wording and metadata; the one that
  matters is the last sentence of the frontmatter claim (finding 1). The result does not depend logically
  on the source listed under `assumes` (finding 3).

## What I checked

1. **Preliminaries, clean runs.** `c_v` is the sum over the ones at position `j` of `3^(ones after j) 2^j`, so
   `0 <= c_v <= 3^d - 2^d`, zero only for the all-even word; `T(u)+1 <= (3/2)(u+1)`. At an uncharged block
   `B u_(i+1) = a u_i`, so `B^l | u_i` on a clean run of length `l`; `u_i = 0` exactly when the block returns.
2. **Contracting case.** "`log|u_i|/d <= C_x + f`" is terse; reconstructed: `|u_i| < 2^d max(x_i+1, 3^d+1)`, the
   maximum does not grow at clean blocks and grows by at most `(3/2)^d` at charged ones, `log2(3^d+1) <= 2d`,
   so `log2|u_i|/d < 3 + log2(x+1)/d + 0.585 f`. Then `f >= sqrt(m) - (C_x+2)/2`, with `C_x <= 5 + log2(x+1)`.
3. **Expanding case, (2), (3).** `a > B` forces `p >= 1`, so `c_w >= 1` and `x_i+1 <= u_i <= 3^d (x_i+1)`; at a
   charged block `u_(i+1) <= (9/2)^d u_i`. For (3): `f <= J^2-1` and `delta <= 1/(4(J^2+1))` give
   `m < m/4 + J^2 (C_x + 3J^2)`.
4. **Local estimate, parameters and grid.** From (4), `log2 G <= 6 + (L/64 - 1) + 7L/32`, so
   `G^2 <= 2^(L-18)` already for `L >= 53`; then `r >= 4096 G`, `r >= 2^(L/2+3) - 1 >= L`, `n <= 2^(6+7L/32) <= 2^r`.
   `|j - kN/G| < N/(128G) < (M+64)/128` and `k (N/G - M) < 64G`, `0 <= k <= G`, give `|j - kM| < r`. The interval
   `[s+iM, s+(i+1)M) = [(i+1)M - r, (i+2)M - r)` meets only the neighbourhood of `(i+1)M`: charged offsets lie
   in `1..2r-1`. `t+n-1 < G` at `t = Hn/2` and `s+(G-1)M < GM <= N`: every interval used is in the window.
5. **Local estimate, recurrences.** (5) by substitution; bracket 0 at uncharged indices, at most `3 * 3^(2d)`;
   `0 <= k_i <= 2dF`; (6) from `x_(i+1) >= 3^(q_i) x_i / B`, `c >= 0`, `y >= 1`. `Q Z_(j+1) = A Z_j + D h_j` with
   integer `h_j`, `|h_j| <= 2^(5dr) a^(2r) <= 2^(8.17dr)`. "`A/Q >= 2`" is given without reason:
   `delta d M = 64 delta d r >= 512 r/H >= 1`, since `delta >= 8/H` and `r >= 65536 H`.
6. **Local estimate, collision.** A collision of `X_t` forces `Q | sum (e_i - e'_i) h_(t+i)` (`D` odd), and
   `2nRU <= 2^(1+r+57dr) < 2^(64dr)`, so it persists; `P` is injective (digits below `R < Q`, `A` odd);
   `Z_t >= 2^(32 delta H d r n) >= 2^(256drn)` against `2KnRA^n <= 2^(1+r+59dr+102drn)`. At `t = 0` the exponent
   for `X_0` is at most `(49.2 + 38.5 n) d r <= (53+41n) d r < 48 d r n`: too few values for `R^n` distinct ones.
7. **Full prefix, uniform version.** `H delta < 40` (`H = 64` if `delta >= 1/8`, else `H < 16/delta`);
   `H < 64(J^2+1)`. Windows disjoint and inside the first `m` blocks; at least `J/28 - 29/28 >= J/40` of them
   for `J >= 97` (uniform: `J/56 - 59/56 >= J/80` for `J >= 197`), each with more than `(k+13)/32 > J/64`
   charges: `f > J^2/2560`, resp. `J^2/5120`, so `4096` and `8192` are safe. `J^2 m^(2/3) = o(m)`, `o(2^(3J/4))`.
8. **Symbolic example.** Cube-freeness of `t`, no twelfth power in the interleaved word, `f >= floor(m/12)`:
   re-derived. The number 12 is sharp for the word `1` (`1^11` occurs).
9. **Claim against proof.** Map, clock, quantifiers (all `m >= m_0(x)`, simultaneously in `d`, `p`, the words),
   alternative and constant are what is proved. Nothing is claimed on convergence, boundedness or cycles.
10. **Source.** Through a fetch tool: pinned `paper/growth.tex`, `Solution.lean`, the linked run. Title, author,
    date agree; sections 2 to 5 are the grid, the common multiplier, the persisting integer relation, the
    passage to all times; section 6 bounds the number `B_x(b,m)` of blocks containing an even input; eight
    Lean targets; run marked successful at that commit. The source node is accurate; only the method is used.
11. **Certificate.** Checks (5), (6), clean-run identity and divisibility, the cycle exceptions, a finite part
    of the symbolic example, as the README says; no `assert`. `python3 <script>` and `python3 -O <script>` exit
    0 under Python 3.9.6, 3.10.17, 3.12.10, 3.13.11, output equal to the receipt; `tools/check.py`: 0 errors.

## How

Scripts: standard library only, nothing imported from the repository, kept outside it; all exit 0, no failure.

| Script | Content | Result |
|---|---|---|
| `t1_affine.py` | all 16,382 words with `d <= 13`: closed form and range of `c_v`, cylinder seed, clean-block identity, injectivity of `c_v`; the height step for `u <= 200000` | as in item 1 |
| `t2_orbits.py` | true orbits of 300 small seeds and 17 seeds built to follow a word for long; the reference sequence of least charge avoiding the first alternative, by dynamic programming over all words and changes; items 1 to 3 on the minimiser | 10,671 contracting and 7,314 expanding cases; `m <= f+(f+1)(C_x+f)` and `m <= f+(f+1)(C_x+delta m+3f)` hold (largest left/right `0.877`, `0.740`); `f >= sqrt(m) - (C_x+2)/2` holds |
| `t3_recurrence.py` | planted itineraries with spoiled blocks and reference changes, a positive seed of the cylinder, the true map: (2), (5), (6), bracket bound, range of `k_i`, contracting height rule, clean runs | 792 orbit segments, 58,608 blocks, 6,280 charges |
| `t4_grid.py` | item 4 with the node's constants in exact integers, `L` from 512 to 2048, charged indices planted at the extreme admissible positions; existence of `q` by exhaustive search for `F <= 2` | 169 parameter sets, 12,156 indices |
| `t5_collision.py` | items 5 and 6 at toy scale (`r <= 3`) on genuine orbit segments: `D` divides `Q Z_(j+1) - A Z_j`, bound on `h_j`, persistence identity, approximation by `P(e) Z_t`, decoding of `P` | 72 segments, 504 intervals (375 with `h_j != 0`, 51 of them negative), 14,400 identities |
| `t6_constants.py` | every exponent inequality of items 4 to 6 in exact rationals at the worst corner (`r = L = 512`, `F = 16`, `n = 64`, `d = 1`) and elsewhere; the chain from (4) for `512 <= L < 6000`; window counts for `J <= 20000` | all hold; the window counts suffice from `J = 84` (uniform: `168`) |
| `t7_symbolic.py` | item 8 on 32,768 letters by another method (periodic runs); all `d <= 40`, all references by dynamic programming | largest power in `t`: 2; in the interleaved word: 11, only for the word `1`; no cube containing a zero; least `f/m = 0.125` (`d = 1`) |
| `t8_controls.py` | the controls below | 22 cycles of `3x+b`; three negative cycles |

**Controls.** For `3x+b` the intercepts are multiplied by `b` and the identities are unchanged (the certificate
checks (5), (6) for `b` in `{1, 5, 7, 13, 61}`; I did not redo the constants for `b > 1`). The conclusion is
harmless: each of the 22 positive cycles of these maps reached from seeds `<= 3000` is contracting and is the
fixed point of its word (`u = 0`), i.e. the first alternative; for block lengths not divisible by the period
the least count is linear in `m` (smallest `f/m = 0.167`, `d <= 9`, `m = 96`). Negative integers are excluded by
positivity, used in "`x_i+1 <= u_i`" and in (6): the cycles through `-1`, `-5`, `-17` have expanding words
(`3 > 2`, `9 > 8`, `2187 > 2048`) followed forever with `u = 0`. On every orbit that reaches 1 the Statement is
true for trivial reasons (first alternative, or at least half of the later blocks charged).

## Findings

1. **MINOR, frontmatter `claim`, last sentence.** "A binary sequence with exponential multiplicative growth
   satisfies a stronger linear bound for the same test." Read as "every such sequence" it is false:
   `(1110)^infinity` has slope product `27/16` on every aligned block of four and count 0 for `d = 4`,
   `w_i = 1110`. The Remarks prove it for one sequence. Proposed: "There is an explicit binary sequence, not
   claimed to be the parity sequence of any integer, with at least three ones in every aligned block of four,
   for which the same count is at least floor(m/12) for all d, p and reference words." Same field: "from each
   fixed integer x" should read "from each fixed positive integer x".
2. **MINOR, `title` and `#` heading.** "Positive orbits must depart from periodic parity blocks at every period
   length." False as a sentence for every orbit that enters a cycle, hence for every known orbit (`x = 1`,
   `d = 2`: the block is `10` forever); the claim's first alternative covers it, the title drops it. Proposed:
   "Positive orbits depart from periodic parity blocks at every period length unless a block returns to its
   start".
3. **MINOR (metadata), `assumes: [banthia-2026-growth-of-individual-orbits]`.** No statement of the source is
   used: the Proof adapts its method and proves every step itself. By SCHEMA section 3 `assumes` lists inputs
   taken without proof and makes the node conditional, so MAP.md shows a self-contained result as resting on
   an external manuscript. Either remove the entry (the link in the Proof stays; MAP.md already lists sources
   used by no node) and regenerate MAP.md, or keep it and add to the Statement: "No statement of the source
   is used: its method is adapted and every step is proved here."
4. **MINOR, presentation.** (a) Two steps need one more line each. After "length at most `log|u_i|/d <= C_x+f`"
   add "(because `|u_i| < 2^d max(x_i+1, 3^d+1)` and `log(3^d+1) <= 2d`)"; after "`A/Q = 2^(delta d M) >= 2`" add
   "(`delta d M = 64 delta d r >= 512 r/H`, with `delta >= 8/H` and `r >= 1024G >= 65536H`)". (b) `q` is the
   pigeonhole multiplier and also `q(v)`, `q_i`; `k` the window scale and `k_i` an exponent; `p` the odd count
   and, in the Remarks, a period. (c) "landing", "full surviving observation", "ordinary steps" are not
   defined here or in NOTATION.md; suggested: "from a start x <= sqrt(Y) followed for ceil((ln Y)^2) steps of
   the Collatz map, odd step and halving counted separately".

## Remarks

1. **Size of the threshold.** In the expanding case the proof says nothing below `m = 2^997` (uniform version:
   `2^665`), since the first window needs `L = ceil(J/2)+13 >= 512` (resp. `ceil(3J/4)+13`); with the largest
   `H` allowed by (3), condition (4) holds from `J = 3813` (resp. `2457`). The application to `ceil((ln Y)^2)`
   steps thus starts beyond `ln Y = 2^332`. "Sufficiently large" is correct; a sentence with these orders of
   magnitude would help. The contracting bound `f >= sqrt(m) - (C_x+2)/2` holds for every `m`.
2. **Relation to the source.** For the all-odd reference (`p = d`) the count `f` is the source's `B_x(d,m)`,
   for which it states the constant `1/160` and explicit thresholds (`J >= k_0+5`, `k_0 >= 247`; read through
   the fetch tool). This node adds all references of common odd count, contracting ones and changes included.

## What I could not check

- **The regime of (1).** For expanding references it starts at `m >= 2^997`; no computation reaches it. The
  local estimate and the final count rest on the written argument, which I re-derived; my scripts test its
  identities, its inequalities at the true parameter sizes and small-scale consequences only.
- **The source's proofs and Lean build**: not re-derived, not built; the logs of the linked run need a login
  and I did not open its report; I read the pinned files through a tool that returns a summary. Its
  verification section says it was produced by an AI system without human peer review; the source node does
  not record this. Nothing in this node depends on it (finding 3).
- **The comparison with `lyapunov-weaver-2026-periodic-dictionary-complexity`** (not opened); **novelty**
  (not assessed). There is no **Lean** for this node.
