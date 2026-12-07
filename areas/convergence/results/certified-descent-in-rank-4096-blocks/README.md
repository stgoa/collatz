---
id: certified-descent-in-rank-4096-blocks
kind: result
title: A billion adjacent starts reach 1 in selected rank-4096 blocks
status: written
claim: >
  For positive shortcut 3x+1, let n=Q·2^4088+r with 256≤Q≤511 and
  1≤r≤2^22. Of the 1,073,741,824 adjacent pairs (n,n+1), exactly
  542,488,695 have disjoint traces through clock 4096, allowing separate
  clocks on the two arms. Both arms of every pair enter [1,65536] by
  clock 21028 and visit 1 by clock 21130.
authors:
  - Codex arithmetic lane (GPT-6, directed by Santiago Armstrong)
created: 2026-12-01
certificates: [check_high_carries.py]
evidence: [check_high_carries.json]
tags: [convergence, adjacent-orbits, finite-computation, descent]
---

# A billion adjacent starts reach 1 in selected rank-4096 blocks

For the positive shortcut map $T(2x)=x$, $T(2x+1)=3x+2$, choose $k=4096$ and $t=k-8$. The [certificate](check_high_carries.py) covers 256 complete intervals of adjacent starts $n=2^t Q+r$, with $256\le Q\le511$ and $1\le r\le2^{22}$. An early survivor has two disjoint sets of visited states through clock $k$, including both endpoints. Of 1,073,741,824 pairs, 542,488,695 are early survivors. Both arms of every pair visit 1 by clock 21,130, well before the tested deadline $12k=49,152$. The evidence is a deterministic count over those intervals. Together they contain $2^{-4066}$ of the full rank-$4096$ shell. [Exact receipt](check_high_carries.json)

## Reducing the high trajectories to 90 low labels

Write $o_j(v)$ for the number of odd inputs in the first $j$ steps. Each binary residue modulo $2^j$ fixes those parities, and adding a multiple of $2^j$ changes the output by the same multiple of $3^{o_j(v)}$ in the quotient coordinate. In particular,

$$T^t(2^tQ+v)=3^{o_t(v)}Q+T^t(v).$$

The certificate computes the first visit $d$ to 1 from every low integer $v\le2^{22}+1$ and sets $b(v)=2o_d(v)-d$. The largest $d$ is 374. Since $1\mapsto2\mapsto1$, the low state at $t$ is $1+e$ and its grade is $a=(t+b(v)+e)/2$, where $e$ is the remainder of $t+b(v)$ modulo 2. Thus the complete high state is $3^a Q+1+e$. The ordered histogram of $(b(r),b(r+1))$ retains the multiplicity of every original pair, including the last neighbor in each interval.

There are 90 distinct values of $b$ and 3,852 ordered pairs of values. For each of the 23,040 choices of $(b,Q)$ the certificate advances the remaining eight steps, recording the native state and odd count at $k$. It follows exact 12-step updates to the first **observed** value at most 65,536, then uses the verified low first-1 time. Every observation occurs by clock 21,028. A stride may pass an earlier entry, which preserves the claimed upper deadline. Three high pairs also receive literal one-step replays with two independent trace sets. [Computed records](check_high_carries.json)

## Testing disjointness with independent clocks

For an arm $v\ge2^k$ with $g=o_k(v)$, every value through $k$ is at least $2^g$. At clock $s$ it is at least $2^{k-s}3^{o_s(v)}$, while $g-o_s(v)\le k-s$. In the exact formula

$$T^s(v)=v3^{o_s(v)}2^{-s}\prod_{i<s,\ T^i(v)\text{ odd}}(1+1/(3T^i(v))),$$

the product is between 1 and $3\cdot2^g/(3\cdot2^g-k)$ when $k<3\cdot2^g$. This upper bound follows from $(1+x)^k\le1/(1-kx)$ for $kx<1$.

Let $G$ be the least larger-to-smaller ratio of $2^h$ and $3^a$ for $0\le h,a\le k$, $(h,a)\ne(0,0)$. For each $2^h$ it suffices to test the two bracketing powers of 3, omitting equality. A contact with different clocks or odd counts would give either a ratio at least $G$, or at least 2 if the two exponent differences have opposite signs. The products for the two arms and their initial ratio bound that ratio by $(1+2^{-k})3\cdot2^g/(3\cdot2^g-k)$ when both grades are at least $g$. Integer comparison at $g=25$ makes the bound strictly less than $G\le2$. The smallest grade in the census is 2,033. Hence every early contact has both clocks and both odd counts equal. Such contact persists to $k$ with the labels $(o_k,T^k)$ equal, so comparing the labels gives the exact early denominator.

## Coverage limit

Even testing every low residue $0\le r<2^t$ for arrival on the $1,2$ cycle by $t$ cannot cover a substantial fraction of the full shell. If $T^t(r)\le2$ and $o_t(r)=a$, then $r\le 2^{t+1}/3^a$. There are exactly $\binom ta$ residues with this grade, because the parity word map on a full binary period is bijective. The ordinary fraction is therefore bounded by

$$2^{-t}\sum_{a=0}^t\min\left\{\binom ta,\,1+\left\lfloor2^{t+1}/3^a\right\rfloor\right\}<2^{-1227}.$$

One can also bound this fraction **among true early survivors**. With a uniform $k$-bit low word, after one step the odd counts on adjacent arms differ by 1. Before a tie, orient by smaller count. At any subsequent clock $s<k$ the current states on a fixed $s$-bit prefix have odd slopes $3^{a_0},3^{a_1}$ in the remaining binary quotient. The next fair bit therefore flips both parities. Equal parities leave the count gap unchanged. With opposite parities the gap takes a fair step of $+1$ or $-1$. One can supply successive directions from an independent stack of fair signs and use separate fair bits for holding steps. If the first $k-1$ directions in the stack avoid zero starting from one, the physical gap stays positive regardless of the number of directions used. By reflection the probability of this event is $2^{1-k}\binom{k-1}{\lfloor(k-1)/2\rfloor}$.

On the complete shell each arm's grade is binomial, including the shifted upper endpoint of the second arm. Subtracting $2^{1-k}\sum_{a<25}\binom ka$ for low grades gives a lower bound greater than 0.01246618 for genuine early survival by the preceding separation argument. Exact division bounds the cycle-carry fraction among all genuine early survivors by $2^{-1221}$. The experiment certifies high-to-low descent on its intervals. The uncovered population controls the unresolved full-shell miss rate.

## Controls

On the identical intervals, divisibility by $d$ is preserved for the positive shortcut $3x+d$ controls. For $d=5,7,13,61$ respectively, the numbers of pairs with exactly one divisible arm are 429,496,730, 306,783,377, 165,191,049 and 35,204,652. Each such pair is permanently disjoint. The certificate counts both residue classes exactly at each interval endpoint. The high-to-low computation above uses $d=1$. Novelty undetermined.
