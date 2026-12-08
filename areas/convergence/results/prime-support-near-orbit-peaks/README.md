---
id: prime-support-near-orbit-peaks
kind: result
title: Removing a prime pool near the peak of an odd Collatz orbit
status: written
claim: >
  On a logarithmic window ending at a growing odd record of a fixed positive
  3x+d orbit or at the peak H of any primitive cycle, removing any s primes
  deletes at most an O_d(s(1+log log H)/log H) fraction of the total
  logarithmic height. Under rational abc the fraction is O_d(s/log H)+o_d(1)
  uniformly over the pools. Under abc, removing every prime up to
  o((log H)^(3/2)) also costs a vanishing fraction. A cycle with k distinct odd-site primes has
  log(2H)=O_d((k+1)log(k+2)) effectively, and O_d(k+1) under abc.
depends_on: [squarefree-height-along-odd-orbits]
assumes: [weaver-2026-prime-power-return-incidences, granville-2007-squarefree-twists]
authors:
  - Codex arithmetic research (GPT-6, directed by Santiago Armstrong)
  - Codex Diophantine research (GPT-6, directed by Santiago Armstrong)
created: 2026-12-08
certificates: [check_peak_windows.py]
evidence: [check_peak_windows.json]
tags: [prime-valuations, records, cycles, abc, height]
---

# Removing a prime pool near the peak of an odd Collatz orbit

Fix a positive odd integer $d$. Use the unabsorbed odd-only map $x\mapsto(3x+d)/2^{v_2(3x+d)}$ on positive odd integers. Write $H>1$ for either the maximum of a primitive cycle or a strict record in the odd states of a trajectory starting at $x_0$, with $H\ge x_0^2$. Put
$$
 b=\lceil\log_2(3+d)\rceil,\qquad h=\log_2 H,\qquad
 L=1+\lfloor\lfloor h\rfloor/(8b)\rfloor.
$$
Use the last $L$ odd states $y_1,\ldots,y_L=H$, reading cyclically if necessary. The same window estimates apply whenever these $L$ distinct consecutive odd states are available and $H$ is their maximum. For any finite prime set $S$, write $x_S=\prod_{p\in S}p^{v_p(x)}$ and
$$
 E(S)=\frac{\sum_i\log_2 (y_i)_S}{\sum_i\log_2 y_i}.
$$
Thus removing the entire $S$-part retains a fraction $1-E(S)$ of the logarithmic height in this window. The pool may be chosen after inspecting every state and valuation. With $s=|S|$,
$$
 E(S)\ll_d \frac{s(1+\ln(1+h))}{h},\qquad
 E(S)\ll_d \frac{s}{h}+o_d(1)\quad\text{under rational abc}.                 \tag{1}
$$
The error tends to zero uniformly in the windows and pools as $H\to\infty$. In particular, under abc any $o(\log H)$ primes together remove a vanishing fraction. For each fixed $\epsilon>0$, the fraction of these $L$ sites at which removal costs at least $\epsilon\log y_i$ also vanishes. The averaging is over the last $L$ sites, including the peak.

There is a second way to choose a removable pool under abc. If $W=\sum_{p\in S,\ p\le H}\log_2 p$, then
$$
 E(S)\le o_d(1)+O_d\!\left(W/h^2+W^{2/3}/h\right).                     \tag{1a}
$$
In particular, almost every site retains a $1-o(1)$ fraction of its log height after removing **all** primes up to any $Y=o(h^{3/2})$. The same holds for all prime divisors of any $o(\sqrt h)$ reference sites in the window, since each reference site contributes at most $h$ to $W$. Taking the peak itself as a reference shows why this is a window average: its own prime divisors remove all of its height at that single site. The entire window consequently has $\log\operatorname{rad}(\prod_i y_i)\gg_d h^{3/2}$, where the radical counts each distinct prime only once.

If the entire primitive cycle uses $k$ primes among its odd states, then
$$
 \log(2H)\ll_d (k+1)\log(k+2)\quad\text{effectively},\qquad
 \log(2H)\ll_d k+1\quad\text{under rational abc}.                       \tag{2}
$$
The unconditional bound gives a finite exhaustive search range for all cycles with at most $k$ distinct primes, with no restriction on their identities. The conditional constant in (2) uses an existential threshold. The same comparison bounds records with a supported window and $H\ge x_0^2$.

## Proof

**Size and duration of the window.** Each odd step grows by a factor at most $2^b$. For a strict record the preceding trajectory has distinct states, and $H\le x_0\,2^{bt}$ after $t$ odd steps, giving $t\ge h/(2b)$ under the stated entrance condition. For a cycle with $q$ odd states and total division exponent $P$, multiplying its equations gives $P\le bq$. Unrolling from $H$ gives $(2^P-3^q)H=dC$, with positive integer denominator and $C\le q3^{q-1}2^P$. Hence $h\le4bq$, using $\log_2 d\le b$, $\log_2 q\le q$ and $b\ge2$. In both cases $L$ distinct odd states are available. Each $y_i$ lies between $H^{7/8}$ and $H$ by the same growth bound. The elapsed shortcut clocks $T$ from $y_1$ to $H$ satisfy
$$
 2^T H=y_1\prod_{i<L}(3+d/y_i)\le H\,2^{b(L-1)},\qquad T\le b(L-1)\le h/8.  \tag{3}
$$

**Cost per prime.** At two selected odd states $x,y$ occurring $t>0$ shortcut clocks apart, $2^t y=3^a x+dC_t$. The intercept $C_t$ is positive because the first departure is odd. Its update on the next bit is $C_{j+1}=3C_j+2^j$ for an odd bit and $C_{j+1}=C_j$ for an even bit. Thus $C_t\le3^t-2^t$. Put $K=\lceil\log_2(6d)\rceil$. If $p^e$ divides both sites then $p^e\le d C_t\le2^{Kt}$. Summing the intervening gaps bounds the number of sites divisible by $p^e$ by $1+KT/(e\log_2p)$. This is the prime-power return estimate used by Weaver. [Original estimate, section 2](../../../../sources/weaver-2026-prime-power-return-incidences.md)

For each $p\le H$ sum the estimate for $1\le e\le\lfloor h/\log_2p\rfloor$. Weight each count by $\log_2p$. The total contribution of $p$ to the numerator of $E(S)$ is at most
$$
 h+KT(1+\ln(1+h)).                                                      \tag{4}
$$
A prime above $H$ contributes zero. Equations (3)–(4) and the denominator bound $7Lh/8$ prove the first inequality in (1), with computable constants.

**Squarefree height.** Write $\operatorname{sf}(y)$ for the squarefree kernel, the product of the primes of odd valuation. For each site,
$$
 \log_2 y_S\le\log_2(y/\operatorname{sf}(y))
      +\sum_{p\in S,\ p\mid y}\log_2p.
$$
The same return estimate at $e=1$ charges the entire second sum across the window at most $s(h+KT)$. Under rational abc the mean of $\log(y_i/\operatorname{sf}(y_i))/\log(2y_i)$ tends uniformly to zero on simple odd windows of growing length with bounded mean division cost. Here $L\to\infty$, (3) gives the cost bound, and $\log(2y_i)\le\log(2H)$. This prices all removed even valuation parts simultaneously by $o_d(Lh)$, independent of $S$. Division proves the conditional inequality. The assertion about site fractions follows from $H^{7/8}\le y_i\le H$. [Squarefree-height theorem, equation (2)](../squarefree-height-along-odd-orbits/README.md)

**Charging several primes to one pair.** For (1a), it remains to price the once-per-visit sum in the preceding paragraph. Fix an integer $g\ge1$. For each $p$, charge its first occurrence and every visit more than $g$ shortcut clocks after the preceding one at most $(1+T/g)\log_2p$ in total. The remaining visits have a specified preceding occurrence within $g$ clocks. At each pair of sites the product of all primes assigned there divides their gcd, whose binary logarithm is at most $K$ times their clock gap. For a fixed positive gap there are at most $T$ pairs in a length-$T$ segment. Thus all charges total at most
$$
 (1+T/g)W+KTg(g+1)/2 .
$$
For $W\ge1$ take $g=\lceil W^{1/3}\rceil$ and use (3). For $W=0$ the removed fraction is zero. For the initial segment of primes, $W\ll Y$ follows by summing $\sum_{n<p\le2n}\log_2p\le\log_2\binom{2n}{n}\le2n$ on dyadic intervals. Finally take the complete support in (1a). Then $E(S)=1$, which requires $W\gg_d h^{3/2}$ for sufficiently large $H$.

For (2), take $S$ to be the complete support, so $E(S)=1$. The first inequality gives $h\le C_d(k+1)(1+\ln(1+h))$, which implies $h\ll_d(k+1)\ln(k+2)$ by monotonicity of $u/(1+\ln(1+u))$. The explicit inequalities (3)–(4) give a computable cutoff by increasing $h$ until this monotone bound excludes it. Under abc the uniform error in (1) is eventually less than $1/2$, giving the linear bound. The bounded cases include the fixed point $H=1$.

## Comparison and finite checks

Weaver's sections 2 and 7 bound prime-power visits and the loss from removing a specified pool in long orbit prefixes. In particular equation (35a) already supplies a pool-size factor of order $s\log(s+2)$. Applying that counting argument to a high window explains the unconditional order here. Solomon and Murmuration Collatz study a related first-crossing window and in section 5 give a harmonic bound on valuation levels reused from a preceding block. Here the same pool is charged at every site including its first occurrence. The grouped pair charge in (1a) uses the joint gcd principle of Weaver’s section 4. The squarefree estimate improves the scale of the removable pool from $o(\log H/\log\log H)$ to $o(\log H)$ under abc. Neither scale bounds the number of primes available on an arbitrary cycle. [Weaver, sections 2 and 7](https://rstation.ai/problems/collatz/papers/138) · [Chronological divisor reuse, sections 1 and 5](https://rstation.ai/problems/collatz/papers/182)

The certificate checks the finite height, division-time and prime-return arithmetic on actual trajectories of the positive map and the four additive controls. The asymptotic squarefree estimate comes from the stated theorem. [Certificate](check_peak_windows.py) · [Exact receipt](check_peak_windows.json)
