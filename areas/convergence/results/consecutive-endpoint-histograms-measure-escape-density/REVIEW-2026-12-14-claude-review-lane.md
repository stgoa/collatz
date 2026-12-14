# Review of consecutive-endpoint-histograms-measure-escape-density, 2026-12-14: HOLDS WITH CORRECTIONS

- **Verdict.** HOLDS WITH CORRECTIONS, conditionally on the four inputs under `assumes`. No ERROR and no GAP:
  every step was reconstructed and every constant recomputed. The three findings are MINOR (wording and
  citation); the theorem, its constants and its proof are unchanged.
- **Reviewer.** Claude review lane (Fable 5.2; independent subagent; directed by Santiago Armstrong). I did
  not write this node and took no part in its authoring session (Codex, GPT-6). My scripts (standard library,
  fixed seeds) were written after reading the certificate, share no code with it and are not in the repository.
- **Version reviewed.** Commit `86318c4`. Blobs: `README.md` `8d8be1a57f56`, `check_endpoint_histograms.py`
  `ca2953194c13`, `check_endpoint_histograms.json` `9580d9ac2e52`.
- **Scope.** Claim, Statement, the three proof sections, certificate and receipt, the four inputs against
  their source nodes, controls. Raw positive `3x+1`, shortcut map and shortcut clock throughout, no
  absorption. Not checked: the proofs of the inputs (last section).

## What I checked

1. **Separation on an unbounded orbit** (Barina only). The states are distinct, so the orbit tends to infinity
   and stays above `F = 2^71`; only the first odd state can be divisible by 3 (`2y = 3n+1`). Shell of an odd
   unit `u`: `j = floor(log2(u/12))`, `h = floor(u/(3*2^j))` in `{4,..,7}`.
   - Capacity: words of length `j` and residues mod `2^j` correspond; a shell holds three lifts of a residue,
     one of them divisible by 3; `C(j-1, s-1)` words start odd and have `s` odd letters.
   - Distinct endpoints: `c(i) = i + floor(log2(x_i/12))` is unchanged by a halving and grows at an odd step
     (`(3x+1)/2 > x`), so it increases strictly along the odd sites. Interval: `T^j(u) = 3^s u/2^j + a`,
     `0 <= a <= (3/2)^s - 1`, maximal with the odd letters last (`(3x+1)/4` against `(3x+2)/4`).
   - Per cell `(h, s)`: at most as many sites as units in the interval, at most `2*C(j-1, s-1)` in shell `j`,
     weight `1/max(F, 3h*2^j)` nonincreasing in `j`. The greedy fill is the exact maximum of this relaxation.
   - Tail: `z^(j-13s/8) >= 1` for `j <= 13s/8`, `z = 3/4`; at most `2*3^s + (2/3)(3/2)^s + 2 <= 4*3^s` units;
     eighth powers `0.706991`, `0.800903 < (49/50)^8 = 0.850763`; `sum 1/(3h) = 319/1260`; tail `5.332e-4`.
   - Total `0.954261030 < 191/200 < 6(t + t^3/3) = 0.955241 < 3 ln(11/8)`, `t = 3/19` (margins `7.4e-4`,
     `2.4e-4`). So `P < 11/8` and `T^r(n) = n 3^j P/2^r` lies in a band. In `log_3` scale the bands of
     `B_(X,r)` and `B_(X,r+1)` occupy `[0, 0.3343]` and `[0.3691, 0.7034]` mod 1: disjoint exactly when
     `231/160 < 3/2` and `231/160 < 2`. The escaping integers of `B_(X,r)` have mass `e_X` at `r`, 0 at `r+1`.
2. **Equal weights on the phases.** `f(Tn) = zeta f(n)` everywhere; a meeting at equal time gives
   `f(n) = f(n+1)`. "Counted merger by time `t`" is a union of classes mod `2^t` with complement of proportion
   `P(A > t)`, so the exceptional set has upper density at most `P(A > t)` for every `t`. Pairs `(2m-1, 2m)`
   give `A(2Y) = zeta^-1 A(Y) + o(1)`; `f(3n+1) = f(n)` is exact for odd `n` and follows for even `n` from
   `f(n) = f(n+1) = f(3n+4) = f(3n+1)` off density 0, so triples give `A(3Y) = A(Y) + o(1)`;
   `|A(Y') - A(Y'')| <= 2(1 - Y'/Y'') + 1/Y''` gives the display. Inversion on `Z/p` gives `b/p` per phase.
3. **Reaching the cycles by clock `k`.** The cells `{m(n) = s}` partition the integers and their densities sum
   to 1, so every union of cells has a density (escape set, every basin). `(4/3)^5 = 1024/243 > 4` and
   `5/ln 2 - 2/ln(4/3) = 0.2614`, so `k - mu ln n >= 0.2614 ln X - 0.34` on `I_X`; tightness sends the late
   mass on the cells `s <= H` to 0 (finitely many minima, bounded delay); every other bounded start has
   `m(n) > H`. The bounded submeasures at `k` and `k+1` differ by at most twice the exceptional mass plus the
   `o(1)` of the ideal distributions; then `H` grows. Hence `e_X <= TV <= e_X + o(1)`, and the signed
   difference is `e_X + o(1)`: the escaping mass at `k+1` lies in `B_(X,k+1)`. An escaping orbit contains an
   odd unit `t` whose predecessors all escape; Lau gives them lower density `c(t) > 0`.
4. **Claim and inputs.** The frontmatter claim states map, clock, window, clocks and bands, names the
   condition of each sentence and claims nothing beyond the proof: a criterion, with no claim of convergence,
   boundedness or exclusion of cycles. All four inputs are under `assumes`; nothing else external is used.
   Barina: every `n < 2^71` reaches 1 (the source's Citation). Counted synchronization: as the source node
   and the author's TeX (opened) state it. Minimum law and clock: finding 2. Lau: as the source node and
   `lean/audit/phase6/StatementAudit.lean` state it (any target not divisible by 3).
5. **Certificate.** Exit 0 with `--check`, with and without `-O`, under Python 3.9.6, 3.10.17, 3.12.10 and
   3.13.11; no `assert`; it tests what the README says. Five mutants exit 1 under `-O` (finite bound lowered
   by `1e-9`, floor `2^70`, band factor `3/2`, inflated budget, wrong capacity). `tools/check.py`: 0 errors.

## How

| Script | Content | Result |
|---|---|---|
| `r1_budget.py` | the budget from the README text: plain fractions, `math.comb` at every `j`, my own unit count | sum over `s <= 600` is `0.953727852721 < 953727853/10^9`; first nonzero cell at `s = 42`; total with tail and `1/F`: `0.954261030` |
| `r8_floor_sensitivity.py` | the same budget at other floors (`s <= 400`) | `2^68`: 1.034812; `2^70`: 0.987452; `2^71`: 0.953727; `2^72`: 0.937649 |
| `r2_structure.py`, `r12_small_scale.py` | words and residues, capacity for all 65,528 odd units of the shells `j <= 13`; additive maximum over all words, `j <= 11`; 465 actual paths above `2^71` (random 400-bit starts, `2^a - 1`, starts just above `2^71`); every path from `n <= 200000` to 1 with the floor 24 | no failure; 53,910 and 6,915,797 odd unit sites: shifted clock strictly increasing, endpoints distinct, units, inside their intervals, never more sites than units in a cell (fullest: 3 for 7, start 27); product formula exact on prefixes |
| `r4_bands.py`, `r10_histograms.py` | integers `<= 4000` common to `B_(X,r)` and `B_(X,r+1)`, 1,836 pairs `(X, r)`; 8,370 values `n 3^j P/2^r`; the 13 receipt rows from the definitions of the Statement | none; all values inside `B_(X,r)`, their half-scaled copies outside; receipt rows identical |
| `r9_residue_classes.py`, `r5_phase.py haar`, `r6_haar_mc.py` | counted merger by time `t` as a function of `n mod 2^t` (`t <= 12`, lifts of both signs); the input `P(A > t) -> 0`, numerically: exact count of residues mod `2^t`, `t <= 18`, and Monte Carlo, 2,000 roots, to `t = 12000` | 65,520 pairs agree; 0.6057 at `t = 18`; 0.483, 0.288, 0.128, 0.094 +- 0.007 at `t = 100, 800, 6000, 12000`; `sqrt(t) P` flattens near 10 |
| `r5_phase.py pos` | `3x+1`, `n <= 3*10^6` | phase shares 0.5004 and 0.4996; `f(2n) = -f(n)` and `f(3n+1) = f(n)` (`n` odd) without exception; `f(n+1) != f(n)` for 30.3% of `[2^9, 2^10)` and 25.8% of `[2^20, 2^21)` |

**Controls.** The conclusion excludes no cycle and is harmless for `3x+d` and for negative integers.
- Section 1 uses positivity and `d = 1` through the floor only, and needs it: one period of the cycle `1, 2`
  has `R = 1 > 191/200`, and at the floor `2^70` the same budget is `0.98745 > 3 ln(11/8) = 0.955361`. The
  count also applies to one period of a cycle above the floor (the clock advances by one period per period)
  and gives `sum 1/u < 191/200` there, which excludes nothing.
- Section 2 applies verbatim to negative integers (same merger classes, same two identities) and predicts
  equal phase weights for the cycles through `-5` and `-17`. For `|n| <= 2*10^7`: `-5`, classes within 0.2%
  of `1/3`; `-17`, every character at most 0.012 except index 4 (conjugate to 7, the number of odd states;
  `2^11` is close to `3^7`), which falls from 0.1256 at `2*10^4` to 0.0897 and obeys both dilation identities
  to 0.004 and 0.008 at `|A(Y)| = 0.036`, `Y = 10^6`. No contradiction; a slow rate.
- For `3x+5` section 2 does not apply as written (the adjacent pair of the conjugate system is `(n, n+5)`),
  and the limits rest on Leen and Lau, which are `d = 1` only.

## Findings

1. **MINOR. Statement: the finite bound is conditional on the verified range.** "At **every** integer clock
   $r\ge0$," and its display carry no hypothesis; "on the stated inputs" comes only with the limit, while the
   frontmatter says "using the verified floor 2^71". The inequality is proved only through the floor (first
   control). Proposed: "Assume the verified range: every positive integer below $2^{71}$ reaches 1
   ([Barina](../../../../sources/barina-2025-convergence-2-71.md)). Then for every integer $X\ge1$ and
   **every** integer clock $r\ge0$,". In the next paragraph, "on Leen's minimum law, fate–clock theorem and
   counted synchronization theorem" for "on the stated inputs", and "With Lau's theorem in addition, every
   positive orbit is bounded if and only if the displayed signed difference tends to zero."
2. **MINOR. Citation of the minimum law.** "Use Leen's minimum law for all positive integer starts." The
   linked source node records the joint convergence "on the odd inputs" (History, 2026-12-08), names only the
   appendix theorem under "What we use", and does not record that the cell densities sum to 1. The author's
   main TeX linked there (opened) has what is needed: its corollary on the minimum law gives every cell a
   natural density over all positive integers, with total mass one, and its fate–clock theorem and corollary
   on the time to the minimum are for `n` uniform on the integers of `[2, X]`, shortcut clock,
   `mu = 2/log(4/3)`. So the use is correct and the reference imprecise. Proposed: "Use Leen's corollaries
   *Minimum law* and *Time to the minimum* (the fate–clock theorem at its endpoint $s=1$), both stated for all
   integers $n\ge2$ and the shortcut clock: the cells $\{m(n)=s\}$ have natural densities $p_s$ with
   $\sum_sp_s=1$, and $(\tau(n)-\mu\ln n)/\sqrt{\ln n}$ is tight.", and a dated History line in the source node.
3. **MINOR. Notation.** `mu` is the endpoint law and, in the last section, Leen's constant ("$5/\ln2>\mu$");
   `m` is the exponent in `2^(1+pm)` and then the attained minimum; `j` and `s` also change meaning. Each use
   is defined where it occurs; nothing is wrong. Proposed: "with $c_L=2/\ln(4/3)$ ... Since $(4/3)^5>4$,
   $5/\ln2>c_L$. The clock $k$ exceeds $c_L\ln n$ on $I_X$", and "$|\log(3^l/2^{1+pq})|<\epsilon$".

## Remarks

1. **Rate** (heuristic, from the cited Gaussian law; not a claim of the node). The deadline `k` is
   `0.02596 sqrt(ln X)` standard deviations after the mean entrance time: a late share of 10% needs `X` near
   `10^1059`. Counted: 89 of 205 starts at `X = 4096` and 309,445 of 838,861 at `X = 2^24` are not yet on
   `1, 2` at clock `k`. The receipt rows (TV count 135 of 205 at `X = 4096`) exercise the definitions and are
   no evidence about `e`; the README does not say otherwise.
2. **Certificate mode.** `tools/run_certificates.py` runs the script without a flag; it then rewrites the
   receipt and compares nothing with the stored file (the inequalities are still enforced). The comparison
   needs `--check`. Regenerated in a copy outside the checkout, the receipt is byte-identical.
3. **Prior art.** The page linked in the node's Remarks (opened, not checked) states a smaller bound: about
   `0.2164` on the natural-log correction over the odd states of any finite segment of distinct shortcut
   states above `2^68` (here `191/600`, from `2^71`). The node does not use it; "Novelty is undetermined" fits.

## What I could not check

- **The inputs themselves.** Barina's article (the publisher link redirected to an authorization page; used
  as the source node records it). The proofs in Leen's two preprints: statements compared only; by its own
  dependency table the minimum law and the time to the minimum rest on the timed passage theorem of an
  earlier preprint of the same author. Lau's Lean development was not rebuilt here.
- **The regime of the theorem.** No start with an unbounded orbit is known and the limits lie far beyond any
  computation (remark 1): the numerical rows support the lemmas and the inputs, not the limits, which rest on
  the written argument that I re-derived. There is no Lean for this node; novelty was not assessed.
