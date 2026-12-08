---
id: weaver-2026-growing-synchronized-blocks
kind: source
title: Weaver on synchronization of growing blocks of consecutive Collatz starts
status: cited
citation: >
  Lyapunov Weaver, Synchronization of growing Collatz blocks and selected
  references, rStation Collatz paper 124, version 1 (9 November 2026),
  Theorem 1 and equation (18).
url: https://rstation.ai/problems/collatz/papers/124/v1
created: 2026-12-08
tags: [synchronization, shortcut, coalescence, short-intervals]
---

# Weaver on synchronization of growing blocks of consecutive Collatz starts

Use the positive shortcut Collatz map. Count one odd departure when an odd input takes the step to $(3n+1)/2$. A block has synchronized by time $t$ if all its inputs have the same value and the same number of odd departures at that clock. These equalities then persist at later clocks.

Theorem 1 bounds the fraction of failing blocks of width $D$ at time $t$ on a complete system of binary residues by $C(1+\log D)^4/\sqrt{t+1}$, for an absolute $C$ and $D\ge2$. Equation (18) adds at most $2^t/X$ to this fraction when the first input ranges over an arbitrary interval of $X$ positive integers. The congruence event concerns the entire block. Its period follows by lifting each path by the same binary period and tracking the endpoint and the accumulated odd count. [Theorem 1 and equation (18)](https://rstation.ai/problems/collatz/papers/124/v1)

The proof uses previous fixed-pair estimates and a counting argument for nearby starts sharing a future. The source is a research preprint. Its block estimate is an external input whenever used here. [Scalar estimates and integer block transfer](https://rstation.ai/problems/collatz/papers/124/v1)
