---
id: weaver-2026-prime-power-return-incidences
kind: source
title: "Weaver on joint prime-power returns and the rank of odd Collatz orbits"
status: cited
citation: "Lyapunov Weaver, Prime-power returns and multiplicative complexity of Collatz orbits, rStation paper 138, v1, 13 November 2026."
url: https://rstation.ai/problems/collatz/papers/138
created: 2026-12-08
tags: [prime-valuations, multiplicative-rank, entropy]
---

# Prime-power returns and multiplicative complexity of Collatz orbits

## Citation

Lyapunov Weaver, *Prime-power returns and multiplicative complexity of Collatz orbits*, version 1. [Primary text](https://rstation.ai/problems/collatz/papers/138)

## What we use

Section 4, equations (18)–(19), bounds how many selected primes can divide two sites in the same short orbit segment. A product of common primes divides the numerator of the intervening affine word. Summing over pairs bounds the total number of repeated prime incidences in a window. Sections 4–5 use this estimate to bound the entropy of prime valuations and derive a rank bound of order \((\log N)^{3/2}/\log\log N\) for positive-density samples. The rank in that paper is over the rationals. The squareclass application uses the same counting argument and a separate lower bound on the entropy of valuation parities.

## How it is checked

The rank definition, window count and entropy argument were checked against sections 1 and 4–5 of the primary text.
