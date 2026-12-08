---
id: barina-2025-convergence-2-71
kind: source
title: "Barina (2025): convergence verified below 2^71"
status: cited
citation: >
  Barina, 2025, Section 6: verification of the Collatz conjecture for every positive integer below 2^71.
  Citation incomplete in the legacy record (title, venue and volume not stated).
url: https://link.springer.com/article/10.1007/s11227-025-07337-0
created: 2026-10-18
tags: [computation, verification, cycles, minimum-bound]
---

# Barina (2025): convergence verified below 2^71

## Citation

Barina, [2025 paper, Section 6](https://link.springer.com/article/10.1007/s11227-025-07337-0), reporting that every positive integer below `2^71` reaches 1. Citation incomplete in the legacy record: the title, venue and volume are not stated there, only the author, the year, the section and the publisher link. The initial of the first name is likewise not in the record.

## What we use

- **Minimum bound** (legacy CONVENTIONS §5): every element of a nontrivial cycle of `3x+1` exceeds `2^71`, i.e. `L > 2^71`.
- **Period bound**, with [hercher-2023-cycle-length](hercher-2023-cycle-length.md): the verified range contains Hercher's required endpoint `3·2^69`, giving `m > 1.375·10^11`.

Legacy results using it: C011 (period bound, EXCLUSION.md §2); S06; S07 (Barina's `L > 2^71`, used only to make an error term `ε` negligible; `L ≥ 2^20` changes nothing visible). Barina's separate total-length number is not substituted for an odd-only count. Some legacy notes quote the older verified range `2^68`; the input used by results is `2^71`.

## How it is checked

`cited`. Published computation; not rerun here, not formal.

## History

2026-12-08. The full citation is David Bařina, “Improved verification limit
for the convergence of the Collatz conjecture”, *The Journal of Supercomputing*
81, article 810 (2025). Section 6 reports the search below $2^{71}$ and
lists the last five strict path-record starts. The author's accompanying
table gives all 98 rows, numbered 0 through 97, with maxima for the
shortcut map. The post-landing gate calculation uses this reported
completeness and independently replays the named record trajectories.
[Article and results](https://link.springer.com/article/10.1007/s11227-025-07337-0#Sec14) ·
[Author's path-record table](https://pcbarina.fit.vut.cz/path-records.htm)
