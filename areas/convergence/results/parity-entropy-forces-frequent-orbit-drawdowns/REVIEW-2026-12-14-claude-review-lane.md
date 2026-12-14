# Review of parity-entropy-forces-frequent-orbit-drawdowns, 2026-12-14: HOLDS WITH CORRECTIONS

- **Verdict.** HOLDS WITH CORRECTIONS. I found no false step and no gap: every identity, inequality, constant,
  case split and limit of the Proof was re-derived and holds. The corrections are wording only. The main one:
  the last three sentences of the frontmatter `claim` drop the scope "nonrepeating orbit" and are false as
  written for the cycle `1, 2, 1, 2, …` of the unabsorbed `3x+1` map (finding 1).
- **Reviewer.** Claude review lane (Fable 5.2; independent subagent; directed by Santiago Armstrong). I took no
  part in the authoring session (OpenAI Codex research sessions, GPT-6). I read the certificate before
  writing my own scripts; they are independent in code and in test data.
- **Version reviewed.** Pull request 308 at commit `fc8de8c`. Blobs: `README.md` `d33ff6c40934`,
  `check_drawdown_entropy.py` `29404f577fd2`, `check_drawdown_entropy.json` `3193317c0127`.

## Scope

Map and clock throughout: the unabsorbed shortcut map `x/2`, `(3x+d)/2` on positive integers, `d` positive odd,
shortcut clock; `alpha = log_3 2`, `w = log_3 D`. What I re-derived, in the order of the Proof:

1. **Future words.** On a class modulo `2^k` the map `T^k` is affine with slope `3^s/2^k`, so two lifts have
   images differing by `3^s`, which is odd; induction gives one residue per word. Distinct states below `2^J`
   have distinct `J`-bit futures, so `E_J(t) = log_2 t`. The block law at offset `v` differs from the law at
   offset 0 on at most `v` of `t` starts; `log_2 t <= floor(J/r)(E_r + o(1)) + r` with `J <= b log_2 t + O(1)`
   gives `E_r/r >= 1/b`. Conditioning on "low" gives `E_J(t) >= (M/t) log_2 M`, hence `p <= b E_r/r` for all `r`.
2. **Restart bookkeeping.** Three cases for a step: new maximum (`h_i = log_3(x_(i+1)/P_i)`), restart
   (`u_i = log_3(P_i/x_(i+1))`), neither. In each, `z_(i+1) - z_i = alpha - b_i + h_i - u_i - eps_i`, and
   `P_i/D <= x_i <= P_i`. A restart edge is an even halving (`x_(i+1) < P_i/D <= x_i`), so `g_i = -alpha` and
   `w < u_i = z_i + alpha <= w + alpha`. `sum h_i = log_3(P_t/P_0) + sum u_i` telescopes. On distinct states
   `sum eps_i <= d(1 + ln t)/(3 ln 3)`. A window's range of `S_j - j alpha` is at most `w + 2 sum |e|`.
3. **Strip count.** `[y, y+1+eta]` holds two integers iff `{-y} <= eta`, else one; the admissible `s` of a word
   form an interval between thresholds, so `N_r(1+eta) <= O(r) 2^((eta+o(1)) r)`; for `w < 1` the language is
   empty for large `r`. Product measure: each counted word has mass at least
   `2^(-r H_2(alpha) - w log_2(alpha/(1-alpha)))`, and `m > w/(1-alpha)` consecutive ones are excluded.
4. **Low visits.** The capped log peak decreases only at restarts ending below `Y`, by at most `u_i`; its
   increases total at most `V` (uses `x_0 >= 1`). Cap-crossing low starts number at most
   `J V / log_3(Y/(DX)) = O(log M) + O(Q/a)`, because `M <= X <= C M^b` keeps `J / log_3(Y/(DX))` bounded. At
   each offset the sample clocks are distinct steps below the cap: their `h` sum to at most `V`, their restarts
   are among the `Q`, their `eps` sum to at most `d(1 + ln m)/(3 ln 3)`. Then
   `log_2 m <= floor(J/r)(log_2 N_r(w) + o(1)) + r` with `J <= b log_2 M + O(1)`. `M <= X` forces `b >= 1`, so
   `w < 1 + 1/b <= 2` stays inside the count of item 3. The compactness step and the three corollaries
   (`X = H_t`; `D = 3` with `C = delta^(-b)`; `H_t/t^b -> infinity`) follow.
5. **Width one.** `|v_(i+1) - e^(2 pi i m alpha) v_i| <= 2 pi |m| |e_i|` gives equidistribution of `z_i`; on
   good starts `S_j = floor(z_i + j alpha)`. Converse: a restart witness has `S_l - l alpha < -1`, every coding
   word has `S_l - l alpha > -1`, witnesses of different restarts are disjoint.
6. **Factor two, `d = 1`.** No "even, even" and no "even, odd, even" inside a stretch, `3E <= t + 4q + 2`,
   `q_2(t) >= ((2 - 3 alpha) t - 3 log_3(H_t/x_0) - 2)/4`, and `(2 - 3 alpha)/4 = 0.02680…`.
7. **Frontmatter against the proof.** Map, clock, parameters and "for M sufficiently large" agree with the
   Statement, except for finding 1. Nothing is claimed about convergence, boundedness or cycles.
8. **External inputs.** None declared, none needed: Weyl equidistribution, subadditivity and continuity of
   entropy and Markov's inequality are textbook. The links in Remarks are comparisons.
9. **Controls.** The argument is stated for every positive odd `d` and does apply to `3x+5`, `3x+7`, `3x+13`,
   `3x+61`. Its conclusions exclude no cycle: the prefix theorem bounds from below the falls on a simple
   prefix, and the orbit statements are for nonrepeating orbits. `d = 1` is used only in item 6, through
   `(3y+2)/8 < y/2` for even `y > 2`; the inequality `3E <= t + 4q + 2` fails for `d = 7` on `6, 3, 8, 4`.
   Positivity is used in `eps_i >= 0`; integrality in `M <= X` and in the distinct futures.

## How

Certificate, from the repository root: `python3` and `python3 -O` exit 0 (3.9.6 and 3.12.10) and print the
committed receipt byte for byte; `--check` exits 0 under 3.9.6, 3.10.17, 3.12.10, 3.13.11, with and without
`-O`. No `assert`; five mutated copies (outside the repository) all fail under `-O`. It tests what the README
says. `tools/check.py`: 656 nodes, 0 errors. My scripts use the standard library only and are not committed.

| Script | Content | Result |
|---|---|---|
| `t1_identities.py` | item 2 in exact arithmetic, `d` in {1, 3, 5, 7, 13, 61, 1001}, eight factors `D` from 4/3 to 27, starts below 1500 and 100 random starts of 40 to 400 bits | 89,544 cases, 1,201,212 restarts, no failure; recurrence residual `5e-14` |
| `t2_injectivity.py` | residues against words for nine `d`, `k <= 13`; distinct `J`-bit futures on orbits | 147,447 pairs, bijection; 25,745 orbit states |
| `t3_strips.py` | `N_r(w)` by brute force (`r <= 14`, nine factors) and by the threshold cells of item 3 (`r <= 800`) | both agree; strict counts equal the receipt; closed equals strict at 3, 7/2, 5; `N_r(1) = r+1` for `r <= 14` and at 20, 50, 100, 200; empty from `r = 4` (`D = 2`), 7 (5/2), 18 (14/5), 64 (29/10); `log_2 N_r / r` = 0.1516 at `r = 800` for `D = 7/2` (`eta` = 0.1403) and 0.4365 for `D = 5` (`eta` = 0.4650); product bound holds for `D` = 5, 9, 27 |
| `t4_capped.py` | every finite step of item 4 on my own prefixes, drops, lows and caps, six `d` | 53,463 cases, 2,169,582 low starts, 6,334 cap crossings, 6,203,728 blocks, no failure |
| `t5_factor_two.py` | item 6 | counters equal the receipt (264,283 and 3,991); starts to 200,000: 15,532,634 simple prefixes, no failure; fails for `d` = 7, 13, 61 |
| `t6_rotation.py`, `t8_width_one_blocks.py` | item 5: coding words are the words of range at most 1 (`r <= 14`); on actual orbits a good start is coded by the rotation | `r + 1` words; drawdown below 1 on 10^6 coding steps; 6,636 good (window, delta) pairs, all coded |
| `t7_controls.py` | 2,300 actual cycles of `3x+d`, `d < 1200` | 554 cycles have a turn with no strict factor-3 restart; on cycles of period at least 60 the restart frequency is at least 0.092; none excluded |

**Not checked.**
- The conclusions in their own regime. `c` and `M_0` are not explicit, and actual prefixes meet the hypothesis
  only for moderate `M`: among the `3x+1` starts below 300,000 the largest `M` with `X <= M^2` is 121, with
  `X <= M^3` it is 274; there `q_3/M >= 0.118`, and `q_5/M >= 0.078` for `b <= 2` (`t9_regime.py`). This agrees
  with the theorem and tests nothing asymptotic: the conclusions rest on the written argument.
- The cited preprints. I opened rStation papers 170 and 28: they exist and the Remarks describe them fairly. I
  did not check their proofs, nor paper 84 and the Leen source beyond the repository's source nodes.
- Negative integers and negative `d` (no claim is made), novelty, and Lean (there is none).

## Findings

1. **MINOR (scope of the frontmatter `claim`; fix before merge).** "Subexponential peak and zero factor-three
   restart frequency together are equivalent to the critical irrational rotation parity law. For d=1
   subexponential peak forces strict factor-two falls at lower frequency at least (2−3 log₃2)/4. On a
   subsequence whose parity law has entropy rate h, the upper fraction of states at or below t^b is at most bh."
   Only the sentence before these says "on a nonrepeating orbit", and the claim opens with the *unabsorbed*
   map, whose orbit of 1 is `1, 2, 1, 2, …`. On it `H_t = 2`, there is no strict restart at `D = 2` or `D = 3`
   (the only fall is `2 -> 1`, not strict at 2), the frequency of odd steps is `1/2`, not `alpha = 0.6309…`,
   the entropy rate is 0 and every state is below `t^b`. So the three sentences fail as written (also on
   `5, 10, 5, …` for `d = 5`): the proof needs `sum eps_i = o(t)` and distinct states. The Statement section is
   correct, because it fixes "an infinite path with distinct states". Proposed end of the claim, from "If the
   count" on:

   > The remaining statements concern a nonrepeating orbit. If its count of strict factor-three falls is o(t),
   > the fraction of clocks i<t with x_i≤t^b tends to zero for every fixed b>0. Subexponential peak and zero
   > factor-three restart frequency together are equivalent to the critical irrational rotation parity law.
   > For d=1 subexponential peak forces strict factor-two falls at lower frequency at least (2−3 log₃2)/4. On
   > a subsequence of clocks whose parity law has entropy rate h, the upper fraction of states at or below
   > t^b is at most bh.

2. **MINOR (Certificates).** "The receipt records all finite ranges." It does not. Proposed text: "The receipt
   records the strip lengths and counts, the clocks and state counts of the future-word check, the starts and
   prefixes of the even-count check and the counters of the cap audit. The other ranges are fixed in the
   script: starts 1 to 256 over 96 steps for the future words, 256 clocks per start for the even count, and
   twelve starts with drops 3/2, 2, 7/2 and low levels 8, 16, 32 for the caps."

3. **MINOR (wording and notation).**
   - "starts whose next r errors sum in absolute value to more than δ/2": the step needs every partial sum
     small. Proposed: "starts whose next r errors have absolute values summing to more than δ/2".
   - "The strict strips tested have widths 3,7/2,5": these are factors `D`; elsewhere width means `w = log_3 D`
     ("width one" is `D = 3`). Proposed: "The strict strips tested have factors D = 3, 7/2, 5."
   - The claim uses `c` without introducing it. Proposed: "… there are c>0 and M₀, depending only on d,b,D,C,
     such that the number of strict falls … is at least cM whenever M≥M₀."
   - Letters used twice: `m` (sampled low starts, run length, Fourier index), `b` and `b_i`, `h_i` and `h_*`,
     `E` and `E_r`, and the claim's exponent `e`, which is `a` in the body beside the errors `e_i`.

## Remarks

1. Terse steps that a sentence each would make explicit: `u_i <= w + alpha` uses `g_i >= -alpha`; "`= o(M)`"
   for the cap crossings uses `X >= M`; "total increases at most `V`" uses `x_0 >= 1`.
2. The product-measure exponent is below `H_2(alpha) = 0.94996 < 1` for every finite `w`, so by the fourth
   bullet the drawdown bound holds for every finite `D` when `b = 1`; the node could say so. In my counts the
   exponent is 0.66 at `D = 89/10`, `r = 400`, against `eta = 0.99`: `D < 3^(1+1/b)` is not sharp, nor claimed.
3. CI runs the certificate without `--check`, so it rewrites the receipt instead of comparing it; I ran
   `--check`. Remarks links paper 84 by URL although the repository has the source node
   `lyapunov-weaver-2026-finite-mechanical-approximation`.
