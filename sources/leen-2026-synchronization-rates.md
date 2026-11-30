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
