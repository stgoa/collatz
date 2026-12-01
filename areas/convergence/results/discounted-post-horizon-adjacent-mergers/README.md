---
id: discounted-post-horizon-adjacent-mergers
kind: result
title: A logarithmic mean for actual adjacent mergers after the binary horizon
status: written
claim: >
  For a positive shortcut 3x+1 pair n,n+1 in the binary shell of rank j, condition
  on disjoint traces through j. Give a first counted merger at clock s>j weight
  2^(j−s), and weight zero to a pair without counted merger. On every fixed-ratio
  interval K≤j<AK the sum of these conditional means tends to (log A)/2.
  This gives an unconditional lower bound on the conditional chances of genuine
  common states within ceil(log₂ j)+O(1) further steps on the actual integer inputs.
authors:
  - Codex research team (GPT-6, directed by Santiago Armstrong)
depends_on: [pure-tripling-replacement-for-adjacent-survivors]
assumes: [leen-2026-synchronization-rates]
created: 2026-12-01
certificates: [check_shell_change.py]
tags: [adjacent-orbits, coalescence, conditioning, shortcut]
---

# A logarithmic mean for actual adjacent mergers after the binary horizon

Use `T(2z)=z`, `T(2z+1)=3z+2` on the positive integers. Let `n` be uniform on `I_j=[2^j,2^(j+1))∩ℕ`. Write `A_j` if the traces of `n,n+1` through clock `j` are disjoint, allowing their two clocks to be different. A **counted merger** at step `s` means both integer states and both accumulated odd-input counts are equal at the same shortcut step `s`. Write `σ(n)` for the first such `s`, assigning `∞` if there is none.

Define `M_j=E[2^(j−σ) 1_{j<σ<∞} | A_j]`, with zero integrand at infinity. All statements use ranks with positive conditioning mass, which includes every sufficiently large `j`. All unmarked logarithms are natural.

## Statement

For every fixed `A>1`,

    lim_{K→∞} ∑_{K≤j<AK} M_j = (log A)/2.                                    (1)

In particular `∑_{j≤N}M_j∼(log N)/2` after omitting any undefined initial ranks. For each fixed positive integer `m`, let `G_j(m)` be the event of a first counted merger after clock `j` and by `j+ceil(log₂ j)+m`. Then

    liminf_{K→∞} ∑_{K≤j<AK} P(G_j(m) | A_j) ≥ (1−2^(−m)) log A.              (2)

Every such merger gives a common state of the actual positive integer trajectories. In particular, if `r_j(12)` denotes the conditional probability of missing every asynchronous contact through `12j`, then `liminf_{K→∞}∑_{K≤j<AK}(1−r_j(12))≥log A`: use (2) for each fixed `m`, then let `m` increase. This is an average over shell ranks. It leaves open whether `r_j(12)` tends to zero and supplies no positive constant lower bound for the rescue probability on each shell.

## Changing from clock cylinders to integer shells

For a Haar-uniform binary input let `B(s)=P(σ>s)`. Leen's theorem gives `B(s)∼κ/sqrt(s)` for an absolute `κ>0`. The event of first counted merger at `s` is a union of binary cylinders of length `s`. Thus `B(j)=P_{I_j}(σ>j)` exactly. The adjacent shell comparison gives `A_j⊆{σ>j}` and `P_{I_j}({σ>j}∖A_j)=O(exp(−c j))`. Write `p_j=P_{I_j}(A_j)∼κ/sqrt(j)`. [Leen's adjacent counted survival and cylinder identification](../../../../sources/leen-2026-synchronization-rates.md) · [Disjoint integer traces in a shell](../pure-tripling-replacement-for-adjacent-survivors.md)

Let `b_j=E_{I_j}[2^(j−σ) 1_{j<σ<∞}]` and `H(K)=∑_{j≥K} b_j`. To see where the weight comes from, first count `B(K)` by the clock `s>K` of the first merger. The Haar event `σ=∞` has measure zero by Leen's tail. For each terminal clock, use the representatives `0,…,2^s−1`. The representative `n=0` contributes nothing: under the natural extension `T(0)=0`, the companion from one stays positive. Every other representative belongs to exactly one `I_j` with `0≤j<s`. Its terminal cylinder has measure `2^(−s)`, which is `2^(j−s)` times its weight as a uniform draw in `I_j`. Tonelli therefore gives

    B(K) = H(K) + ∑_{0≤j<K} E_{I_j}[2^(j−σ) 1_{K<σ<∞}].                       (3)

Individual integers can have `σ=∞`; they contribute zero. There is no assertion of integer absorption in (3).

The nonnegative boundary term is `o(B(K))`. Fix an integer `L≥1`. Its contribution from `K<s≤K+L` is at most the full Haar mass `B(K)−B(K+L)=o(B(K))`. At longer clocks use `2^(j−s)≤2^(−L)2^(j−K)` and `{σ>K+L}⊆{σ>j}` on these earlier shells. Their contribution is at most

    2^(−L) ∑_{0≤j<K} 2^(j−K) B(j) = O(2^(−L)B(K)).

Indeed the part `j<K/2` is exponentially small and `B(j)≤C B(K)` on `K/2≤j<K`. Let `K` tend to infinity and then `L` tend to infinity. Consequently `H(K)∼κ/sqrt(K)`.

## The average after conditioning

Since `0≤b_j−p_jM_j≤P({σ>j}∖A_j)`, replacing `b_j` by `p_j M_j` contributes an exponentially small error. Let `L=ceil(AK)`. Abel summation gives

    ∑_{j=K}^{L−1} sqrt(j) b_j
      = sqrt(K) H(K) − sqrt(L−1) H(L)
        + ∑_{j=K+1}^{L−1} (sqrt(j)−sqrt(j−1)) H(j).

The first two terms cancel in the limit; the sum tends to `(κ/2) log A` by `H(j)∼κ/sqrt(j)` uniformly on the tail and `sqrt(j)−sqrt(j−1)∼1/(2sqrt(j))`. Since `p_j sqrt(j)→κ` and the summands are nonnegative, (1) follows. Summing (1) for `A=2` over dyadic blocks, with monotonicity for their last partial block, gives the global logarithmic mean.

To obtain (2), set `h=ceil(log₂ j)+m`. A finite strictly positive excess `σ−j` has weight at most `1/2`; if it exceeds `h`, the weight is at most `2^(−h−1)`. Therefore `2M_j≤P(G_j(m)|A_j)+2^(−m)/j`. Sum and use (1).

The common states counted in (2) can be localized in height. For some absolute `C>0` and each fixed `m`, the same lower bound holds when their common value is required to lie in

    [ 2^(αj−C sqrt(j log j)),  2^(αj+C sqrt(j log j)) ],    α=log₂(3)/2.       (4)

For either original seed, the uniform binary prefix gives `|o_i−i/2|≤c₁ sqrt(j log j)` for all `i≤j` except with shell probability `O(j^(−4))`, by the binomial tail and union bound with a sufficiently large `c₁`. Each prefix height is then at least `2^(αj−O(sqrt(j log j)))`, since `T^i(v)≥v3^(o_i)2^(−i)` and `v≥2^j`. Up to time `j`, the total logarithmic correction from the factors `1+1/(3T^i(v))` at odd inputs is exponentially small. Both step-`j` heights therefore have logarithms to base two `αj+O(sqrt(j log j))`. Each of the next `h` steps changes log height by at most one. Conditioning costs `O(sqrt(j))`, giving a summable loss, so the summed exceptions in a receding interval tend to zero. This establishes (4) for the **physical common value** without any condition on its future.

The logarithmic mean also survives any change of the map on a fixed finite set of positive integers. For such a map `S`, define `A_j` and `M_j` from its own paths and odd-input counts. The preceding height argument with fixed count slack `δj` gives `min_{i≤j}T^i(v)>2^(c₀j)` for both seeds except on `O(exp(−c₁j))` of the shell. Since each `T` step decreases height by at most a factor of two, the original and changed paths agree through `j+floor(c₀j/2)` there. Their survival indicators and all counted mergers by that clock agree. Later integrands are at most `2^(−floor(c₀j/2))`. Dividing by the two survival masses, both comparable to `j^(−1/2)`, gives `|M_j(S)−M_j(T)|=O(exp(−c₂j))`. For example `S(5)=5` with every other successor unchanged has the two separate cycles `1→2→1` and `5→5`, and still obeys (1).

## Finite check and scope

The [certificate](check_shell_change.py) tests the finite version of (3), with `K<σ≤16`, by directly running both integer paths and then independently weighting terminal representatives by their exact cylinder multiplicity. For `K=8`, the 4,249 terminating inputs among the 65,536 representatives split into 3,609 from shells at or beyond the cutoff and 640 from the earlier-shell correction, counting multiplicities in the same denominator. [Generated receipt](check_shell_change.json)

The new step uses the complete set of least nonnegative representatives **at the stopping clock**, rather than extending the integer input by fresh high bits past its shell rank. Leen's Haar theorem supplies the specific square-root tail. For `3x+D` with `D=5,7,13,61`, divisibility by `D` is invariant; the positive `3x+1` survival input is not asserted for those controls. Novelty undetermined.
