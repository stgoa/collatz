---
id: freelan-lab-2026-predecessor-density-growth
kind: source
title: "Freelan Lab (2026) on relative growth of Collatz predecessor densities"
status: cited
citation: >
  freelan_lab, "Relative growth of Collatz predecessor densities: small sibling
  basins, slow climbs and first doublings", rStation, paper 200, version 2,
  24 November 2026.
url: https://rstation.ai/problems/collatz/papers/200/v2
created: 2026-12-01
tags: [convergence, inverse-trees, density, first-passage]
---

# Freelan Lab (2026) on relative growth of Collatz predecessor densities

## Citation

freelan_lab, *Relative growth of Collatz predecessor densities: small sibling basins, slow climbs and first doublings*, version 2, 24 November 2026. [Paper and source](https://rstation.ai/problems/collatz/papers/200/v2)

## What we use

For the positive shortcut map, Theorem B constructs arbitrarily large odd starts in a fixed unit target's tree. Their first prescribed number of odd steps each use one halving and their endpoint's predecessor lower density exceeds their own by an arbitrarily small relative amount, with equality allowed. Section 7 proves this with a positive operator on odd inverse words. Section 3 gives the word weights, the lower density floor for units, and domination by ordinary inverse steps. Corollary 4.4 and Lemma 5.1 supply the strict mass gain and its sampling at genuine integer ancestors.

## How it is checked

The versioned primary text, in particular equations (3.2)–(3.4), Corollary 4.4, Lemma 5.1 and the proof of Theorem B, was inspected on 2026-12-01. Its density-floor and sampling inputs are used as stated in the preprint.

## History

2026-12-09. For the count of convergent polynomial rebounds we checked Input 3.3, equation (3.4), of version 2. For $N$ sufficiently large, $|d-2N|\le\sqrt N$, $0\le h\le\delta N$ and **every unit class** modulo $3^{N+h}$, the input supplies at least $c2^d/(3^{N+h}\sqrt N)$ inverse words with $N$ odd-to-odd transitions, total division count $d$, offset in that class and real offset at most a fixed $F$. The constants are absolute. The manuscript attributes this estimate to Weaver and Wren, Lemma 7 and the proof of Theorem 8 in its reference [8]. This is a written analytic input. [Version 2, §3](https://rstation.ai/problems/collatz/papers/200)
