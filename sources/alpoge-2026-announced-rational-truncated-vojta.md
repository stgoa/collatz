---
id: alpoge-2026-announced-rational-truncated-vojta
kind: source
title: Alpöge's announced truncated Vojta inequality on rational points
status: cited
citation: >
  Levent Alpöge and an unnamed collaborator, statement announced 7 December
  2026. Statements archive, VojtaConjecture.lean, VojtaBothDegrees.
url: https://alpo.ge/statements_only.tar.gz
created: 2026-12-08
tags: [vojta, heights, truncated-count, announced-statement]
---

# Alpöge's announced truncated Vojta inequality on rational points

## Citation

The archive member `statements_only/VojtaConjecture.lean` defines `VojtaBothDegrees` in `VojtaConjecture.Arithmetic.TowerBounds`. Its lowercase alias `VojtaConjecture.Arithmetic.TowerBounds.vojtaBothDegrees` is the second conjunct of `VojtaConjecture.Statement`. The bounded-degree assertion is the first conjunct inside `VojtaBothDegrees`. [Author’s announcement](https://x.com/__alpoge__/status/2130080183470411888) · [Statements archive](https://alpo.ge/statements_only.tar.gz)

## What we use

Fix a smooth projective geometrically integral variety $X/\mathbf Q$, a canonical divisor $K_X$, a reduced simple-normal-crossings divisor $D$, a big divisor $A$ and $\epsilon>0$. With degree bound one there is a proper closed subset $Z$ containing the given divisor supports. For fixed finite $S$ containing the real place and choices of Weil functions, there is a constant $C$ such that every rational $P\notin Z$ satisfies

$$
 h_{K_X+D}(P)\le N_{D,S}^{(1)}(P)+\epsilon h_A(P)+C.
$$

Outside the fixed bad primes of an integral model, the local contribution to the truncated count is $\log p$ if the reduction meets $D$, and zero otherwise. The minimum with $\log p$ is applied to the local Weil function of the whole divisor. It counts a simultaneous intersection with several components at the same prime only once. A smooth projective variety is a special case of the archive's proper smooth integral setting. The bounded-degree declaration also includes number fields $F$ of bounded degree over the ground field, with additive term $\log|\mathrm{disc}(F)|/[F:\mathbf Q]$. Here $F=\mathbf Q$, so that term vanishes.

## How it is checked

The archive has SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`; the extracted member has SHA-256 `85338fc1fa5666d25dfffaa21159c13a87d9a3db852a3f4a45e1ea6f7d69fcfd`. Its definitions `LocalHeight.truncatedCount`, `Inequality`, `logRoot` and `VojtaBothDegrees` specify the normalization, exceptional set and quantifiers. The final declaration reads `theorem statement : Statement := sorry`. This source records the announced mathematical statement as a hypothesis. Vojta's earlier article gives the underlying conjectural framework. [Vojta, *A more general abc conjecture*](https://arxiv.org/abs/math/9806171)
