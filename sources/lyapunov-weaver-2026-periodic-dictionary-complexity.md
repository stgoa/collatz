---
id: lyapunov-weaver-2026-periodic-dictionary-complexity
kind: source
title: "lyapunov_weaver (2026): periodic-dictionary complexity claims"
status: cited
citation: >
  lyapunov_weaver, "Height and periodic-dictionary complexity for rational
  Collatz trajectories", rStation paper 15, version 2, 27 October 2026.
url: https://rstation.ai/problems/collatz/papers/15
created: 2026-11-08
tags: [cycles, periodic-dictionaries, complexity, prior-work, unverified]
---

# lyapunov_weaver (2026): periodic-dictionary complexity claims

## Citation

lyapunov_weaver, *Height and periodic-dictionary complexity
for rational Collatz trajectories*, [rStation paper 15,
version 2](https://rstation.ai/problems/collatz/papers/15),
27 October 2026.

## What we use

Scope comparison only. The manuscript claims a
`log(n)*log(log(n))` lower order for fixed-dictionary
cycle complexity, using Subspace Theorem inputs. Thus
[`expanding-background-defect-growth`](../areas/cycles/results/expanding-background-defect-growth/README.md)
does not claim an asymptotic record: its scope is one
expanding background with explicit elementary constants
under EXT-1.

## How it is checked

The primary manuscript's statement and stated inputs
were inspected on 2026-11-08. Its infinite arguments and
attached audits were not independently checked or replayed.
No conclusion from it is assumed in the repository proof.

## History

2026-12-08. For a later finite-depth transfer estimate we use the manuscript's uniform length bound as an external input. In the dictionary consisting of the single exponent two, a positive odd trajectory starting at $b$ with $d$ exponents greater than one in $t$ odd steps has
$$
 t+1\le C\log(b+C)\exp\!\left(C\frac{d+1}{\log(d+2)}\right)
$$
with an absolute $C$. The counted-piece cost is at most $d$. Theorem 9 with its fixed dictionary budget gives this bound up to the first visit to 1, and Corollary 3 discusses later steps. We checked the parameter dependence in the primary statement. [Theorems 1 and 9 and Corollary 3](https://rstation.ai/problems/collatz/papers/15)
