---
id: banthia-2026-localized-density-and-controlled-descent
kind: source
title: Banthia on localized fast predecessors and timed visits below fixed ceilings
status: cited
citation: >
  Rahil Banthia, Explicit positive density for Collatz convergence and
  How far Collatz orbits descend, December 2026. Lean package
  anotb/collatz-density-local, commit 71f5850426af2ca6e1cd61380e5911019e96f785.
url: https://github.com/anotb/collatz-density-local/tree/71f5850426af2ca6e1cd61380e5911019e96f785
created: 2026-12-13
tags: [convergence, density, first-passage, shortcut]
---

# Banthia on localized fast predecessors and timed visits below fixed ceilings

## Citation

Rahil Banthia, December 2026. The umbrella repository links the paper on inverse-tree counting and the later development on finite descent thresholds. [Author's repository](https://github.com/anotb/collatz-density) · [Pinned descent overview](https://github.com/anotb/collatz-density-local/blob/71f5850426af2ca6e1cd61380e5911019e96f785/Level/Descent/README.md)

## What we use

- For every positive integer $Y$, there are at least $\lfloor Y/2^{862127422}\rfloor$ odd $q$ in $(Y/3,Y)$ reaching 1 within $\lfloor3.47606\ln q\rfloor$ odd-to-odd steps. The same starts satisfy an ordinary-time bound. [Expanded statement](https://github.com/anotb/collatz-density-local/blob/71f5850426af2ca6e1cd61380e5911019e96f785/Level/Short/Audit.lean#L62-L71)
- For fixed positive integer $j$, all but at most $2^{40-j}Y$ positive starts $n<Y$ reach below $2^{312j}$ by ordinary time at most $\frac{3}{\ln(4/3)}((1+64/\lfloor\sqrt{2^j}\rfloor)\ln n+2^{23+2j})$. This follows by keeping the upper clock inequality in the controlled descent theorem. [Exact theorem](https://github.com/anotb/collatz-density-local/blob/71f5850426af2ca6e1cd61380e5911019e96f785/Level/Descent/Paths/Results.lean#L23-L31)
- Any predicate invariant under shortcut steps above a fixed ceiling has a natural density, equal to its relative density in every fixed arithmetic progression. [Cutoff density theorem](https://github.com/anotb/collatz-density-local/blob/71f5850426af2ca6e1cd61380e5911019e96f785/Level/Descent/Landings/Eventual.lean#L77-L87)
- For $1\le b\le B$ odd and prime to three, and $Y\ge2^{4269617743}B$, at least $Y/(2^{3746232315}B)$ distinct odd starts in $(Y/3,Y)$ first enter the odd sites at or below $B$ at $b$. [Definition and finite first-entry theorem](https://github.com/anotb/collatz-density-local/blob/71f5850426af2ca6e1cd61380e5911019e96f785/Level/Descent/Base/Entry.lean#L91-L95)

## How it is checked

The displayed inequalities, clock definitions, residue quantifiers and commit were checked in the pinned files. The first count also occurs at the earlier pinned release with a passing upstream preflight. This node cites the external statements. [Earlier release check](https://github.com/anotb/collatz-density-local/actions/runs/49074585121/job/150955571738)

On 2026-12-13 a Codex helper session downloaded the pinned commit and ran an offline, sandboxed `lake build` with Lean `v4.35.0-rc2`. The build ended with "Build completed successfully (5057 jobs)". Its 26 axiom-audit lines, which include `CollatzLocal.controlled_descent`, `CollatzLocal.Narrow.eventual_density`, `CollatzLocal.Descent.first_landing` and `CollatzLocal.fast_minimum`, name only `propext`, `Classical.choice` and `Quot.sound`. The Claude lane read that log on 2026-12-14 and found no `sorry`, `admit` or `native_decide` in the package's proof sources (the only `sorry` is the placeholder in `Challenge.lean`). Neither the download nor the log is kept in this repository, so the status stays `cited`.
