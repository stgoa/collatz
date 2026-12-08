---
id: valbuena-2026-positive-stationary-envelope
kind: source
title: Valbuena's arithmetic trace of the Syracuse stationary measure
status: cited
citation: >
  Lucas Valbuena, A positive semicontinuous density for the Syracuse stationary law,
  public research manuscript dated 8 October 2026, sections 1–4.
url: https://github.com/x1xhlol/collatz-two-coordinate-obstruction/blob/a7275d5a73814d3d9a400c6fe6577de9542b03a3/paper/positive-stationary-envelope.tex
created: 2026-12-08
tags: [stationary-measure, first-hits, superharmonic-functions]
---

# Valbuena's arithmetic trace of the Syracuse stationary measure

## Citation

Lucas Valbuena, *A positive semicontinuous density for the Syracuse stationary law*, 8 October 2026. The author presents an arithmetic construction relying on upstream first-hit and clock results and credits work of Mazur and Said Duran. [Pinned manuscript](https://github.com/x1xhlol/collatz-two-coordinate-obstruction/blob/a7275d5a73814d3d9a400c6fe6577de9542b03a3/paper/positive-stationary-envelope.tex)

## What we use

For the unabsorbed positive shortcut map write $R_t(q)=3^{o_t(q)}2^{-t}$, where $o_t$ counts odd departures. If $q$ first reaches $N$ at time $t$, set $w_N(q)=qR_t(q)/N$, otherwise zero. With $D_N$ the natural mean of $w_N$, define
$$
g(N)=\tfrac12\log(4/3)\,G_N N D_N,
$$
where $G_N=1$ unless $N$ has a least positive return $r$, in which case $G_N=(1-R_r(N))^{-1}$.

The main theorem identifies the ternary cylinder-infimum envelope $E_g$ as the greatest nonnegative lower semicontinuous density of the Syracuse stationary probability relative to additive Haar probability on $\mathbb Z_3$. It equals $g$ at every positive integer, vanishes on multiples of three and has a uniform positive lower bound on ternary units. The trace is harmonic for the two shortcut inverse branches.

Section 2's *Periodic marked first-hit mean* and *Inverse-layer bound* apply to the same kernel $C_{K,N}(q)$. Its value is $R_t(q)$ for odd first-hit sources $q$ with $o_t(q)\le K$, and zero elsewhere. If $N$ has no positive return, the limit of $K^{-1}\sum_q C_{K,N}(q)p(q)$ equals $2g(N)$ times the period mean of every nonnegative bounded periodic mask $p$ supported on odd ternary units. If $p\le f$ for a finite nonnegative integer-domain superharmonic function $f$, the unnormalized sum is at most $(K+1)f(N)$.

## How it is checked

The definitions, main theorem and both kernel estimates were inspected at the linked revision. Their arithmetic inputs and the author's accompanying formal development are cited externally.
