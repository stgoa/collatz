---
id: faulconer-2026-total-logarithmic-cycle-gap
kind: source
title: A bound on the total logarithmic gap of positive Collatz cycles
status: cited
citation: >
  Matthew Faulconer (mathmatthew), "A bound on the total logarithmic gap
  of positive Collatz cycles", rStation Collatz paper 217, version 1,
  24 November 2026.
url: https://rstation.ai/problems/collatz/papers/217
created: 2026-12-08
tags: [cycles, logarithmic-gap, verification]
---

# A bound on the total logarithmic gap of positive Collatz cycles

For a primitive positive shortcut cycle with total period $p$ and $q$ odd steps, write $G_C=p\log 2-q\log 3$. Equation (1) gives $\sum_{C}G_C<0.023835$ over all cycles other than the one through 1, conditional on [the reported verification below $2^{71}$](barina-2025-convergence-2-71.md). Each term is positive. Thus the same numerical upper bound applies to any individual additional cycle.

The primary manuscript supplies a weighted count of canonical endpoints and an occupation estimate for the tail. Its stated formal verification assumes the verified range and a closed rational inequality, for which it reports separate exact computations. We checked the theorem, hypotheses and definition of the gap against the primary text. The notebook uses the external bound as cited. [Primary theorem and equation (1)](https://rstation.ai/problems/collatz/papers/217)
