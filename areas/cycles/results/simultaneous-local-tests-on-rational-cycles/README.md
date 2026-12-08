---
id: simultaneous-local-tests-on-rational-cycles
kind: result
title: High rational cycles can pass growing local integrality tests at every phase
status: written
claim: >
  For each fixed 0<ε<1/4 and infinitely many shortcut periods p there are
  exponentially many primitive positive rational 3x+1 cycles with all states
  in [p^(1−ε),p^(1+ε)], exactly floor(p log_3 2) odd departures, and all
  binary factors through length K=floor(c(ε) log_2 p). For each prime from 5 to
  c sqrt(log p), all powers through that cutoff divide the cycle determinant
  and the full valuation cancels from the denominator. A specified factor
  ≥2^(p/2) survives. Every phase has a positive integer shadow for K steps
  matching the residues modulo lcm(1,…,B), B≥c sqrt(log p), with relative
  error at most p^(−1/3).
authors:
  - Codex structural research (GPT-6, directed by Santiago Armstrong)
  - Codex arithmetic research (GPT-6, directed by Santiago Armstrong)
assumes: [bugeaud-2022-two-logarithms]
created: 2026-12-08
certificates: [check_simultaneous_cycle.py]
evidence: [check_simultaneous_cycle.json]
tags: [rational-cycles, denominators, local-integrality, parity-words, controls]
---

# High rational cycles can pass growing local integrality tests at every phase

## Statement

Use the unabsorbed shortcut $T(x)=x/2$ at even inputs and $(3x+1)/2$ at odd inputs, extended to rationals with odd reduced denominator by the parity of their numerator. Put $\gamma=\log_3 2$. Fix $0<\epsilon<1/4$. For arbitrarily large integers $B$, there are periods $p=2N\to\infty$ with $B\ge c\sqrt{\log p}$ and at least $\exp(c_0p)$ distinct primitive rational cycles, up to rotation, sharing the following properties. The constants $c,c_0>0$ may be chosen independently of $B$.

1. The number of odd departures is $2q=\lfloor\gamma p\rfloor$. Every state lies in $[p^{1-\epsilon},p^{1+\epsilon}]$. Each individual cycle contains all binary words of length $K=\lfloor c_\epsilon\log_2 p\rfloor$ as consecutive parity factors, for some $c_\epsilon>0$.
2. Write $D=2^p-3^{2q}$ and let $d$ be the common reduced denominator. For each $5\le\ell\le B$ prime, every power $\ell^a\le B$ divides $D$ and $v_\ell(d)=0$. Yet $2^N+3^q$ divides $d$. Thus these local tests examine actual prime factors of the unreduced determinant.
3. For every phase $y$ there is a positive integer $n$ such that for every $0\le i\le K$, the states $T^i(n),T^i(y)$ agree modulo $L=\operatorname{lcm}(1,\dots,B)$ and differ by at most $p^{-1/3}T^i(y)$ in real size. In particular all those parities agree. The integer $n$ can depend on the phase.

## Proof

**Choosing the totals.** Take $B\ge7$. Let $M$ be the part of $L$ coprime to six, $r=\varphi(M)$, and $m$ the full part of $4^r-3^r$ supported on primes dividing $M$. Euler’s theorem gives $M\mid m$. Put
$$P=Lm\varphi(m\operatorname{rad}M).$$
Here $\log P=O(B^2)$. Indeed for each $\ell\mid M$, the order $g$ of $4/3$ modulo $\ell$ divides both $\ell-1$ and $r$. The elementary lifting identity gives
$$v_\ell(4^r-3^r)=v_\ell(4^g-3^g)+v_\ell(r/g).$$
For odd $\ell$ this follows by expanding $(v+w)^a-v^a$ when $\ell\mid w$ and $\ell\nmid v$: powering by $\ell$ adds one valuation, and raising to an exponent coprime to $\ell$ leaves it unchanged. The logarithmic contribution from the first terms is bounded by $\sum_{\ell\le B}\ell\log4$, and from the second terms by $\log r$. Since $L\le B^B$, the claimed estimate follows.

Choose $N=2r+Pj$ and $q=\lfloor\gamma N\rfloor$ so that $q\equiv r\pmod P$ and $1/4\le\{\gamma N\}\le1/3$, with $P^4\le N\le P^{O(1)}$. Here is the quantitative selection. The two-logarithm bound for $2,3$ gives $\|s\gamma\|\ge c_1 s^{-C_1}$ for integers $s\ge1$, using the nearest integer multiple of $\log3$. The first continued-fraction denominator $Q\ge100P$ then satisfies $Q\le C_2 P^{C_1}$, by applying the bound to its predecessor and using the convergent error $\|Q_{\rm prev}\gamma\|<1/Q$. The first $Q$ multiples of $\gamma$ lie within $1/Q$ of the points of a complete $1/Q$ grid, by comparison with the convergent of denominator $Q$. A translate of these multiples hits every interval longer than $3/Q$. Thus some $P^3\le j<P^3+Q$ places the fractional part of $j\gamma+(2\gamma r-r)/P$ in $[1/(4P),1/(3P)]$. This proves the selection and $B\gg\sqrt{\log p}$. [Two-logarithm input](../../../../sources/bugeaud-2022-two-logarithms.md)

Let $D_-=2^N-3^q$ and $D_+=2^N+3^q$. The construction fixes $2^N-3^q\equiv4^r-3^r\pmod{m\operatorname{rad}M}$, so the full $M$-primary part of $D_-$ equals $m$. The two factors are coprime, since both are odd and their common divisors divide $2^{N+1}$ and $2\cdot3^q$. Thus $m$ is also the full $M$-primary part of $D=D_-D_+$. Our fractional interval ensures $2q=\lfloor p\gamma\rfloor$ and $1-3^{2q}/2^p$ is bounded below by $1-3^{-1/2}>0$.

**A family with an explicit surviving divisor.** For a word $U$, let $S(U)$ be its affine numerator, the sum of $2^i3^a$ over its ones, where $i$ starts at zero and $a$ counts the later ones. Concatenation gives $S(AB)=3^{|B|_1}S(A)+2^{|A|}S(B)$. Take length-$N$, weight-$q$ halves $U=01Z$, $V=10Z$ and put $W=UV$. With $\Delta=3^{q-1}$,
$$
S(U)-S(V)=\Delta,\qquad S(W)=D_+S(U)-2^N\Delta. \tag{1}
$$
The rational phase of $W$ is $S(W)/D$, and rotating the word gives its shortcut orbit. Indeed $2S(\rho W)=3^{W_0}S(W)+W_0D$ for a one-place left rotation $\rho$, and $S(W)\equiv W_0\pmod2$. As $D$ is coprime to six, its gcd with the numerator stays constant. Equation (1) makes $S(W)$ coprime to $D_+$ and will make it divisible by $m$ once $S(U)\equiv2^N\Delta/D_+\pmod m$. Every resulting word is primitive. Its half-turn changes exactly four positions. A repetition with even multiplicity would be invariant under the half-turn, and an odd repetition of multiplicity greater than one would make that multiplicity divide four.

**Building one half.** Partition the $N$ positions into blocks of length $h=4K$ and a final shorter remainder, taking $c_\epsilon$ sufficiently small. Give each block the increment of $\lfloor qt/N\rfloor$ between its two endpoints $t$. The full-block weights lie between $h/2$ and $3h/4$ for large $N$. Use one block for the required initial 01. In $2^K$ other blocks prescribe their first $K$ symbols, once for each binary word. Each block admits its required weight regardless of those prescribed symbols. Use $m-1$ additional full blocks, each with one reserved adjacent pair which can be either 01 or 10, and fix the rest of the block to achieve its weight. Since $m\le P\le N^{1/4}$ and $2^Kh=o(N)$, there is space for all reservations.

With the rest fixed, interchanging the pair in any reserved block changes $S(U)$ by a unit $2^i3^a$ modulo $m$. This unit is independent of the other switches since their individual weights stay fixed. The subset sums of $m-1$ units with either choice at each switch cover all of $\mathbb Z/m$. In fact $E\cup(E+u)$ strictly enlarges every nonempty proper subset $E$ if $u$ generates the additive group. We may therefore enforce the target after (1) for every filling of the unrestricted blocks. Those blocks contain $N-o(N)$ positions. Each full block of weight $s$ has at least $2^{\min(s,h-s)}$ fillings by switching disjoint unequal pairs. This yields $\exp(c_0p)$ cycles even after accounting for the at most $p$ rootings per cycle, with $c_0$ decreased if needed. By (1), their reduced denominators are divisible by $D_+\ge2^{p/2}$ and coprime to $L$.

**Real size and integer shadows.** At block boundaries the cumulative number of ones in $U$ differs from $qt/N$ by at most one. Inside a block the error is at most $h+1$. The initial switch in $V$ adds at most one. Thus every circular interval of length $l\le p$ has weight $a$ satisfying $|a-\gamma l|\le 2h+6$. At any rotation, divide the affine numerator by $2^p$. A one with $l$ later symbols contributes $3^a/2^{l+1}$, between $3^{-2h-6}/2$ and $3^{2h+6}/2$. There are $2q\asymp p$ such terms. Dividing by $1-3^{2q}/2^p$ gives the asserted band for all phases, for example with $c_\epsilon=\epsilon/100$.

For a phase $y$, let $n$ be its nearest integer in the residue class of $y$ modulo $2^K L$, which exists since its reduced denominator is coprime to $2L$. Then $|y-n|\le2^KL$ and $n>0$ for large $p$. Equal parity and the two affine branches show inductively that at time $i\le K$ the difference is divisible by $2^{K-i}L$ in the rationals integral at the primes of $L$. The ratio of the difference in real size to the rational state cannot increase: halving preserves it, and the positive additive term on an odd step decreases it. Initially the ratio is at most $2^K L p^{-1+\epsilon}\le p^{-1/3}$ for large $p$, since $L\le P\le N^{1/4}$ and $\epsilon<1/4$. This proves all three properties simultaneously.

## Certificates

The finite example checks the same certificate of global nonintegrality and complete local cancellation by integer computation, and matches actual integer paths at every phase. The example has 26,900 phases, 16,972 odd departures and contains all eight three-bit words. The full tested primary part 35 cancels. The surviving plus factor has 13,451 bits. Each phase has an integer patch matching three steps modulo 420, with maximum relative error below 0.02366 (also below the inverse cube root of its period). This example checks the arithmetic interface and shadow bound at one period. [Certificate](check_simultaneous_cycle.py) · [Receipt](check_simultaneous_cycle.json)

## Remarks

The formal mechanical result already supplies arbitrarily high positive rational cycles. Four half-turn mismatches already exclude integer cycles, and related constructions give large families of high rational cycles. The point here is that a single cycle can combine full local cancellation at growing moduli, every short parity pattern and actual nearby positive integer paths at all its phases. A method that compares these paths separately must still show that the integer starts are consistent around an entire orbit. Equation (1) detects their incompatibility for this family. For general positive words it remains necessary to find an uncancelled prime power of their determinant or another obstruction to integer closure. This construction places no bound on the probability of a missed meeting for integer neighbors. [Formal mechanical result](../mechanical-cycles-high-rational-controls/README.md) · [Half-turn result, Theorem 1 and §5](https://rstation.ai/problems/collatz/papers/250) · [Related large families, Theorem 2](https://rstation.ai/problems/collatz/papers/309)

For the shortcut controls $3x+b$, $b=5,7,13,61$, scaling these rational phases by $b$ gives the same cyclic parity sequence. Integer closure of this word would require its reduced denominator to divide $b$. The growing factor $D_+$ excludes the displayed family for each fixed control while permitting the controls’ other actual cycles.
