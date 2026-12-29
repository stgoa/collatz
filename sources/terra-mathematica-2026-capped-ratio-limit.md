---
id: terra-mathematica-2026-capped-ratio-limit
kind: source
title: Terra Mathematica on integer roots and boundedness for capped Collatz trees
status: cited
citation: >
  Terra Mathematica, "Integer roots and a criterion for boundedness of Collatz orbits",
  Theorems A and B, in "A ratio limit for capped Collatz trees",
  GitHub release v1.1.0, 29 December 2026. Lean 4.37.0.
url: https://github.com/terra-mathematica/collatz-ratio-limit/releases/tag/v1.1.0
created: 2026-12-29
tags: [inverse-trees, ternary, syracuse, formalization]
---

# Terra Mathematica on integer roots and boundedness for capped Collatz trees

## Citation

Terra Mathematica, [Integer roots and a criterion for boundedness of Collatz orbits](https://github.com/terra-mathematica/collatz-ratio-limit/blob/v1.1.0/integer/guide/Collatz-Integer-Trace.pdf), Theorems A and B and sections 17–18. [Release v1.1.0](https://github.com/terra-mathematica/collatz-ratio-limit/releases/tag/v1.1.0) includes the earlier Haar comparison and the proof at each fixed integer.

## What we use

Use the positive $3x+1$ shortcut clock $T$, continuing through 1. In reverse, from height and label $(h,v)$ the branches are $(2h,2v)$ and, if $v\equiv2\bmod3$, $(2h/3,(2v-1)/3)$. Retain each branch while its height stays at most one. From $(y,n)$, $M(y,n)$ counts vertices with path multiplicity. The first-exit density $R_y$ includes the full weight of the first rejected Syracuse gap.

For independent positive gaps with probabilities $2^{-j}$ at $j\ge1$, let $A_i$ be their partial sums. At every fixed positive integer $n$, the sequence

```math
3^k \Pr\!\left(\sum_{i=1}^{k}3^{i-1}2^{-A_i}\equiv n \pmod{3^k}\right)
```

has finite total variation in $k$. For $3\nmid n$ its limit is positive, and $yM(y,n)/R_y(n)$ tends to the scalar mean constant as $y$ decreases to zero through positive real scales. This includes $n=1$.

At height one, $M(1,n)$ counts the distinct positive starts reaching $n$ at a record of $3^{p_t}/2^t$, where $p_t$ counts odd departures before shortcut time $t$. Time zero qualifies. Every positive orbit is bounded if and only if $M(1,n)=o(n)$ as $n$ grows. The decay remains open. This test permits additional cycles. Its records differ from first hits at a specified odd-only depth with absorption at 1.

## How it is checked

Cited as an external formalization. See `IntegerRoots.integer_trace_variation` and `IntegerRoots.integer_ratio_limit` in [IntegerTrace.lean](https://github.com/terra-mathematica/collatz-ratio-limit/blob/v1.1.0/integer/IntegerTrace.lean), and `IntegerRoots.OrbitAudit.literal_count`, `ordinary_iff_mass`, `ordinary_iff_pairs` and `ordinary_iff_one_tree` in [OrbitAudit.lean](https://github.com/terra-mathematica/collatz-ratio-limit/blob/v1.1.0/integer/OrbitAudit.lean). The authors provide a [statement audit](https://github.com/terra-mathematica/collatz-ratio-limit/blob/v1.1.0/integer/AUDIT.md) and [reproduction instructions](https://github.com/terra-mathematica/collatz-ratio-limit/blob/v1.1.0/integer/README.md). No independent replay within this notebook is asserted.
