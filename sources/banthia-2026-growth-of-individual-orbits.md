---
id: banthia-2026-growth-of-individual-orbits
kind: source
title: Banthia on the spacing of even inputs along individual Collatz orbits
status: cited
citation: >
  Rahil Banthia, How fast can one Collatz orbit grow?,
  12 December 2026, manuscript and Lean formalization, revision
  9afb5d8fb1643519b6f1604fd3095c7021429655.
url: https://github.com/anotb/collatz-growth/tree/9afb5d8fb1643519b6f1604fd3095c7021429655
created: 2026-12-13
tags: [shortcut, parity-words, orbit-growth, lean]
---

# Banthia on the spacing of even inputs along individual Collatz orbits

## Citation

Rahil Banthia, *How fast can one Collatz orbit grow?* (12 December 2026).
[Pinned manuscript](https://github.com/anotb/collatz-growth/blob/9afb5d8fb1643519b6f1604fd3095c7021429655/paper/growth.tex)

## What we use

The author bounds the number of equal-length blocks containing an even
shortcut input along each fixed positive trajectory. Sections 2–5 use
simultaneous approximation to collect the exceptional dates close to grid
boundaries, then propagate equality of integer sums on this grid. This
is the source of the grid and collision method in the mixed-word argument.

## How it is checked

We inspected the paper, the Lean declarations and the public comparator
report. The report concerns Banthia's own eight targets.
[Lean solution](https://github.com/anotb/collatz-growth/blob/9afb5d8fb1643519b6f1604fd3095c7021429655/Solution.lean) · [Verification run](https://github.com/anotb/collatz-growth/actions/runs/48970177210)
