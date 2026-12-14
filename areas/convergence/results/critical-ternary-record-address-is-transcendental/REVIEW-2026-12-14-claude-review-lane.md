# Review of critical-ternary-record-address-is-transcendental, 2026-12-14

**Verdict: HOLDS WITH CORRECTIONS.** I found no mathematical error and no gap. Every sentence of the frontmatter
claim is proved in the node. The transcendence alone is conditional, on Ridout's theorem, which is declared under
`assumes` and is applied in the right field (a 3-adic target, the 3-adic absolute value). The four corrections
below are all MINOR: wording, provenance and one vacuous certificate line. Statement, constants and proof stand.

- **Reviewer.** Claude review lane (Fable 5.2; independent subagent; directed by Santiago Armstrong). I did not
  write this node and took no part in its authoring session (Codex, GPT-6); I saw only the committed files.
- **Version.** Pull-request head `55fd06b`; blobs `README.md` `db61f30765bd`, certificate `d5221d9de362`, receipt
  `5e9bbc57ed82`; source `ridout-1958-p-adic-roth` `5c02f0935d71` (unchanged by the pull request), read in full.
- **Scope.** The whole node: claim, Statement, the four proof sections, certificate, receipt, controls. Odd-only
  `3x+1` map on positive odd integers, no absorption; `b` counts odd steps; the shortcut clock is never used.
  The Remarks were only compared with the pages they link.

## What I checked

1. **Record word.** `phi_(e_1) ... phi_(e_b)(x) = sum_(j<=b) 3^(j-1)/2^(a_j) + 3^b x/2^(a_b)`, so `y = v mod 3^b`
   exactly when the `b` inverse steps from `y` are integral. For odd `y >= 1` each site `(2^e z - 1)/3` is positive
   and odd, forward exponents are exact, and `x_j = F_j (y - c_j)` with `c_j > 0`, `F_j < 1` gives `x_j < y`.
   Uniqueness: by induction the `j`-th letter is at most `e_j <= 2` and its parity is fixed by `2^f z = 1 mod 3`.
2. **Lift bound.** Sites are distinct: `x_i = x_j`, `i < j`, would put `y` on a cycle through some `x_k`, `k >= 1`.
   Block totals are `a_(i+k) - a_i >= a_k`. A block depends on `t = {i lambda}` through `floor(t + j lambda)`,
   `j <= k`, with `k` break points, so there are at most `k+1` blocks against `b-k+1 > k+1` positions when
   `b > 2k`. Then `2^s (z - z') = 3^k (x - x')` with `z - z'` even and `0 < x, x' < y` give
   `y > |x - x'| >= 2^(s+1) >= 2^(a_k + 1) > 3^k`. `k = floor((b-1)/2)` satisfies `b > 2k`; for `b <= 2`,
   `y = 2 mod 3`. The corollary `9 y^2 > 3^(v_3(y - v))` follows for both parities of the depth.
3. **Periodic approximants.** Re-derived: `|j lambda - s| >= |delta|` for `0 < j < Q`; `a_(q+j) = p + a_j` for
   `1 <= j < Q`, failing by exactly `sign(delta)` at `j = Q`; `e_(q+j) = e_j` for `2 <= j < Q`. At position `q+Q`
   the periodic word has `e_Q` and the true word `e_Q ± 1`; the letters 1 and 2 put the two 3-adic integer tails
   in different classes modulo 3, so `v_3(v - R_q) = q + Q - 1` exactly, for every pair with `q < Q`.
4. **Denominators and heights.** `B_q = p` needs `-{lambda} < delta < 1 - {lambda}`, true for every convergent
   except `1/1`. The block is the phase `k = p - q` (`delta > 0`) or `k = p - q - 1` (`delta < 0`) of the
   mechanical word of slope `p/q`. The gcd is rotation invariant by `2^g N_k = D + 3 N_(k+p mod q)`, and
   `N_k - N_(k+1) = 3^(j-1) 2^(p-f-1)`; hence `gcd(N_k, D) = 1`. Each term `3^(i-1)/2^(B_i)` is `2^theta/9`,
   `1 <= theta < 2`, so `2/9 <= C/(q 2^p) < 4/9`. The provisos "for large q" on `B_q = p`, the mechanical block
   and the sign are not needed: they hold whenever `q < Q`.
5. **Exponent.** With `n` the least late index such that `3^(q_(n+1) - 1) > 2 C_0 h q_n`, the failure at `n - 1`
   gives `q_n - log_3 q_n <= log_3 h + O(1)`. For `x = a/b` different from `R_q = N/D'`,
   `0 < |a D' - b N| <= 2 h H(R_q) < 3^(q+Q-1)`, so `v_3(v - x) = v_3(x - R_q) <= log_3 h + q + log_3 q + O(1)`,
   which is `2 log_3 h + O(log log h)`. Hence the upper limit over all rationals is `max(2, 1 + limsup Q/q)`. Of
   two consecutive ratios one is at least `3/2`, so this is `1 + limsup Q/q >= 5/2`, and along `Q >= 3q/2` the
   exponents have lower limit at least `5/2 > 9/4`.
6. **Transcendence and the external input.** The theorem invoked is Ridout's p-adic Roth theorem in the form the
   source node quotes from Bilu: `S` a finite set of primes containing infinity, an algebraic `alpha_p` for each
   `p` in `S`, and only finitely many rational `xi` with `prod min(1, |alpha_p - xi|_p) < H(xi)^(-2-eps)`. The
   node takes `S = {infinity, 3}`, `alpha_3 = v`, `alpha_infinity = 0`, `eps = 1/4`. The field is right: the
   target is 3-adic, the distance is `|.|_3`, and an algebraic element of `Q_3` is an algebraic number for the
   extension of `|.|_3` given by its embedding. The hypothesis holds: the `R_q` with `Q >= 3q/2` are infinitely
   many, distinct, and `0 < min(1, |R_q|) |v - R_q|_3 < H(R_q)^(-9/4)`. The quotation in the source node agrees
   with an HTML rendering of arXiv:0907.2098, section 1. The separate irrationality argument is correct.
7. **Certificate.** Exits 0 and reproduces its receipt, with and without `-O`, under Python 3.9.6, 3.10.17,
   3.12.10 and 3.13.11; no `assert`. It tests what the README says, on five pairs `(3/2, 8/5)` to
   `(84/53, 485/306)` and the least odd lifts for `b <= 80`; the README table is in the receipt.
8. **Controls.** No statement about all orbits or all cycles is made. The lift bound uses `d = 1` and positivity
   where the inverse sites are shown positive and below `y` (`2^e y - 1 >= 1`). Without them it fails: for `3x+5`
   the target `y = 1` is in the class of `5v` to depth 2, with inverse sites `-1, -3`; and `-7`, on the negative
   cycle `(-5, -7)`, agrees with `v` to depth 6 although `7 < 9`. The approximants are themselves control cycles:
   `R_2 = -7`, and for `8/5` the point `C = 421` is on the `3x+13` cycle `(421, 319, 485, 367, 557)`.

## How

Standard library only, single process, nothing imported from the repository, kept outside it; under 35 s each.

| Check | Result |
|---|---|
| Uniqueness by enumeration: all words with letters `>= 1` and prefix totals `<= a_j`, `b <= 15` | at `b = 15`: 108,950 words in 44,732 classes; at every `b` exactly one word, the critical one, is in the class of `v` |
| Least positive odd lift for `b <= 400`, replayed forwards with the true map; the pigeonhole step followed literally for `3 <= b <= 300`; all positive odd `y < 2,000,000` | strict maximum, distinct sites, exact exponents; at most `k+1` blocks (`k <= 120`); the two sources differ by a nonzero multiple of `2^(s+1)`, above `3^k` and below `y`; the bound and `9 y^2 > 3^depth` always hold |
| Ten pairs, `(2/1, 3/2)` to `(50508/31867, 125743/79335)`; convergents from a 420-digit `log_2 3`, signs by exact powers | floor identity and its failure at `Q`; `v_3(v - R_q) = q + Q - 1` in exact integers, up to 111,201 digits; `gcd(C, D) = 1`; block equal to the predicted phase; `2/9 <= C/(q 2^p) < 4/9`; `H <= q 3^q`; sign rule; exponents 3.17, 3.39, 2.72, 3.83, 2.13, 6.40, 3.12, 24.27, 3.04, 3.49 |
| Denominator lemma for every coprime `q < p <= 2q`, `q <= 60` | 1,101 pairs, 44,230 phases, all coprime to `D` |
| Every reduced `a/b` of height `<= 20,000` with `v_3(v - a/b) >= 4` (4,503,580 rationals) | the determinant inequality of item 5 holds for each; outside the sequence the largest exponent is below 2 in every dyadic height window from 128 on (1.58 for heights 16,384 to 20,000); above height 20 only `71/94` (2.42) and `-118/121` (2.06) exceed 2 |
| Controls `d = 1, 5, 7, 13, 61`: all positive odd `y < 1,000,000` in the class of `d v` | the bound never fails on a positive segment; it fails once, at `d = 5`, `y = 1`, where the sites are negative |

## Findings

No ERROR and no GAP. Four MINOR corrections:

1. **MINOR, frontmatter `claim` and Statement (wording).** "The 3-adic integer v = ... is transcendental over the
   rationals" does not say that this sentence, and only this one, uses Ridout's theorem; three of the four
   other nodes resting on that source name it in their claim. "exactly one inverse word" means a word of length
   `b`. "belong to the displayed sequence of rational continued-fraction approximants" refers to a sequence that
   neither the claim nor the Statement defines; its "continued-fraction" refers to log₂3, not to `v`.
   Proposed: "Assuming Ridout's p-adic Roth theorem (used for this sentence only), the 3-adic integer
   v = sum over j ≥ 1 of 3^(j−1) / 2^a_j is transcendental over the rationals." · "... exactly one inverse word
   of length b ..." · "For consecutive convergents p/q, P/Q of log₂3 with q < Q put D = 2^p − 3^q,
   C = sum over 1 ≤ i ≤ q of 3^(i−1) 2^(p+1−a_(i+1)) and R_q = (D + 3C)/(2D). Then v_3(v − R_q) = q + Q − 1, and
   for every ε > 0 each rational x of sufficiently large height with v_3(v − x) ≥ (2 + ε) log_3 H(x) is one of
   the R_q." The Statement should give the same definition of `R_q`.
2. **MINOR, Proof, last paragraph (which form of the theorem).** "Ridout's theorem at the 3-adic place then rules
   out an algebraic irrational target. In the product formulation one can take zero as the additional
   Archimedean target, whose truncated distance factor is at most one." The source node quotes two forms; the
   second (Waldschmidt's) has rational targets at the finite primes and cannot be the one meant. Proposed:
   "Suppose v were algebraic. Ridout's theorem in Bilu's form, with S = {∞, 3}, α_3 = v, α_∞ = 0 and ε = 1/4,
   allows only finitely many rationals ξ with min(1, |ξ|_∞) · min(1, |v − ξ|_3) < H(ξ)^(−9/4). The first factor
   is at most one, so each of the infinitely many approximants above is a solution, a contradiction.
   Waldschmidt's form in the source node is not the one used."
3. **MINOR, certificate, line 122 (vacuous check).**
   `require(3*source + 1 == (site << exponent), "incorrect forward replay")` cannot fail: it restates
   `source = ((site << exponent) - 1) // 3` after the divisibility test. The forward exponent is exact all the
   same, because every `site` is odd (the target by construction, the later ones by `source % 2`). Proposed
   replacement, run on a copy against the committed receipt (exit 0, also with `-O`):
   `image = 3 * source + 1`, then `valuation = (image & -image).bit_length() - 1`, then
   `require(valuation == exponent and image >> valuation == site, "incorrect forward replay")`.
4. **MINOR, `sources/ridout-1958-p-adic-roth.md`, "What we use" (provenance).** It describes only the case
   `S = {infinity, 2, 3}` with rational targets, the case for which its two secondary statements were compared.
   Proposed addition: "Also the case `S = {infinity, 3}` of Bilu's form with `alpha_infinity = 0` and `alpha_3`
   an algebraic 3-adic number: such a number has only finitely many rational approximants `xi` with
   `|alpha_3 - xi|_3 < H(xi)^(-2-epsilon)`. Waldschmidt's form does not cover an irrational target at a finite
   prime, so this use rests on Bilu's statement alone. Used by `critical-ternary-record-address-is-transcendental`."

## Remarks

- **Conditionality.** Only the transcendence rests on Ridout. The record word, the lift bound, the exact
  valuations, the approximants of exponent above `9/4` and the exponent formula are unconditional, yet MAP.md
  lists the whole node as resting on the source. The Statement could say so, or the node could be split.
- **Duplication.** `gcd(C, D) = 1` is already formal in this repository: the reversed block is
  `mech(p, q, q-1-k)` of `mechanical-word-exact-denominator` and `C` is its intercept `C_w` (checked on six
  pairs). The in-line proof is correct; a `depends_on` or a cross-reference would do.
- **Constant.** `H(R_q)/(q 3^q)` lies between 0.38 and 0.67 on my ten pairs, so `C_0 = 1` works there.

## What I could not check

- **Ridout's original papers.** The form used is the one Bilu states; I did not re-read Waldschmidt's notes.
- **The Remarks.** Through a tool that returns extracts of a page I saw the abstract of López and Stoll, the
  pinned TeX of De Jesús (series with exponent `-ceil(j/x)`, hypothesis `a_n >= 4`, valuation
  `p_n + p_(n+1) - 1`, a Liouville corollary) and the Lean Assurance Lab page (balanced-cycle denominator,
  ineffective source bounds): they agree with the node. Numbering, the PDF and novelty were not checked.
- **The asymptotic statements** beyond the ten pairs rest on the proof, which I re-derived. There is no Lean.
