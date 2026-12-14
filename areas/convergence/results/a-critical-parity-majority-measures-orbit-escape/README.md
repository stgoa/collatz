---
id: a-critical-parity-majority-measures-orbit-escape
kind: result
title: A critical parity majority measures the density of unbounded orbits
status: reviewed
claim: >
  For the raw positive 3x+1 shortcut map on all positive integers, let k(n) be
  twice the floor of log base 4/3 of n, plus one. Under Leen's joint minimum
  and clock law, the natural density of starts with a strict majority of odd
  departures in the first k(n) steps is (1+p)/2, where p is the natural density
  of unbounded starts. The same proportion holds in growing binary octaves with
  the clock frozen at the left endpoint. With Lau's bound, a liminf at most one
  half in either count is equivalent to boundedness of every positive orbit.
  On the same octaves the fraction satisfying 3^S > 16^N, with S the odd count
  in exactly 5N departures, converges directly to p. Independently of any
  density input, every start n in [2^N, 2^(N+1)) with 3^S <= 16^N has a
  repeated state within 5N+117 shortcut steps. Hence, by Lau's bound alone,
  if the number of starts with 3^S > 16^N is o(2^N) along one infinite
  sequence of N, every positive orbit is bounded. No such estimate is proved.
  Banthia's controlled descent and invariant-set theorems give an alternative
  proof of the 5N density identity.
authors:
  - OpenAI Codex research sessions (GPT-6, directed by Santiago Armstrong)
created: 2026-12-13
assumes: [leen-2026-brownian-collatz-orbits, banthia-2026-localized-density-and-controlled-descent, lau-2026-positive-density]
depends_on: [lau-density-formal-replay]
certificates: [check_critical_parity.py, check_pointwise_parity.py]
reviewed_by:
  - by: Claude review lane (Fable 5.2; independent subagent; directed by Santiago Armstrong)
    date: 2026-12-14
    link: REVIEW-2026-12-14-claude-review-lane.md
    scope: "The whole node at commit f7d4880, both halves: implication (3) re-derived and its budget recomputed (17.335226 < 18), with exact brute force on all starts up to 300000 and 2000 random starts up to 401 bits; the Lau sufficiency argument, inequality (4), the timed-descent proof of (2) and the finite upper bound checked step by step and constant by constant; (1) and (2) from Leen's two corollaries, read in the main TeX; the four statements quoted from Banthia's package compared with the Lean statements in the pinned files (constants, quantifiers, maps, clocks); both certificates; controls (no cycle of 3x+5, 7, 13, 61 is excluded; on negative integers (2) is false and the proof breaks at the step that needs positive states). Verdict: holds with minor corrections, applied (see History). Not checked: the proofs in Leen's preprint; Lau's Lean development (the replay node was relied on); Banthia's package was not built by the reviewer; (1), (2), (4) and the finite bound are out of numerical reach and rest on the re-derived argument; the two citations in the Remarks; novelty; no Lean here. The reviewer is not an author of this node (author: Codex, GPT-6); it was launched by the Claude lane, which also committed the node's second half unchanged"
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

Call a start counted in (2) marked. For every $n$ and integer $k\ge0$ there is a pointwise implication

$$
n3^{S_k(n)}\le 2^{k+1}\quad\Longrightarrow\quad
T^in=T^\ell n\ \text{for some }0\le i<\ell\le k+117. \tag{3}
$$

Thus every unmarked start in an octave exhibits a repeat by step $5N+117$. No distributional assumptions enter (3). Lau alone then makes an $o(2^N)$ upper bound on the marked count along any infinite subsequence sufficient for universal boundedness. The full limit (2) can be obtained either from Leen or from [Banthia's timed descent and invariant-set theorems](../../../../sources/banthia-2026-localized-density-and-controlled-descent.md). The proof also gives a finite upper bound for the marked count from Banthia's separate fast-predecessor theorem.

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

**The pointwise bound.** Suppose the segment through time $k$ has distinct states, all above $2^{11}$. In shell $[2^j,2^{j+1})$ count only odd departures and set $s=\lfloor3j/5\rfloor-2$. At most $\sum_{a>s}\binom{j-1}{a-1}$ possible odd starts have a $j$-bit word of weight above $s$. For the other starts their $j$-step endpoints are distinct when available on the segment, and at most $2\cdot3^s+(3/2)^j$. At most $j$ positions lack a $j$-step endpoint. The shell's contribution to the reciprocal sum of odd departures is at most $U_j/2^j+(3/4)^j+j/2^j$, where

$$
U_j=2\cdot3^s+\sum_{a=s+1}^{j}\binom{j-1}{a-1}.
$$

The [exact replay](check_pointwise_parity.py) sums the first term for $11\le j\le350$. To bound the rest, weight all binary words by $(3/2)^a$. Their mean weight under uniform bits is $(5/4)^j$. Since $a>s$ implies $a>3j/5-2$, the high-word fraction is at most $(9/4)[(5/4)(2/3)^{3/5}]^j$. The low-endpoint term divided by $2^j$ is at most $(2/9)(3^{3/5}/2)^j$. Taking fifth powers verifies that both geometric bases are at most $63/64$. The two prefactors sum to less than three. Hence the omitted sum of $U_j/2^j$ is at most $192(63/64)^{351}$. Adding $\sum_{j\ge11}[(3/4)^j+j/2^j]$ gives a total less than $18$, using rational arithmetic.

It follows that $\rho_k<e^6<3^6=729$. If $Z_k=n3^{S_k}/2^k\le2$, this puts $T^kn<1458$, contradicting the assumption that the whole segment is above $2048$. Hence either it already has a repeat or it visits an integer at most $2048$. The [small-range receipt](check_pointwise_parity.json) verifies that each such integer hits 1 within 115 further shortcut steps. Two more steps repeat 1, proving (3).

For $X=2^N$ and $X\le n<2X$, an unmarked start has $Z_{5N}\le n/X<2$. In particular any escaping start is marked in its own octave. If an odd unit $a$ modulo three escapes, take every odd Lau predecessor $q<2X$ of $a$ and multiply by the unique power of two placing it in $[X,2X)$. These integers are distinct by their odd parts and all escape. Lau supplies at least $2X/(a^4 L)$ of them for $2X\ge 2^{a^3L}$ with his constant $L$. This gives a uniform positive lower bound on the marked fraction of **each** sufficiently large octave. Every unbounded orbit contains such an $a$. This proof of sufficiency uses the predecessor count and (3) alone.

**At the critical time.** Write $r=m(n)=\min_{i\ge0}T^in$ and $\tau(n)=\min\{i:T^in=r\}$. These exist on every positive orbit. Put $\mu=2/\lambda$ and $\sigma^2=2(\ln3)^2/\lambda^3$. The cited preprint gives masses $p_r=d\{m(n)=r\}$ summing to one. In each fixed cell the joint natural density with $(\tau-\mu\ln n)/(\sigma\sqrt{\ln n})\le u$ is $p_r\Phi(u)$, where $\Phi$ is the standard normal distribution function. Each cell belongs wholly to $E$ or wholly to its complement according to the orbit of $r$. Truncate the labels at $R$ and use the tail mass $1-\sum_{r\le R}p_r\to0$. This gives $p=\sum_{r\in E}p_r$.

For clarity, allow a clock $h(n)=\mu\ln n+u\sigma\sqrt{\ln n}+O(1)$ rounded to a nonnegative integer, for fixed real $u$. In each cell discard the strip $|\tau-h|\le(\ln n)^{1/4}$, which has density zero by continuity of $\Phi$ at $u$. The side $\tau>h+(\ln n)^{1/4}$ has density $p_r(1-\Phi(u))$ and the side $\tau<h-(\ln n)^{1/4}$ has density $p_r\Phi(u)$.

- On the first side the segment through time $h$ is simple. A repeat before the first minimum would prevent the orbit from ever reaching a new state. Also $T^hn\to\infty$. If $T^hn\le B$, the remaining time to the minimum is at most $\max_{1\le z\le B}\tau(z)$, a fixed finite number. The product bound now gives $Z_h(n)\to\infty$.
- On the second side $T^hn=T^{h-\tau}r$. If $r\in E$, its forward orbit eventually leaves every finite set because a repeated state makes a positive orbit bounded. The entire orbit from $n$ is simple, so again $Z_h(n)\to\infty$.
- On the second side with $r\notin E$, the orbit of $r$ enters a finite cycle. Its endpoints are bounded by a constant depending on $r$. Each lap multiplies $\rho$ by a fixed factor greater than one because every positive cycle contains an odd state. As $h-\tau\to\infty$, this gives $Z_h(n)\to0$.

Consequently, for any threshold sequence $0<a\le A(n)\le b<\infty$, the event $Z_h(n)>A(n)$ has density $1-(1-p)\Phi(u)$. This follows first on finitely many cells and then by the tail bound above. Now set $u=0$, $h=k(n)$, and $A(n)=n(\sqrt{3}/2)^{k(n)}$. The threshold lies between $\sqrt3/2$ and $2/\sqrt3$ since $\ln(\sqrt3/2)=-\lambda/2$. Cancelling the common factors makes $Z_h>A$ exactly $2S_h>h$. This proves (1).

For the octave assertion set $h(n)=k(2^{\lfloor\log_2n\rfloor})$. It differs from $\mu\ln n$ by a bounded amount, hence $n(\sqrt3/2)^{h(n)}$ still lies between two fixed positive constants. The same proof gives the cumulative density. Subtract the cumulative counts at $2^{N+1}$ and $2^N$ and divide by $2^N$ to get the octave limit. Subtraction at the two ends of the $4/3$ shells gives the third version, where $k(n)$ is constant by definition.

For (2), let $N=\lfloor\log_2 n\rfloor$ and $h=5N$. The inequality $(4/3)^5>4$ gives $5/\ln2>\mu$. Thus $(h-\mu\ln n)/\sqrt{\ln n}\to+\infty$. In each fixed minimum cell, the preprint's normal limit puts $\tau<h-(\ln n)^{1/4}$ on the whole cell up to a set of density zero. Indeed one can first cut off the standardized clock at any fixed $u$ and then send $u$ to infinity. The two post-minimum cases give $Z_h\to\infty$ on the escaping side and $Z_h\to0$ on the bounded side outside that exceptional set. Since $Z_h=(n/2^N)3^{S_h}/16^N$ and $1\le n/2^N<2$, the stated integer test has cumulative density $p$. Subtraction gives the octave limit.

Finally, an unbounded positive orbit contains an odd state and hence a subsequent odd state $a$ coprime to three, obtained by removing all powers of two from $3x+1$. Every positive start reaching $a$ has an unbounded orbit. Lau gives its odd predecessors positive lower density among all integers. On an odd target, ordinary and shortcut reachability agree because shortcut steps skip only even intermediate states. Thus $p=0$ forces $E$ empty. The reverse implication is immediate.

Banthia's finite first-entry bound also gives an inequality in the reverse direction across scales. Write $M_N$ for the number marked in the octave, and $e(B)$ for the number of escaping odd integers $b\le B$ coprime to three. For $B\ge1$ and $2X\ge2^{4269617743}B$,

$$
e(B) \le \frac{2^{3746232315}B}{2X}\,M_N. \tag{4}
$$

Indeed, each such $b$ is the first odd site at or below $B$ of at least $2X/(2^{3746232315}B)$ odd starts in $(2X/3,2X)$. Different $b$ give disjoint starting sets. Doubling each odd start into the octave preserves escape, so all images contribute to $M_N$ by (3). This is a finite inequality. Its scale and denominator are large, and it needs an upper bound on $M_N$ to exclude a target. [Pinned first-entry theorem](../../../../sources/banthia-2026-localized-density-and-controlled-descent.md)

**An alternative proof of (2) from timed descent.** By Banthia's cutoff density theorem the invariant escape set has a natural density $p$. Fix a sufficiently large integer $j$ and put $B=2^{312j}$. Outside at most $2^{40-j}Y$ exceptions among positive $n<Y$, Banthia gives an ordinary visit below $B$ within time $t\le(3/\lambda)[(1+64/\lfloor\sqrt{2^j}\rfloor)\ln n+2^{23+2j}]$. For $n\ge B$ the first such ordinary visit comes at a shortcut endpoint $y$ since an ordinary odd step increases the state. Its ordinary time $t'\le t$ equals $u+S_u$ for its shortcut time $u$. This first-passage prefix is simple. Taking logarithms of the product formula gives

$$
u=(\ln n+t'\ln3+\ln\rho_u-\ln y)/\ln6.
$$

Use the absolute prefix bound $C$ proved above. Since $(1+3\ln3/\lambda)/\ln6=2/\lambda<5/\ln2$, for all sufficiently large fixed $j$, the time $u$ lies below $5N$ by a positive multiple of $N$ for large $N=\lfloor\log_2 n\rfloor$. Among the finitely many $y<B$, each bounded $y$ has $Z_d(y)\to0$ as $d\to\infty$, by the cycle product argument. The identity $Z_{5N}(n)=Z_{5N-u}(y)/\rho_u(n)$ then makes every such bounded good start unmarked for all sufficiently large $N$. Every escaping start is marked by (3). Thus the upper limiting fraction of disagreements on an octave is at most $2^{41-j}$, from applying the exceptional count with $Y=2^{N+1}$. Let $j\to\infty$ and use the density of the escape set. This recovers (2) without the minimum-clock normal law.

**A finite upper bound on the marked count.** Set $D=2^{862127422}$, $X=2^N$, and $m=\lfloor2X/D\rfloor$. For $N\ge100$ at least $(3m-s_3(m))/2$ starts in the octave are unmarked, where $s_3$ is the base-three digit sum. In particular the asymptotic upper bound for the marked fraction from this argument is $1-3/D$.

Indeed, at each $Y_j=\lfloor2X/3^j\rfloor>0$, Banthia supplies $\lfloor Y_j/D\rfloor$ different odd $q\in(Y_j/3,Y_j)$ reaching 1 within $J\le3.47606\ln q$ odd departures. The open intervals are disjoint. Lift each $q$ into the octave by multiplying by a power of two, preserving $J$ up to its first visit to 1. We have $J<(49/20)(N+1)$ using $3.47606<7/2$ and $\ln2<7/10$. Hence $J+2<5N/2$ for $N\ge100$, and $3^{5N/2}<16^N$ since $3^5<2^8$. If the first visit to 1 comes at a time $t\ge5N-3$, then $S_{5N}\le J+2$: at most three of the times $t,\ldots,5N-1$ exist, and their states run through $1,2,1$. If it comes at time $t\le5N-4$, then $Z_t=1/\rho_t\le1$ and $Z_{5N}=Z_t\,3^{\lceil(5N-t)/2\rceil}/2^{5N-t}\le1$ on the cycle. Either way the start is unmarked. The guaranteed counts sum to $\sum_{j\ge0}\lfloor m/3^j\rfloor=(3m-s_3(m))/2$ by the base-three expansion. This upper bound still permits a positive escape density.

## Certificates

The [finite replay](check_critical_parity.py) enumerates the binary octaves $4\le N\le15$ and checks a pairing that isolates the missing sign estimate. For $n$ in an octave, pair its first $N$ parity bits with their bitwise complement. Each word occurs once. If $B_N$ counts unordered pairs with two critical-clock strict majorities and $D_N$ counts pairs with two minorities, and $P_N$ is the fraction of starts with a majority, then

$$
2P_N-1=(B_N-D_N)/2^{N-1}.
$$

Every mixed pair contributes zero. At $N=8$, starts 257 and 258 have complementary eight-bit prefixes and each has 25 odd departures in 39 steps. The octave contains 97 majorities among 256 starts. Thus individual paired words can both have a majority. The remaining arithmetic question is whether the signed excess on the right has liminf at most zero. The [receipt](check_critical_parity.json) gives the remaining finite counts. Run the script with no argument to verify the receipt, or with `--write` to regenerate it.

## Remarks

Terras's coefficient stopping time tests when $3^{S_k}/2^k<1$. Here the test puts a bound on $n3^{S_k}/2^k$ itself. Nikzad, Frinkle and Bagherzadeh give a sharper correction bound of $4/3$ on simple segments above 1, which also implies the pointwise certificate. The argument here verifies its own weaker constant using the 2048 small inputs. The one-sided asymptotic parity estimate remains open. Novelty undetermined. [Lagarias on coefficient stopping times](https://websites.umich.edu/~lagarias/doc/3x%2B1bib.pdf) · [Nikzad, Frinkle and Bagherzadeh, Corollary 2.21 and Theorem 2.22](https://hexagonmath.org/pdf/2611.00033#page=35)

## History

- 2026-12-13: the pointwise implication (3), the sufficiency argument from Lau alone, inequality (4), the
  second proof of (2) and the finite upper bound on the marked count were staged by the authoring Codex
  session when it was cut off; the Claude lane committed them unchanged on 2026-12-14.
- 2026-12-14: independently reviewed (see `reviewed_by` and the review file); verdict holds with
  corrections, all minor. Applied: the end of the claim now defines the starts it speaks of and says what
  would follow from the missing estimate, and that the estimate is not proved; `assumes` lists Lau's
  theorem, like the other nodes that depend on its replay; in the finite upper bound the case of a first
  visit to 1 exactly at time `5N` is now covered by the wording (the inequality already held there). The
  source nodes of Leen and Banthia were updated (the two corollaries used here; a line anchor). No
  constant and no proof step changed. Status set to `reviewed`; the node stays conditional on Leen's
  preprint, Lau's theorem and Banthia's package as cited.
