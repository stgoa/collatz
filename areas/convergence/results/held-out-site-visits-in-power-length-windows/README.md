---
id: held-out-site-visits-in-power-length-windows
kind: result
title: Held-out visits to a shared site in sampled Collatz windows
status: written
claim: >
  In a reproducible positive shortcut sample at five ranks from 64 through
  1024 and three power widths, every observed start visited 1 by 12k.
  Near the typical descent clock, a site chosen on separate training
  trajectories reduced the measured deficit on some windows. Literal
  two-clock checks nevertheless exhibit 12k misses at ranks 64 and 128
  and give positive integer lower bounds for their ordinary ordered counts.
authors:
  - Codex research team (GPT-6, directed by Santiago Armstrong)
created: 2026-12-01
depends_on: [site-majorities-detect-local-orbit-meetings]
certificates: [check_sampled_site_witnesses.py]
evidence: [check_sampled_site_witnesses.json, explore_window_site_profiles.py, explore_window_site_profiles.json, explore_tilted_twelve_k.py, explore_tilted_twelve_k.json]
tags: [convergence, first-passage, shortcut, short-intervals]
---

# Held-out visits to a shared site in sampled Collatz windows

Use the positive shortcut map, with $T(x)=x/2$ for even $x$ and $T(x)=(3x+1)/2$ for odd $x$. The ordinary experiment draws an integer anchor $n$ uniformly from $I_k=[2^k,2^{k+1})$, then draws two independent integer offsets in $[0,W)$ with $W=2^{\lfloor\beta k\rfloor}$. Its full population has $2^k W^2$ ordered triples. The two-clock deadline $M(x,y)$ is the least $\max(i,j)$ with $T^i(x)=T^j(y)$. Clocks include zero. The best single-site deficit in a window is the fraction of offsets missing its most visited site by a given deadline. The [site-majority result](../site-majorities-detect-local-orbit-meetings/README.md) relates that quantity at $12k$ to adjacent survival.

## Sampled ordinary windows

The [ordinary exploration](explore_window_site_profiles.py) uses ranks 64, 128, 256, 512 and 1024 and widths $\beta=1/4,1/2,3/4$. Each of the 15 cells has one pseudorandom anchor in each of 64 equal subintervals of its shell. For each anchor the program draws 16 training offsets and 16 separate validation offsets, all uniformly with replacement. It follows all 30,720 sampled starts to their first 1 and aborts on reaching its step guard. All paths in this sample reached 1. Every one had done so by $12k$.

At each deadline, choose a site visited by as many training arms as possible. Break ties by the smallest remaining time from the site to 1, then by the smallest site. Score this choice on the validation offsets, and separately score sites 1 and 8. Each cell has 1,024 one-path validation observations and 7,680 unordered pairs of distinct validation indices. Each such pair has the ordinary independent-offset marginal after averaging equally over strata. Pairs sharing an anchor or an index are dependent. The expected training deficit is at most the true best-site deficit, and the expected validation deficit is at least that optimum. An individual realized sample need not bracket the optimum.

For $\gamma=(1-\tfrac12\log_2 3)^{-1}$, the following are counts at $k=1024$. The table uses $L=\lfloor\gamma k+u\sqrt{k}\rfloor$.

| $\beta$ | $u$ | Training misses | Validation misses of chosen site | Validation misses of 1 | Validation misses of 8 | Validation pairs with $M>L$ |
|---|---:|---:|---:|---:|---:|---:|
| 1/4 | 0 | 325 | 353 | 550 | 550 | 3,300 |
| 1/2 | 0 | 339 | 409 | 480 | 480 | 3,947 |
| 3/4 | 0 | 448 | 499 | 487 | 487 | 4,838 |
| 1/4 | 6 | 177 | 172 | 238 | 232 | 1,821 |
| 1/2 | 6 | 168 | 198 | 227 | 227 | 2,118 |
| 3/4 | 6 | 237 | 255 | 263 | 260 | 2,973 |

At $k=1024$, $\beta=1/4$, $u=0$, exactly 2,405 of the 3,300 missed pairs had one arm already at 1 by the deadline. The median additional budget until a genuine meeting was 217 steps, compared with 234 until the slower arm first reached 1. At $u=20$ all 163 observed misses in this cell had one arm already at 1. Across all 15 cells the ordinary $12k$ sample contained zero missed pairs among 115,200 validation pairs. The [full sampled receipt](explore_window_site_profiles.json) includes the other four shoulders, per-cell denominators, and median, 90th percentile and maximum extra clocks.

The site search is exact on the training traces. Orient their common tree toward 1 and index a path by its remaining depth to 1. The deepest shared vertex of two such paths is their first common ancestor, and its depth $d$ gives $M=\max(\tau_1(x),\tau_1(y))-d$. For any site reached by a nonempty group by $L$, their deepest common ancestor is reached at least as early by every member. It is one of the starts or the deepest common ancestor of two members. Scanning these candidates therefore gives the largest training coverage without enumerating every site. For starts above 2 that reach 1, the first visit to 1 already includes the other cycle site, 2. Stopping there preserves the set of sites at every longer deadline.

## A positive ordinary count at the 12k deadline

A [second exploration](explore_tilted_twelve_k.py) uses $\beta=1/2$ at ranks 64 and 128. It draws 16,384 independent proposal triples per tilt, for 81,920 draws per rank. Choose which arm to tilt uniformly and draw both offsets uniformly. Give the first $k$ parities of the chosen start independent odd probability $p$ for $p\in\{8,10,12,14,15\}/16$. These bits specify a unique residue of that start modulo $2^k$. Subtract its offset to obtain the unique anchor in $I_k$. With the two starts' odd counts $s_0,s_1$, the density of this proposal relative to the ordinary population is
$$
D_p=\tfrac12\sum_{i=0}^1(2p)^{s_i}(2(1-p))^{k-s_i}.
$$
The balanced estimator of an ordinary probability averages the event indicator times $5/\sum_p D_p$ over all draws. This follows directly by summing the five proposal expectations. At each rank a single proposal observation dominated the estimated missed mass. The observed weighted means have estimated standard errors almost as large as the means. The [tilted receipt](explore_tilted_twelve_k.json) preserves the weights and proposal counts. Their reliable use here is to find witnesses.

At rank 64, 73 proposal draws missed by $12k$. At rank 128 there were four. Every such draw had exactly one arm late to 1. Two of the discoveries have these literal independent clocks.

| $k$ | $n$ | offsets in the stated order | first clocks at 1 | first common site | its two clocks | $12k$ |
|---:|---:|---|---|---:|---|---:|
| 64 | 18459941244938380821 | 174397812, 3492096211 | 787, 199 | 20 | 781, 193 | 768 |
| 128 | 589069744197082561267165553754370273219 | 13938693773296253670, 6425847668361976338 | 1546, 888 | 8 | 1543, 885 | 1536 |

The [certificate](check_sampled_site_witnesses.py) replays all 14 archived examples with first-clock dictionaries and searches the entire intersection. It also keeps the slow start fixed for each example and checks the 64 consecutive integers beginning at its fast partner. For every confirmed distinct unordered miss $x<y$, the number of contributing ordered triples equals twice the number of integer anchors in $I_k\cap[y-W+1,x]$. Summing only distinct pairs gives these rigorous ordinary numerator lower bounds.

| $k$ | Unordered pairs checked | Confirmed misses | Ordered miss numerator at least | Full ordinary denominator |
|---:|---:|---:|---:|---:|
| 64 | 640 | 484 | 2,734,159,646,266 | $2^{128}$ |
| 128 | 256 | 167 | 4,392,325,274,275,038,839,436 | $2^{256}$ |

For each shortcut $3x+d$ control, $d=5,7,13,61$, the certificate also checks an ordinary rank-6 window with starts $x,x+1$, where $x$ is the first multiple of $d$ in the shell. The arms are genuinely disjoint through 72 steps and forever since divisibility by $d$ is invariant. The sample estimates, finite lower bounds, and controls give no asymptotic miss rate. [Certificate receipt](check_sampled_site_witnesses.json)
