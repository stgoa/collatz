---
id: a-fixed-clock-selects-one-meeting-site-per-leading-cell
kind: result
title: One prescribed clock selects a meeting site from leading digits alone
status: written
claim: >
  For positive shortcut 3x+1 in binary rank k, any power saving for the
  conditional adjacent 12k miss is equivalent to a power saving for one
  ordinary start failing to visit a prescribed site during a specified
  time interval. For each fixed 0<alpha<1 the site uses only the top
  floor(k^alpha) variable bits, one deterministic clock, and one fixed
  iterate. Under the premise it captures both actual early survivors.
  Unconditionally, a positive ordinary capture occurs somewhere in every
  sufficiently large tower of a fixed number of successively squared ranks.
authors:
  - Codex research team (GPT-6, directed by Santiago Armstrong)
created: 2026-12-01
depends_on: [one-rank-tests-higher-adjacent-orbit-meetings, adjacent-rescue-forces-a-common-site-after-descent, both-surviving-arms-reach-small-values]
assumes: [leen-2026-synchronization-rates, leen-2026-brownian-collatz-orbits, lau-2026-positive-density]
evidence: [explore_fixed_cell_clock.py, explore_fixed_cell_clock.json]
tags: [convergence-criterion, coalescence, cutoff, shortcut]
---

# One prescribed clock selects a meeting site from leading digits alone

Take the positive shortcut $T(2v)=v$, $T(2v+1)=3v+2$, continued through 1. Let $n$ be uniform on the integer octave $I_k=[2^k,2^{k+1})$. Let $M$ be the least $\max(i,j)$ at which $T^i(n)=T^j(n+1)$, with infinity allowed. Put $A_k=\{M>k\}$ and $r_k=P(M>12k\mid A_k)$.

Fix $0<\alpha<1$. Set $m=\lfloor k^\alpha\rfloor$, $R=2^m$, $\lambda=\log_2 3$ and $\gamma=(1-\lambda/2)^{-1}$. Retain the leading $m$ bits after the initial 1, equivalently the cell's left endpoint $n_*=2^{k-m}\lfloor n/2^{k-m}\rfloor$. Define
$$
 h=\lfloor\gamma(k-m)\rfloor,\quad L=\lceil k/\log_2(k+2)\rceil,
 \qquad D_k=\lfloor\gamma k+2L\rfloor.
$$
There is exactly one integer $a$ for which $2R/5\le 3^a n_*2^{-h}<6R/5$. Put $p=\lfloor3^a n_*2^{-h}\rfloor$ and prescribe the physical site $Z=T^L(p)$ for that whole cell. Form the **ordinary one-arm** statistic
$$
 b_k=P_{n\in I_k}\{\ T^t(n)\ne Z\text{ for every integer } k\le t\le D_k\ \}.
$$
The existence of any positive power saving for $b_k$ is equivalent to the existence of any positive power saving for $r_k$, with possible loss of exponent. Under either premise, off $O(k^{-c})$ conditional mass given $A_k$, both actual adjacent orbits visit this **same** $Z$ within their respective clock intervals $[k,D_k]$. This holds at every fixed $\alpha$, and a saving at any one such width suffices. The value $h$ is prescribed for every cell and uses neither observed entrance clock. Neither saving is established here.

There is also a direct estimate in the ordinary law, with no premise or exponent loss:
$$
 P(M>D_k)\le 2b_k+O(2^{m-k}).                                          \tag{1}
$$
Thus $\sum_k b_k<\infty$ suffices for summability of the ordinary adjacent $12k$ misses. In particular $b_k=O(k^{-1-\xi})$ for any $\xi>0$ gives $r_k=O(k^{-1/2-\xi})$.

There is a version giving an integer $R/2<p\le R$ in the native landing octave for every cell. With unrounded center $z=3^a n_*2^{-h}$, replace $h$ by $h-1$ if $z>R$, by $h+1$ if $\lfloor z\rfloor\le R/2$, and otherwise keep $h$. Recompute the unique grade on the original ratio-three interval. In the first case the new center is $2z/3$, and in the second $3z/2$, both strictly inside the requested octave with fixed proportional margin at large ranks. All assertions hold with this deterministic adjustment too.

## Moving an ordinary start down in rank

Assume $r_j=O(j^{-\delta})$ for some $\delta>0$. Fix $c_0>0$ with $c_0<\delta$ and $\alpha(1+c_0)<1$. Choose
$$
 \max\{1/2,1/(1+2\delta),1/(1+c_0)\}<\theta<1,
 \qquad (1+\theta)/2<\omega<1.
$$
For $x$ uniform on $[0,1)$ write $V_r(x)=\lfloor 2^{r+x}\rfloor$. For every sufficiently large real $r$ there is an integer $S$ independent of $x$ such that $u=r-S+\lambda\lfloor S/2\rfloor$ lies between $r^\theta/3$ and $4r^\theta$, and off $O(r^{-e})$ of $x$ the true paths of $V_r(x),V_u(x)$ meet at clocks at most $S+Cr^\omega$ and $Cr^\omega$ respectively, for a fixed $e>0$.

We recall the ordinary release argument used in the parallel individual-stopping-time comparison (draft 177). Put $K=\lfloor r^\theta\rfloor$ and average $S$ over the middle half of $[\gamma(r-2K),\gamma(r-K)]$. The [common-site graph, equations (2)–(4)](../adjacent-rescue-forces-a-common-site-after-descent/README.md) uses actual release sites and the integer rows around $3^a V_r/2^S$. The true state at $S$ lies in this graph off a power error. Outside another power error each edge meets by $40K$; after the common burn $\ell=\lfloor K/8\rfloor$, its expected number of remaining unequal edges is $O(r^\eta\sqrt{r\log r/K})$, with $\eta>0$ arbitrarily small. The estimates apply on this real octave by domination by the two surrounding integer octaves, with bounded endpoint and $K$ shifts. Its middle-half time interval has comparable length inside both admissible intervals. The true edge error is $O(r^\eta\sqrt{r\log r/K}\,K^{-\delta})$, and the chance the remaining graph diameter exceeds $r^\omega$ is $O(r^\eta\sqrt{rK\log r}/r^\omega)$. The parameter inequalities make both power-small. Choose one $S$ with this bound after averaging. For the central grade $a=\lfloor S/2\rfloor$, the site $V_u(x)$ is either $\lfloor3^a2^{-S}V_r(x)\rfloor$ or its successor, since $3^a2^{-S}<1$. Both are in the central row. Its comparison to the actual release site after the burn, with $S+\ell$ steps already used on the source and $\ell$ on the central site, proves the two stated clocks.

From rank $k$ iterate with the same $x$ until the first rank $s\le m^{1+c_0}$. The preceding rank was larger, so $s\ge m^{\theta(1+c_0)}/3>8m$ for all large $k$. The ranks at least halve at each step. The sum of exceptional measures is $O(m^{-e'})$ and the sum of error clocks is $O(k^\omega)$. For successive meeting witnesses $(a,b)$ and $(c,d)$ on a common middle orbit, the endpoint clocks can be chosen as $(a+(c-b)_+,d+(b-c)_+)$. Thus the large elapsed source clocks add only on the source side. Let $S_0$ be the sum of the selected release times and $a_0$ the sum of their integer central grades. Then
$$
 2^{s-k}=3^{a_0}2^{-S_0},\qquad S_0=\gamma(k-s)+O(\log k).
$$
The error counts at most a constant per choice of release. The large and small paths meet by clocks respectively bounded by $\gamma(k-s)+O(k^\omega)$ and $O(k^\omega)$. This intermediate rank and these choices enter only the proof.

## Returning to the prescribed rank and clock

Write $v=V_s(x)$, $n=V_k(x)$ and keep the **original** $n_*$. In rank-$s$ coordinates the left endpoint is the real number $w=2^{s-k}n_*$, and the cell width is exactly $2^{s-m}$. Thus $w-1<v<w+2^{s-m}$. Every such cell has $x$-probability $O(2^{-m})$.

Use the [one-rank graph and its first-entrance estimate](../one-rank-tests-higher-adjacent-orbit-meetings/README.md) on the ordinary rank-$s$ octave with target $R$. It has integer rows through all $t$ in $\gamma(s-m)\pm C\sqrt{s\log s}$. Their centers are $z_t=\lfloor3^{a(t)}2^{-t}w\rfloor$ with the unrounded center in $[2R/5,6R/5)$. Include $O(\log s)$ neighboring integers per row. The actual first-$R$ site from $v$ lies in its own row off a power-small exception. Indeed its time is in this interval and its total log correction is $O((\log s)/R)$, by the one-rank proof on the two surrounding integer octaves. Replacing $v$ by $w$ costs $O(1)$ after the multiplier of order $2^{m-s}$, including its possible one-unit discrete displacement. The true grade remains in the chosen ratio-three interval because the actual landing is in $(R/2,R]$.

At fixed $t$ the possible anchor grades cover at most two consecutive integers over the real octave. On each grade consecutive anchor centers have spacing at least $1/5$ before flooring, so any particular row site has probability $O(2^{-m})$. This bound uses the full cell law before selecting any actual entrance. Each horizontal edge lifts by a bounded common power of two to a chain of native adjacent edges entirely in $I_{m+1}$. The deterministic vertical arrows align at the common clock $t_* =\max t+\lfloor m/4\rfloor$. The graph proof now gives two costs. First, some native edge misses by $12(m+1)$ with probability at most
$$
 O\big((\log s)^{3/2}\sqrt{s/m}\ r_{m+1}\big)=O(m^{-\delta+c_0/2+o(1)}).
$$
Second, the expected number of horizontal edges still unequal after advancing their rows to $t_*$ is $O((\log s)^{3/2}\sqrt{s/m})$. This uses the counted synchronization upper bound on complete residues after $\lfloor m/4\rfloor$ steps, as in the linked proof. [Leen's synchronization rates](../../../../sources/leen-2026-synchronization-rates.md)

Since $s\le m^{1+c_0}$, Markov gives at most $m^{c_0}$ unequal edges off $O(m^{-c_0/2+o(1)})$. All remaining edges have genuine meeting distance $O(m)$ on the good graph, also after their common advance. Its diameter is $O(m^{1+c_0})$ by the meeting triangle inequality.

The particular row at $t=h-S_0$ is present since $t=\gamma(s-m)+O(\log k)$ and $s\gg k^\alpha$. More precisely $s\ge8m$ and $\log k=o(\sqrt{s\log s})$. Its center is exactly $p$ by the identity for $2^{s-k}$. The optional neighboring row at $t\pm1$ is also present. At the graph's common clock the source $v$ has spent $t_*$ steps and the site $p$ has spent $t_*-t$. Both are $O(s)$. The diameter therefore gives a witness for $v,p$ with both local clocks $O(m^{1+c_0})$. Compose this witness with the two earlier unequal clocks. The original $n$ and the final $p$ meet with clocks bounded respectively by $\gamma(k-s)+O(k^\omega+m^{1+c_0})$ and $O(k^\omega+m^{1+c_0})$.

The errors save a power of $k$ for the fixed $\alpha$. The final error clocks are $o(L)$. Advance the witness on both paths until the $p$ arm has taken exactly $L$ steps. The original source has now visited $Z$ by $D_k$. Passing from logarithmic $x$ to an ordinary uniform seed $n$ costs a bounded density factor, for instance by sampling $n+\xi$ with independent uniform fractional part. At every $t\le k$ the orbit starting at $n$ has height at least $2^{o_k(n)}$, where $o_k$ is its full $k$-step odd count. This follows from $T^t(n)\ge2^{k-t}3^{o_t(n)}$ and $o_k-o_t\le k-t$. Every $Z$ is at most $2^{m+L+2}=2^{o(k)}$. Thus any pre-$k$ visit has exponentially small ordinary mass by the full binomial parity period. This proves the ordinary bound for $b_k$.

## Keeping the leading cell under actual survivor conditioning

The [conditional single-arm domination](../both-surviving-arms-reach-small-values/README.md) also applies with the leading $m$-bit cell retained in the test. Here are the changes for $m\le k/8$. Let $b$ be the ordinary mass of any test on the cell and the specified time-$k$ endpoint. If $b\le1/k$, simple conditioning costs $O(\sqrt k b)$. In the other nontrivial range its proof compares the two source arms with two translated probes $n+J$ where $0\le J<2^u$ and $u<k/4$. An offset changing the original cell is possible only in its last $2^u$ positions, of total ordinary probability at most $2^{u+m-k}$. Discarding such source starts costs an exponentially small conditional probability regardless of the chosen offsets. The tag on the true right arm can be replaced by its own cell except for the last point of each cell.

For an independent uniform shift $J$ in the same range, hold the output $a=n+J$ fixed. The mark on $(\operatorname{cell}(a),T^k(a))$ is then fixed throughout its input interval. Away from the ends of the octave this interval is one full period for the original low-bit counted survival event $W_u$. Thus its probability and the marked output cost the same product used in the linked proof, with the same $O(2^{u-k})$ endpoint error. The tilted probes have the identical density bound and all the scalar coupling exceptions are unchanged. Consequently the tagged conditional mass is $O(b^\eta+e^{-c k})$ for absolute constants; the same conclusion holds for the neighboring source and its own cell. This argument records the leading-cell extension of that proof, also used in the parallel one-arm marked comparison.

Apply the tagged bound to the test that the future from the time-$k$ endpoint misses its own $Z$ through $D_k-k$. Both source arms have the same ordinary bound up to a one-site shell-end discrepancy, and their cell tags agree except at cell boundaries. Under $A_k$ both arms therefore visit the same physical $Z$ with the asserted power-small loss. Conversely this tagged implication applies whenever $b_k$ saves a power, with no assumption on smaller-rank misses. Since $D_k<12k$ at all large ranks, these two visits are a genuine meeting by the original deadline. This proves the converse. In the ordinary law, the two source-specific cell tags already agree except on $2^{m-k}$ of the octave. Each arm misses its own site's interval with probability at most $b_k+O(2^{-k})$ by shifting the octave by one point. A union bound proves (1). Summing, or dividing by $P(A_k)\asymp k^{-1/2}$ for the pointwise claim, gives the stated implications.

## Positive ordinary capture on a tower of ranks

There are absolute $d\ge2$ and $c>0$ such that for every sufficiently large integer $K$, put $k_i=K^{2^i}$ for $0\le i<d$. Some $i<j$ has ordinary capture probability $1-b_{k_j}\ge c$ at the exactly prescribed width $m=k_i=k_j^{2^{i-j}}$. This conclusion assumes no power saving. In particular, for at least one fixed $\alpha$ in the finite list $2^{-1},\ldots,2^{1-d}$ there is positive limsup capture along unbounded ranks. The conclusion also holds for the octave-adjusted rule.

For each $i$ put $g_i=2\lfloor\gamma k_i/2\rfloor$ and $W_i=2^{g_i}3^{-g_i/2}=2^{g_i/\gamma}$. Draw a single real $x$ uniformly in $[4/3,2)$ and use $y_i=\lfloor W_i x\rfloor$ for all $i$. Since $3/4<W_i/2^{k_i}\le1$, these seeds lie in their indicated octaves, and each law has a bounded density relative to its ordinary shell. For fixed $C>0$ each $y_i$ has probability at least $p>0$ of a first visit to 1 by $\gamma k_i+C\sqrt{k_i}$, uniformly at large ranks. Indeed the fixed-target Gaussian first-visit law has positive total mass for 1. Its bounded standardized time slab has positive natural density. Subtraction at the endpoints of $[4W_i/3,2W_i)$ puts positive mass in such a slab uniformly, since its length is comparable to its endpoints. One may take a smaller fixed slab and enlarge $C$ to cover the bounded changes of centering on each octave. [Fixed-target first-visit law](../../../../sources/leen-2026-brownian-collatz-orbits.md) · [Positive fixed-target density](../../../../sources/lau-2026-positive-density.md)

If $S$ of the indices have this timely visit, then $E[S(S-1)]\ge (dp)^2-d$. Choose $d$ sufficiently large. Some pair has a uniformly positive joint probability. We now compare such a pair with its actual canonical target, simultaneously excluding a negligible exceptional set for all the finitely many pairs.

For $i<j$, form $p$ from leading bits of the actual source $y_j$ at $m=k_i$. Even allowing the one-clock adjustment, write the clock as $h'=\lfloor\gamma(k_j-k_i)\rfloor+O(1)$ and its selected grade as $a$. The additive error in replacing the integer center by the unrounded value $3^a2^{-h'}W_j x$ is $O(1)$, since the discarded leading cell has width $2^{k_j-k_i}$ and the multiplier has order $2^{k_i-k_j}$. Hence
$$
 p=\lfloor 2^e3^f y_i\rfloor+c',\qquad
 e=g_j-g_i-h',\qquad f=a-(g_j-g_i)/2 .
$$
The clock floors bound $e$ absolutely. Comparing the real center with the height of $y_i$, both of order $2^{k_i}$, bounds the integer $f$ absolutely. Rounding then bounds the integer $c'$ absolutely. These finitely many possible maps need no independence from $y_i$.

For each fixed map in this family, the image and $y_i$ have $M$-distance $O(k_i)$ outside ordinary probability $O(k_i^{-1/2})$. To see this, multiply first by the positive powers of two and three, then divide by the negative powers with integer floor, and finally take the bounded unit steps. At each intermediate site the integer map from $y_i$ has bounded point multiplicity and lies in an octave comparable to $2^{k_i}$. Each unit edge therefore fails even counted agreement through $\lfloor k_i/4\rfloor$ with probability $O(k_i^{-1/2})$ by the complete residue comparison. The factor-two edge is an exact shortcut. For a factor-three edge $(v,3v)$ use the two deterministic identities $T(2v)=v$ and $T(2v+1)=3v+2$: the adjacent edge from $2v$ to $2v+1$ and two unit corrections from $3v+2$ to $3v$ give the same rate by the meeting triangle inequality. For division by two or three, correct to the nearest lower multiple with at most two further unit edges. Flooring after the successive integer divisions gives precisely the combined rational floor. Finite unions over these edges, the possible maps and the index pairs still cost $o_K(1)$.

Thus the lower seed's timely visit to 1 gives $p$ a visit to 1 by $O(k_i)$: after any meeting witness of cost $O(k_i)$ the shared site either still reaches 1 within the lower seed's known time or already lies on its terminal two-cycle. Since $k_i\le\sqrt{k_j}$, this puts $Z=T^{L_{k_j}}p$ on $\{1,2\}$ at all large $K$. The higher seed's own timely first visit ensures it sees either site during $[k_j,D_{k_j}]$. Its bounded density relative to the ordinary shell gives a positive lower bound there. The pair of indices may depend on $K$; the fixed-exponent subsequence follows by the finite pigeonhole principle. This result does not control the capture fraction at all ranks or transfer a positive lower fraction to the survivor-conditioned law.

## Finite checks and scope

The [exploration](explore_fixed_cell_clock.py) replays the global clock, the one-step adjustment, and independent-clock visits to the resulting shared site. Its four additive controls use $d=5,7,13,61$; opposite divisibility is preserved, so both arms in such a pair cannot visit any one target. The asymptotic equivalence uses specific positive $3x+1$ estimates and does not establish the required decay. [Generated receipt](explore_fixed_cell_clock.json)

Among 256 stratified rank-1,024 starts, 70 adjacent pairs survived to clock 1,024. With $m=32$ the fixed-clock site was missed by 197 ordinary left arms; 13 of the 70 surviving pairs both visited it by 5,140. With $m=181$ the corresponding counts were 245 ordinary misses and zero jointly visiting pairs. The interval-adjusted rule captured one such pair at $m=181$. These finite widths use $m=\lfloor\sqrt k\rfloor$ and $m=\lfloor k^{3/4}\rfloor$ respectively. They show that the explicit common-site test can be demanding even at accessible sample sizes.

A separate common-mantissa replay used 64 midpoint samples at ranks 8, 64 and 4,096. For the pair with native rank 64 and high rank 4,096, both first visits to 1 were timely on 21 samples; 19 of these high paths visited the actual canonical site in its interval. A sampled finite tower need not realize every timely joint event as a canonical capture.
