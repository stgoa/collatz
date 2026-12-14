# Review of nonperiodic-reflected-roots-have-finite-small-ancestor-lists, 2026-12-14: HOLDS WITH CORRECTIONS

- **Verdict.** HOLDS WITH CORRECTIONS. I found no mathematical error in either part: the classification of small
  ancestors at nonperiodic negative rational roots, and the identification of the ternary limits of record
  highs. Every inequality and constant I recomputed is right. The three corrections are wording only: a
  misplaced sentence in the frontmatter claim, a missing cross-reference, notation. No statement changes.
- **Reviewer.** Claude review lane (Fable 5.2; independent subagent; directed by Santiago Armstrong). I did not
  write this node and took no part in its authoring session (Codex, GPT-6). I read the certificate before
  writing my own scripts; they are independent in code and in test data.
- **Version reviewed.** Detached checkout at `28dcdcc` (the node's commits are `c27f11f` and `28dcdcc`). Blobs:
  `README.md` `8016d893c319`, `check_minus_eleven_ancestors.py` `df76205c5ca9`, its receipt `a03c67f08f1e`.
- **Scope.** The whole node: frontmatter claim, Statement, every Proof section, certificate, receipt, controls.
  Odd-only `3x+1` map on positive odd integers, not absorbed at 1; every depth counts odd steps (shortcut steps
  of the reflected map occur only inside counting bounds). `assumes` and `depends_on` are empty, rightly: the
  proof uses no outside result.

## What I checked

1. **Identities.** `q x_i + u_i = F_i (q y + p)`; legality transfers both ways at each step `i <= K`
   (`3^(K-i+1)` divides `q x_(i-1) + u_(i-1)`); `3u_i - q = 2^(e_i) u_(i-1)`, so the forward reflected map
   retraces the word and `u_h/F = p * prod 3u_i/(3u_i - q) >= p`. A nonperiodic `p` makes the shortcut segment
   simple and the word a function of its leaf `u_h`.
2. **Site count** `|A| <= k^2 + k + (5/3)(2r)^k`. An image of a retained site that is not itself retained is
   `>= 2^k` or one of the `<= k` discarded sites, so `prod images >= prod starts / 2^(k^2)`. With
   `image <= 3^s start / 2^k`: mean `s >= (k - k^2/N) log_3 2 > (5/8)(k-1)` if `N > k^2`. Distinct sites below
   `2^k` have distinct parity words (`S^j(n + 2^j) = S^j(n) + 3^(s_j)`); AM-GM on the weights gives
   `N < (5/3) b^k`, `b = 8/(5^(5/8) 3^(3/8)) = 1.93782 <= 1.94` (`4^8 = 65536 <= 66128.3`). Valid for all odd `q`.
3. **The constant 11.** Non-initial odd sites are `-q 2^(-e) mod 3`, never multiples of 3 (uses `3 !| q`).
   Pieces: `1/8`; `1/2 + 1/14 + (1 + 100 ln 2)/9 = 8.3842`; shells `k >= 100`: `1/(3*2^k - 1) <= (3/8) 2^(-k)`,
   polynomial part below `10^-14`, exponential part `(5/4) r^101/(1-r) = 1.92191`. Total `10.43 < 11`, and
   `-ln(1-x) <= x/(1-x)` gives `C_1 = e^11`. General `q`: at most `(q+1)/2` factors with `u <= q`, each
   `<= 3q/2`; for `u > q`, `ln <= q/(3u-q) < q/(2u)` and `sum 1/u < 33`. So `(3q)^q e^(33q/2)` works.
4. **Finite list.** `x >= F(y+p/q)/2` once `qy+p >= 2 C_q p`; candidates have `F < 2B`, leaves below `2 C_q B p`;
   `F <= B` gives `x <= By` by `u_h >= pF`; a word with `F > B` fails once `y > (u_h - Fp)/(q(F-B))`.
5. **K+J, (1), density.** `U(n)+1 <= (3/2)(n+1)`, `x' < (3/2)^J (B+1) y`, `F' < 2(B+1)(3/2)^J`, one precision
   per leaf below `X = 2 C_q p (B+1)(3/2)^J`, at most `X/2 + 1/2` odd leaves. Exceptional sites have
   `3^s > 2^(k-1)`; tail `<= u^(-alpha(k-1)) (1+u)^k = u^alpha 2^(hk)` since `u^(-alpha)(1+u) = 2^h`;
   `h = 0.9499555`, `1/h = 1.052681`. From `v > 2q+2` the next value exceeds `q+1`, so halving endpoints stay
   positive. Count on `[N, 2N)`: `O(N^(1 - h eps) log^2 N)`; simultaneous anchors: `(1+h) gamma + h delta`.
6. **One orbit.** `3^(K_t) <= (q (3/2)^t (x_0+1) + p)/2` gives `t >= K_t` eventually; the exact-depth statement
   (case `J = 0` of (1), finding 2) gives `x_(t-K_t)/x_t -> infinity`, then `t ln(3/2) - K_t ln(9/2) -> infinity`.
7. **Record limits.** Sites of a strict-record segment are distinct, so `y >= 2*length + 1`. Ancestors are
   `F_i (y - A_i)`, `i/3 < A_i <= (3/2)^i - 1`; `F_i < 1` once `y > A_i (3^i + 1)`. The sites
   `z_i = (2^(S_i) r - D_i)/3^i` lie in `Z_3`: denominator dividing `q`, odd numerator, `U(z_i) = z_(i-1)`.
   For late `i`, `z_i < 0`, and item 4 at the reduced root `z_i` leaves finitely many continuations with
   `F <= 1/F_i` unless `z_i` is periodic; a cycle through a negative site is negative. Sufficiency, the
   prefix-forcing congruence, the periodic phase `-D_d/(3^d - 2^(S_d))` (its primitive period divides `d`,
   so one lap is a prefix) and closedness are right.
8. **Root -11, rising minimum.** `22 e^11 = 1317231.1 < 1496519 = floor(22 (11/4)^11)`; no odd `u < 11` reaches
   11; factors `<= 23/22`; `2(y+11-11c) > (4y-1)/3` iff `2(y+11) + 45 > 66c`; induction step `172 * 3^K > 45`;
   `K = 1`, and divisibility by 3 at `K >= 2`, are right. Valuations exactly 1 and 2; example 763 right.
9. **Certificate.** It tests what the README says: constants, 23 forward targets, the routing of all 748,260
   odd leaves, the sufficiency construction on 313 words. No `assert`. Exit 0 for `python3 <script>` and
   `python3 -O <script>` (3.9.6; receipt byte-identical afterwards), and with `--check`, with and without `-O`,
   under 3.9.6, 3.10.17, 3.12.10 and 3.13.11. `tools/check.py`: 656 nodes, 0 errors.

## How

All scripts use the standard library only, import nothing from the repository and are kept outside it.

| Script | Content | Result |
|---|---|---|
| `t1_product_bound.py` | parity-word bijection (14 values of `q`, `k <= 12`); on 1,440 real segments (six `q`, 70-bit random starts) and `k <= 40`: product inequality, affine gain, distinct words, count bound, in exact integers; `sum 1/(3u-1)` for all starts `<= 20000`, ten `q`; telescoping on 3,000 random legal words | no failure; largest ratio of the site count to its bound 0.244; largest sum 0.6714 (`q = 13`; 0.625 at `q = 1`). `N > k^2` never occurs on real segments |
| `t2_finite_list.py`, `t7_deep_words.py` | 48 nonperiodic roots (`q` in 1, 5, 7, 11, 13; 18 with 3 dividing `p`), `B` in 1/2, 1, 2, 4: legal words by routing every odd leaf `<= 600000`, against all ancestors `<= By` through depth `K + J` of the 30 smallest targets (exhaustive backward search), `K <= 9`, `J <= 3`; 8 roots with deep words (depth up to 28) at `K = 11, 12, 13`, with 464 forward replays | `J = 0`: the ancestors are exactly the words with `F <= B` of depth `<= K`, for every tested `K >= 4` (onset 1 to 4); deep words replay; `J >= 1`: exceptional `K` up to 9 occur, as the theorem allows |
| `t3_minus_eleven.py` | own routing of every odd leaf `<= 1496519`; every proper ancestor `<= 2y` through depth `K` of 3,720 targets, `K <= 11`; the inequality for `K <= 400`; rising minimum for `K, L <= 6` | 99,948 hits, depth 149, only leaf 15 has `F <= 2` (receipt reproduced); the only proper ancestor `<= 2y` is `(4y-1)/3`, in every case |
| `t9_weight_bound.py` | the combinatorial core of the site count, where it bites: the largest number of distinct words of length `k` whose mean number of odd letters exceeds `5k/8 - 1` (greedy by layers, exact integers), `k <= 300` | always below `(5/3)(2r)^k`; largest ratio 0.763 |
| `t4_counting.py` | exceptional sites per shell (`k <= 18`, six `q`), tail bound for `k <= 399`, halving procedure for all `v <= 2^15` | counts `<=` tail `<= u^alpha 2^(hk)`; at most 13 halvings and 56 shortcuts (`L = 17`) |
| `t5_record_limits.py`, `t8_record_extra.py` | (A) without theory, `d <= 8`, 19,680 odd `y` above `((3/2)^d - 1)(3^d + 1)`: a strict-record segment of length `d` ends at `y` iff `y mod 3^d` is the class of a word with all prefix multipliers below one; (B) the tree of legal words with prefix multipliers below one against the cycle criterion, for 15,348 rationals `a/q` (`|a| < 800`, 21 denominators) and all odd integers `|a| <= 30001`; (C) closure construction; positive integers `<= 3000` | (A) agree, 313 words; (B) agree everywhere: 14 limits in the box, among integers exactly -1, -7, -91; (C) 4,402 words through depth 11 give 4,368 phases, all allowed; no positive integer is a limit |
| `t6_controls.py` | mechanism of (1) at the root -11 (`K <= 10`, 30 targets); controls | exceptional precisions `{3,4,8}` for `(B,J) = (2,3)`, `{3,8}` for `(4,1)`, `{2,3,4,5,7,8,10}` for `(4,2)`, `{2..10}` for `(4,3)`, none for `(2,1)`, `(2,2)`: exactly the `K` whose least slope at exact reflected depth `K` (7.11, 4.74, 6.32, 8.43, 11.24, 7.49, 4.99, 13.32, 8.88 for `K = 2..10`) is `<= B (3/2)^J`; all 131 extra ancestors pass through a leaf of exact depth `K` |

**Controls.** The node excludes no cycle and bounds no orbit; its conclusions are harmless for the controls.
(a) Periodic roots: at -1, -5, -7, -17, -91 the number of proper ancestors `<= y` through depth `K` grows with
`K` (37, 10, 16, 1, 24 at `K = 12`). The finite list fails exactly where nonperiodicity fails; the proof uses
that hypothesis twice (simple segment; one word per leaf). (b) `3x+d`: the argument is about inverse trees and
applies equally to the numerators of `3x+d`, where it gives a true statement: at the root -11 the ancestors
`<= 2n` of `n = -11d mod 3^K` are `n` and `(4n-d)/3` for every tested `K >= 3`, `d = 5, 7, 13, 61`. The 6, 2,
10, 3 cycles of these maps (seeds below 3000) are fixed targets with `v_3(n + 11d) <= 2`, never admissible
at large `K`. (c) Negative integers: the cycles through -1, -5, -17 are where the hypothesis fails; their
phases -1, -7, -91 are the integer record limits. (d) Real orbits, starts `<= 60001`: the largest precision
at a strict running high with `t >= K_t` is at most 2 at eleven nonperiodic roots, and 14, 9, 10 at -1, -7, -91.

## What I could not check

- "Sufficiently large `K`", the count (1) and the density-one statement are asymptotic. I checked them by
  proof; brute force reaches only `K <= 13`, and the mechanism of (1) only `K <= 10`.
- The site-count lemma bites only when `N > k^2`, which no real segment reaches: its steps are tested on real
  segments, its combinatorial core exactly for `k <= 300`; the constant for `q > 1` rests on the proof.
- The papers cited in the Remarks (Weaver 108 and 184, Lean Assurance Lab 339, Freelan 200 Proposition 4.3)
  are not inputs. I opened the four links; the cited statements match the node's descriptions, but I saw them
  only through an automated summary of each page.
- Lean: there is none. Novelty: not assessed.

## Findings

No ERROR and no GAP. Three wording corrections:

1. **MINOR, frontmatter `claim`.** "In particular the minimum including depth zero is eventually one fixed
   affine function." Since the second commit this follows "The entire set of ternary record limits is the
   closure of those phases", from which it does not follow: it is the case `B = 1` of the list. Delete it
   there and end the list sentence with: "... consists of the same finite list of affine functions of y at
   fixed depths, namely the legal reverse words at the root with multiplier at most B. In particular, with
   B=1 the minimum over depths 0 through K is, for all sufficiently large K, one fixed affine function of y."
2. **MINOR, Proof, missing cross-reference.** Statement: "The complete list also shows that the minimum at
   *exact* depth h, divided by y, tends uniformly to infinity as h→∞, K≥h"; one-orbit section: "Apply the
   exact-depth statement with h=K=K_t". The Proof never derives a statement under that name. It is the case
   `J = 0` of (1). Add after the proof of (1): "With J=0 this is the exact-depth statement: for all but
   finitely many K no admissible y has an ancestor x ≤ By at exact depth K. A target admissible at a
   precision K ≥ h is admissible at precision h, so for every large h, every K ≥ h and every admissible y,
   each ancestor at exact depth h exceeds By. B is arbitrary."
3. **MINOR, notation.** `h` is a depth and `u` a reflected numerator everywhere except in "Counting distinct
   signed arrival depths", where `h = H_2(alpha)` and `u = alpha/(1-alpha)` (the next section applies
   "h=K=K_t"); `r` is `97/100`, later a ternary number; the certificate's `q = 11` is the README's `p`.
   Suggested: `eta = H_2(alpha)`, `theta = alpha/(1-alpha)`, `rho = 97/100`, `anchor = 11`. Nothing is wrong.

## Remarks

- The one-orbit bound is uniform in the start for the times `t >= K_t` ((1) with `J = 0`, `B = 1`); only the
  times `t < K_t` depend on the start.
- The certificate proves the finite step at -11 and tests sufficiency on 313 words; the general theorems rest
  on the written proof. CI runs it without `--check`, which rewrites the receipt instead of comparing it.
- -10 and -136 are record limits with even numerator, so the restriction to odd numerators in the rational
  criterion is needed, as the node says. The bound 11 is far from sharp (largest observed sum 0.67).
- The record-limit theorem (second commit) is a second result that uses the first ("one idea, one node").
  The Remarks cite rStation papers 108, 339 and 184 by URL without source nodes.
