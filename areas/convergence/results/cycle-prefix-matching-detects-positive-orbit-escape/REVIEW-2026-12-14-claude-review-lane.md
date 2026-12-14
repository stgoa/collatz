# Review of cycle-prefix-matching-detects-positive-orbit-escape, 2026-12-14: HOLDS WITH CORRECTIONS

- **Verdict.** HOLDS WITH CORRECTIONS. I found no mathematical error and no gap. The frontmatter claim, the
  Statement and the proof agree, and the trichotomy is proved in both directions. The three findings are
  MINOR: two concern what the certificate tests and how the README describes it, one is a hypothesis
  missing from the claim that is automatic. No claim, constant or proof step changes.
- **Reviewer.** Claude review lane (Fable 5.2; independent subagent; directed by Santiago Armstrong). I did
  not write this node and took no part in its authoring session (OpenAI Codex, GPT-6). I saw only the
  committed files, and read the certificate before writing my own scripts.
- **Version reviewed.** Commit `35aad6b`. Blobs: `README.md` `1ded15800314`,
  `check_cycle_prefix_matching.py` `4dd95205b108`, `check_cycle_prefix_matching.json` `97b6188cbc02`.
- **Scope.** The whole node: frontmatter claim, Statement, the five proof sections, the certificate, its
  receipt, the controls. Map `3x+1`, odd-only clock continued through 1 (not absorbed), as the node says.

## What I checked

1. **Claim against proof.** The catalogue is the set of words all of whose suffixes expand, not all
   negative rational cycles; the claim says so. A positive orbit that never repeats takes each value once,
   so "unbounded" and "escapes" coincide and the three fates are exhaustive. `R` lies in `{c}`, `(c, 1)` or
   `{1}` accordingly, so "all positive orbits are bounded iff `R(x) < 1` for all positive odd `x`" holds
   both ways. No external input is used (only that `log_2 3` is irrational, and a harmonic sum), so empty
   `depends_on` and `assumes` are right. The conjecture, boundedness and cycle exclusion are not claimed.
2. **(1) and the ternary address.** `C` is odd, `3^d - 2^(S_d)` is positive, odd and prime to 3, and
   `v_2(3 x_j + 1) = a_(j+1)` iff `v_2(x_j - r_j) >= a_(j+1) + 1`, with `x_j - r_j = 3^j (x - r)/2^(S_j)`.
   `D_l = 2^(e_l) D_(l-1) + 3^(l-1)` is odd, and the congruence modulo `3^l` forces the one modulo `3^(l-1)`:
   intermediate integrality, nested classes for `v_*`, and length-`d` phases in exactly the compatible classes.
3. **(2), (3), (4).** Necessity and sufficiency of (2) re-derived, with `k + b = d`, `b = 0` and `k = d`.
   `S_k - k + M_k` is nondecreasing. In (3) a competitor that agrees through `l - 1` has `e'_l <= e_l` by
   the cap and the parity of `e_l` by legality modulo 3, so `e'_l = e_l`; `T_b - b = floor(cb)`. (4) is (2)
   at the worst class, and `{cb} > 0` keeps `k = 0` admissible.
4. **Forced history.** `z_i = F_i (y - A_i)`, `A_i = A_(i-1) + 1/(3 F_i)`, `F_i = 2^(-{i lambda})` in
   `(1/2, 1)`, `A_i < 2i/3`. The `t + 1` sites are distinct because two equal earlier sites would make the
   segment periodic and `y` would repeat an earlier site (the README gives no reason), so `y >= 2t + 1`.
   At a first deviation `x_(t-i) >= 4 z_i + 1 > 2y - 4i/3 + 1 > y`, as `y >= 2i + 1`; `z_i > y/3` as `y >= 2i`.
5. **Record gaps.** For fixed `j`, `x_(t-j)/y = F_j (1 - A_j/y)` tends to `F_j`, and `sup_j F_j = 1`. A
   previous record within `G` steps gives `y^-/y < max_(j <= G) F_j < 1`. Cesaro gives `log max = o(t)`.
6. **Bounded starts.** `lambda < a <= 2`, with equality only at the fixed point 1. If
   `|S_k - k + M_k - (a-1) k| <= K_x`, the optimiser of (2) and of (4) is `c n/(a-1) + O(K_x + 1)`, uniformly
   in `b`, which enters only through `{cb}`. `J_d(1) = floor(cd)` and the exact eventual law re-derived.
7. **Unbounded starts.** `x_j 2^(S_j) = x 3^j P_j`; at a record
   `H_j - H_t = log_2(x_j/x_t) + log_2(P_t/P_j) <= log_2 P_t`. As `S_t - t = ct - H_t`, (4) at `k = t` reads
   `M_t - H_t < c(n - t) + {cb}`, true for the chosen `n`, and `n - t = O(log t)`.
8. **Certificate.** `python3 <script>` and `python3 -O <script>` exit 0 under Python 3.9.6 and 3.12.10
   (0.7 s) and reproduce the receipt byte for byte. No `assert`; standard library only. The numbers of
   the README (15,975, depth six, ten steps) are in the receipt. `tools/check.py`: 656 nodes, 0 errors.

## How

Standard library, exact arithmetic, kept outside the repository. `s1` to `s5` and `s7` import nothing from
it; `s6`, `s8`, `s9` run or load copies of the certificate.

| Script | Content | Result |
|---|---|---|
| `s1_matching.py 14 20001` | catalogue from the definition; `J_d` by comparing letters; (1) word by word; (2) with `b = 0` | catalogue sizes `1, 2, 3, 7, 12, 30, 85, 173, 476, 961, 2652, 8045, 17637, 51033` (the first ten are the receipt's); (1): 1,029,600 tests; (2): 140,014 pairs `(x, d)` with odd `x <= 20001`, `d <= 14`, and 52,000 pairs with random starts up to 90 bits; the nine rows `binary_scores_by_seed` reproduced |
| `s2_ternary.py 14` | phase residues from the rational fixed point; compatible classes; `E_b(v)`; (2) for `b >= 1`; (3); (4) from the definition of `L_(n,b)` | (3) and a single word at `v_*` for `b <= 14`; class counts, tie counts and `v_*` equal the receipt for `b <= 10`; (2): 1,098,140 cases; (4): 2,080 cases with `n + b <= 14` and 4,620 with random starts; exhaustive search at `v_*`: one admissible word at every depth up to 600 |
| `s3_records.py 300001` | forced history at every site of every orbit of the odd seeds up to 300,001, with its longest look-back window | 933,564 cases with `min(b, t) >= 1`, forced lengths 1 to 11, no failure; ancestors equal `F_i (y - A_i)` and exceed `y/3`. At 427,478 sites the letters beyond the window are not mechanical: the record hypothesis is needed |
| `s4_records_construction.py 20001` | every strict record time of the orbits of odd `x <= 20001` and 14 long starts: product formula, `0 <= M_t - H_t <= log_2 P_t`, harmonic bound, and the words "first `t` letters, ones, terminal word" against the definition | 26,259 record times; 65,360 completions with mechanical and random admissible terminal words, `b` in `{1, 2, 3, 5, 8, 13, 40, 100}`; `n - t <= 2` throughout |
| `s5_controls.py` | exact eventual law; `3x+d` controls; negative starts | `J_d = ceil(cd - B_x - M) - 1` for every odd `x <= 5001` and every `d` from (steps to 1) + 36 to 3 (steps to 1) + 150; controls below |
| `s7_lifts_and_escape.py` | lifts of phases; illustration on `5x+1` (outside the node) | 4,734 lifts follow their word and end at a strict high with the phase residue; orbit of 7 under `5x+1`: 962 records in 2,950 steps, `J_n >= t` at each, `J_3000/3000 = 0.9983` |
| `s6_mutations.py`, `s8_certificate_census.py`, `s9_patch_test.py` | scratch copies of the certificate under 13 one-line mutations; census of its comparisons; the fix of finding 2 | 11 mutations detected, 2 not (finding 2); census in finding 1; the patched copy exits 0, and 1 without the extra bit |

**Controls.** The argument excludes no cycle and no orbit, so it cannot prove too much, and its
conclusions are true on the controls. For `3x+5`, `3x+7`, `3x+13`, `3x+61` (17 cycles from seeds below 2000)
criterion (2), equal to the definition for `d <= 11`, gives `|J_d - d c/(a-1)| <= 11.7` for
`350 <= d <= 700`, with rates from 0.117 (`3x+61`, fixed point 1, `a = 6`) to 0.9944 (`3x+5`, cycle through
187, `a = 27/17`): a positive cycle has `a > lambda`, hence `R < 1`. Where `d = 1` and positivity are used:

- `a <= 2` with equality only at 1 uses `d = 1`. For `3x+7` the cycle `(5, 11)` has `a = 2` and `R = c`; for
  `3x+5` the fixed point 1 has `a = 3` and `R = c/2`. The first two rows of the table hold for `3x+1` only.
- `a > lambda`, `P_j >= 1`, the harmonic bound and `y >= 2t + 1` use positivity. The negative cycles are
  catalogue phases themselves (`-1` for `(1)`, `-7` for `(2,1)`, `-91` for `(4,1,1,1,2,1,1)`): there
  `J_d = d` for infinitely many `d`, so `R = 1` on a bounded orbit. The node claims nothing for negative
  starts; criterion (2) itself holds for them (5,500 pairs).

## Findings

1. **MINOR. Certificates section, third sentence.** "It compares 15,975 matching tests through ten odd steps
   and checks all residue classes, including the inaccessible ones, through depth six." These are two
   different checks, and the classes used by the first are not stated. In `finite_check` the comparison
   uses all `3^b` classes only for `b <= 3`; for `4 <= b <= 10` it uses the two classes of `-1` and `-7`.
   As `v_*` is the class of `-7` modulo `3^6` but not modulo `3^7`, the worst class, and with it (4), is
   compared only for `b <= 6`. Of the 15,975 comparisons, 11,601 sit on inaccessible classes, where both
   sides are empty. The check of all classes through depth six is the one in `minimax_audit`, between the
   two computations of the terminal cost. Proposed text: "It compares 15,975 individual matching tests
   through ten odd steps for nine starts: on all residue classes modulo $3^b$, including the inaccessible
   ones, for $b\le3$, and on the classes of $-1$ and $-7$ for $4\le b\le10$. Separately it compares the two
   computations of the terminal cost on all residue classes, including the inaccessible ones, through
   depth six."
2. **MINOR. Certificate, `finite_check` and the control loop of `build_receipt`.** The certificate cannot
   see the extra bit of (1): replacing `2**(totals[k] + 1)` by `2**totals[k]` in either place leaves the
   exit code 0 and the receipt unchanged. The weaker congruence adds a false match at `k = j + 1` exactly
   when letter `j + 1` of the start is smaller than that of the word. Lowering that letter keeps every
   suffix condition and, as `k + b <= d`, the last `b` letters; so the false match is a true match of
   another catalogue word, and the union over phases, which is all that is compared, does not move.
   Without the extra bit the statement is wrong for 8,579 of the certificate's 15,750 (start, depth, phase)
   triples, while the union for `b = 0` changes on none of its 90 (start, depth) pairs. Statement (1) is
   correct as written (item 2; 1,029,600 direct tests). Proposed fix, tried on a scratch copy (exit 0 with
   the receipt unchanged; exit 1 once the extra bit is dropped): in `finite_check` keep
   `words = list(record_words(depth))` and
   `letters = {x: tuple(trajectory(x, 1, max_depth)[1]) for x in seeds}`, loop over `zip(words, phases)`,
   and after `dyadic` add
   `require(dyadic == [k for k in range(depth + 1) if letters[seed][:k] == word[:k]], "statement (1)")`.
3. **MINOR. Frontmatter claim, last sentence.** "Along any sequence of actual strict highs of one orbit
   tending ternarily to that point" omits the hypothesis `t -> infinity` of the proof. Nothing is lost:
   distinct highs have `t -> infinity`, and a sequence repeating one high forever cannot tend to `v_*`,
   which is not a positive integer (its mechanical ancestors `F_i (v_* - A_i)` would be positive integers
   for every `i`, as `z >= 1` gives `(2^e z - 1)/3 > 0`, while `A_i > i/3` is unbounded). Proposed: write
   "any sequence of distinct actual strict highs" in the claim, or add after "and $t\to\infty$" in the
   proof: "(automatic, since $v_*$ is not a positive integer: its mechanical ancestors $F_i(v_*-A_i)$
   would all be positive integers, while $A_i\to\infty$)".

## Remarks

1. **What has no certificate.** The certificate covers (2), (3), `J_d(1) = floor(cd)` and the lap formula on
   finite ranges; the forced history, the record gaps and the unbounded construction rest on the text alone.
2. **Structure.** The forced history and the record gaps are not used by the trichotomy; "one idea, one
   node" would make them a node of their own. A suggestion, not a defect.

## What I could not check

- **Rows 2 and 3 on `3x+1` itself.** No nontrivial positive cycle and no escaping orbit is known, so these
  rows rest on the written argument, which I re-derived. Their mechanisms were tested on the `3x+d`
  controls, at the record times of terminating orbits and, outside the node, on `5x+1`.
- **The record-gap statement and `log max = o(t)`.** Asymptotic and conditional; re-derived by hand only.
- **The works cited in the Remarks, and novelty.** The two relative links resolve. I opened rStation 139
  once, through an automated summary of the page (title "Inverse minima for balanced Collatz words up to
  the critical slope"); the node's one-line description is consistent with it. No step of the proof uses
  these works. Novelty was not assessed. There is no Lean for this node.
