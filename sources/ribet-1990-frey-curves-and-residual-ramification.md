---
id: ribet-1990-frey-curves-and-residual-ramification
kind: source
title: Ribet's local ramification test for the torsion of a Frey curve
status: cited
citation: >
  Kenneth A. Ribet, From the Taniyama-Shimura conjecture to Fermat's
  last theorem, Annales de la Faculté des sciences de Toulouse,
  Mathématiques, série 5, 11 (1990), no. 1, 116–139,
  Propositions 3.3 and 3.4. DOI 10.5802/afst.698.
url: https://doi.org/10.5802/afst.698
created: 2026-12-08
tags: [elliptic-curves, frey-curves, galois-representations, ramification]
---

# Ribet's local ramification test for the torsion of a Frey curve

## Citation

Kenneth A. Ribet, *From the Taniyama-Shimura conjecture to Fermat's last theorem*, Annales de la Faculté des sciences de Toulouse, Mathématiques, 5th series, 11 (1990), no. 1, 116–139. [Journal record](https://doi.org/10.5802/afst.698) · [Published propositions](https://www.numdam.org/item/AFST_1990_5_11_1_116_0.pdf#page=8)

## What we use

Ribet's Section 3 uses the Frey model $Y^2=X(X-A)(X+B)$ with coprime nonzero integers $A,B$, with $A+B\ne0$, $32\mid B$, $4\mid(A+1)$, and a residual prime $\ell\ge5$. For $p\ne\ell$, Proposition 3.3 gives trivial inertia on $E[\ell]$ at good reduction. At a prime of bad reduction, multiplicative for this model, Proposition 3.4 gives

$$
E[\ell]\ \text{unramified at }p
\quad\Longleftrightarrow\quad
\ell\mid v_p(\Delta_{\min}).
$$

The proof gives the same test for any elliptic curve with multiplicative reduction at the prime under study and any $\ell\ne p$, including $\ell=3$. After an unramified extension the curve is a split Tate curve. Over the maximal unramified extension its $\ell$-torsion is obtained by adjoining an $\ell$th root of the Tate parameter $q$, for which $v_p(q)=v_p(\Delta_{\min})$. Units already have $\ell$th roots there. If $\ell\nmid v_p(q)$, inertia acts by a nontrivial tame unipotent group with a one-dimensional fixed space, giving Artin conductor exponent one. If $\ell\mid v_p(q)$, the exponent is zero. This calculation uses the action on the full torsion module. [Ribet's proof of Proposition 3.4](https://math.berkeley.edu/~ribet/Articles/toulousela.pdf#page=7)

Section 5 records that the semisimple residual representation attached to a maximal ideal of the weight-two Hecke algebra of level $M$ is unramified away from $M\ell$. Its elliptic-curve example identifies this representation with the global semisimplification of $E[\ell]$. When $E[\ell]$ is globally irreducible, each ramified prime $p\ne\ell$ must therefore divide any matching level. [Section 5, property 2 and the following example](https://math.berkeley.edu/~ribet/Articles/toulousela.pdf#page=11)

## How it is checked

Equation (2) and the opening of Section 3 specify the global model and the range of $\ell$. The proof of Proposition 3.4 uses only multiplicative reduction at $p$ and $p\ne\ell$. The paragraph after it invokes Proposition 3.3 for good reduction, where the minimal discriminant has valuation zero. The dependent calculation verifies the reduction type and minimal discriminant of its own equation at each prime it retains. [Published article, Section 3](https://www.numdam.org/item/AFST_1990_5_11_1_116_0.pdf#page=6)
