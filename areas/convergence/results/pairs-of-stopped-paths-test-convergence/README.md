---
id: pairs-of-stopped-paths-test-convergence
kind: result
title: Independent pairs of stopped paths test Collatz convergence
status: written
claim: >
  For ordinary positive 3x+1, sample two starts independently with
  reciprocal weights on [X,X^(1001/1000)], trace each for at most
  8 ceil(log2 n) steps and discard paths observed to hit 1. The probability
  that the paths record the same cycle or at least ceil(Y/4) common sites
  at or above Y=floor(log2 X/2) tends to zero exactly under universal
  convergence. For a uniform octave, the exact pair probability has a
  finite lower bound from any family of distinct counterexample components.
authors:
  - OpenAI Codex research sessions (GPT-6, directed by Santiago Armstrong)
created: 2026-12-08
depends_on: [a-censored-octave-histogram-bounds-every-counterexample, high-target-concentration-tests-convergence]
assumes: [lau-2026-all-cutoff-predecessor-density, tao-2019-almost-all, weaver-2026-first-landing-power-bounds]
certificates: [check_trace_pairs.py]
evidence: [check_trace_pairs.json]
tags: [convergence, independent-pairs, occupation, finite-test]
---

# Independent pairs of stopped paths test Collatz convergence

## Statement

Use the positive ordinary \(3n+1\) map. In the uniform integer sample \([X,2X)\), trace each start \(n\) until its first visit to 1, first repeated site, or \(D(n)=8\lceil\log_2 n\rceil\) steps, whichever comes first. Include the endpoints. Discard paths observed to visit 1, retaining the original sample denominator. Choose two independent starts with replacement. For \(X\ge4\) put \(Y=\lfloor(\log_2 X)/2\rfloor\), \(J=\lceil Y/4\rceil\). A discarded path has an empty site list and no cycle label. On the remaining paths keep distinct observed sites at least \(Y\). If a repeat was observed, identify its actual cycle by the minimum site from the first occurrence of the repeated state through the repeat.

Let \(P_X\) be the probability of **the same observed cycle, or at least \(J\) distinct common high sites**. Both alternatives certify a common forward orbit. Two starts belong to the same component when their unrestricted forward paths intersect. For a uniform octave and any finite set of positive targets \(m_i\) prime to 3 whose orbits never reach 1 and belong to different components, put \(H=2^{2^{2^{163}}}\), \(M_i=\lfloor X/(H m_i^{25/11})\rfloor\). Then
\[
 P_X\ \ge\ \sum_i (M_i/X)^2 .
\]
The same pair test on the reciprocal-weighted window specified below has probability tending to zero exactly when every positive integer reaches 1. Proving that the measured probability tends to zero remains open.

## Proof

By the [all-cutoff lower bound and padding argument](../a-censored-octave-histogram-bounds-every-counterexample/README.md), each \(m_i\) has at least \(M_i\) odd fast sources below \(X\), which pad injectively by powers of two into \([X,2X)\), preserving the time budget \(10.46\log(n/m_i)\). Their paths never reach 1. After arrival at \(m_i\), the deadline \(8\lceil\log_2 n\rceil\) allows \(Y+J-1\) more ordinary steps: \(Y+J-1\le5Y/4\le(5/8)\log_2 n\) and \(10.46\log 2+5/8<8\). If the resulting \(Y+J\) common states repeat, the entire cohort records the same actual cycle. Otherwise these states include at least \(J+1\) sites at or above \(Y\). An earlier repeat on an individual trace preserves every site scheduled after that repeat, since its full eventual cycle was already recorded. Thus every ordered pair from the cohort succeeds. Independence and disjointness of the component cohorts yield the sum. In particular one exact census gives \(m>[H(\sqrt{P_X}+1/X)]^{-11/25}\) for every counterexample prime to three. A sample frequency requires a statistical upper confidence bound before it can be substituted in a probabilistic version of this conclusion.

Write \(r_X\) for the mass of observed repeats, \(p_y\) for the mass of retained paths visiting \(y\), and \(D_{\max}\) for the largest deadline. Pair independence gives the expected number of distinct shared high sites as \(\sum_{y\ge Y}p_y^2\). Consequently
\[
 P_X\ \le\ r_X^2+J^{-1}\sum_{y\ge Y}p_y^2
 \ \le\ r_X^2+(D_{\max}+1)J^{-1}\max_{y\ge Y}p_y .
\]
The path length bound gives the last inequality. The deterministic ratio stays bounded for both sampling laws below. Under universal convergence there are no observed repeats, and the single-site upper of the earlier concentration test implies \(P_X\to0\). These single-site estimates are used in the proof only. To measure \(P_X\), compare the two actual paths.

For independent draws from the complete integer window \([X,X^{1001/1000}]\), each with weight proportional to \(1/n\), use exactly the same gate, \(J\), and event. Now \(D_{\max}\le8\lceil(1001/1000)\log_2X\rceil\). For each fixed bad \(m\), the first-hit lower bound and summation by parts from the earlier concentration test give a positive limiting lower mass of fast odd sources in this window. With Lau v2 the lower limit is at least \(c_m=1/(Hm^{25/11})\): the fast-odd prefix count at any real \(t\) is at least \(c_m t-O(1)\); partial summation and subtraction of the lower endpoint yield \(c_m\log(X^{1/1000})-O(1)\) before dividing by the total reciprocal weight. Thus \(\liminf P_X\ge\sum_i c_{m_i}^2\) for every fixed finite list in distinct bad components; this reciprocal-window conclusion does not assert the uniform-octave finite floor. The reciprocal converse uses the earlier singleton estimate derived from corrected Tao. The uniform-octave converse uses the additional first-landing input already declared in that result. In both cases zero lower limit is equivalent to all positive starts reaching 1. An actual numerical upper bound tending to zero remains open.

## Certificates

The [checker](check_trace_pairs.py) counts all ordered pairs with replacement on the complete octaves beginning at 64, 256 and 4096 in the native map and the four controls \(3n+d\) for \(d=5,7,13,61\). On the two smaller octaves it cross-checks the set intersections of every ordered pair against an independent count by site membership. At \(X=4096\) the native map gives 1,655,678 successful ordered pairs out of 16,777,216, all by shared high sites. There are just two required common sites at this scale. These fractions have no asserted asymptotic interpretation. [Generated receipt](check_trace_pairs.json)

## Remarks

The earlier [concentration test](../high-target-concentration-tests-convergence/README.md) proves the single-site upper estimate with corrected Tao for reciprocal draws, and with Weaver's additional first-landing estimate for uniform octaves. Both estimates transfer to the censored paths by inclusion. The observable here needs only two paths, and a shared observed cycle must be the very same cycle in both. The lower bound requires Lau's input only. Priority undetermined. [Lau v2](../../../../sources/lau-2026-all-cutoff-predecessor-density.md) · [Tao](../../../../sources/tao-2019-almost-all.md) · [Weaver](../../../../sources/weaver-2026-first-landing-power-bounds.md)
