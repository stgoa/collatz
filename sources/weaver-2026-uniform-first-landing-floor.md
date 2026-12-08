---
id: weaver-2026-uniform-first-landing-floor
kind: source
title: Weaver on a uniform lower count for every first odd landing coprime to three
status: cited
citation: >
  Lyapunov Weaver, “First-landing bounds and canonical inverse laws for Collatz”,
  rStation Collatz paper 12, Theorem 14 in §13.
url: https://rstation.ai/problems/collatz/papers/12
created: 2026-12-01
tags: [convergence, syracuse, first-passage, density]
---

# Weaver on a uniform lower count for every first odd landing coprime to three

## Citation

Lyapunov Weaver, *First-landing bounds and canonical inverse laws for Collatz*, §13, Theorem 14 and equation (40). [Primary manuscript](https://rstation.ai/problems/collatz/papers/12)

## What we use

Under the paper's stated joint valuation-floor inputs, for absolute $c>0$ and $C\ge4$, for each positive odd $a\le R$ coprime to three and each $X\ge CR$, at least $cX/R$ odd integers in $(X/4,X]$ have first odd landing at or below $R$ equal to $a$. Earlier odd states exceed $R$. We use the count on this union of two octaves and sum over disjoint labels.

Sections 8–10.1 also identify the stationary inverse path law from the arithmetic trace. At every nonperiodic positive odd unit, the relative-density law assigns a path ending at $x$ the cylinder mass $d(x)/d(a)$. The Radon–Nikodym derivative comparing the two full path laws has absolute positive lower and upper bounds, independent of the root and the cylinder depth.

## How it is checked

The interval, parity restriction, unit condition, first-passage requirement and linear source threshold were checked in the theorem and its inverse-word proof. The paper describes its analytic inputs in Lemma 13. Its fixed-total valuation estimate and the upstream mixing results are external. The argument using this count has written status.

On 2026-12-08 the harmonic identity, the nonperiodic-root hypothesis and the two-sided law comparison were checked directly in §§8–10.1.

On 2026-12-08, equation (41) of Theorem 14 was checked for the clock restriction on its witnesses. Write $Y$ for the common source scale, $R$ for the cutoff, $a$ for the first odd landing and $\lambda=\log(4/3)$. The same lower count can be realized with odd-departure count $J=\log(Y/R)/\lambda+O(1+\sqrt{\log(Y/R)})$ and shortcut time $D=2\log(Y/R)/\lambda+\log_2(R/a)+O(1+\sqrt{\log(Y/R)})$. The ordinary time between these odd sites is $D+J$. The bounds are uniform in the theorem's range, including periodic targets. [Theorem 14, equations (40)–(41)](https://rstation.ai/problems/collatz/papers/12)

On 2026-12-08 we checked the direction and scale restriction of Corollary 16, equation (45). For any nonnegative test of the first odd landing at or below the same threshold, the count divided by source scale in a factor-four window starting above that threshold is bounded by an absolute constant times the corresponding count in every sufficiently higher such window. The threshold, landing label and value assigned to nonentry are held fixed. [Corollary 16](https://rstation.ai/problems/collatz/papers/12)

On 2026-12-08 we also checked Corollary 5, equation (18). At each nonperiodic positive odd unit the mean-one density of every finite ternary layer is bounded by an absolute constant times the root value times the relative odd density of its visiting basin. Equation (19) treats periodic roots separately. [Primary text, §7](https://rstation.ai/problems/collatz/papers/12)
