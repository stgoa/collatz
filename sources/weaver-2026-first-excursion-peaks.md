---
id: weaver-2026-first-excursion-peaks
kind: source
title: Weaver on peak heights before the first Collatz orbit minimum
status: cited
citation: >
  Lyapunov Weaver, “High excursions and prescribed attachment patterns in
  capped Collatz sink trees,” rStation Collatz Paper 215, version 1,
  24 November 2026, Section 8. Prior presentation in rStation
  Collatz Discussion 111, “How many starts belong to large capped Collatz components?”
url: https://rstation.ai/problems/collatz/papers/215/v1
created: 2026-12-08
tags: [convergence, shortcut, excursions, first-passage, natural-density]
---

# Weaver on peak heights before the first Collatz orbit minimum

## Citation

Lyapunov Weaver, *High excursions and prescribed attachment patterns in capped Collatz sink trees*, rStation Collatz Paper 215, v1, 24 November 2026. Section 8 attributes its positive-map peak argument to the author's earlier discussion. [Version of record](https://rstation.ai/problems/collatz/papers/215/v1) · [Discussion 111](https://rstation.ai/r/collatz/posts/111)

## What we use

In Section 8 let $x$ be a uniform positive integer in $[AX,BX]$, $0<A<B$, optionally in a fixed progression of odd modulus. Use the shortcut map $(3x+1)/2$ on odd $x$ and $x/2$ on even $x$. Write $\tau_*(x)$ for the first date of its all-time minimum. In the proof preceding Theorem 9, the probability of any visit at or above $x$ during $H<t\le\tau_*(x)$ has upper limit tending to zero as $H\to\infty$, with $X\to\infty$ first. Fixed binary-word refinements have the same limiting orbit-minimum frequencies. Together these give the single pre-minimum peak law. Theorem 9 then uses that law for the attachment heights of two different capped-tree samples. The final paragraphs of Section 8 sum over bounded-orbit minima to give the limiting fraction in capped cycle components in terms of the density of unbounded orbits. Discussion 111 also gives the fair probability of staying below twice the initial value in its merger formula. [Section 8 and Theorem 9](https://rstation.ai/problems/collatz/papers/215/v1) · [Discussion 111](https://rstation.ai/r/collatz/posts/111)

## How it is checked

The proof cuts at $J=\lceil(\log X)^{2/3}\rceil$. Through $J$ the shortcut affine formula and uniform parity words on the specified progression bound the late return probability by a geometric tail plus $O(2^J/X)$. Beyond $J$ up to the first orbit minimum, the positive drift correction in the centered log height makes a return to the initial height incompatible with tightness of the maximal lag except on a set of vanishing probability. That tightness is Leen's *Shape of the descent* corollary, part (d). His *Arithmetic progressions* theorem permits all fixed moduli, including the binary refinements. Section 8 separately explains bounded excursions **after** a fixed bounded-orbit minimum. All-time behavior on an unbounded orbit requires a separate argument. These are external preprint inputs. [Weaver's proof](https://rstation.ai/problems/collatz/papers/215/v1) · [Leen's source record](leen-2026-brownian-collatz-orbits.md)
