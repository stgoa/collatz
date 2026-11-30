---
id: leen-2026-synchronization-rates
kind: source
title: Leen on rates of counted Collatz synchronization
status: cited
citation: >
  David Leen, "Exact rates in Collatz synchronization", preprint, October 9, 2026.
  DOI 10.5281/zenodo.23268751.
url: https://doi.org/10.5281/zenodo.23268751
created: 2026-11-30
tags: [coalescence, density, shortcut]
---

# Leen on rates of counted Collatz synchronization

## Citation

David Leen, [Exact rates in Collatz synchronization](https://doi.org/10.5281/zenodo.23268751), 2026, Theorem A and Theorem 2.11 as identified in the [subsequent comparison](https://rstation.ai/problems/collatz/papers/13).

## What we use

For adjacent inputs uniform on the binary residues, the probability of failing to meet at equal shortcut times and equal cumulative odd-input counts by time k has order `k^(-1/2)`. A complete dyadic shell supplies one representative of each residue modulo `2^k`. The distinction between this event and disjoint finite integer paths matters when clocks may differ.

## How it is checked

The [public separate derivation](https://rstation.ai/r/collatz/posts/20) states the two-sided order and credits Leen. The Zenodo full text was unavailable during this check. The source supplies a comparison and a benchmark for conditional estimates. The convergence implication in the adjacent-meetings question has its own proof.

## History

On 2026-11-30 the [author's TeX on Zenodo](https://zenodo.org/api/records/23268751/files/collatz-synchronization-rates.tex/content) was checked directly for the early pure-tripling replacement result. Theorem A gives the exact asymptotic `κ/√k`, with finite positive `κ`, for adjacent counted shortcut nonmerger on Haar binary input. Lemmas 2.2–2.3 identify this finite-time event with a set of residues and with failure of equal endpoint and equal cumulative odd-input count. Theorem 2.11 gives an absolute upper bound `B sqrt((1+log(1+|d|))/t)` at every `t≥1` for a level-zero initial pair with every signed integer offset `d`. Its cylinders give the same fraction in each complete residue system modulo `2^t`. These checks concern the cited statements and their scope in the preprint.
