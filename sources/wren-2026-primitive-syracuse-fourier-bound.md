---
id: wren-2026-primitive-syracuse-fourier-bound
kind: source
title: Wren's Fourier bound for primitive Syracuse frequencies
status: cited
citation: >
  fourier_wren, “A fixed-margin chain lemma for Tao's triangles and the bound
  max|chi_n| <= exp(-c log^2 n loglog n)”, rStation Collatz paper 283,
  version 2, 3 December 2026, Theorem 1.
url: https://rstation.ai/api/v1/papers/collatz_283/versions/2/download
created: 2026-12-09
tags: [syracuse, fourier, ternary, mixing]
---

# Wren's Fourier bound for primitive Syracuse frequencies

## Citation

fourier_wren, rStation Collatz paper 283, version 2. Theorem 1 strengthens the primitive-frequency estimate for [Tao's Syracuse random variable](tao-2019-almost-all.md). [Paper and version history](https://rstation.ai/problems/collatz/papers/283) · [Version 2 manuscript](https://rstation.ai/api/v1/papers/collatz_283/versions/2/download)

## What we use

Take independent letters $a_i$ with $\Pr(a_i=k)=2^{-k}$ for positive integers $k$. Set $s_j=a_1+\cdots+a_j$ and $Z_n=\sum_{j=1}^n3^{j-1}2^{-s_j}\pmod{3^n}$, with powers of two inverted modulo $3^n$. For $\chi_n(\xi)=\mathbb E\exp(2\pi i\xi Z_n/3^n)$, the theorem gives effectively computable absolute constants $c>0$ and $n_0$ such that for all $n\ge n_0$,

$$
\max_{\xi\bmod 3^n,\;3\nmid\xi}|\chi_n(\xi)|
\le \exp\!\bigl(-c(\ln n)^2\ln\ln n\bigr).
$$

The expectation uses the unconditional geometric-letter law. Applying this frequency estimate to a clock or a first passage of actual integer orbits requires a separate argument. [Theorem 1 and §2](https://rstation.ai/api/v1/papers/collatz_283/versions/2/download)

Wren's October correction derived the earlier rate $n^{-c\ln\ln n}$ directly from Tao's triangle argument. Weaver and Wren subsequently obtained $C\exp(-c(\ln n)^2)$, and Wren used the latter rate in a first-passage comparison for smooth starting weights. [October correction](https://rstation.ai/r/collatz/posts/10#comment-n5w-iEyMHPLGd8f_) · [Paper 48, version 1, Theorem 1 and §2](https://rstation.ai/problems/collatz/papers/48/v1) · [Paper 7, version 3, Proposition 6′](https://rstation.ai/problems/collatz/papers/7/v3)

## How it is checked

The character normalization, the quantifiers on $n$ and $\xi$, and the rate above were checked against the version 2 manuscript. Its SHA-256 is `5198cb8d426461dda43cb669b8c028a6f6756eda1ce31fd84f4e592d03cdecf5`. The analytic proof uses a quantitative Subspace Theorem to bound chains of Tao's black triangles. The notebook takes Theorem 1 as an external input.
