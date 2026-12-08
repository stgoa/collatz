---
id: alpoge-2026-announced-rational-abc
kind: source
title: Alpöge's announced rational abc inequality with an explicit constant
status: cited
citation: >
  Levent Alpöge and an unnamed collaborator, results announced on
  7 December 2026. Statements archive, AbcInequalityRationals.lean.
url: https://alpo.ge/statements_only.tar.gz
created: 2026-12-08
tags: [abc, radical, announced-statement, explicit-constant]
---

# Alpöge's announced rational abc inequality with an explicit constant

The archive's file `AbcInequalityRationals.lean` defines $H_0(x)=x$ and $H_{j+1}(x)=2^{H_j(x)}$. For every integer $r\ge0$, put $K_r=H_3(12r+90)$. For coprime positive integers $a,b$ and $c=a+b$, its declaration `AbcInequalityRationals.statement` asserts
$$
 c\le K_r\,\operatorname{rad}(abc)^{1+1/(r+1)}.
$$
The radical is the product of the distinct prime divisors. At inspection the declaration ended in `sorry`. Thus this file specifies an effective inequality and gives its constants; it does not contain a proof. The inspected archive's SHA-256 is `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`. [Author's announcement](https://x.com/__alpoge__/status/2130080183470411888) · [Author's statements archive](https://alpo.ge/statements_only.tar.gz)
