---
id: growing-moduli-for-fixed-weight-cycle-numerators
kind: result
title: "Growing moduli and the full gcd law for fixed-weight cycle numerators"
status: written
claim: >
  Uniform rooted shortcut words of length p and weight q with q/p bounded away from zero and one
  have cycle numerators S equidistributed modulo every d≤exp(a p^(1/3)) coprime to six, with
  total variation error O(exp(−c p^(1/3))). For D=|2^p−3^q| the full distribution of gcd(D,S−z)
  is within O(exp(−c p^(1/6))) in total variation of that for a uniform residue modulo D, uniformly
  in integer z. The expected log gcd has error O(exp(−c p^(1/3))). All statements also hold for
  uniform primitive words. This includes the positive critical slice q=floor(p log_3 2).
authors: ["OpenAI Codex, directed by Santiago Armstrong"]
created: 2026-12-08
certificates: [check_joint_residues.py]
tags: [cycles, denominators, parity-words]
---

# Growing moduli and the full gcd law for fixed-weight cycle numerators

## Statement

Fix $0<\epsilon<1/2$. Choose a binary word $W$ uniformly among the length-$p$ words with exactly $q$ ones, where $\epsilon\le q/p\le1-\epsilon$. Alternatively choose uniformly among the primitive such words, meaning words of least period $p$. Both ensembles count rooted words. Set

$$ S(W)=\sum_{i:W_i=1}2^i3^{\#\{j>i:W_j=1\}},\qquad D=|2^p-3^q|. $$

There exist positive $a,c,C$ depending only on $\epsilon$ for which the following statements hold. Write $U_d$ for a uniform residue modulo $d$ and $d_{\rm TV}$ for total variation distance.

1. For every $d\le\exp(a p^{1/3})$ coprime to six,
   $$d_{\rm TV}(S\bmod d,U_d)\le C\exp(-c p^{1/3}).$$
2. For every integer $z$, the **whole cancellation factor** has the comparison
   $$d_{\rm TV}(\gcd(D,S-z),\gcd(D,U_D))\le C\exp(-c p^{1/6}).$$
3. The first log moment admits the sharper bound
   $$\left|\mathbb E\log\gcd(D,S-z)-\sum_{\substack{\ell^j\mid D\\\ell\ \mathrm{prime},\ j\ge1}}\frac{\log\ell}{\ell^j}\right|\le C\exp(-c p^{1/3}).$$

The shortcut map sends even $x$ to $x/2$ and odd $x$ to $(3x+b)/2$ for positive odd $b$. Along the given word its affine iterate is $(3^qx+bS)/2^p$. A positive integer cycle requires $2^p>3^q$ and $D\mid bS$. The critical slice $q=\lfloor p\log_3 2\rfloor$ is covered. All three probabilities concern uniform words, before any selection for being a cycle.

## Proof

**Modular mixing with the weight recorded.** On $\mathbb Z/d$ let $A(x)=x/2$ and $B(x)=(3x+1)/2$. They are permutations. Let $U_g$ send point mass $\delta_x$ to $\delta_{g(x)}$ on complex Euclidean space. The operators preserve the subspace $V$ of vectors with coordinate sum zero. Put $\rho=q/p$. For every complex $z_0$ on the unit circle, consider the contraction

$$ T=(1-\rho)U_A+\rho z_0 U_B \quad\text{on }V. $$

We first bound its powers uniformly in $z_0$. Take a unit vector $f\in V$ and a unit scalar $\lambda$. If $e=\|(\lambda-T)f\|$, then

$$ (1-\rho)\|U_A f-\lambda f\|^2+\rho\|z_0 U_B f-\lambda f\|^2
   =2\operatorname{Re}\langle\lambda f,(\lambda-T)f\rangle\le2e. $$

Thus $U_A,U_B$ on $f$ approximate the scalars $\lambda,\lambda/z_0$ within $C\sqrt e$. Their inverses approximate the inverse scalars with the same error by unitarity. Telescoping a product of $L$ generators and inverses costs at most $CL\sqrt e$. In particular any word whose signed exponent sums in both generators vanish approximately fixes $f$.

The commutator $C_0=BA(AB)^{-1}$ translates by $1/4$. Every translation by $n/4$, $0\le n<d$, has a word of length $O(\log(2d))$ with both signed exponent sums zero. Start with the identity and read the binary expansion of $n$ from the leading bit. If $P$ translates by $v/4$, replace it with $A^{-1} P A C_0^b$ on reading the next bit $b$. This translates by $(2v+b)/4$ and adds at most six letters. Since four is a unit, averaging these translations annihilates $f$. Hence $1\le C\log(2d)\sqrt e$. In particular every $\lambda-T$ on the unit circle is invertible on $V$ and its inverse has norm at most $K=C\log^2(2d)$, with $K\ge2$.

The Neumann series extends this resolvent bound to $2K$ throughout $1-(2K)^{-1}\le|w|\le1$, by comparison with $\lambda=w/|w|$. The spectrum lies inside the inner circle since $T$ is a contraction. The matrix Cauchy formula on that circle gives

$$ \|T^p\|\le 2K\exp[-p/(2K)]. $$

This bounds the actual powers even though $T$ need not be normal.

Start from $\delta_0-U_d\in V$, viewing $U_d$ as its probability vector. In $T^p$ each word of grade $q$ carries the same factor $z_0^q\rho^q(1-\rho)^{p-q}$ and takes $0$ to $2^{-p}S(W)$. Extract the coefficient at $q$ by integration on $|z_0|=1$. To condition on the grade, divide by $\Pr(\operatorname{Bin}(p,\rho)=q)\ge1/(p+1)$ since $q$ is a mode. Multiplication by $2^p$ permutes residues. Cauchy–Schwarz from Euclidean norm to total variation now bounds the first distance by

$$ (p+1)\sqrt d\,K\exp[-p/(2K)]. $$

For $d\le\exp(a p^{1/3})$ a sufficiently small fixed $a>0$ makes the negative exponent dominate $\tfrac12\log d$ and the polynomial prefactor by $c p^{1/3}$. Modulus one is immediate.

**Large divisor atoms.** For every $d$ coprime to six in $\exp(a p^{1/3})<d\le3^p$, and every residue $u$, we have $\Pr(S\equiv u\pmod d)\le C e^{-c p^{1/3}}$. Use the first $t=\min(\lfloor\log_3d\rfloor,\lfloor p/2\rfloor)$ symbols. Outside an event of probability $\le C(p+1)e^{-c t}$ their weight $j$ lies in $[\epsilon t/2,(1-\epsilon/2)t]$. This follows from the exponential Markov bound for iid Bernoulli($\rho$) bits and the modal conditioning bound above. Conditional on the remaining symbols, the prefix is a uniform weight-$j$ word. Its numerator lies between zero and $3^t-2^t<d$ by comparison with the all-ones word. At fixed weight it determines the entire prefix: its parity gives its first bit $b$, and the suffix numerator is $(S_{\rm prefix}-b3^{j-b})/2$ at weight $j-b$. By concatenation, $S(UV)=3^{\mathrm{wt}(V)}S(U)+2^{|U|}S(V)$, so distinct prefix numerators stay distinct modulo $d$. Thus any one residue costs at most $1/\binom tj\le C e^{-ct}$ on the indicated range. For the last bound one may use $\binom tj\ge 2^{t H_2(j/t)}/(t+1)$ by the binomial mode bound, where $H_2(v)=-v\log_2v-(1-v)\log_2(1-v)$. Now $t\ge c' p^{1/3}$.

The identity $\log\gcd(D,S-z)=\sum_{\ell^j\mid D}(\log\ell)\mathbf1_{\ell^j\mid S-z}$ runs over positive prime powers. All such moduli are coprime to six, each is at most $3^p$, and their logarithmic coefficients sum to $\log D\le p\log 3$. The first bound below the cutoff and the atom bound above it give statement 3 after reducing $c$. Uniform residues give probability exactly $1/\ell^j$.

**The distribution of the full gcd.** Put $Z=\exp(b p^{1/6})$ and $t=\lfloor b p^{1/6}\rfloor$, with fixed $b>0$ so small that $Z^{t+1}\le\exp(a p^{1/3})$ for large $p$. Delete from $D$ all prime powers belonging to primes larger than $Z$, leaving $D'$. For each deleted prime, the two preceding bounds give a divisibility probability $\le1/Z+Ce^{-c p^{1/3}}$ for $S-z$. For a uniform residue it is $\le1/Z$. There are at most $Cp$ primes. Thus replacing $D$ by $D'$ in either gcd costs $O(e^{-c'p^{1/6}})$ in total variation.

Fix a divisor $g\le Z$ of $D'$. For any integer $v$, the event $\gcd(D',v)=g$ requires $g\mid v$ and excludes $g\ell\mid v$ for all primes $\ell$ with $g\ell\mid D'$. Apply the two consecutive Bonferroni truncations of orders $t-1,t$ on $g\mid v$. Their terms have moduli $g\prod_{\ell\in J}\ell\le Z^{t+1}$ for distinct primes in $J$, including primes already dividing $g$. There are at most $(1+Cp)^{t+1}$ terms, each with absolute difference $\le Ce^{-c p^{1/3}}$ between $v=S-z$ and uniform. For uniform residues the width between the two truncations is bounded by

$$ \frac{1}{g\,t!}\left(\sum_{\ell\mid D'}\frac{1}{\ell}\right)^t \le \frac{(C\log(2p))^t}{g\,t!}, $$

by ordering the at most $Cp$ distinct primes. The full small-atom error after summing over $g\le Z$ is therefore $O(e^{-c'p^{1/6}})$, since $t!\ge(t/e)^t$ and $\log Z=O(t)$.

For the uniform residue, for any fixed $0<\sigma<1/6$,

$$ \Pr(\gcd(D',U_D)>Z)\le Z^{-\sigma}\sum_{d\mid D'}d^{\sigma-1}
   \le Z^{-\sigma}\prod_{\ell\mid D'}(1-\ell^{\sigma-1})^{-1}. $$

Indeed $\gcd(D',U_D)^\sigma\le\sum_{d\mid\gcd(D',U_D)}d^\sigma$. The logarithm of the product is $O_\sigma(p^\sigma)$ by ordering the primes and comparing with $\sum_{2\le n\le Cp+1}n^{\sigma-1}$. This tail is $O(e^{-c'p^{1/6}})$. Since both distributions have mass one, the bound for the small atoms also bounds the other law's tail. This proves statement 2.

For the primitive ensemble, a word formed from $j\ge2$ copies has base length $p/j$ and weight $q/j$. Its count is at most $2^{pH_2(\rho)/j}$ when the parameters are integral. Divide the sum of these bounds by $\binom pq\ge 2^{pH_2(\rho)}/(p+1)$. Removing imprimitive words costs $O(e^{-c p})$ since $H_2(\rho)$ is bounded below. The cost for the log moment has an extra factor at most $p\log 3$.

## Certificates

The [certificate](check_joint_residues.py) computes complete residue histograms by appending symbols, subtracts shorter least periods using the exact repetition multiplier, and compares two small slices with literal words and their rotations. The [receipt](check_joint_residues.json) gives integer counts, exact total variation numerators, the entire translated gcd histograms, and all prime-power terms of the first-moment calculation at $p=16$ for three translations. On that slice 56 of 8,008 words have numerator divisible by 499, all imprimitive. At $p=96$, $q=60$, modulus $455=5\cdot7\cdot13$ divides the cycle denominator. The total variation on all 320,376,499,329,908,113,689,172,368 words is less than $7\cdot10^{-9}$. Five literal shortcut cycles check $xD=bS$ at $b=1,5,7,13,61$.

## Remarks

A uniform **residue** law modulo the whole denominator is impossible on infinitely many critical slices. Indeed $\gamma=\log_3 2$ is irrational; infinitely many $p$ have $\{p\gamma\}\ge1/2$. For these, $D\ge(1-3^{-1/2})2^p$, whereas at most $\binom pq\le2^{pH_2(q/p)}$ residues occur and $H_2(\gamma)<1$. The gcd retains far less information and does obey statement 2. Its absolute error still exceeds the mass of an individual word exponentially. An integer cycle is selected by full divisibility, and a single exceptional primitive cycle could be consistent with these estimates.

The fixed-divisor theorem in rStation paper 245 proves exponential decay for zero-class error on a fixed $d\mid D$ over compact weight intervals, including primitive words. Its commutator and fixed-grade coefficient extraction also appear here. The additional quantitative step represents every translation by a short balanced word and bounds the twisted resolvent uniformly over growing moduli. Lagarias studied numerator divisibility at growing moduli on the ensemble aggregated over all weights. The notebook's [primitive cancellation census](../algebraic-and-primitive-cancellation-census/README.md) computes exact gcds for restricted few-arc families. Novelty beyond these comparisons is undetermined. The proof uses no abc hypothesis. [rStation paper 245, v2, Theorem 1 and §6](https://rstation.ai/problems/collatz/papers/245/v2) · [Lagarias, *The set of rational cycles for the 3x+1 problem*, §4](https://doi.org/10.4064/aa-56-1-33-53)
