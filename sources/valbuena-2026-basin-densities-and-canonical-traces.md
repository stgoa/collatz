---
id: valbuena-2026-basin-densities-and-canonical-traces
kind: source
title: Valbuena on backward-basin densities and forward component traces
status: cited
citation: >
  Lucas Valbuena, “Collatz basin densities and canonical traces from first-passage
  stabilization”, public research manuscript dated 7 October 2026,
  Propositions 9, 15, 23 and 25 and Theorem 17.
url: https://github.com/x1xhlol/collatz-two-coordinate-obstruction/blob/a7275d5a73814d3d9a400c6fe6577de9542b03a3/paper/tao-basin-densities.tex
created: 2026-12-08
tags: [convergence, density, first-passage, stationary-measure]
---

# Valbuena on backward-basin densities and forward component traces

For the positive shortcut, let $g(v)$ be the canonical first-hit trace and $d_v$ the ordinary density of starts reaching $v$. Proposition 9 bounds $d_v$ by a function tending to zero with $M$ whenever no start at most $M$ reaches $v$ (first for logarithmic density, then naturally by Theorem 16). At each nonperiodic site $g(v)/v\le\delta d_v$, $\delta=\tfrac12\log(4/3)$.

Proposition 15 proves that $g(v)/v$ converges along every divergent forward orbit to a common limit $t_C$ for its component $C$. This limit is positive when the component has positive logarithmic density and is at most $\delta$ times that density. The component masses are countably additive. Theorem 17 and Proposition 23 supply positivity for unit targets and an absolute positive floor for $g$ on those targets. Proposition 15 explicitly restricts its sublinearity criterion to nonperiodic targets because the return multiplier appears in the denominator on a cycle.

The proof of Proposition 25 selects short unit predecessors by division exponents at most six. The text and result numbers were checked in the pinned [primary manuscript](https://github.com/x1xhlol/collatz-two-coordinate-obstruction/blob/a7275d5a73814d3d9a400c6fe6577de9542b03a3/paper/tao-basin-densities.tex), SHA-256 fa4e6c790002bdbb32c1679eb0b833574e110f0462f16a0e2303594137822850. The author identifies the upstream first-passage, clock, basin-density and predecessor results used to establish these inputs.

## History

On 2026-12-08 we checked the predecessor-set observation in the proof of
Proposition 15. Along a divergent ray the predecessor sets increase to its
component, and their logarithmic densities tend to the component mass. This
is already a statement about actual visits in the source, alongside its
result about the normalized trace. The comparison of the complete natural
hitting-density spectrum uses this prior observation. [Pinned source manuscript](https://github.com/x1xhlol/collatz-two-coordinate-obstruction/blob/a7275d5a73814d3d9a400c6fe6577de9542b03a3/paper/tao-basin-densities.tex)
