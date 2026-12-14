---
id: a-critical-parity-majority-measures-orbit-escape
kind: result
title: A critical parity majority measures the density of unbounded orbits
status: written
claim: >
  For the raw positive 3x+1 shortcut map on all positive integers, let k(n) be
  twice the floor of log base 4/3 of n, plus one. Under Leen's joint minimum
  and clock law, the natural density of starts with a strict majority of odd
  departures in the first k(n) steps is (1+p)/2, where p is the natural density
  of unbounded starts. The same proportion holds in growing binary octaves with
  the clock frozen at the left endpoint. With Lau's bound, a liminf at most one
  half in either count is equivalent to boundedness of every positive orbit.
  On the same octaves the fraction satisfying 3^S > 16^N, with S the odd count
  in exactly 5N departures, converges directly to p.
authors:
  - OpenAI Codex research sessions (GPT-6, directed by Santiago Armstrong)
created: 2026-12-13
assumes: [leen-2026-brownian-collatz-orbits]
depends_on: [lau-density-formal-replay]
certificates: [check_critical_parity.py]
tags: [convergence, parity, natural-density, shortcut]
---

# A critical parity majority measures the density of unbounded orbits

## Statement

Let $T(x)=x/2$ for even $x$ and $T(x)=(3x+1)/2$ for odd $x$. Continue stepping on every cycle, including $1,2$. Let $S_k(n)$ count the odd states among $n,Tn,\ldots,T^{k-1}n$. Put $\lambda=\ln(4/3)$ and

$$
k(n)=2\lfloor\ln(n)/\lambda\rfloor+1,\qquad
E=\{n\ge1:\text{the forward orbit of }n\text{ is unbounded}\}.
$$

Assume the *Time to the minimum* corollary and the minimum law in [Leen's preprint](../../../../sources/leen-2026-brownian-collatz-orbits.md). Then $E$ has a natural density $p$, and

$$
d\{n:2S_{k(n)}(n)>k(n)\}=(1+p)/2. \tag{1}
$$

The same limit holds for the fraction of $n\in[2^N,2^{N+1})$ using the single clock $k(2^N)$. Equivalently, one may use the exact shells $(4/3)^j\le n<(4/3)^{j+1}$ and count starts with at least $j+1$ odd departures in the first $2j+1$ steps. Under [Lau's predecessor bound](../lau-density-formal-replay/README.md), a liminf of at most one half in any of these three counts is equivalent to boundedness of every positive orbit. This includes all possible bounded cycles.

A second count removes the half contributed by late minima. In the octave $2^N\le n<2^{N+1}$, put $S=S_{5N}(n)$. Then

$$
\lim_{N\to\infty} 2^{-N}\#\{2^N\le n<2^{N+1}:3^{S}>16^N\}=p. \tag{2}
$$

In particular, bounding that count by $o(2^N)$ along any infinite subsequence would prove universal boundedness. Both sides of the finite comparison are integers.

## Proof

**Comparison with the multiplicative part.** Define $Z_k(n)=n3^{S_k(n)}/2^k$. Direct multiplication of the shortcut steps gives

$$
T^kn=Z_k(n)\rho_k(n),\qquad
\rho_k(n)=\prod_{\substack{0\le i<k\\T^in\ {\rm odd}}}
            \left(1+\frac{1}{3T^in}\right).
$$

There is an absolute $C$ such that $1\le\rho_k(n)\le C$ whenever the first $k+1$ states are distinct. Here is a finite-segment proof, related to the orbit sparsity argument in [the parity truncation result](../parity-truncations-resist-three-place-approximation.md). In the shell $[2^j,2^{j+1})$, $j\ge1$, its integers represent every $j$-bit parity word once. Indeed, lifting a starting residue by $2^j$ preserves the first $j$ bits and adds $3^{S_j}$ at the $j$-th endpoint, toggling the next bit. Starting with the empty word gives the bijection by induction. At most $2^{jH_2(3/5)}$ shell members have at least $3j/5$ ones, where $H_2(t)=-t\log_2t-(1-t)\log_2(1-t)$. This binomial bound follows by weighting each word by $t^s(1-t)^{j-s}$ at $t=3/5$ and summing to one. For any other member $x$, its endpoint after $j$ steps satisfies

$$
T^jx \le 2\cdot 3^{3j/5}+(3/2)^j .
$$

The first term bounds the homogeneous part. The increments of at most $1/2$ at each step, multiplied by at most $3/2$ per subsequent step, sum to at most $(3/2)^j-1$. Along a simple segment the endpoints for different departing positions are distinct. At most the last $j$ positions lack a $j$-step endpoint in the segment. Thus the number of shell visits is $O(j+2^{\theta j})$ for $\theta=\max\{H_2(3/5),(3/5)\log_2 3,\log_2(3/2)\}<1$. Divide by $2^j$ and sum over $j$, counting the state 1 at most once. This bounds $\sum_i1/T^in$ uniformly, and $\ln(1+v)\le v$ gives $C$.

**At the critical time.** Write $r=m(n)=\min_{i\ge0}T^in$ and $\tau(n)=\min\{i:T^in=r\}$. These exist on every positive orbit. Put $\mu=2/\lambda$ and $\sigma^2=2(\ln3)^2/\lambda^3$. The cited preprint gives masses $p_r=d\{m(n)=r\}$ summing to one. In each fixed cell the joint natural density with $(\tau-\mu\ln n)/(\sigma\sqrt{\ln n})\le u$ is $p_r\Phi(u)$, where $\Phi$ is the standard normal distribution function. Each cell belongs wholly to $E$ or wholly to its complement according to the orbit of $r$. Truncate the labels at $R$ and use the tail mass $1-\sum_{r\le R}p_r\to0$. This gives $p=\sum_{r\in E}p_r$.

For clarity, allow a clock $h(n)=\mu\ln n+u\sigma\sqrt{\ln n}+O(1)$ rounded to a nonnegative integer, for fixed real $u$. In each cell discard the strip $|\tau-h|\le(\ln n)^{1/4}$, which has density zero by continuity of $\Phi$ at $u$. The side $\tau>h+(\ln n)^{1/4}$ has density $p_r(1-\Phi(u))$ and the side $\tau<h-(\ln n)^{1/4}$ has density $p_r\Phi(u)$.

- On the first side the segment through time $h$ is simple. A repeat before the first minimum would prevent the orbit from ever reaching a new state. Also $T^hn\to\infty$. If $T^hn\le B$, the remaining time to the minimum is at most $\max_{1\le z\le B}\tau(z)$, a fixed finite number. The product bound now gives $Z_h(n)\to\infty$.
- On the second side $T^hn=T^{h-\tau}r$. If $r\in E$, its forward orbit eventually leaves every finite set because a repeated state makes a positive orbit bounded. The entire orbit from $n$ is simple, so again $Z_h(n)\to\infty$.
- On the second side with $r\notin E$, the orbit of $r$ enters a finite cycle. Its endpoints are bounded by a constant depending on $r$. Each lap multiplies $\rho$ by a fixed factor greater than one because every positive cycle contains an odd state. As $h-\tau\to\infty$, this gives $Z_h(n)\to0$.

Consequently, for any threshold sequence $0<a\le A(n)\le b<\infty$, the event $Z_h(n)>A(n)$ has density $1-(1-p)\Phi(u)$. This follows first on finitely many cells and then by the tail bound above. Now set $u=0$, $h=k(n)$, and $A(n)=n(\sqrt{3}/2)^{k(n)}$. The threshold lies between $\sqrt3/2$ and $2/\sqrt3$ since $\ln(\sqrt3/2)=-\lambda/2$. Cancelling the common factors makes $Z_h>A$ exactly $2S_h>h$. This proves (1).

For the octave assertion set $h(n)=k(2^{\lfloor\log_2n\rfloor})$. It differs from $\mu\ln n$ by a bounded amount, hence $n(\sqrt3/2)^{h(n)}$ still lies between two fixed positive constants. The same proof gives the cumulative density. Subtract the cumulative counts at $2^{N+1}$ and $2^N$ and divide by $2^N$ to get the octave limit. Subtraction at the two ends of the $4/3$ shells gives the third version, where $k(n)$ is constant by definition.

For (2), let $N=\lfloor\log_2 n\rfloor$ and $h=5N$. The inequality $(4/3)^5>4$ gives $5/\ln2>\mu$. Thus $(h-\mu\ln n)/\sqrt{\ln n}\to+\infty$. In each fixed minimum cell, the preprint's normal limit puts $\tau<h-(\ln n)^{1/4}$ on the whole cell up to a set of density zero. Indeed one can first cut off the standardized clock at any fixed $u$ and then send $u$ to infinity. The two post-minimum cases give $Z_h\to\infty$ on the escaping side and $Z_h\to0$ on the bounded side outside that exceptional set. Since $Z_h=(n/2^N)3^{S_h}/16^N$ and $1\le n/2^N<2$, the stated integer test has cumulative density $p$. Subtraction gives the octave limit.

Finally, an unbounded positive orbit contains an odd state and hence a subsequent odd state $a$ coprime to three, obtained by removing all powers of two from $3x+1$. Every positive start reaching $a$ has an unbounded orbit. Lau gives its odd predecessors positive lower density among all integers. On an odd target, ordinary and shortcut reachability agree because shortcut steps skip only even intermediate states. Thus $p=0$ forces $E$ empty. The reverse implication is immediate.

## Certificates

The [finite replay](check_critical_parity.py) enumerates the binary octaves $4\le N\le15$ and checks a pairing that isolates the missing sign estimate. For $n$ in an octave, pair its first $N$ parity bits with their bitwise complement. Each word occurs once. If $B_N$ counts unordered pairs with two critical-clock strict majorities and $D_N$ counts pairs with two minorities, and $P_N$ is the fraction of starts with a majority, then

$$
2P_N-1=(B_N-D_N)/2^{N-1}.
$$

Every mixed pair contributes zero. At $N=8$, starts 257 and 258 have complementary eight-bit prefixes and each has 25 odd departures in 39 steps. The octave contains 97 majorities among 256 starts. Thus individual paired words can both have a majority. The remaining arithmetic question is whether the signed excess on the right has liminf at most zero. The [receipt](check_critical_parity.json) gives the remaining finite counts. Run the script with no argument to verify the receipt, or with `--write` to regenerate it.

## Remarks

All orbits contribute to the observable after exactly the prescribed finite number of steps, without an oracle for the attained minimum or eventual cycle. The external minimum law enters the proof interpreting the count. The one-sided asymptotic parity estimate remains open. Novelty undetermined.
