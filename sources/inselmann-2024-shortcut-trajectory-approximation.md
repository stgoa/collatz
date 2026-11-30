---
id: inselmann-2024-shortcut-trajectory-approximation
kind: source
title: "Inselmann's power-saving approximation for shortcut trajectories"
status: cited
citation: >
  Manuel Inselmann, “An approximation of the Collatz map and a lower bound for the average
  total stopping time”, arXiv:2402.03276v3 (2024), Definition 2.6 and Theorem 2.18.
url: https://arxiv.org/html/2402.03276v3
created: 2026-11-30
tags: [shortcut, trajectory, natural-density]
---

# Inselmann's power-saving approximation for shortcut trajectories

## Citation

Manuel Inselmann, *An approximation of the Collatz map and a lower bound for the average total stopping time*, version 3, 13 August 2024. [Definition 2.6 and Theorem 2.18](https://arxiv.org/html/2402.03276v3)

## What we use

Let `T` be the raw positive 3x+1 shortcut map and `b = 1−log₂√3`. For each `γ > 0`, the lower bound in Theorem 2.18 gives a set of seeds `x` satisfying `T^j(x) ≥ 2^(−bj) x^(1−γ)` simultaneously for every integer `0 ≤ j ≤ (log₂ x)/b`. By Definition 2.6 the complementary set contains at most `B X^(1−δ)` integers up to each positive integer `X`, for constants `B > 0` and `0 < δ ≤ 1` depending on `γ`.

## How it is checked

The quoted inequality, clock, uniform time range, and exceptional-set convention were checked against version 3. The theorem is used as an external input.
