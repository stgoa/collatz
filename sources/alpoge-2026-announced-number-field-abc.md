---
id: alpoge-2026-announced-number-field-abc
kind: source
title: Alpöge's announced abc inequality uniform over number fields of fixed degree
status: cited
citation: >
  Levent Alpöge and an unnamed collaborator, statement announced
  7 December 2026. Statements archive, AbcInequalityFields.lean.
url: https://alpo.ge/statements_only.tar.gz
created: 2026-12-08
tags: [abc, number-fields, discriminant, announced-statement]
---

# Alpöge's announced abc inequality uniform over number fields of fixed degree

## Citation

The archive member `statements_only/AbcInequalityFields.lean` defines `AbcInequalityFields.AbcStatement.SharpInequalityAt` and `SharpInequalityAllDegrees`. The latter is the first conjunct of `AbcInequalityFields.Statement`. [Author's announcement](https://x.com/__alpoge__/status/2130080183470411888) · [Statements archive](https://alpo.ge/statements_only.tar.gz)

## What we use

Let $K$ be a degree-$d$ number field of absolute discriminant $|D_K|$. For $z\in K\setminus\{0,1\}$ let $h(z)$ be the absolute logarithmic Weil height. Define
$$
 R_K(z)=d^{-1}\sum_{\mathfrak p}\log N\mathfrak p,
$$
with one term for each finite prime at which $z$ or $z-1$ is a nonunit. For each $n\ge0$ the declaration asserts
$$
 h(z)\le\left(1+\frac1{n+1}\right)
 \left(R_K(z)+\frac{\log |D_K|}{d}\right)+C_{d,n},
 \qquad C_{d,n}=2^{2^{2^{((d+3)!)^{80(d+1)}(n+2)^{d+1}}}}.
$$
The constant depends only on $d,n$ even when $K$ varies. The discriminant contribution has exactly the same coefficient as the radical.

## How it is checked

The inspected archive has SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`. The closing `theorem statement : Statement := sorry` leaves the proof open in this archive. This node records the announced inequality as a hypothesis.
