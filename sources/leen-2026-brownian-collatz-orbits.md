---
id: leen-2026-brownian-collatz-orbits
kind: source
title: Leen on the joint clock and landing point of positive Collatz passages
status: cited
citation: >
  David Leen, “Brownian motion in Collatz orbits”, version 1, 9 October 2026,
  Zenodo, DOI 10.5281/zenodo.23252395.
url: https://doi.org/10.5281/zenodo.23252395
created: 2026-12-01
tags: [convergence, first-passage, shortcut, syracuse]
---

# Leen on the joint clock and landing point of positive Collatz passages

## Citation

David Leen, *Brownian motion in Collatz orbits*, version 1, 9 October 2026. [Zenodo record](https://doi.org/10.5281/zenodo.23252395) · [Main TeX](https://zenodo.org/api/records/23252395/files/collatz-brownian-motion.tex/content) · [Moderate-deviation appendix](https://zenodo.org/api/records/23252395/files/collatz-brownian-motion-md.tex/content)

## What we use

The appendix theorem *Joint relative passage* (`thm:md-joint`) estimates arbitrary bounded joint tests of the first Syracuse clock at or below a high threshold and its odd landing point, starting uniformly on the odd integers of a source octave. We use its nonnegative kernel for comparable source and threshold logarithms and the bound `H_x(1)=O(1)` on the sum of the mixing weights. The original result concerns first passage at a positive fraction of the initial logarithmic height. Its application to later shortcut clocks uses the orbit arithmetic in the dependent node.

## How it is checked

The source octave, Syracuse clock, range of the index and mixing weights were checked in the main TeX and the displayed kernel and quantifiers in the appendix. The argument uses this preprint as an external input. Its terminal-clock central limit theorem gives a density limit for a fixed target. The paper explicitly leaves the slow-side upper moderate-deviation estimate at the actual orbit minimum open.

## Orbit sparsity

Manuel V. P. Garcia and Fabio A. Tal proved that each orbit of a family of Hasse maps including positive shortcut `3x+1` has Banach density zero. Their Proposition 2 and equation (6) bound the number of points with distinct iterates at a given clock. [*A note on the generalized 3n+1 problem*, Acta Arithmetica 90 (1999), 245–250](https://doi.org/10.4064/aa-90-3-245-250)

Leen's main TeX, in the input *Sparsity of orbit sets*, records a bound `C_θ h^θ` in every interval of length `h` for every shortcut orbit and `θ>H₂(log₃2)`, and attributes its proof to the appendix of his companion preprint. The dependent node gives its own elementary power bound for `[1,H]`, the interval used for the landing event. [Main TeX](https://zenodo.org/api/records/23252395/files/collatz-brownian-motion.tex/content) · [Leen, *Gaussian but not locally Gaussian*](https://doi.org/10.5281/zenodo.23252397)

## History

2026-12-08. The fate–clock and arithmetic-progression theorems give joint convergence on the odd inputs of the first shortcut clock at the attained minimum and the minimum label itself. The standardized clock has a standard normal limit independent of the discrete label. With natural logarithms and $\lambda=\log(4/3)$ the centering coefficient is $2/\lambda$ and the variance coefficient is $2(\log 3)^2/\lambda^3$. [Author’s main text, constants and main theorems](https://zenodo.org/api/records/23252395/files/collatz-brownian-motion.tex/content)

On 2026-12-08 we checked the theorem titled *Invariant sets* in the main manuscript. Every set whose membership is preserved by each ordinary step above a fixed threshold has a natural density. On the part of the set that enters the threshold, the centered and normalized first shortcut entrance time has the stated normal limit, multiplied by the density of that part. Both the set and threshold are fixed for the limit. [Main manuscript](https://zenodo.org/api/records/23252395/files/collatz-brownian-motion.tex/content)

2026-12-14. [`a-critical-parity-majority-measures-orbit-escape`](../areas/convergence/results/a-critical-parity-majority-measures-orbit-escape/README.md) and [`consecutive-endpoint-histograms-measure-escape-density`](../areas/convergence/results/consecutive-endpoint-histograms-measure-escape-density/README.md) use Corollary *Time to the minimum* (`cor:min`): for every $r\ge1$ and real $t$, the set of $n\ge2$ with $m(n)=r$ and first shortcut time at the minimum at most $\mu\log n+t\sigma\sqrt{\log n}$ has natural density $p_r\Phi(t)$; and Corollary *Minimum law* (`cor:ML`): each set $\{m=r\}$ has a natural density $p_r$, and the $p_r$ sum to one. Both are stated over all positive integers, on the shortcut clock, with the constants $\mu$ and $\sigma^2$ recorded above. The second node uses only the tightness of the centred, normalised time that follows from the first corollary. The reviewing Claude lane read both statements in the main TeX on 2026-12-14; their proofs were not checked. [Main TeX](https://zenodo.org/api/records/23252395/files/collatz-brownian-motion.tex/content)
