---
id: shaik-2026-polylogarithmic-descent
kind: source
title: "Shaik's quantitative polylogarithmic descent theorem"
status: cited
citation: >
  Idris Ali Shaik, “Polylogarithmic Descent for Almost All Collatz Orbits in Natural Density”,
  preprint v4.0.2 (4 October 2026), equation (1.1) and Corollary 1.2.
  DOI 10.5281/zenodo.23132901.
url: https://doi.org/10.5281/zenodo.23132901
created: 2026-11-30
tags: [convergence, shortcut, first-passage, natural-density]
---

# Shaik's quantitative polylogarithmic descent theorem

## Citation

Idris Ali Shaik, *Polylogarithmic Descent for Almost All Collatz Orbits in Natural Density*, preprint v4.0.2, 4 October 2026. [Author's full text, equation (1.1) and Corollary 1.2](https://shaikidris.github.io/polylog/paper/)

## What we use

Let `T` be the positive 3x+1 shortcut map, `log` the natural logarithm, and `H₂` the base-two binary entropy. Put `κ = 1−H₂(log₃ 2)` and `c = 2/log(4/3)`. For each fixed `A > 1/(2κ)`, set `q = κA−1/2`. For all sufficiently large `X`, apart from at most `O_A(X/(log X)^q)` positive integers through `X`, each seed `x` has a time `h` satisfying

```
T^h(x) < (log x)^A,      |h − c log x| ≤ K_A sqrt(log x · log log x).
```

These are the shortcut conclusions of Corollary 1.2. Its additional unaccelerated clock and orbit-height bounds hold for the same witness.

## How it is checked

`cited`. The clock, error term and exceptional count were checked against the cited manuscript. The mathematical proof and accompanying formalization have not been independently replayed here.
