---
id: rational-isogeny-degrees-and-cm-values
kind: source
title: Rational cyclic isogeny degrees and rational CM invariants
status: cited
citation: >
  Garen Chiloyan and Álvaro Lozano-Robledo, A classification of
  isogeny-torsion graphs of Q-isogeny classes of elliptic curves,
  Transactions of the London Mathematical Society 8 (2021), no. 1,
  1–34, Theorem 4.6 and Table 5.
url: https://doi.org/10.1112/tlm3.12024
created: 2026-12-08
tags: [elliptic-curves, isogenies, complex-multiplication, modular-curves]
---

# Rational cyclic isogeny degrees and rational CM invariants

## Citation

Garen Chiloyan and Álvaro Lozano-Robledo, *A classification of isogeny-torsion graphs of $\mathbb Q$-isogeny classes of elliptic curves*, Transactions of the London Mathematical Society 8 (2021), no. 1, 1–34. Section 4 records the rational isogeny degree classification of Fricke, Kenku, Klein, Kubert, Ligozat, Mazur, Ogg and others. Section 3 classifies the graphs with complex multiplication (CM). [Journal article](https://doi.org/10.1112/tlm3.12024)

## What we use

For an elliptic curve over $\mathbb Q$ with a Galois-stable cyclic subgroup of order $N$, the pair defines a noncuspidal rational point of $X_0(N)$. Theorem 4.6 restricts $N\ge2$ to

$$
\{2,\ldots,19\}\ \cup\ \{21,25,27,37,43,67,163\}.
$$

The identity adds degree $1$. Table 5 lists the thirteen rational CM $j$-invariants, all integers. [Theorem 4.6](https://arxiv.org/pdf/2001.05616#page=8) · [Table 5](https://arxiv.org/pdf/2001.05616#page=7)

Here is the deduction needed when only a geometric isogeny is given. Choose rational models $E,E'$ for two rational, non-CM invariants in the same geometric isogeny class. The geometric group $\operatorname{Hom}(E,E')$ is free of rank one. Galois acts on a generator by a sign, so its kernel is stable. The kernel is cyclic because a noncyclic kernel would contain $E[p]$ for some prime $p$, making the generator divisible by $p$. The generator therefore realizes a degree on the displayed list, including $1$. For a CM starting curve, every isogenous curve has CM, so Table 5 bounds the possible rational invariants directly.

## How it is checked

The degree set combines the three cases of Theorem 4.6. The second column of Table 5 gives the CM values, with multiple rows for twists of the same invariant. For a fixed source curve and degree there are only finitely many cyclic subgroups. Consequently a single geometric isogeny class meets only finitely many rational $j$-values in either case.

For explicit polynomial computations, the classical modular polynomial $\Phi_N(X,Y)$ cuts out pairs of invariants linked by a cyclic isogeny of degree $N$ in characteristic zero, with $\Phi_1(X,Y)=X-Y$ up to sign. An auxiliary algorithmic reference is Andreas Enge, *Computing modular polynomials in quasi-linear time*, Mathematics of Computation 78 (2009), 1809–1824. Its conjugate-product construction and discussion of composite levels give a way to compute each required polynomial. [Enge's paper](https://arxiv.org/abs/0704.3177)
