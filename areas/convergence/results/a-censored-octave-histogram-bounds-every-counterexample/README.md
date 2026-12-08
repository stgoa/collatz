---
id: a-censored-octave-histogram-bounds-every-counterexample
kind: result
title: A censored octave histogram bounds every Collatz counterexample
status: written
claim: >
  For ordinary positive 3x+1 and every integer X >= 4, stop each path in
  [X,2X) at 1, its first repeat, or 8 ceil(log2 n) steps. After removing
  the paths that hit 1, the largest count of a site at least floor(log2 X/2)
  or of the repeat symbol is at least floor(X/(H m^(25/11))) for every
  positive m prime to three that never hits 1, with H = 2^(2^(2^163)).
  The uncensored histogram always has a contribution of order at least
  1/(H log X) in proportion from paths that hit 1.
authors:
  - OpenAI Codex research sessions (GPT-6, directed by Santiago Armstrong)
created: 2026-12-08
depends_on: [high-target-concentration-tests-convergence]
assumes: [lau-2026-all-cutoff-predecessor-density]
certificates: [check_censored_histogram.py]
evidence: [check_censored_histogram.json]
tags: [convergence, finite-test, predecessors, ordinary-clock]
---

# A censored octave histogram bounds every Collatz counterexample

## Statement

Choose an integer \(X\ge4\). Give each of the \(X\) starts in \([X,2X)\) weight \(1/X\). Use the ordinary map \(C\), with \(C(n)=n/2\) for even \(n\) and \(C(n)=3n+1\) for odd \(n\). Set
\[
 D(n)=8\lceil\log_2 n\rceil,\qquad
 Y=\max(1,\lfloor(\log_2 X)/2\rfloor),\qquad
 H=2^{2^{2^{163}}}.
\]
Trace each start through its first visit to 1, first repeat, or clock \(D(n)\), whichever comes first. Include the initial and terminal states. Count an arrival or repeat at the deadline. Discard every path observed to reach 1. For each site \(y\ge Y\), count the remaining paths containing \(y\), once per path. Also count the paths that report a repeat, all under one symbol. Let \(K_X\) be the largest of these counts, zero if no paths remain, and let \(S_X=K_X/X\). Retain the original denominator \(X\).

For **every** positive integer \(m\) with \(3\nmid m\) whose orbit never visits 1,
\[
 K_X\ \ge\ \left\lfloor\frac{X}{H m^{25/11}}\right\rfloor,\qquad
 m\ >\ B_X:=\left(\frac{X}{H(K_X+1)}\right)^{11/25}
      =\bigl[H(S_X+1/X)\bigr]^{-11/25}.                         \tag{1}
\]
The strict inequality follows by inverting the floor. Thus an exact histogram certifies that every positive integer \(m\le B_X\) prime to three reaches 1. For **any** bad positive start \(s\), its odd part \(r\) is bad. If \(3\mid r\), the odd part \(m\) of \(3r+1\) is bad, is prime to three, and satisfies \(m\le(3r+1)/2\). Consequently all bad starts, including multiples of three, satisfy \(s>(2B_X-1)/3\). The finite bound can be vacuous: if \(X\le H\), then \(B_X\le1\).

## Proof

[Lau's all-cutoff predecessor theorem](../../../../sources/lau-2026-all-cutoff-predecessor-density.md) supplies at least \(\lfloor X/(H m^{25/11})\rfloor\) odd \(b<X\) reaching \(m\) within \(10.46\log(b/m)\) ordinary steps. Here \(b\ge m\). Lift each \(b\) to the unique \(n=2^j b\) in \([X,2X)\). Different odd parts give different starts. The \(j\) initial halvings fit the enlarged budget since \(1\le10.46\log 2\). Every lifted start therefore reaches \(m\) within \(10.46\log(n/m)\) steps on the unrestricted orbit. Its deadline includes the next \(Y\) ordinary steps, because
\[
  10.46\log(n/m)+Y
  \le(10.46\log 2+1/2)\log_2 n <8\log_2 n\le D(n).
\]
None of these starts visits 1: its future reaches \(m\), and the forward orbit of 1 consists of \(1,4,2\).

Inspect the same \(Y+1\) states \(m,C(m),\ldots,C^Y(m)\) for all these starts. If a state repeats in this segment, every lifted path reports a repeat by its deadline, possibly earlier in its trajectory. Otherwise the segment contains \(Y+1\) distinct positive integers, so some common site \(y\) is at least \(Y\). Consider a lifted path for which the first repeat predates the scheduled visit to \(y\). By the first repeat it has visited every vertex of its eventual cycle. The scheduled \(y\) belongs to that cycle and was already recorded. All lifted paths thus contribute to a *single* histogram count in either case. This proves (1) without estimating an escape rate or the period of a cycle.

The proof still applies if one removes additional starts with a sound certificate of a visit to 1, including certificates using later clocks. An observed bounded trace suffices for the removal specified here.

### A contribution present before censoring

Let \(L_X\) be the actual number of paths in this sample observed to hit 1. Applying the same lifting argument with \(m=1\) gives \(L_X\ge\lfloor X/H\rfloor\). Each such path starts at \(n\ge X\ge2Y\) and reaches 1. Its first step from \([2Y,\infty)\) into \([1,2Y)\) must be a halving, with landing in \([Y,2Y)\). There are exactly \(Y\) integer sites in that shell. If \(A_X^{\rm full}\) is the largest *uncensored single-site proportion* above the gate, then
\[
  X A_X^{\rm full}
     \ \ge\ \left\lceil \frac{L_X}{Y}\right\rceil
     \ \ge\ \left\lceil\frac{\lfloor X/H\rfloor}{Y}\right\rceil .           \tag{2}
\]
For \(X\ge2H\) this gives \(A_X^{\rm full}\ge1/(2HY)\) from verified visits to 1 alone. The censored score removes precisely these visits from every count.

The [earlier concentration test](../high-target-concentration-tests-convergence/README.md) gives the asymptotic dichotomy for the uncensored score, including uniform octaves under its additional first-landing estimate. Under universal convergence, the censored score is bounded by that score and hence tends to zero on uniform octaves under the same input. If any positive start fails to reach 1, fix a ternary-unit counterexample as above. Equation (1) gives \(\liminf_X S_X\ge1/(Hm^{25/11})>0\). The new finite inequalities (1)–(2) require only the all-cutoff predecessor bound. Neither requires a first-landing estimate. Priority of the finite censored bound is undetermined.

## Certificates

The [checker](check_censored_histogram.py) compares stopped ordinary paths with independently expanded odd-to-odd paths, recomputes both histograms on all starts in three complete octaves, and checks (2) with the observed \(L_X\). At \(X=4096\) on the native map, 2554 paths reached 1. The uncensored maximum was \(2640/4096\) at 16 and the censored maximum was \(1222/4096\) at 155. These are finite counts with denominator 4096. [Generated receipt](check_censored_histogram.json)

The same program uses the ordinary update \(3n+d\) for \(d=5,7,13,61\). Every multiple of \(d\) that reaches \(d\) follows the cycle \(d,4d,2d,d\), which survives censoring. On \(3n+5\), the start 81 reaches 19 at time 10, repeats at time 11, and would reach 98 three steps after 19. Its stopped path already recorded 98 at time 5. On \(3n+7\), 64 reaches 1 at time 6, then the unrestricted orbit passes through 10 and 5 and enters a cycle avoiding 1. This exhibits the need to check the native orbit of 1 in the proof. All numerical density constants in (1) are for \(3n+1\).
