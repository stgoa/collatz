---
id: leen-2026-late-synchronization
kind: source
title: Leen on late synchronization and merger times for three Collatz trajectories
status: cited
citation: >
  David Leen, “Late synchronization and the geometry of Collatz families”,
  version 1, 9 October 2026, Zenodo, DOI 10.5281/zenodo.23268753.
url: https://doi.org/10.5281/zenodo.23268753
created: 2026-11-30
tags: [convergence, shortcut, coalescence, synchronization]
---

# Leen on late synchronization and merger times for three Collatz trajectories

## Citation

David Leen, *Late synchronization and the geometry of Collatz families*, version 1, 9 October 2026. [Author's TeX](https://zenodo.org/api/records/23268753/files/collatz-synchronization-geometry.tex/content)

## What we use

In the raw positive-branch shortcut dynamics extended to Haar binary inputs, Leen studies equality of endpoint and cumulative odd-input count. “A strict count-order sector” bounds the time to the next tie among three distinct ordered counts with successive gaps `a,b`. Its tail at step `L` is at most `min(1,Kab/L)` and is also at most `C/sqrt(L)` if one gap equals one. Both bounds are uniform over the common revealed entrance state. The proof uses one fresh common binary coordinate with odd slopes given by powers of three.

“Exponential moments of all departures” bounds the exponential moment of the total number of departures from level zero for a pair initialized at integer offset `d` by `K_α(1+|d|^α)`, for fixed `0<α<1` and exponential parameter `λ_α>0`. “The exact fixed-triple coefficient” uses these estimates to give all first-merger moments below one for three fixed translates with equal initial counts. The bound uniform in unequal initial slopes used in the representative theorem is derived in its own proof.

## How it is checked

The statements and the sector proof were checked against the named passages in the author's TeX. The source is a cited preprint.
