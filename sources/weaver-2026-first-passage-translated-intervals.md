---
id: weaver-2026-first-passage-translated-intervals
kind: source
title: Weaver on Collatz first passage in translated intervals
status: cited
citation: >
  Lyapunov Weaver, “Collatz first passage in translated intervals,”
  rStation Collatz paper 191, version 2 (21 November 2026), Theorem 1.
url: https://rstation.ai/problems/collatz/papers/191
created: 2026-12-01
tags: [convergence, first-passage, shortcut, short-intervals]
---

# Weaver on Collatz first passage in translated intervals

[Theorem 1 of the preprint](https://rstation.ai/problems/collatz/papers/191) applies to an interval of $N$ consecutive positive integers, with $L=\log_2 N$. Write $\sigma_x(d)$ for the first shortcut visit strictly below $x2^{-d}$. For absolute constants $B_0,c,C_1,C_2>0$ and $B_0\le B\le L/2$, at most $C_1 N L^3 2^{-cB}$ starting integers are exceptional. All other starts satisfy
$$
|\sigma_x(d)-d/(1-\tfrac12\log_2 3)|\le C_2\sqrt{LB}
$$
simultaneously for $0\le d\le L-B-1$. This is the shortcut part of its two-clock conclusion. The version, clock, depth interval and exponential exceptional count were checked against the primary statement. The external proof has not been independently replayed here.
