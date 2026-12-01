---
id: mixed-meeting-decisions-at-the-same-entrance-clocks
kind: result
title: Identical entrance observations can give opposite adjacent meeting decisions
status: written
claim: >
  On complete positive 3x+1 shortcut shells, different genuine early survivors
  can share the top m source bits and both exact first-entrance clocks at
  2^m but have opposite decisions for independent-clock contact by 12k.
  For k=28,m=3, even supplying both entrance sites leaves 169 unavoidable
  decisions in error among 153915429 survivors with both clocks recorded.
  At k=28,m=18 genuine ambiguity persists with both clocks before 6k,
  and a one-unit change at just one entrance changes the deadline from
  153 to 344. The assertions are finite.
authors:
  - Codex research team (GPT-6, directed by Santiago Armstrong)
created: 2026-12-01
depends_on: [leading-digits-and-entry-clocks-test-true-meetings]
certificates: [check_clock_cell_witnesses.py]
evidence: [check_clock_cell_witnesses.json, explore_clock_cells.cpp, explore_clock_cells.py, explore_clock_cells.json]
tags: [convergence, shortcut, adjacent-orbits, first-passage, finite-computation]
---

# Identical entrance observations can give opposite adjacent meeting decisions

Use the positive shortcut $T(2x)=x$, $T(2x+1)=3x+2$. Draw $n$ uniformly from the integers $I_k=[2^k,2^{k+1})$. For the paths from $n,n+1$, let $M$ be the least $\max(i,j)$ at a common value, allowing independent clocks starting at zero. Condition on the **entire** genuine early-survivor population $A=\{M>k\}$. The decision to predict is $F=\mathbf 1_{\{M>12k\}}$.

Record the top $m$ variable binary digits of $n$, equivalently the cell $b=(n-2^k)\mathbin{\mathrm{div}}2^{k-m}$. Also record the two ordered first clocks $t_0,t_1$ at or below $R=2^m$. When an entrance is recorded, call its site $y_i$. We compare three experiments.

- **Full clocks:** retain each true first time, with infinity for permanent nonentry.
- **Deadline-censored clocks:** replace times greater than $12k-\lfloor m/3\rfloor$ by a missing symbol, as in the [leading-digit meeting test](../leading-digits-and-entry-clocks-test-true-meetings/README.md).
- **Both observed:** retain only population members with both clocks at or below that threshold. Within this stratum the two clock conventions coincide. We may further give the decision rule either or both actual sites. A site's entire subsequent path is determined by its value.

## Two exact ways to lose the decision

At rank 24 with $m=3$, the deadline is 288. The two inputs below give **identical leading bits, exact clocks, entrance sites and post-entrance paths with their remaining budgets**.

| $n$ | $b$ | $(t_0,t_1)$ | $(y_0,y_1)$ | First contact $(i,j;\text{site})$ | First deadline after both entries |
|---:|---:|---:|---:|---:|---:|
| 17,731,215 | 0 | (286,163) | (7,5) | (287,157;11) | 293 |
| 17,943,707 | 0 | (286,163) | (7,5) | (291,161;20) | 293 |

The first pair meets by 288 because its right arm had already visited 11 six steps before first entering $[1,8]$. The second pair misses. A rule based on the two timed entrance records and their futures must give these records the same answer. Both seeds are in $A$. This uses the interval $[1,8]$, which is not forward-closed: a path from 7 next visits 11.

At rank 28 and $m=18$, the deadline is 336 and both clocks in the next example are already known by $6k=168$. Here the two entrance clocks and the **entire right-arm future** agree. One unit of uncertainty at the left site suffices to change the result.

| $n$ | $b$ | $(t_0,t_1)$ | $(y_0,y_1)$ | First contact $(i,j;\text{site})$ |
|---:|---:|---:|---:|---:|
| 270,725,663 | 2,236 | (121,41) | (254912, 143089) | (153,69;11) |
| 270,725,279 | 2,236 | (121,41) | (254911, 143089) | (344,73;20) |

Both first contacts here use post-entrance states on both arms. There are examples in each orientation. At rank 24 and $m=12$, inputs 32,185,050 and 32,183,184 share the left site 2,692 and times $(50,181)$, while the right site changes from 3,946 to 3,947. Their first deadlines are 207 and 291, on opposite sides of 288. The pair of inputs 32,185,051 and 32,183,187 exchanges the roles of the two arms with the same deadlines. The [literal replay](check_clock_cell_witnesses.json) records the full witnesses. The widths $m=12$ and $18$ are additional finite precision tests outside the cited theorem's upper width.

## Exact optimal risks

For each possible recorded value $c$ in the chosen population, let $h_c$ and $f_c$ be the counts of true meetings and misses by $12k$. Every deterministic classifier incurs at least $\min(h_c,f_c)$ mistakes in that cell. A randomized decision gives a convex combination of the two error counts and has the same lower bound in expectation. An oracle that knows all cell frequencies attains the sum by predicting the majority label. Thus
$$
 e_{\rm opt}=\sum_c\min(h_c,f_c)
$$
is the **exact** minimum number of mistakes. Dividing by the selected population gives its optimal error probability. This measures total mistakes, including both possible kinds of error.

The table gives complete positive-shell results on the **both-observed** stratum. The final columns add the indicated site coordinates to $(b,t_0,t_1)$ and repeat the minimization.

| $k$ | $m$ | Both observed | True misses | Mixed clock cells | Clock-only errors | With $y_0$ | With $y_1$ | With both |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 20 | 10 | 626,847 | 573 | 0 | 0 | 0 | 0 | 0 |
| 22 | 11 | 2,478,463 | 1,958 | 1 | 1 | 0 | 1 | 0 |
| 24 | 3 | 9,799,171 | 97 | 6 | 7 | 7 | 7 | 7 |
| 24 | 6 | 9,806,432 | 3,820 | 125 | 166 | 85 | 88 | 5 |
| 26 | 6 | 38,845,425 | 11,501 | 391 | 761 | 403 | 408 | 38 |
| 28 | 3 | 153,915,429 | 1,304 | 54 | 169 | 169 | 169 | 169 |
| 28 | 7 | 154,006,421 | 54,544 | 384 | 1,076 | 650 | 637 | 232 |
| 28 | 14 | 154,028,799 | 75,711 | 247 | 290 | 143 | 142 | 0 |
| 28 | 18 | 154,032,374 | 79,269 | 83 | 95 | 48 | 47 | 0 |

At $k=28,m=18$, requiring **both arrivals by $6k$** leaves 152,660,553 survivors and 7,846 true misses. The clock-only oracle still makes 41 errors in 41 mixed cells. At $m=3$ on the **whole** rank-28 survivor population, there are 154,035,021 survivors and 81,899 true misses. Full uncensored clocks give 16,022 unavoidable errors, and deadline-censored clocks give 31,908. Restricting to data available on both arms changes the denominator and gives the 169 errors in the table.

For $k=16,m=4$, the control maps $T_d(x)=(3x+d)/2$ on odd inputs and $x/2$ on even inputs give the following exact counts. The positive-theorem input does not transfer to these maps. In particular, divisibility by each listed $d$ is preserved and can force two neighbors to remain disjoint.

| $d$ | Both clocks observed | True misses | Optimal errors from clocks and leading bits | Optimal errors after both sites |
|---:|---:|---:|---:|---:|
| 5 | 41,134 | 27,382 | 43 | 0 |
| 7 | 65,388 | 18,699 | 561 | 0 |
| 13 | 19,364 | 5,052 | 45 | 0 |
| 61 | 56,493 | 38 | 0 | 0 |

## Reproduction and scope

The [exploration driver](explore_clock_cells.py) compiles the [C++17 scanner](explore_clock_cells.cpp) and writes the [complete counts](explore_clock_cells.json). Invoke it without arguments for ranks through 28, or pass `--max-rank 16 --output small-clock-cells.json` for the smaller scans. The scan enumerates every integer in each listed shell exactly once. It retains a representative pair of opposite true labels for each reported witness summary. All scan sizes are finite and every native arithmetic jump is bounded or checked.

For the positive map the scanner first verifies each start reaches 1 within its internal clock limit, recording each first threshold crossing. An eight-step affine jump is used before a crossing only when even eight halvings would leave the start above that cutoff. To test a deadline $L$ write $a,b$ for the two first-1 depths, $\Delta=|a-b|$, and order the paths as slower and faster by depth. If both first-1 depths are at most $L$, they meet. Otherwise a common site by $L$ must be attained before the slower first-1 clock, and can first be witnessed with depth-aligned clocks: prior to first 1, any common site's remaining first-1 depth is fixed. A visit by the faster arm to the terminal cycle after its first 1 can only contribute the site 2; its first visit to 2 is one step before its first 1 and also furnishes an aligned witness. A contact exists precisely if $\Delta\le L$ and the slower state at $L$ agrees with the faster state at $L-\Delta$. The scanner uses this equality at $L=k$ and $L=12k$. For the four controls it walks each path to its exact first repeat and intersects recorded first-visit dictionaries. The positive rank-12 and rank-16 scans are also replayed by that independent method.

The [Python certificate](check_clock_cell_witnesses.py) uses only literal single steps. It directly intersects the two first-visit dictionaries for six selected pairs of opposite records, and independently computes all seven observation counts on the complete rank-12 populations at three widths for each of the five maps. The larger exhaustive scans are reproducible exploration. The results establish finite nonidentifiability and do not bound a limiting Bayes error, the original $r_k(12)$, or the decay exponent in the leading-digit theorem. Novelty undetermined.
