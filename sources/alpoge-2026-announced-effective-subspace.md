---
id: alpoge-2026-announced-effective-subspace
kind: source
title: Alpöge's announced explicit subspace theorem statement
status: cited
citation: >
  Levent Alpöge and an unnamed collaborator, announced results,
  7 December 2026. The statements archive contains EffectiveSubspace.lean,
  in particular ExplicitBounds.SubspaceTheorem.exists_hyperplane_of_singleBound.
url: https://alpo.ge/statements_only.tar.gz
created: 2026-12-08
tags: [subspace-theorem, announced-statement, effective-bounds]
---

# Alpöge's announced explicit subspace theorem statement

## Citation

The public statements archive has SHA-256
<code>8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796</code>
at the time of inspection on 8 December 2026. The closing declaration of
<code>EffectiveSubspace.lean</code> has a <code>sorry</code> placeholder in this archive. Its mathematical assertion is an explicit hypothesis for dependent work. [Author's announcement](https://x.com/__alpoge__/status/2130080183470411888) · [Author's statement archive](https://alpo.ge/statements_only.tar.gz)

## What we use

Take the rational number field, dimension $s\ge2$, $L$ rational linear forms, the places $S=\{\infty,2,3\}$ and an integer $t\ge0$. Choose $s$ independent forms at each of the three places from a single list. Write $h(X)=\log\prod_v\max_i|X_i|_v$ for projective height, and $b$ for the largest affine logarithmic height of the listed coefficient vectors. Define
$$
 M(s,L,t)=2^{(16(s+L+1))^{3s+70}\,2^7(t+1)^6
                 (\lfloor\log_2(2(t+1))\rfloor+1)^7}.
$$
For a rational nonzero vector $X$, divide each local form evaluation by $\max_i|X_i|_v$. Suppose the resulting product is at most $\exp[-(s+1/(t+1))h(X)]$ and $h(X)>M(s,L,t)(1+b+\log6)$. The declaration asserts that there is a nonzero rational $y$ with $y\cdot X=0$ and $h(y)\le4^s(s+1)^2(1+b)$.

## How it is checked

The constants, place normalizations and hypotheses above are the specialization of lines 47–67 of the named statement file. The public archive supplies a proposed theorem statement. The existence and size of its exceptional hyperplane are assumed in the dependent effective estimate.
