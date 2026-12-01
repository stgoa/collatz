---
id: adjacent-savings-limit-individual-stopping-times
kind: result
title: A power saving on adjacent survivors limits every individual stopping time
status: written
claim: >
  For the positive shortcut map, suppose dyadic rank averages of the genuine
  adjacent 12k miss fraction conditioned on disjointness through k save any
  fixed positive power. Then every positive integer m reaches 1 within
  exp(B m^D) steps for fixed B,D. Both surviving arms visit the fixed site 1
  by gamma k + O(sqrt(k log k)) except on inverse-log-power conditional mass.
  The assumed saving is open.
authors:
  - Codex research team (GPT-6, directed by Santiago Armstrong)
created: 2026-12-01
depends_on: [adjacent-rescue-forces-a-common-site-after-descent, both-surviving-arms-reach-small-values]
assumes: [leen-2026-brownian-collatz-orbits, wren-2026-fixed-valuation-syracuse-atoms]
certificates: [check_clock_transport.py]
evidence: [check_clock_transport.json]
tags: [convergence, shortcut, stopping-time, coalescence, first-passage]
---

# A power saving on adjacent survivors limits every individual stopping time

Use the positive shortcut $T(2v)=v$, $T(2v+1)=3v+2$, including the cycle $1,2$. Let $M(x,y)$ be the least $\max(i,j)$ over all independent nonnegative clocks with $T^i(x)=T^j(y)$, and infinity if there is no meeting. Write $\tau(x)$ for the first clock at 1. Choose $n$ uniformly in the integer shell $I_k=[2^k,2^{k+1})$. Put $A_k=\{M(n,n+1)>k\}$, $r_k=\Pr(M(n,n+1)>12k\mid A_k)$ and $\gamma=(1-(\log_2 3)/2)^{-1}$.

Assume that for every sufficiently large dyadic $J$,
$$
 J^{-1}\sum_{J\le j<2J}r_j\le C J^{-\delta}
 \qquad\text{for some fixed }\delta>0.                                      \tag{1}
$$
There are $B,D,c,C'>0$ such that every positive integer satisfies $\tau(m)\le\exp(Bm^D)$, and
$$
 \Pr\big(\max(\tau(n),\tau(n+1))>\gamma k+C'\sqrt{k\log k}\mid A_k\big)
   = O((\log k)^{-c}).                                                      \tag{2}
$$
The common site in (2) is the same integer at every rank and for every pair. Each arm has its own arrival clock. The following finite-scale inequality also applies when (1) is unknown. Fix any $\delta>0$. There exist $1/2<\theta<1$ and positive constants $c_0,C_0,e,b,C$ such that for real $h$ sufficiently large define
$$
 L(h)=\max_{c_0(\log h)^\theta\le J\le C_0 h^\theta,\ J\text{ dyadic}}
             J^\delta\left(J^{-1}\sum_{J\le j<2J}r_j\right),
 \qquad F(h)=(1+L(h))(\log h)^{-e}.
$$
Uniformly for $h_0\le h\le\sqrt k$ and large $k$,
$$
 \Pr\big(\max(\tau(n),\tau(n+1))>\gamma k+C\sqrt{k\log k}\mid A_k\big)
      \le C\min(1,F(h)^b).                                                   \tag{F}
$$
The same bound applies to $r_k$ for large $k$. Thus data from any one suitable band of lower ranks control a fixed-site test at every sufficiently higher rank. If $\liminf_{h\to\infty}F(h)=0$, the guaranteed finite ranges of inputs reaching 1 proved below tend to infinity along a subsequence. For each fixed such $h$, (F) holds for every $k\ge h^2$, so $r_k\to0$ as well. The factor $J^\delta$ on the unknown true miss fractions prevents this inequality from closing by itself. The constants are existential and may depend on the chosen $\delta$ and the cited analytic inputs.

## Following one physical representative down the ranks

Write $X_r(x)=\lfloor 2^{r+x}\rfloor$ for real rank $r$ and $0\le x<1$, measured with Lebesgue probability. Fix
$$
 \max(3/4,(1+\delta)/(1+2\delta))<\omega<1 .
$$
There are fixed $\epsilon>0$, $1/2<\theta<\omega$ for which each sufficiently large real $r$ admits an integer $S$ and a deterministic real $u=r-S+(\log_2 3)\lfloor S/2\rfloor$ in $[r^\theta/3,4r^\theta]$ such that, except on $O(r^{-\epsilon})$ of $x$, the paths of $X_r(x)$ and $X_u(x)$ meet at clocks respectively bounded by
$$
 (S+Cr^\omega,\ Cr^\omega).                                                \tag{3}
$$
Keeping the two bounds separately preserves the descent clock upon iteration.

Here are the details from the [adjacent release graph and its probability bounds](../adjacent-rescue-forces-a-common-site-after-descent/README.md). Set $k_0=\lfloor r\rfloor$, $K=\lfloor k_0^\theta\rfloor$ and take the release time in the middle half of the interval $[\gamma(k_0-2K),\gamma(k_0-K)]$. The choices of $\theta$ and the small row-width exponent in equations (2)–(4) of that proof make all three error terms $O(k_0^{-\epsilon})$ under (1) with $H=k_0^\omega$. Without (1) the same errors are at most $C k_0^{-\epsilon}(1+L_{k_0})$, with $L_{k_0}$ the maximum of $J^\delta$ times the dyadic mean over $K/8\le J\le 8K$. Indeed the sole term using (1) is linear in $K^{-1}\sum_{K/3\le j\le4K}r_j$; the bounded dyadic cover bounds this last average by $C K^{-\delta}L_{k_0}$. Use the single seed $v=X_r(x)$ as its own anchor. At time $S$ its actual state lies in the graph, except for the release exception. Every horizontal or vertical edge meets by $40K$ outside the true edge failure. After the synchronous advance $l=\lfloor K/8\rfloor$, contracting equal endpoints leaves $N$ edges with different endpoints. Every vertex of that contracted graph is at $M$-distance at most $40KN$ from every other vertex. The Markov term in (4) bounds the event $40KN>H$ at the stated power cost.

These estimates hold on the real octave: its log-uniform seed density is dominated by a constant times the sum of the uniform laws of ranks $k_0,k_0+1$. The middle-half interval is contained in each integer rank's admissible time range for all large $k_0$ and has comparable length. The two choices of $K$ at these adjacent ranks differ by at most one. Equivalently use the common $K$ throughout: all height bands in the graph proof allow the bounded shift, and sum the same adjacent failures over $K/3\le j\le4K$. The parity, single-seed and count-of-edges estimates apply separately to the two octaves. Averaging over $S$ selects one deterministic time for the whole real octave.

With $q=3^{\lfloor S/2\rfloor}/2^S<1$, the central row begins at $V=\lfloor qv\rfloor$. The desired $X_u(x)=\lfloor q 2^{r+x}\rfloor$ equals $V$ or $V+1$, both included physical vertices. Apply the diameter bound to it and the release state, then prepend $S+l$ and $l$ on the two respective arms. Since $l\le Cr^\omega$, this gives (3).

Choose an integer top rank $k$. For any $g_0\le g\le k/2$, iterate (3) down to the first rank $u\le g/3$, always using the same real coordinate $x$. All ranks before the last exceed $g/3$ and each sufficiently large rank is cut by at least a factor of two. The total exceptional measure is $O(g^{-\epsilon})$. The sum of the $r^\omega$ terms is $O(k^\omega)$. If $x_0,x_1$ meet at clocks $(a,b)$ and $x_1,x_2$ meet at $(c,d)$, then $x_0,x_2$ meet at
$$
 (a+\max(0,c-b),\ d+\max(0,b-c)).
$$
Both coordinates therefore add in their respective directions along the chain. Since $S=\gamma(r-u)+O(1)$ at each individual step, the total witness bounds for $X_k(x)$ and $X_u(x)$ are
$$
 (\gamma(k-u)+O(k^\omega),\ O(k^\omega)).                                \tag{4}
$$

In particular, take an ordinary anchor $n\in I_k$ and any integer width $1\le W\le 2^{k-g}$. The **mean fraction missing a best single site** in $[n,n+W)$ by $\gamma k+O(k^\omega)$ is $O(g^{-\epsilon})$, uniformly in $W,g$. To see this, give the anchor an independent uniform fractional part $\xi\in[0,1)$. For offset $h<W$ read the coordinate $x=\log_2(n+h+\xi)-k$. Crossing the end of the large shell costs at most $W/2^k$. Within the shell this measure is bounded by a constant times Lebesgue measure in $x$. Outside an anchor exception of probability $O((W+1)2^{u-k}+W/2^k)$, every offset has the same lower readout $v=\lfloor 2^{u-k}(n+h+\xi)\rfloor$, by counting the lower cell boundaries. In this case every offset satisfying (4) reaches the single site $T^{\lceil C k^\omega\rceil}(v)$ by $\gamma k+O(k^\omega)$: advance its lower witness clock up to the indicated iterate. Integrate first over offsets and then over anchors. The best actual site in a window can only increase this capture. As $u\le g/3$, both shell and cell-boundary errors are $O(2^{-g/2})$. Without (1), multiply the $O(g^{-\epsilon})$ bound by $1+$ the maximum of the weighted means over the relevant dyadic $J$. Every such $J$ lies between constant multiples of $g^\theta$ and $k^\theta$, since all pre-release ranks lie in $[g/3,k]$.

## Fixing the site at 1

We give the positive fraction of quick paths needed in windows of relative width $k^{-a}$. The basin of 1 has positive natural density $p$. Existence follows from Leen's lemma Densities (b) applied to the set entering 1; positivity follows from Wren's uniform predecessor floor at 1. Thus the full-shell fraction in that basin tends to $p$. Fix a sufficiently large constant $R_0$. The ordinary first-cut estimate underlying [the two-arm result](../both-surviving-arms-reach-small-values/README.md) puts first visits to $[1,R_0]$ by $\gamma k+O(\sqrt{k\log k})$ outside an ordinary exceptional fraction less than $p/8$. Of these small sites, each belonging to the basin of 1 reaches it within one fixed additional time, the maximum over a finite set. The same first-cut estimate at $R=k$ puts the first entrance to $[1,k]$ at $\gamma k+O(\sqrt{k\log k})$ outside $O(k^{-c_1})$ mass. Thus the full shell has probability at least $p/2$ of a first $k$-cut site $E_k$ satisfying $\tau(E_k)\le k$, for large $k$. The $k$-cut always precedes or coincides with the $R_0$-cut on those paths.

For clarity, this lower bound on the fraction of favorable sites transfers **uniformly** to every interval $I=[n,n+W)$ with $n\in I_k$ and $2^k/k^a\le W\le 2^k$ for some fixed $a>0$. For $G_k=\{y\le k:\tau(y)\le k\}$, the test $E_k\in G_k$ is invariant above $k$, and each positive member enters $[1,k]$. In [Leen's proof of the lemma Densities, part (b)](../../../../sources/leen-2026-brownian-collatz-orbits.md), the zero-frequency error is uniform over these indicator tests: on every real odd octave of lower endpoint $Y$, the difference from the limiting probability for this particular test is $O((\log Y)^{-c_2})$ when $Y^{1/(1001/1000)}\ge k$. This follows by summing the geometric sequence of source differences from $\log Y$ upward as in that proof. For each integer $P\in[2^k,3\cdot2^k]$, decompose $[1,P)$ into real octaves down to the first of size $O(2^{k/2})$. Discard states divisible by $2^{\lceil k/4\rceil}$ at cost $O(2^{3k/4})$. Within the remaining fixed valuation groups the odd parts occupy real odd octaves with lower endpoint $\gg2^{k/4}$; the initial halvings preserve the tested site. The favorable prefix count is consequently $(P-1)p_k+O(2^k k^{-c_2})$ for one and the same limiting $p_k$. The bound for the full shell gives $p_k\ge p/2-o(1)$. Subtracting the two prefix counts for $I$ gives a favorable fraction at least $p/3$ if $a<c_2$. The ordinary fraction failing to reach the $k$-cut by $6k$ is $O(k^{-c_1})$ on either shell covering $[2^k,3\cdot2^k)$, so its restriction to $I$ costs $O(k^{a-c_1})$. Taking $a$ smaller if necessary, a fixed fraction $p_0>0$ of every such interval reaches 1 by $7k$.

Use $W=\lceil2^k/k^a\rceil$ and $g=(a/2)\log_2 k$ in (4) and its window consequence. Except on $O((\log k)^{-\epsilon})$ of anchors, a single site captures more than a $1-p_0/2$ fraction of the offsets by $\gamma k+O(k^\omega)$. It must capture at least one of the paths visiting 1 by $7k$. From that site the first clock to 1 is at most $7k+1$, including the case where the witness has already reached the cycle. Every captured offset therefore visits 1 by $12k$ for large $k$, since $\gamma+7<12$. Average the actual missed fraction, including the exceptional anchors, and translate the single sampled offset back to the original shell at cost at most $W/2^k$. This proves
$$
 \Pr_{I_k}(\tau>12k)=O((\log k)^{-\epsilon}).                              \tag{5}
$$

Without (1), the same averaging yields the upper bound $C F(k)$ in (5), with $e=\epsilon$. The probability includes starts whose first-1 time is infinite. The constants $c_0,C_0$ in the definition of $L$ can be enlarged outward to cover every dyadic band used for (5) at any rank $j$ between $k/100$ and $k$. All these uses have $g=(a/2)\log_2 j$.

## Individual inputs and the surviving population

The [uniform predecessor lower bound](../../../../sources/wren-2026-fixed-valuation-syracuse-atoms.md), Theorem 1, gives at least $cX/m$ visitors to each $m$ coprime to 3 among the positive integers up to $X\ge m$. Fix $h$ large. If $m>2$ is coprime to 3 and $\tau(m)>h/2$ (including infinity), all its visitors have first-1 clock greater than $h/2$: the orbit of 1 never revisits $m$. Take $L_0=\lfloor h/25\rfloor$ and $X=2^{L_0}$. For $m\le X$ discard the first $2^{L_0/2}$ integers and the single endpoint $X$. On the remaining shells $j<L_0$ every visitor has $\tau>12j$. Weight the unconditional form of (5) by shell sizes. Every such $j$ is between $h/100$ and $h$ for large $h$, so
$$
 c/m\le C(2^{-L_0/2}+F(h))\le C'F(h).
$$
Consequently there is $\kappa>0$ such that *every* $m\le R=\lfloor\kappa/F(h)\rfloor$ reaches 1 by $h$. Indeed $R\ll(\log h)^e$, so these sites are below $X$. For $3\mid m$ strip its powers of two and take one odd shortcut step to a number coprime to 3 of size at most $(3m+1)/2$, adding $O(1+\log m)<h/2$ steps. Choose $\kappa$ small enough for both cases.

When $F(h)$ is bounded below the probability bound (F) follows by enlarging its constant. Otherwise $R\ge2$ and $R\asymp1/F(h)$. On the actual conditional population $A_k$, the [simultaneous first-cut estimate, equation (2)](../both-surviving-arms-reach-small-values/README.md) places each arm below or at $R$ by $\gamma k+O(\sqrt{k\log k})$ outside mass $O(R^{-b})$ for some $b>0$. Its range $2\le R\le k$ includes these cutoffs since $h\le\sqrt k$. Each remaining path reaches 1 within $h\le\sqrt k$ steps. This proves (F).

Under (1), $L(h)$ is bounded at all large $h$. The guaranteed range of timely inputs is then at least $c'(\log h)^e$. Taking $h=\exp(Bm^{1/e})$ with $B$ sufficiently large gives the claimed pointwise bound, including small inputs after increasing $B$. Taking $h=\sqrt k$ in (F) proves (2).

The argument supplies a necessary quantitative test for the original target. Summability of the raw adjacent $12k$ miss probabilities implies (1) with $\delta=1/2$ by the shell survival comparison in the release-graph result. A sequence of first-1 times exceeding $\exp(Bm^D)$ for every fixed pair of constants would therefore contradict that summability and every positive power in (1). No such sequence or positive exponent for $r_k$ is supplied here. For the controls $3x+d$ with $d=5,7,13,61$, opposite divisibility by $d$ forces permanent separation on a positive fraction of adjacent starts. Their versions of (1) fail.

The [finite certificate](check_clock_transport.py) checks the separate witness-clock composition and the use of a common lower vertex on all five maps. Across 7,680 deterministic start and map cases at ranks 16, 32, 64 and 128, the two local edges both met within the test budgets in 3,714 cases. In every such case the composed unequal-clock witness replayed to the same integer. The [receipt](check_clock_transport.json) lists the counts for each map and rank. The estimates about limiting probabilities use the mathematical arguments above. Novelty undetermined.
