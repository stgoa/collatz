# Review of a-critical-parity-majority-measures-orbit-escape, 2026-12-14: HOLDS WITH CORRECTIONS

- **Reviewer.** Claude review lane (Fable 5.2; independent subagent; directed by Santiago Armstrong). I did
  not write this node and took no part in its authoring session (OpenAI Codex, GPT-6). I saw the committed
  files of the pull request, the pinned Banthia Lean package (read, not built) and Leen's main TeX (read).
- **Version reviewed.** Commit `f7d4880`. Blobs: `README.md` `c888e46b0fb1`, `check_critical_parity.py`
  `c975c5c016fc`, its receipt `0b28137695c5`, `check_pointwise_parity.py` `9c420af8e2a5`, its receipt
  `c3882d7dd6dc`, source node `banthia-2026-localized-density-and-controlled-descent` `0510a6d04e22`.
- **Verdict.** HOLDS WITH CORRECTIONS. I found no mathematical error and no gap. Every inequality, constant,
  case split and limit of the Proof section was re-derived; (3), the sufficiency argument from Lau, (4), the
  timed-descent proof of (2) and the finite upper bound are correct as written. The four findings below are
  all MINOR (wording and frontmatter): no statement, constant or proof step changes.
- **Scope.** Raw positive `3x+1` shortcut map and clock; the ordinary and odd-to-odd clocks of the sources
  are converted correctly. The node claims conditional limits, an equivalence and a sufficient condition,
  not the conjecture, boundedness of all orbits or any cycle exclusion. (3) needs no external input; the
  sufficiency of an `o(2^N)` marked count needs (3) and Lau; (1) needs Leen; the equivalence with
  boundedness Leen and Lau; (2) Leen, or Banthia with (3); (4) and the finite upper bound Banthia.

## What I checked

1. **Product formula and the constant `C`.** `T^k n = Z_k rho_k`. The integers of `[2^j, 2^(j+1))` are `2^j`
   consecutive residues, so their `j`-bit parity words form a bijection. The weight `t^s (1-t)^(j-s)` at
   `t = 3/5` bounds the members with at least `3j/5` odd steps; the others end below `2*3^(3j/5) + (3/2)^j`.
   On a simple segment endpoints are distinct. The exponents are `0.970951`, `0.950978`, `0.584963`.
2. **The pointwise bound (3).** In shell `j >= 11` the odd departures number at most `U_j + (3/2)^j + j`:
   `sum_(a>s) C(j-1, a-1)` words of weight above `s` with first bit 1, the others by distinct endpoints below
   `2*3^s + (3/2)^j`, at most `j - 1` without endpoint. Tail: Markov with weight `(3/2)^a` gives
   `(9/4)[(5/4)(2/3)^(3/5)]^j`; the fifth powers `3125/3456` and `27/32` are below `(63/64)^5 = 0.924279`;
   `9/4 + 2/9 < 3`. Recomputed: finite part `16.391323`, tail `192(63/64)^351 = 0.763244`, `12/1024` and
   `4(3/4)^11 = 0.168941` for the other two sums, total `17.335226 < 18`. So `ln rho_k < 6`, and `Z_k <= 2`
   gives `T^k n < 2 e^6 < 1458 < 2048`. Every `n <= 2048` reaches 1 within 115 steps (maximum at 1161) and
   `1, 2, 1` repeats, so `l <= k + 117`. An unmarked start has `n 3^S <= n 16^N < 2^(5N+1)`: (3) applies.
3. **Sufficiency from Lau alone.** An escaping start has no repeat, so (3) marks it. An unbounded orbit
   contains an odd `a` prime to 3. Lau gives at least `2X/(a^4 L)` odd `q < 2X` reaching `a` once
   `2X >= 2^(a^3 L)`; an odd target reached by the ordinary map is reached by `T`; the lifts `2^e q` into
   `[X, 2X)` have distinct odd parts and escape. Every large octave has marked fraction at least `2/(a^4 L)`.
4. **Critical time, (1).** In a cell `{m = r}`: before the minimum the prefix is simple and `T^h n` tends to
   infinity, because the remaining time `tau(T^h n)` is bounded on bounded values; after it, `T^(h-tau) r`
   tends to infinity if `r` escapes, and otherwise `T^h n` is bounded while `rho_h(n) >= rho_(h-tau)(r)`
   gains a factor above 1 per lap. The strip has density zero. The density is `1 - (1-p) Phi(u)`, so
   `(1+p)/2` at `u = 0`. `A(n) = n (sqrt3/2)^(k(n))` lies in `[sqrt3/2, 2/sqrt3)` and `Z_h > A` is exactly
   `2 S_h > h`. Octave and `4/3`-shell forms: subtraction; `k(2^N) - mu ln n` is bounded by `mu ln 2 + 1`.
5. **(2) from Leen.** `(4/3)^5 = 1024/243 > 4` gives `5/ln 2 = 7.2135 > mu = 6.9521`; cutting the clock at
   `u`, then letting `u` grow, puts the minimum before `5N`; marked means `Z_(5N) > n/2^N >= 1`.
6. **(4).** It is `first_entry` at `N := 2X`. The sets for different `b` are disjoint (the first odd iterate
   at or below `B` is unique); doubling keeps odd parts distinct; all starts escape, so (3) marks them.
7. **Timed-descent proof of (2).** The first ordinary visit below `B` is made by a halving, so it is a
   shortcut state `y = T^u n` at ordinary time `u + S_u`. The prefix is simple: a repeat among states `>= B`
   would keep the orbit there (a line left to the reader). `u ln 6 = ln n + t' ln 3 + ln rho_u - ln y`, and
   `(1 + 3 ln 3/lambda)/ln 6 = 2/lambda` exactly, since `lambda + 3 ln 3 = 2 ln 6`. The slope of `u` in `N`
   is `4.818842 + 4.431989 * 64/floor(sqrt(2^j))`, below 5 from `j = 22` on.
   `Z_(5N)(n) = Z_(5N-u)(y)/rho_u(n) <= Z_(5N-u)(y)` tends to 0 uniformly over the finitely many bounded
   `y < B`. Disagreements lie among at most `2^(40-j) 2^(N+1)` exceptions. `E` is `T`-invariant.
8. **Finite upper bound.** `floor(Y_j/D) = floor(m/3^j)`; `Y_(j+1) = floor(Y_j/3)`, so the intervals are
   disjoint; `sum_j floor(m/3^j) = (3m - s_3(m))/2`. `J <= 3.47606 ln q < (49/20)(N+1)`, and
   `(49/20)(N+1) + 2 <= 5N/2` from `N = 89` on; `3^5 < 2^8`. For `t >= 5N-3`, `S_(5N) <= J+2`; for
   `t <= 5N-4`, `3^ceil(d/2) <= 2^d` holds for every `d = 5N - t >= 4` (it fails only at `d = 1, 3`). The
   bound is empty below `N = 862127421`, and (4) below `N` about `4.27e9`.
9. **External inputs.**
   - *Banthia.* The four statements of the source node agree with the Lean statements in constants,
     quantifiers, maps and clocks. `Level/Short/Audit.lean` (the set `clockBand`): for every `N`, at least
     `floor(N/2^862127422)` odd `n` in `(N/3, N)` reach 1 within `floor(3.47606 ln n)` odd-to-odd steps.
     `controlled_descent`: ordinary map, strict `< 2^(312 j)`,
     `|ln(4/3)/3 * t - ln x| <= 64 ln x / Nat.sqrt(2^j) + 2^23 (2^j)^2`, exceptions times `2^j` at most
     `2^40 N`. `cutoff_density`: `tmap` is the shortcut map; invariance for `x >= M` gives a natural density.
     `first_entry`: `b` odd, prime to 3, `b <= B`, `N >= 2^4269617743 B`; a set `A` of odd `n` in `(N/3, N)`
     whose odd-to-odd iterates stay above `B` until they equal `b`, with `N <= 2^3746232315 B |A|`.
   - *Leen.* I read the main TeX at the address given in the source node. Corollary *Time to the minimum* and
     Corollary *Minimum law* are stated for natural density over all `n >= 2` ("It holds over all integers",
     Leen), with the first shortcut time at the minimum, `mu = 2/lambda`, `sigma^2 = 2 (ln 3)^2/lambda^3`
     and `sum p_r = 1`. The node uses exactly these.
   - *Lau.* Used as stated in `lau-density-formal-replay`: any target prime to 3, odd sources, counts
     normalised by all integers, every `N >= 2^(t^3 L)`.
10. **Certificates.** Both scripts exit 0 with and without `-O` on Python 3.9.6, 3.10.17 and 3.13.11, use no
    `assert` and compare their receipts byte for byte. `check_pointwise_parity.py` checks exactly the finite
    step of (3); `check_critical_parity.py` certifies the numbers of the Certificates section and no step of
    the proof. `tools/check.py`: 0 errors.
11. **Controls.** (3) concludes a repeat, which every cycle satisfies. On the cycles of `3x+5`, `3x+7`,
    `3x+13`, `3x+61` (6, 2, 10, 3 cycles from starts up to 20000) the lap factor `3^m/2^A` of `Z` is below 1,
    so they become unmarked: nothing is excluded. On negative integers the three cycles have lap factors
    `3/2`, `9/8`, `2187/2048`: bounded but marked (fraction above 0.995 at `N = 10, 12, 14`), so (2) is false
    there. The proof stops, as it should, at "Each lap multiplies rho by a fixed factor greater than one",
    which needs positive states. Also specific to `3x+1`: `1 + 1/(3x)`, the check below 2048, the sources.

## How

Scripts are standard library only, import nothing from the repository and are kept outside it.

| Script | Content | Result |
|---|---|---|
| `t1_budget.py` | `U_j` from the complement form; the four parts of the budget with fractions; both Markov steps and `U_j/2^j <= 3(63/64)^j` for `11 <= j <= 1500`; shells `1 <= j <= 18` exhaustively | receipt numbers reproduced; envelope holds from `j = 11`; `sum_(j<=1500) U_j/2^j = 16.3968`; bijection, odd high-word counts and endpoint bound hold on all 524,286 members |
| `t2_pointwise.py` | (3) with exact integers at every `k` up to the first repeat, `n <= 300000` and 2000 random starts of 41 to 401 bits | no failure; the first repeat comes at most 2 steps after the first `k` with `Z_k <= 2`; reciprocal sum of odd departures above 2048 at most `0.00844` (budget 18); largest `rho` over departures above 1: `1.2531` |
| `t3_octaves.py` | octave counts `N = 4..15` by plain simulation, the pairing, the witness, `Z_h > A` against `2 S_h > h`, marked against `Z_(5N) > n/2^N` | all twelve receipt rows reproduced; both equivalences exact |
| `t4_second_half.py` | 1020 random first passages (halving entry, `t' = u + S_u`, simple prefix, formula for `u`, the `Z` identity); floors and base-three sum; the two cases around the horizon for all `n <= 3000`; 4000 random odd `q` at `N = 100..160` | all hold; 2050 of the `q` meet `J <= 3.47606 ln q` and every lift is unmarked |
| `t5_controls.py` | cycles and lap factors of `3x+d` and of the negative integers; marked fractions | as in item 11 |

## Findings

1. **MINOR (Proof, finite upper bound, case split).** "If the first visit to 1 comes after time $5N$, or
   within the preceding three steps, then $S_{5N}\le J+2$." With the next sentence the cases must cover
   `t >= 5N-3` and `t <= 5N-4`; as worded `t = 5N` is in neither. The inequality holds there (`S_(5N) = J`).
   Proposed: "If the first visit to 1 comes at a time $t\ge5N-3$, then $S_{5N}\le J+2$: at most three of the
   times $t,\ldots,5N-1$ exist, and their states run through $1,2,1$."
2. **MINOR (frontmatter claim).** "every unmarked orbit exhibits a repeated state by step 5N+117. Thus a
   subsequential zero upper estimate suffices using Lau alone." The claim never defines "unmarked", and
   "suffices" has no object. Proposed: "Independently of any density input, every start n in
   [2^N, 2^(N+1)) with 3^S <= 16^N has a repeated state within 5N+117 shortcut steps. Hence, by Lau's bound
   alone, if the number of starts with 3^S > 16^N is o(2^N) along one infinite sequence of N, every positive
   orbit is bounded."
3. **MINOR (frontmatter `assumes`).** Lau's theorem is an external input, reached only through
   `depends_on: [lau-density-formal-replay]`. MAP.md already lists `lau-2026-positive-density` under "Rests
   on", so nothing is hidden, but the replay node asks for it ("Any result that uses them lists
   `lau-2026-positive-density` under `assumes`") and the eleven other nodes that depend on it comply.
   Proposed: add `lau-2026-positive-density` to the `assumes` list.
4. **MINOR (source nodes, bookkeeping).** The node is right; the records it points to are imprecise.
   - `leen-2026-brownian-collatz-orbits`: "What we use" names only `thm:md-joint`, and the History entry of
     2026-12-08 places the joint law "on the odd inputs", while the two corollaries assumed here hold over
     all integers. Proposed History line: "2026-12-14. `a-critical-parity-majority-measures-orbit-escape`
     uses Corollary *Time to the minimum* (`cor:min`): for every r >= 1 and real t, the set of n >= 2 with
     m(n) = r and first shortcut time at the minimum at most mu log n + t sigma sqrt(log n) has natural
     density p_r Phi(t); and Corollary *Minimum law* (`cor:ML`): each set {m = r} has a natural density p_r,
     and the p_r sum to one. Both are stated over all positive integers."
   - `banthia-2026-localized-density-and-controlled-descent`, first bullet: the anchor `Audit.lean#L62-L71`
     should be `#L64-L71` (lines 62 and 63 are an axiom print and a blank line).

## Remarks

1. **Finite data.** At `N = 15` the majority and marked fractions are both `0.4507`, against limits
   `(1+p)/2` and `p`. This is no evidence either way: `5N` exceeds `mu ln n` by about `0.181 N`, while the
   time to the minimum has standard deviation about `8.4 sqrt(N)`, so (2) shows only for `N` in the
   thousands. The README draws no conclusion from the receipt, correctly.
2. **Structure.** (3) is unconditional and elementary, but it lives in a node that MAP.md lists as resting on
   three sources. A node of its own would let others cite it unconditionally. A suggestion, not a defect.

## What I could not check

- **Leen and Lau.** Statements only. Leen's preprint is unrefereed and names inputs that have no refereed
  proof. Lau's Lean development was not rebuilt; I relied on the replay node as reviewed.
- **Banthia.** Not built, no axiom report. A lexical scan found one `sorry` (the placeholder in
  `Challenge.lean`) and no `admit`, `native_decide` or `axiom` declaration. I did not see the build log.
- **The asymptotic statements.** (1), (2), (4) and the finite upper bound are out of numerical reach. They
  rest on the written argument, which I re-derived, and on the sources.
- **Other.** The citations in the Remarks (Nikzad, Frinkle and Bagherzadeh; the Lagarias bibliography) were
  not read; the proof does not use them. There is no Lean for this node. Novelty was not assessed.
