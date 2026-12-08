---
id: least-gaussian-norm-on-an-orbit-has-a-tight-law
kind: result
title: The least Gaussian norm visited by a Collatz orbit has a tight distribution
status: written
claim: >
  Under the cited analytic first-landing and density estimates for the
  positive 3x+1 map, for every epsilon > 0 a finite set of odd
  sums of two squares coprime to three is visited by a set of starting
  integers of natural density greater than 1-epsilon. On each growing
  octave the least such norm has a limiting probability law, and its
  first shortcut clock differs in probability by a bounded amount from
  the first clock of the unrestricted orbit minimum. Its standardized
  clock converges to a standard normal independent of the least norm.
  The same laws hold for odd Gaussian-norm starts and their ternary units.
  For every epsilon > 0 the limiting mass missing all marks up to R is
  O_epsilon((log R)^(-1/6+epsilon)).
depends_on: [harmonic-descent-within-arbitrary-sets-of-odd-units, algebraic-norm-starts-sample-the-full-collatz-future, stopped-landing-measure-controls-adjacent-clocks]
assumes: [weaver-2026-uniform-first-landing-floor, leen-2026-brownian-collatz-orbits, matomaki-radziwill-short-interval-norms, weaver-2026-growing-synchronized-blocks, weaver-2026-first-landing-power-bounds]
authors:
  - OpenAI Codex research sessions (GPT-6, directed by Santiago Armstrong)
created: 2026-12-08
tags: [marked-orbits, gaussian-norms, first-passage, natural-density]
---

# The least Gaussian norm visited by a Collatz orbit has a tight distribution

## Statement

Let $T(n)=n/2$ for even $n$ and $(3n+1)/2$ for odd $n$. Let $G$ consist of the positive odd sums of two integer squares coprime to three. Write $m_G(n)$ for the least value in $G$ visited by the forward orbit of $n$, including $n$ itself. Take $m_G(n)=\infty$ if the orbit misses $G$.

For every $\epsilon>0$ there is a finite $M$ for which the starts that visit $G\cap[1,M]$ have natural density greater than $1-\epsilon$. In particular, for **every** function $f(n)\to\infty$, the proportion in $[X,2X)$ that visit a member of $G$ below $f(n)$ tends to one as $X\to\infty$. Both assertions use the written first-landing and density inputs below. No rate for choosing $M$ is asserted.

## Proof

**From moving marks to finite targets.**

Consider any fixed set $A$ of positive odd integers coprime to three. Define $m_A$ as above. Let $E_M=\{m_A\le M\}$, $d_M=d(E_M)$, $d_0=0$, and $d_\infty=\lim_{M\to\infty}d_M$. Each $E_M$ has a natural density by Leen's invariant-set theorem: membership is unchanged by an ordinary Collatz step above $M$, and every member reaches $[1,M]$. Because $E_M(2n)=E_M(n)$, its relative density on odd starts is also $d_M$. In particular the exact label $w$ has density $p_w=d_w-d_{w-1}$. [Leen, invariant-set theorem](../../../sources/leen-2026-brownian-collatz-orbits.md)

The following uniform estimate is the part that permits a moving upper threshold. For every integer $X\ge2$ and $M\ge0$,
$$
 \frac1X\#\{X\le n<2X:\ n\text{ odd},\ M<m_A(n)\le n\}
 \ \le\ C(d_\infty-d_M).                                      \tag{1}
$$
To prove it, embed each counted $n$ as $a=n$ when $3\nmid n$ and as $a=4n+1$ otherwise. The images are distinct odd units in $[1,R]$ for $R=8X+1$: the moved images lie above $4X$. The two odd starts $n$ and $4n+1$ have the same next odd state. In the moved case $n\notin A$, and the extra possible mark $4n+1$ is larger than the attained $m_A(n)\le n$. Thus $m_A(a)=m_A(n)$ in both cases.

Fix $Y\ge C_0R$. By Weaver's first-landing floor each image $a$ receives at least $cY/R$ odd sources in $(Y/4,Y]$ whose first odd visit to $[1,R]$ is $a$. The sets of sources are disjoint. Every earlier odd value is greater than $R$, so the least mark of each source is exactly $m_A(a)\in(M,2X]$. The proportion of these latter labels among odd sources tends to $d_{2X}-d_M$ when $M\le2X$. Taking $Y\to\infty$ at fixed $X,M$ gives (1), since $R/X$ is absolutely bounded. For $M>2X$ the left side is zero. This is Weaver's integer embedding from Corollary 16, with the extra check for the least mark, which can change at arbitrarily high marked sites. [Weaver, Theorem 14, equation (40), and Corollary 16](../../../sources/weaver-2026-uniform-first-landing-floor.md)

On large odd octaves $E_M\subseteq\{m_A(n)\le n\}$. The part of the latter event outside $E_M$ costs at most $O(d_\infty-d_M)$ by (1). The limiting relative odd-octave proportion of $\{m_A(n)\le n\}$ is therefore $d_\infty$. In particular, if this moving-threshold event has relative logarithmic density one on odd starts, then $d_M\uparrow1$. Indeed convergence on octaves gives the same relative natural density by dyadic summation and the same relative logarithmic density by partial summation.

For $A=G$ the required logarithmic density one follows from the marked-descent theorem, using its ordinary-start assertion with $f=0$. The complement has relative logarithmic density zero also on the odd integers. It follows that $d_M\uparrow1$ and $\sum_{w\in G}p_w=1$. On each growing octave $m_G$ converges in total variation to this discrete law, by pointwise convergence on a fixed finite set followed by its arbitrarily small tail. The statement for $f(n)\to\infty$ follows by first fixing $M$ and using $f(n)>M$ eventually. [Marked descent in logarithmic density](harmonic-descent-within-arbitrary-sets-of-odd-units/README.md)

**First clock of the least mark.**

Let $\tau_*(n)$ be the first shortcut time of the unrestricted minimum, and let $\tau_G(n)$ be the first shortcut time of $m_G(n)$, with value $\infty$ on failure. On $E_M$ the first shortcut entrance at $z\le M$ precedes or equals both times. From that entrance onward both target times depend only on $z$. Consequently $|\tau_G-\tau_*|\le B_M$ on $E_M$, where $B_M$ is the maximum of the absolute differences for the finitely many $z\le M$ in $E_M$ (zero if there are none). Thus the difference is bounded in probability on growing octaves, in unscaled shortcut steps.

Put $\lambda=\log(4/3)$, $\mu=2/\lambda$, and $\sigma^2=2(\log3)^2/\lambda^3$. For uniform $n\in[X,2X)$ and each $w\in G,\ s\in\mathbb R$,
$$
 \Pr\{m_G(n)=w,\ \tau_G(n)\le\mu\log X+s\sigma\sqrt{\log X}\}
 \ \longrightarrow\ p_w\Phi(s),                                \tag{2}
$$
where $\Phi$ is the standard normal distribution function. Indeed $\{m_G=w\}$ is invariant above $w$ and every member enters $[1,w]$. Leen's invariant-set clock theorem applies to that entry, whose distance in shortcut time from the first visit to $w$ is bounded on this cell. An asymptotic on $[1,X]$ gives the octave law by subtraction. Replacing $\log n$ by $\log X$ in the normalization changes the standardized boundary by $o(1)$. Summation using $\sum p_w=1$ gives a standard normal clock independent of the limiting norm. [Leen, invariant-set and terminal-data theorems](../../../sources/leen-2026-brownian-collatz-orbits.md)

The same least-value distribution, bounded-in-probability clock difference and joint law (2) hold under uniform sampling from the **odd sums of two squares** in the octave or from $G$ in the octave. For fixed $M$, through shortcut time $t=\lceil(\log\log X)^9\rceil$ every state is at least $X/2^t>M$. All tests just used on $E_M$, including both clocks, therefore depend only on $T^t(n)$ and $t$ when centered at $\log X$. The norm sampling theorem, with the odd and ternary-unit restrictions justified in the marked-descent node, compares these endpoint laws to ordinary starts in total variation. Transfer the fixed-$M$ tests, then let $M\to\infty$. [Norm sampling](algebraic-norm-starts-sample-the-full-collatz-future/README.md)

**A quantitative tail for the least Gaussian mark.**

Let $G$ be the odd sums of two squares coprime to three. Write $T_G(R)=1-d\{m_G\le R\}$, and use $S$ for the shortcut map in this subsection. For every $\epsilon>0$,

$$
 T_G(R)\ll_\epsilon (\log R)^{-1/6+\epsilon}. \tag{3}
$$

Thus the limiting least-mark law has a finite moment of $\log(2+m_G)$ of each order $0<s<1/6$. The estimate uses the written marked-descent, synchronization and stopped-landing estimates. The implicit constants are not numerically evaluated here.

Put $K=\log R$, $t=\lceil K^{1/3}\rceil$ and $A=G\cap[\sqrt R,R]$. Call $m\in A$ bad if its orbit makes no marked drop by a factor strictly exceeding $2^{t+2}$ within the ordinary deadline in the marked-descent theorem. By its one-drop estimate the bad marks have total reciprocal weight $O(t)$. There are $\gg K$ complete dyadic octaves $[Z,2Z)$ in $[\sqrt R,R]$, so one contains at most $O(t Z/K)$ bad marks; here $1/m\ge1/(2Z)$. Fix this $Z$. [Marked descent, equation (1)](harmonic-descent-within-arbitrary-sets-of-odd-units/README.md)

Set $H=\lfloor K^b\rfloor$, where $b$ is a sufficiently large fixed constant. Apart from $O(Z/K)$ integer anchors $n\in[Z,2Z)$, there are at least $cH/\sqrt K$ members of $G$ in $(n,n+H]$. To see this, write the count as $A_1-A_2-A_9+A_{18}$, where $A_d$ counts all Gaussian norms in $(n/d,(n+H)/d]$. By Matomäki and Radziwiłł's Theorem 1.4 the four main terms are $C_{\mathbb Q(i)}(H/d)\delta_{\mathbb Q(i)}(Z/d)$. For fixed $d$ the density-product ratio to $\delta_{\mathbb Q(i)}(Z)$ tends to one (Mertens' estimate over a fixed multiplicative interval), and $\delta_{\mathbb Q(i)}(Z)\asymp K^{-1/2}$. The signed main term has positive limiting coefficient $1-1/2-1/9+1/18=4/9$. Choose a fixed tolerance small enough relative to that coefficient and the field constant. For each of the four counts the exceptional fraction is $O((H/\sqrt K)^{-\eta})$ with fixed $\eta>0$. Passing to $\lfloor n/d\rfloor$ costs at most two boundary integers per count and each rounded anchor has at most $d$ preimages. For a bound stated in real-anchor measure, moving the anchor by less than one changes the count by at most two. A bad integer anchor therefore gives a whole exceptional unit interval at half the fixed tolerance once $H/\sqrt K$ is large. The boundary of the anchor range costs $O(1)$ intervals. Taking $(b-1/2)\eta>1$ gives the asserted bound. [Matomäki and Radziwiłł, Theorem 1.4](../../../sources/matomaki-radziwill-short-interval-norms.md)

Outside a further fraction $O((1+\log H)^4/\sqrt t+2^t/Z)$ of all anchors, every $n,\ldots,n+H$ has the same shortcut state and odd-departure count at time $t$, by Weaver's growing-block Theorem 1 and equation (18). Discard the last $H$ anchors to keep every neighbor below $2Z$. If any neighbor $m\in G$ is a good mark, it visits some $v\in A$ with $v<m/2^{t+2}<Z/2^t$. Until time $t$ every shortcut state from $m$ is at least $Z/2^t$. The visit is therefore on the common future and $n$ visits $G\cap[1,R]$. Consequently every remaining anchor that never visits this target set has at least $cH/\sqrt K$ bad marked neighbors. Each bad mark can be paired with at most $H$ anchors. The fraction of the entire octave that never visits the target set is consequently

$$
 O\!\left(\frac{t}{\sqrt K}+\frac{(1+\log H)^4}{\sqrt t}
              +K^{-1}+\frac{H+2^t}{Z}\right)
 \ll K^{-1/6}(1+\log K)^4 . \tag{4}
$$

[Weaver, growing-block Theorem 1 and the integer-interval error](../../../sources/weaver-2026-growing-synchronized-blocks.md)

Use cutoff $r=2Z$. For an odd source above $r$, nonentry below $r$ has probability $O(r^{-\eta_0})$ for an absolute $\eta_0>0$, uniformly in high source octaves. When entry occurs, its first shortcut site lies in $(Z,2Z]$. Its proportion of bad sites as measured under uniform integers is bounded by (4) plus $O(1/Z)$ for the switched endpoint. Failing to visit $G\cap[1,R]$ requires either nonentry at $r$ or such a bad landing. The stopped-landing estimate (1) bounds this probability on arbitrarily high odd source octaves by

$$
 C r^{-\eta_0}+C_q\!\left(K^{-1/6}(1+\log K)^4+Z^{-1}\right)^{1/q}
    +C_D(\log r)^{-D},\qquad q>1.
$$

Here $Z\ge\sqrt R$. Pass to the source limit at fixed $R$; the density on odd octaves equals the ordinary density since the target event is preserved by doubling. Take $D=1$ and then a fixed $q>1$ sufficiently close to one to get (3). The logarithmic moments follow by tail integration. [Stopped-landing estimate, equation (1)](stopped-landing-measure-controls-adjacent-clocks/README.md) [Weaver, first-landing Theorem 1](../../../sources/weaver-2026-first-landing-power-bounds.md)

## Remarks

**Which labels can obstruct convergence.** For each $w\in G$, $p_w>0$ if and only if the forward orbit of $w$ visits no smaller member of $G$. In this case $p_w\ge c_1/w$ with an absolute $c_1>0$. Indeed a smaller subsequent mark rules out $w$ as the least mark of every orbit that visits it. In the opposite case every incoming odd source whose first odd landing at or below $w$ equals $w$ has least mark $w$. The lower floor (40) at cutoff $w$, followed by the fixed-label density limit, proves the inequality.

Every forward component contains an odd unit $u$ by stripping powers of two and, if necessary, taking one odd step. The same floor at $u$ gives its predecessors positive lower density. Since $d_M\to1$, some predecessor of $u$ visits a mark, whose least visited mark $w$ belongs to this component. Its subsequent orbit visits no smaller mark. A component missing 1 thus contributes an atom $w>1$ of mass at least $c_1/w$.

For a precise sufficient test, write $T(R)=\sum_{w>R}p_w$. Suppose each $w\in G$ with $1<w\le R_0$ has a smaller mark downstream. If also $T(R)<c_1/(R+1)$ for every integer $R\ge R_0$, there can be no remaining positive atom above 1, by applying the inequality at $R=w-1$. The estimates proved here establish $T(R)\to0$ without that rate.

Escape alone has a weaker sufficient test. An unbounded, nonrepeating positive orbit eventually stays above each $R$. For all sufficiently large $R$ let $u$ be the odd state immediately after its last odd state at most $R$. Then $R<u\le(3R+1)/2$ and $u$ is coprime to three. Every source whose first odd landing at or below $u$ equals $u$ misses $G\cap[1,R]$ throughout its orbit. The same landing count gives $T(R)\ge c_2/R$ for all such $R$. Thus $\liminf_{R\to\infty}R T(R)=0$ would rule out escape. A bounded orbit in the positive integers is eventually periodic, so other cycles require their own exclusion.

As a control, for $3x+5$ both 1 and 5 are fixed on the odd clock and are Gaussian norms. Distinct convergent labels on this control are compatible with a law supported on multiple marks.

The fact that $1\in G$ alone gives only the contribution $d(\operatorname{Pred}(1))$. For $A=\{1\}$, both $d_\infty$ and the density of $\{m_A(n)\le n\}$ are exactly this undetermined density. The input about visits to Gaussian norms is what supplies total mass one in the argument. A fixed finite list may still miss a positive fraction of starts, and the theorem leaves open whether any individual orbit avoids all the marks. The first-landing and Brownian inputs apply to the positive $3x+1$ map; no transfer of those estimates to the $3x+d$ control maps is used.

Novelty beyond the comparison with the cited results is undetermined.

## History

On 2026-12-08 we added the explicit inverse-logarithmic exponent in (3). Equations (3) and (4) quantify the earlier conclusion that the missed mass tends to zero. The cited passage and synchronization estimates are external analytic inputs.
