---
id: algebraic-norm-starts-sample-the-full-collatz-future
kind: result
title: Algebraic norm starts sample the full Collatz future
status: written
claim: >
  For every fixed number field, uniform positive norm values and uniform
  integers in the same octave have asymptotically identical laws in total
  variation for the shortcut 3x+1 state and odd-departure count after
  ceil((log log X)^9) steps. This transfers the whole later path and all
  low first-entry records. Deleting a relative-density-zero set of norm
  values still leaves a sufficient set for convergence.
assumes: [matomaki-radziwill-short-interval-norms, weaver-2026-growing-synchronized-blocks, wren-2026-fixed-valuation-syracuse-atoms]
certificates: [check_norm_futures.py]
evidence: [check_norm_futures.json]
authors:
  - OpenAI Codex research sessions (GPT-6, directed by Santiago Armstrong)
created: 2026-12-08
tags: [sufficient-sets, algebraic-norms, first-hits, synchronization]
---

# Algebraic norm starts sample the full Collatz future

## Statement

Fix a number field $K$. Let $\mathcal N_K$ be the **distinct positive integer values** $N_{K/\mathbb Q}(\alpha)$ for $\alpha$ in its full ring of integers. Count a represented integer once regardless of its number of representations. Let $I_X=[X,2X)\cap\mathbb Z$ for integers $X\to\infty$, with $U_X$ uniform on $I_X$ and $V_X$ uniform on $\mathcal N_K\cap I_X$.

Use the unabsorbed shortcut map $T(n)=n/2$ on even inputs and $T(n)=(3n+1)/2$ on odd inputs. Write $o_t$ for the number of odd departures in the first $t$ steps and $J_t(n)=(T^t(n),o_t(n))$. With natural logarithms, take $t=\lceil(\log\log X)^9\rceil$. Then

$$
 d_{\rm TV}\bigl(\mathcal L(J_t(U_X)),\mathcal L(J_t(V_X))\bigr)=o_K(1). \tag{1}
$$

The bound holds for the entire future from the shared state with its shortcut and ordinary clocks. It holds jointly for first-entry sites and clocks for all subsets of $[1,X/2^t)$, including the outcome of no visit. Targets and tests may vary with $X$. A component consists of starts whose paths eventually meet, allowing different clocks. Every such component has positive lower relative density among norm values in the octaves. If a relative-density-one subset of $\mathcal N_K$ reaches 1, every positive integer reaches 1. The same sufficiency holds for relative density one among odd sums of two squares.

## Proof

**Sampling a norm in a short interval.** Put $H=\lfloor\exp((\log\log X)^{17/16})\rfloor$ and $A(n)=|\mathcal N_K\cap(n,n+H]|$. In Theorem 1.4 of Matomäki and Radziwiłł take $h_0=H\delta_K(X)$, where $\delta_K(X)$ is their product of $1-1/p$ over primes $p\le X$ which are not norms of integral ideals. Mertens’s prime product estimate applied to the product over all primes gives $\delta_K(X)\gg1/\log X$. Put $a_X=C_K h_0$ for their positive field constant. For fixed $0<\varepsilon<1/1000$, all but $O_K(Xh_0^{-c_K\varepsilon^{\kappa_K}})$ integer anchors in $I_X$ have $|A(n)-a_X|\le\varepsilon h_0$. Their theorem counts norms of elements also for class number greater than one. [Matomäki–Radziwiłł, Theorem 1.4](../../../../sources/matomaki-radziwill-short-interval-norms.md)

The exceptional anchors contribute $O_K((1+\log X)h_0^{-c_K\varepsilon^{\kappa_K}})=o(1)$ to the mean of $|A(n)/a_X-1|$, since $A(n)\le H$ and $h_0$ exceeds every fixed power of $\log X$. Sending $\varepsilon$ to zero after $X$ tends to infinity proves

$$
 \frac1X\sum_{n\in I_X}|A(n)/a_X-1|=o_K(1). \tag{2}
$$

Give every pair $(n,m)$ with $n\in I_X$, $n<m\le n+H$ and $m\in\mathcal N_K$ equal probability. Its $n$-marginal weights are $A(n)/\sum A$, so (2) puts it within $o_K(1)$ in total variation of $U_X$. Each norm $m\in[X+H,2X)$ has multiplicity $H$. Relative to giving every norm in $I_X$ multiplicity $H$, the sum of absolute multiplicity errors is at most $2H^2$, from the two boundary strips. The pair count is $(1+o(1))Xa_X$, and $H^2/(Xa_X)\ll_K H\log X/X=o(1)$. Hence its $m$-marginal is within $o_K(1)$ of $V_X$. In particular

$$
 |\mathcal N_K\cap I_X|=(1+o_K(1))C_K X\delta_K(X). \tag{3}
$$

**Synchronizing the whole interval.** Weaver's Theorem 1 bounds the probability under uniform binary residues that the $J_t$ values of $D$ consecutive starts fail to agree by $C(1+\log D)^4/\sqrt{t+1}$. Agreement depends only on the first start modulo $2^t$. Adding $2^t u$ preserves each parity prefix and changes the final state by $3^{o_t}u$. Thus an incomplete residue period in $I_X$ costs at most $2^t/X$. Take $D=H+1$. The two errors sum to $O((\log\log X)^{-1/4})+o(1)$. As the pair's $n$-marginal is within $o_K(1)$ of uniform, outside $o_K(1)$ of the pair mass all starts $n,\ldots,n+H$ have the same $J_t$. In particular $J_t(n)=J_t(m)$. The coupling inequality and the two marginal errors prove (1). [Weaver, Theorem 1](../../../../sources/weaver-2026-growing-synchronized-blocks.md)

The ordinary map takes $t+o_t$ steps to the shared shortcut state. Every shortcut state through time $t$ is at least $X/2^t$ for starts in $I_X$. Each extra ordinary state $3z+1$ inserted after an odd departure is larger than its preceding state. Thus $J_t$ and $X$ determine every first-entry record below the stated bound, including its site, clock and subsequent itinerary. Total variation decreases under these deterministic observations.

**Every component is represented.** Each forward component contains an odd $v$ coprime to 3. From an odd multiple of 3, one odd departure followed by halving reaches such a $v$. Wren's predecessor bound gives at least $cX/v$ starts up to $X$ visiting $v$, with an absolute $0<c<1$. At least $cX/(2v)-O(1)$ are in $[cX/(2v),X]$. Double each until first entering $I_X$. Its new trajectory still visits $v$, and each image has at most $2+\lceil\log_2(2v/c)\rceil$ preimages in that interval. The fraction of ordinary visitors stays bounded below by a positive constant depending on $v$ in every large octave. Equation (1) transfers their proportion up to $o_K(1)$ to the norm starts. This uses the predecessor and synchronization inputs as stated in the cited research preprints. [Wren, uniform predecessor floor](../../../../sources/wren-2026-fixed-valuation-syracuse-atoms.md)

For the prefix definition of relative density, the total number of norms up to $2X$ is $O_K(X\delta_K(X))$. For $\sqrt X\le Y\le2X$ the ratio $\delta_K(Y)/\delta_K(X)$ is bounded by comparison with the reciprocal prime product between $\sqrt X$ and $2X$. Sum (3) over dyadic octaves down to $\sqrt X$, then count the lower remainder trivially. A relative-density-zero subset therefore contributes $o_K(X\delta_K(X))$ norms in $I_X$. A component missing 1 would retain a member after such a deletion.

For Gaussian norms, $2m$ is a sum of two integer squares if and only if $m$ is. The coordinates $a+b,a-b$ double $a^2+b^2$, and $(a+b)/2,(a-b)/2$ halve an even norm. If $E$ has relative density zero among positive odd norm values, then $|E\cap[1,Y]|=o(Y/\sqrt{\log Y})$ by (3) and the normal quadratic case $\delta_K(Y)\asymp1/\sqrt{\log Y}$ from the norm theorem. The number of norms up to $X$ with odd part in $E$ equals $\sum_{a\ge0}|E\cap[1,X/2^a]|$. Summing the uniform little-oh bound over $X/2^a\ge\sqrt X$ gives $o(X/\sqrt{\log X})$. All smaller ranges total $O(\sqrt X)$. Repeated halving reaches the odd part, proving the assertion for odd norm values.

## Field dependence and prior work

A finite list of fields can be specified at once. Apply (1) to their compositum $L$. By transitivity of the field norm, every positive norm of an algebraic integer of $L$ is a positive norm of an algebraic integer from each field on the list. In particular, their common represented set meets every component. The sampling law (1) in this argument is for the norms of $L$.

Fixing the field before taking the limit matters even among imaginary quadratic fields. For each $X$ take an odd prime $p>2X$ and $K_X=\mathbb Q(\sqrt{-2p})$. Its integers are $a+b\sqrt{-2p}$ with $a,b\in\mathbb Z$. In $I_X$ all its positive element norms are squares, since $b\ne0$ gives $a^2+2p b^2>2X$. They yield only $O(\sqrt X)$ marked states. Each shortcut state has at most two immediate predecessors, so uniform integer starts hit this set of marks at time $t$ with probability $O(2^t/\sqrt X)=o(1)$. The total variation distance in this example tends to one. A reduction to positive integer squares would require another argument.

Petojević and Tamura's Theorem 12.47 and Corollary 12.49 already transfer upper-density bounds for invariant sets and almost-boundedness to sums of two squares. Equation (1) compares both sides of every bounded test of the counted state at a growing early time, for each fixed number field. The argument here uses the simultaneous block estimate and the two-sided norm count. Novelty beyond this comparison is undetermined. [Petojević and Tamura, *Coalescence of orbits, natural density of invariant sets and primes for Collatz-type maps*](https://arxiv.org/abs/2611.39424)

## Examples and controls

For each $d=5,7,13,61$, use the positive norms $x^2+2y^2$ from $\mathbb Q(\sqrt{-2})$. Each $d$ is prime and $-2$ is a quadratic nonresidue modulo $d$. A norm divisible by $d$ has both coordinates divisible by $d$, so such norms are precisely $d^2$ times the set of norms. By (3) the proportion in the octave divisible by $d$ tends to $1/d^2$. Indeed, the ratio $\delta_K(X/d^2)/\delta_K(X)$ tends to one by the prime product over this fixed multiplicative interval. The fraction among all starts tends to $1/d$. Under the shortcut $3x+d$ map, $d\mid n$ is preserved in both directions on every step because $d\nmid 6$. The two state laws therefore stay at total variation distance at least $(d-1)/d^2-o(1)$ at every clock.

A return to a represented value can increase the starting value. The odd-only $3x+1$ path $857=29^2+4^2\to643\to965=26^2+17^2$ first returns to an odd Gaussian norm above the start, since $643\equiv3\bmod4$. More generally, take $k\equiv2\bmod15$, $k\ge2$. The consecutive odd states

$$
 (12k+4)^2+(8k+3)^2,\qquad
 156k^2+108k+19,\qquad
 (15k+5)^2+(3k+2)^2
$$

have division exponents 2 and 1 on the two steps. The middle state is 3 modulo 4 and the last exceeds the first. Both end representations are primitive. Twice the first coordinate minus three times the second is $-1$ at the start, and the gcd at the end divides 5 while $3k+2\not\equiv0\bmod5$. Both endpoints are 2 modulo 3 and hence nonsquares. Whether relative-density-one many odd Gaussian norms reach 1 remains open.


## Certificates

The [finite check](check_norm_futures.py) enumerates distinct $a^2+b^2$ and $a^2+2b^2$ values in dyadic octaves. It checks both multiplicities in the sampling argument, computes exact total variation for the joint endpoint and odd count, and checks the coupling inequality. On each control it checks the norm scaling by $d^2$ as an equality of finite sets, alongside preservation of divisibility on actual paths. It verifies the two-step Gaussian examples with integer arithmetic. The [receipt](check_norm_futures.json) records finite quantities. The asymptotic estimates are the cited mathematical inputs.
