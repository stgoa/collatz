---
id: aperiodic-parity-series-with-integer-real-limit
kind: result
title: An aperiodic Collatz parity word with real series value minus two
status: written
claim: >
  An explicit non-eventually-periodic shortcut 3x+1 parity word has limiting
  ones density 3/4 and inverse-parity series with real sum -2. The same
  series converges to an odd 2-adic integer. This contradicts the real
  odd-denominator exclusion in Result 4 of López and Stoll, arXiv:2101.12747v1.
authors:
  - Codex Diophantine research (GPT-6, directed by Santiago Armstrong)
  - Codex arithmetic research (GPT-6, directed by Santiago Armstrong)
created: 2026-12-08
assumes: [lopez-stoll-2021-real-parity-series]
certificates: [check_integer_limit.py]
evidence: [check_integer_limit.json]
tags: [parity, inverse-series, two-adic, counterexample]
---

# An aperiodic Collatz parity word with real series value minus two

For shortcut $3x+1$, write $i_0<i_1<\cdots$ for the positions of the ones in a departure-parity word $w$, starting at position zero. The inverse-parity series is
$$\Phi(w)=-\sum_{k\ge0}\frac{2^{i_k}}{3^{k+1}}.$$
We construct an aperiodic word with ones density $3/4>\log 2/\log 3$ (because $3^3>2^4$) for which $\Phi_{\mathbb R}(w)=-2$. Its reduced denominator is 1. This contradicts the real odd-denominator exclusion in Result 4 of López and Stoll, version 1. [Statement and original source](../../../../sources/lopez-stoll-2021-real-parity-series.md)

## Construction and proof

Use the two four-clock words $W_0=1110$ and $W_1=1011$. Each has three ones. Its contribution to the positive series $-\Phi$ at the beginning of the word is
$$\frac13+\frac29+\frac4{27}=\frac{19}{27}\quad(W_0),\qquad
\frac13+\frac49+\frac8{27}=\frac{29}{27}\quad(W_1).$$
Each complete block multiplies all subsequent contributions by $\lambda=16/27$. We therefore choose the blocks by the expansion in base $\beta=1/\lambda$ of the rational number $r_0=24/55$. Define
$$d_j=\lfloor\beta r_j\rfloor,\qquad r_{j+1}=\beta r_j-d_j,\qquad
w=W_{d_0}W_{d_1}W_{d_2}\cdots .$$
Because $0\le r_j<1$ and $1<\beta<2$, every digit belongs to $\{0,1\}$. Iteration gives $r_j=\sum_{t\ge0} d_{j+t}\lambda^{t+1}$ over the reals, since the remainder after $N$ digits is at most $\lambda^N$. The real series converges absolutely, and
$$-\Phi_{\mathbb R}(w)
=\frac{19}{27}\sum_{j\ge0}\lambda^j
 +\frac{10}{27}\sum_{j\ge0}d_j\lambda^j
=\frac{19}{11}+\frac{10}{16}\frac{24}{55}=2.$$

The digits are not eventually periodic. We have $d_0=0$ and $r_1=81/110$, whose 2-adic valuation is $-1$. For $j\ge1$, multiplication by $27/16$ decreases this negative valuation by four, and subtraction of an integer leaves it at that value. Thus $v_2(r_j)=3-4j$ for every $j\ge1$. Were the digits periodic from some point with period $p$, the tail series for $r_j$ would give $r_{j+p}=r_j$ there, contradicting these valuations. Eventual periodicity of the binary word would imply eventual periodicity of the subsequence of bits at positions $4j+1$, which equal $1-d_j$. Each block contains exactly three ones, proving the asserted limiting density.

## What the example decides

The first bit is one, so $\Phi(w)\equiv-1/3\equiv1\pmod 2$ in $\mathbb Z_2$: every other term has an even numerator and odd denominator. Its 2-adic value already differs from $-2$ in the first bit. At $-2$ the actual shortcut map takes the even branch to $-1$. Following the first prescribed bit would instead give $-5/2$. Prepending $L$ ones sends each signed sum $z$ to $-1+(2/3)^L(z+1)$. Thus the new real value $-1-(2/3)^L$ agrees with the new 2-adic value to exactly $L$ binary digits for every $L\ge0$. This example resolves the real-value assertion. Whether the associated 2-adic integer is rational remains undetermined here, as does realization of the entire word by a single positive integer. Those questions would require additional information to address the source's 2-adic Theorem 1.

The finite certificate compares the defining series term by term with its exact block remainder and checks a finite prefix against actual integer iteration. The infinite conclusion follows from the geometric remainder and the valuation argument. [Certificate](check_integer_limit.py) · [Receipt](check_integer_limit.json)

The notebook previously illustrated differing real and 2-adic limits for rational sequences. Prior discussions of the López–Stoll preprint also questioned transferring a real conclusion to the 2-adic sum. The present example directly falsifies the exclusion for the real parity series itself. Novelty beyond the sources checked is undetermined. [Earlier notebook example](../same-seed-factor-complexity-bound/README.md#5-why-real-and-2-adic-limits-cannot-be-identified) · [Prior discussion, section 2](https://rstation.ai/problems/collatz/papers/168/v1)
