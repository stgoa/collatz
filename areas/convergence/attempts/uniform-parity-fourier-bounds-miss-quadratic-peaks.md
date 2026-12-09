---
id: uniform-parity-fourier-bounds-miss-quadratic-peaks
kind: attempt
title: Uniform Fourier bounds on parity residues miss quadratic peaks
status: written
claim: >
  For positive shortcut 3x+1, try to force a peak at least n² by finding a
  small positive source n in a length-t parity layer with s odd departures.
  Bounding the primitive part of the interval Fourier sum in absolute value
  by one common coefficient bound cannot certify this via the multiplier
  3^s/2^t. The exact primitive mean square for the uniform layer is
  1/binom(t,s). The corresponding ceiling on the multiplier-certified peak
  exponent is 1+2/ω, where (3/2)^ω+(1/2)^ω=4 and 3<ω<4.
authors:
  - OpenAI Codex arithmetic lane (GPT-6, directed by Santiago Armstrong)
created: 2026-12-09
tags: [convergence, parity-words, fourier, peak-height]
---

# Uniform Fourier bounds on parity residues miss quadratic peaks

## Idea

Let $T(n)=n/2$ for even $n$ and $(3n+1)/2$ for odd $n$, on the raw
shortcut clock. A word of length $t$ with $s$ odd departures gives
$2^tT^t(n)=3^s n+C$ with $C\ge0$, by composition. Thus every source in
$I=\{1,\ldots,L\}$ with that word reaches at least $n^{1+q}$ whenever
$L^q\le3^s/2^t$, for $q>0$. A quadratic peak corresponds to $q=1$.
This sufficient test leaves the positive affine term and any earlier peak unused.

Put $N=2^t$. One could try to prove the parity layer meets $I$ by
Fourier inversion on $\mathbb Z/N$. Consider the proof that compares the
uniform main term $L/N$ with an absolute error, using one upper bound for
all Fourier coefficients at odd frequencies. Even if its other error terms
are zero, the primitive error allowance is already too large.

## What happened

The length-$t$ parity words correspond bijectively to the residues modulo
$N$. Indeed, the two lifts of a fixed length-$(t-1)$ residue follow the
same prefix, and their $(t-1)$st iterates differ by the odd integer
$3^{s'}$, where $s'$ is the prefix grade. Exactly one lift has each last
bit. Induction starts at the empty word. In particular reduction modulo
$N/2$ is injective on the grade-$s$ layer: at most one last bit gives $s$.
The residue zero has the all-even word and the interval always excludes it.

Write $\mu$ for any probability on this layer and
$\widehat\mu(a)=\sum_x\mu(x)e^{2\pi iax/N}$. Orthogonality gives
$\sum_a|\widehat\mu(a)|^2=N\sum_x\mu(x)^2$. Its even-frequency sum is
$(N/2)\sum_x\mu(x)^2$ by the same identity for the injective projection.
Consequently
$$
 \frac{2}{N}\sum_{a\ {\rm odd}}|\widehat\mu(a)|^2
 =\sum_x\mu(x)^2\ \ge\ \binom ts^{-1}.
$$
Uniform weights give equality. This identity holds for every $t\ge1$,
including the singleton layers.

## Why it fails

Take $1\le L<N/2$ and let $\widehat{1_I}$ use normalized counting measure.
The difference $1_I(1)-1_I(1+N/2)=1$ cancels the even frequencies.
Thus $\sum_{a\ {\rm odd}}|\widehat{1_I}(a)|\ge1/2$. Replacing every
primitive coefficient of $\mu$ in the inversion error by their supremum
costs at least $\tfrac12\binom ts^{-1/2}$. This is a lower bound on the
**error allowance**, irrespective of the sign of the actual error.

Set $p=s/t$ and let $H_2$ be binary entropy. The elementary binomial
bound $\binom ts\le2^{tH_2(p)}$ follows by retaining the $s$ term of
$(p+1-p)^t$, with endpoints interpreted by continuity. For a quadratic
peak the main term is at most $2^{t(p\log_2 3-2)}$. The ratio of that
main term to the error allowance is at most
$$
 2\,2^{t(p\log_2 3+H_2(p)/2-2)}
 \le 2(\sqrt{10}/4)^t .
$$
The maximum in the exponent occurs at $p=9/10$. The bound tends to zero
uniformly in the grade. Grades incapable of certifying even $n>1$ by the
multiplier need no Fourier test.

More generally let $q_*$ be the maximum of
$(p\log_2 3-1)/(1-H_2(p)/2)$ over $p\ge\log_3 2$. The same comparison
rules out this proof for every fixed $q>q_*$ as $t\to\infty$. To compute
the ceiling, maximize $p\log_2 3+(q/2)H_2(p)$ over $p$; differentiation
gives $(q/2)\log_2(1+3^{2/q})$. Equality with $1+q$ gives $q_*=2/\omega$,
where $(3/2)^\omega+(1/2)^\omega=4$. This strictly convex sum starts at
$2$, is below $4$ at $3$ and above $4$ at $4$, hence has a unique
positive crossing. The optimizing $p=3^\omega/(1+3^\omega)>\log_3 2$.
In particular the ceiling on $1+q$ lies below $5/3$.

## What survives

Cancellation for this one interval, a restricted-frequency estimate, or
a large affine term could still certify a small positive source. For
comparison, the actual [near-fast rebounds](../results/near-fast-rebounds-below-the-mersenne-cutoff/README.md)
use prescribed native residues. Independently, rStation paper 279,
Theorem 2, studies two families of protected or tame word laws and gives
decay $\exp[-c(\log t)^2\log\log t]$ in the dyadic conductor exponent.
Paper 87, Theorem 1 and Corollary 2, instead treats words conditioned to
avoid coefficient descent and estimates selected low frequencies. Neither
law is the fixed-grade measure above. These preprints supply comparisons
only. Novelty undetermined. [Paper 279](https://rstation.ai/problems/collatz/papers/279) · [Paper 87](https://rstation.ai/problems/collatz/papers/87)
