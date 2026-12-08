---
id: denominator-gap-for-a-candidate-cycle-minimum
kind: result
title: The denominator gap for a candidate cycle minimum
status: written
claim: >
  For the positive 3x+1 shortcut map, let the first p pre-end states of a path from n
  be distinct and at least n, with q positive odd departures, D=2^p−3^q>0
  and 3nD≤q3^q. The endpoint differs from n by an integer e with |e|<q/3.
  Either e=0 and n has least period p, or the word's reduced rational cycle
  denominator exceeds 3D/q. The last b odd departures and all intervening and
  following halvings test equality exactly modulo 3^b, where b is the least
  positive integer with 3^b≥q/3. Every primitive integer cycle passes the input
  guards at its minimum. Only the explicit exponential estimate uses the external gap bound.
authors: ["OpenAI Codex (GPT-6, directed by Santiago Armstrong)"]
created: 2026-12-08
assumes: [musson-collatz-gap-all]
certificates: [check_perigee_return.py]
evidence: [check_perigee_return.json]
tags: [cycles, denominators, minimum, shortcut]
---

# The denominator gap for a candidate cycle minimum

## Statement

Use the positive shortcut map $T$ with $T(x)=x/2$ at even inputs and $T(x)=(3x+1)/2$ at odd inputs. Fix an odd positive integer $n$. For an integer $p\ge1$, write $x_i=T^i(n)$, $y=x_p$, and let $W$ be the **actual** parity word of $x_0,\ldots,x_{p-1}$. Define its odd count $q$, its determinant $D$ and its numerator $S(W)$ by

$$
q=\sum_i W_i,\qquad D=2^p-3^q,\qquad
S(W)=\sum_{i:W_i=1}2^i3^{\sum_{j>i}W_j}.
$$

Assume that $q>0$, $D>0$, and the $p$ pre-end states are pairwise distinct and at least $n$. Use either of the following caps on $n$:

$$
3nD\le q3^q,\qquad\text{or, more generally,}\qquad
3nD\le q2^p. \tag{1}
$$

Every positive integer cycle, started at its minimum and run for its least period, satisfies the stronger cap. Under either cap, put $e=y-n$. Then

$$
 |e|<q/3,\qquad \gcd(D,S(W))=\gcd(D,e).                 \tag{2}
$$

If $e=0$, this is a least-period-$p$ integer return. Otherwise the positive rational cycle point $S(W)/D$ has reduced denominator **strictly greater than $3D/q$**. In particular, any divisor of $D$ at least $q/3$ that also divides $S(W)$ certifies a true return under the stated guards. By the [replayed effective gap bound](../../../../sources/musson-collatz-gap-all.md), the nonreturn denominator is greater than $3\cdot2^{p-172}/q^{342}$. The rest of the result is elementary.

There is also a test using a modulus coprime to $D$. Let $b$ be the least positive integer with $3^b\ge q/3$, so $b\le q$. Let $V$ start at the earliest of the last $b$ odd departures and run to the end of $W$, including every trailing even departure. Put $t=|V|$. Then

$$
             n\text{ returns at }p
       \quad\Longleftrightarrow\quad
             2^t n\equiv S(V)\pmod{3^b}.                  \tag{3}
$$

The test uses logarithmically many **odd departures** in a genuine suffix. It requires the input guards on the whole path, and the number of shortcut clocks in that suffix can exceed $b$.

## Proof

Put $s=3^q/2^p<1$. Multiplying the ratios of consecutive states and sorting the odd departure sites as $u_0<\cdots<u_{q-1}$ gives

$$
 y=sn\prod_{i=0}^{q-1}\left(1+\frac1{3u_i}\right).
$$

The pre-end assumptions imply $u_i\ge n+2i$. Hence $3u_i\ge3n+i$. The resulting product telescopes:

$$
 sn<y\le sn\prod_{i=0}^{q-1}\frac{3n+i+1}{3n+i}
       =s(n+q/3)<n+q/3.                                  \tag{4}
$$

When $y=n$, the middle inequality gives $3nD\le q3^q$. The minimum of a positive cycle is odd because an even minimum would immediately decrease. Its pre-end states are distinct through its least period, and the exact product forces $D>0$. For any candidate satisfying the weaker cap in (1), the lower inequality gives $e>-(1-s)n\ge-q/3$. The upper inequality proves the other side of (2).

Composition of the actual steps gives $2^py=3^qn+S(W)$, so $S(W)-Dn=2^p e$. As $D$ is odd, taking gcd with $D$ proves (2). The word's affine return fixes $S(W)/D$ and realizes the prescribed itinerary there: its denominator is odd, its first parity agrees with the parity of $S(W)$, and rotating the word gives its successive phases by the same updates. Equivalently its difference from $n$ is $2^p e/D$, divisible by $2^p$ in the rationals with odd denominator, which gives the same first $p$ parities. The false-candidate denominator bound follows from $\gcd(D,e)\le |e|$. Finally the suffix identity reads $2^ty=3^b x_{p-t}+S(V)$. Reduction modulo $3^b$ gives (3), since zero is the only multiple of $3^b$ in $(-q/3,q/3)$.

Repeating the ternary test at rotated phases supplies no independent congruences at that precision. Write $x^*=S(W)/D$, let $x_j^*$ be its $j$th phase and let $q_j$ count the odd departures before time $j$. Subtraction along the same affine itinerary gives

$$
     x_j-x_j^*=\frac{3^{q_j}}{2^j}(n-x^*).
$$

Since $3\nmid D$, all phases after the first $b$ odd departures automatically agree modulo $3^b$. Earlier phase conditions are nested, with the strongest at the initial phase. This calculation imposes no upper limit on $p$.

## Certificates

The [certificate](check_perigee_return.py) scans all 2,048 odd starts from 1 through 4,095 and every prefix of length at most 96 under the stronger cap in (1). The four qualifying $(n,p,e)$ are $(1,2,0)$, $(27,59,-4)$, $(47,54,-1)$ and $(63,54,-2)$. For instance, the word from 27 has 37 odd departures, its cancellation factor is 1, and its rational denominator is $126176846412426125$. The prefix from 13 at time two illustrates the role of the cap: $13\to20\to10$ passes the modulo-three test without returning. All values and suffix lengths are in the [receipt](check_perigee_return.json).

The same endpoint argument supplies a control test for any fixed positive odd additive parameter $d$. Keep the raw shortcut clock and the distinctness and minimum guards. For $q>0$ and $s<1$, define

$$
 P_d=\prod_{i=0}^{q-1}\left(1+\frac{d}{3(n+2i)}\right),
 \qquad B_d=n\max\{1-s,P_d-1\}.
$$

The exact multiplier product gives $sn<y\le snP_d<nP_d$, hence $|e|<B_d$. The actual intercept is $dS(W)$ and the full gcd equals $\gcd(D,e)$. Whenever $1\le b\le q$ and $3^b\ge B_d$, the suffix test (3) uses $dS(V)$ on the right. The certificate accepts genuine returns from the minima 19, 5, 211 and 235 for $d=5,7,13,61$, respectively, at shortcut periods 5, 4, 8 and 66.

## Remarks

Belaga's perigee inequality bounds an actual cycle minimum by $1/(2^{p/q}-3)$ for $d=1$. Here distinct pre-end sites bound the signed endpoint displacement even when the word fails to return. The local calculation uses the same positive integer start for the whole word. The [primewise construction](../primewise-integrality-without-an-integer-cycle/README.md) allows different witnesses at different primes, and the [fixed-weight gcd law](../growing-moduli-for-fixed-weight-cycle-numerators/README.md) concerns uniformly chosen words. Neither distribution is used here. See [Belaga, Acta Arithmetica 106 (2003), equation (1.3)](https://www.impan.pl/shop/publication/transaction/download/product/82606).

Once the endpoint has already been computed, direct equality gives the same answer. The gcd and suffix tests specify how much arithmetic information suffices under the guards. They do not decide whether such candidates return at unbounded periods.
