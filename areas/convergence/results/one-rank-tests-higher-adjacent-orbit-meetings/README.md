---
id: one-rank-tests-higher-adjacent-orbit-meetings
kind: result
title: One test rank per dyadic block suffices for a power saving on adjacent survivors
status: written
claim: >
  For positive shortcut 3x+1, a power saving on the actual conditional 12k
  miss at one rank in each sufficiently large dyadic block implies a power
  saving at every rank, even shortly after the usual descent time. An
  unconditional one-rank inequality also implies that the visit-to-5
  indicator changes across exponentially many adjacent starts in every
  large shell. The same crossing lower bound holds for each nonconstant
  invariant component coloring. No power saving on the actual misses is proved.
authors:
  - Codex research team (GPT-6, directed by Santiago Armstrong)
created: 2026-12-01
depends_on: [adjacent-rescue-forces-a-common-site-after-descent, finite-rank-windows-detect-orbit-boundaries, pure-tripling-replacement-for-adjacent-survivors]
assumes: [leen-2026-synchronization-rates, bugeaud-2022-two-logarithms]
certificates: [check_single_rank.py]
evidence: [check_single_rank.json]
tags: [convergence, coalescence, adjacent-orbits, shortcut, first-passage]
---

# One test rank per dyadic block suffices for a power saving on adjacent survivors

Use the positive shortcut $T(2x)=x$, $T(2x+1)=3x+2$, continued through 1. For two starts $M$ is the minimum of $\max(i,j)$ at a common value, allowing independent nonnegative clocks, or infinity. Draw $n$ uniformly from $I_k=[2^k,2^{k+1})\cap\mathbb N$. Put $A_k=\{M(n,n+1)>k\}$, $a_k=\Pr(A_k)$ and $r_k=\Pr(M(n,n+1)>12k\mid A_k)$. Write $\alpha=\log_2 3$ and $\gamma=(1-\alpha/2)^{-1}$.

## Statement

For every fixed $D>0$ there are constants $B_D,C_D$ such that, uniformly over all integer $B_D\log_2 k\le m\le k/8$ for large $k$,
$$
 r_k\le C_D k^{-D}+C_D(\log k)^{3/2}
       \left[\sqrt{k/m}\,r_{m+1}+\sqrt{m/k}\right].                     \tag{1}
$$
The only lower-rank miss probability used in (1) is at the single specified rank $m+1$. Suppose some fixed $\delta>0$ has the following property: each sufficiently large dyadic block $[J,2J)$ contains **one** $j$ with $r_j\le Cj^{-\delta}$. For every fixed
$$
 (1+\delta)/(1+2\delta)<\omega<1
$$
there is $c>0$ such that $\Pr(M(n,n+1)>\gamma k+k^\omega\mid A_k)=O(k^{-c})$ at **all** large ranks. In particular the premise implies global convergence by the [finite-rank criterion](../finite-rank-windows-detect-orbit-boundaries.md). The premise has not been proved. The [previous release-graph comparison](../adjacent-rescue-forces-a-common-site-after-descent/README.md) assumes a small mean on the dyadic block. Here the other ranks in each test block may all be uncontrolled.

Larger gaps between tests are allowed. It suffices even to have $r_{j_i}\le Cj_i^{-\delta}$ along an unbounded increasing sequence with $j_{i+1}\le C j_i^\lambda$ for fixed $1\le\lambda<1+2\delta$. The same conclusion holds for every $\omega<1$ satisfying $2\omega-1>\lambda/(1+2\delta)$.

There is also an absolute $\varepsilon>0$ such that for every nonconstant binary coloring $h$ constant on eventual-meeting components,
$$
 N_j(h)=\#\{v\in I_j:h(v)\ne h(v+1)\}>2^{\varepsilon j}
 \quad\hbox{at every sufficiently large }j.                              \tag{2}
$$
The onset can depend on $h$. The same lower bound holds **unconditionally on the actual positive map** for $h(v)={\bf1}_{\{v\text{ visits }5\}}$. Its colors genuinely differ, for instance at 5 and 8, and both these particular paths visit 1. At the explicit ranks $j=\lfloor2\log_2 q\rfloor$ for denominators of sufficiently large continued-fraction convergents to $\log_2 3$, the stronger bound $N_j(h)\ge c_h 2^{j/2}$ holds. Consequently, if at arbitrarily sparse unbounded ranks the number of adjacent $12j$ misses is at most $2^{\varepsilon j}$, all positive inputs reach 1: a boundary of the basin of 1 is a permanent miss and is included in that finite count. Neither such a sequence of ranks nor permanent separation is asserted.

## First entrances with a logarithmic integer error

Set $R=2^m$. For each original arm $v=n,n+1$ let $t$ be its first entrance clock into $[1,R]$, with site $y$. Except on conditional probability $O_D(k^{-D})$ both clocks belong to
$$
 \mathcal T=\{t: |t-\gamma(k-m)|\le C_D\sqrt{k\log k}\}.
$$
Writing $o$ for the number of odd departures up to that clock gives
$$
 y=2^{-t}3^o v\,2^E,\qquad 0\le R E\le C_D\log k.                      \tag{3}
$$
We give the uniformity down to $m=B_D\log_2 k$. Use the [geometric first-entrance argument](../adjacent-rescue-forces-a-common-site-after-descent/README.md), beginning at rank bound $k+1$ and lowering integer exponents $j$ successively to $j'=\max(m,\lfloor7j/8\rfloor)$. At a first $2^j$ entry the start lies in $(2^{j-1},2^j]$. Begin with the original octave, allowing its endpoints. At an unclipped stage use $j$ steps of a full $j$-bit parity word and mark any start with some prefix whose centered odd count exceeds $C_D\sqrt{j\log k}$ in absolute value. Also mark any start with a block of $b=\lceil C_D\log k\rceil$ consecutive departures whose multiplier $3^{o'}/2^b$ exceeds $1/4$. Use the same marks at the clipped stage. The fair-bit binomial bounds, union over $O(j)$ positions, and increased $C_D$ make the marked fraction $O_D(k^{-D-6})$ in the octave. The endpoint convention or replacing the full residue period by an octave of half its length costs at most a constant.

A successful stage enters $[1,2^{j'}]$ within $j$ steps. Indeed, if it stays above that cutoff, the positive logarithmic correction is $O(j/2^{j'})$, whereas its drift through $j$ steps subtracts $j/\gamma$ from its logarithmic height with fluctuation $O_D(\sqrt{j\log k})$. Since $1/\gamma>1/8$, increasing $B_D$ suffices even at the last stage. If already below a clipped cutoff no additional step is required. The geometric sum of stage lengths is $O(k)$. For any set of $s$ possible first $2^j$ sites attained by $Ck$ clocks, the original source price is $O(k^2s/2^j)$: at a specified site and clock the positive prelanding log correction is $O(k/2^j)$, so at most one odd count fits the source octave (its ratio is two, the grade spacing is three). The corresponding source interval has length $O(2^k k/2^j)$; summing over sites and clocks includes the integer endpoint cost since $j\le k+1$. Charge a first marked stage only. The initial octave costs its own raw marked fraction. The translated right source costs at most $2^{-k}$ extra. The [genuine survival comparison](../pure-tripling-replacement-for-adjacent-survivors.md) gives $a_k\asymp k^{-1/2}$. Thus all stage marks can be removed at the claimed conditional cost by increasing their exponent.

Within a successful stage partition its pre-entry times by their residue modulo $b$. Along each subsequence successive heights decrease at least by a factor two, since the $b$-step multiplier is at most $1/4$ and its log correction is $O(b/2^{j'})$. All pre-entry heights exceed $2^{j'}$. Their reciprocals therefore sum to at most $2b/2^{j'}$ in that stage. The integer targets are strictly decreasing, so summing this bound down to $m$ gives $R E=O_D(b)$. The centered odd-count prefix errors sum to $O_D(\sqrt{k\log k})$ by the geometric decrease of the ranks, also allowing a final clipped step. Applying the full logarithmic formula at the first $R$ site, whose logarithm is $m+O(1)$, proves the clock bound in (3).

## A path of candidates priced in one shell

Keep the left endpoint $x=2^{k-m}\lfloor n/2^{k-m}\rfloor$ of the source's leading-digit cell. Each of its $R$ possible values has conditional probability at most $C/R$. Indeed $A_k$ implies counted nonmerger through $k-m$, an event in the low $k-m$ bits alone with probability $O((k-m)^{-1/2})$. These bits are independent of the leading cell in the ordinary shell. Divide by $a_k$ and use $m\le k/8$.

At each integer $t\in\mathcal T$ choose the unique integer $s_t$ for which the unrounded value $q_t x=3^{s_t}2^{-t}x$ is in $[2R/5,6R/5)$. Put $z_t=\lfloor q_t x\rfloor$. The interval has ratio exactly three. Since $2R/5<R/2$ and $6R/5>R$, equation (3) and $0\le v-x\le2^{k-m}$ imply that at either actual entrance $s_t=o$ and $|y-z_t|\le C_D\log k$. Include the row of all integers $z_t+d$, $|d|\le b'=\lceil C'_D\log k\rceil$, with edges between successive integers. These enlarged rows stay positive. For each successive pair of times, $s_{t+1}-s_t=e$ belongs to $\{0,1\}$. Choose $p=z_t$ or $z_t+1$ of parity $e$. Then $T(p)$ lies within three units of $z_{t+1}$ by the two floor formulas and the odd additive $1/2$. Join $p$ in the earlier row to its literal image in the next. The graph connects both true entrance sites. The time interval and all rows are formed before the actual two entrance clocks are used.

For fixed $t,d$, each particular site $z_t+d$ has conditional probability at most $C/R$. Across the octave of possible $x$ there are at most two eligible grades $s_t$, and on each grade the unrounded values at successive cell positions have spacing $q_t2^{k-m}\ge1/5$. Thus each output has bounded multiplicity. To price a horizontal edge $u,u+1$, lift it by the common factor $2^e$ with $2^e u\in I_{m+1}$. Here $e$ is bounded absolutely, since $u$ lies between $2R/5-b'-1$ and $6R/5+b'$. For all large $k$ one can take $1\le e\le3$. The consecutive edge starts from $2^e u$ through $2^e(u+1)-1$ all lie **in that same shell**, because its upper endpoint is an integer multiple of $2^e$. Each lifted start, at fixed $t,d,e$ and position in that short string, still has the bound $C/R$. Descending $e$ steps recovers the two original ends.

There are $O_D(\sqrt k(\log k)^{3/2})$ horizontal edges counting all rows. With probability at least $1-C_D(\log k)^{3/2}\sqrt{k/m}\,r_{m+1}$, every lifted edge meets by $12(m+1)$ on its own two clocks, because its full-shell raw failure at the one native rank is $a_{m+1}r_{m+1}$. By the triangle inequality and common forward iteration, every original horizontal edge then has $M$-distance $O(m)$. For the triangle inequality, advance along the intermediate orbit from its earlier contact to its later one. Applying the same number of forward steps to both starts cannot increase $M$.

Advance the row at $t$ by $t_* -t$, with $t_*=\max\mathcal T+\lfloor m/4\rfloor$. All vertical links now identify the exact same physical state. Let $N$ count horizontal edges with different advanced endpoints. If all the lifted adjacent pairs through one short string agree synchronously after $\lfloor m/4\rfloor+e$ steps, the corresponding advanced original endpoints agree. On a full octave at rank $m+1$ the probability of failing even counted agreement by that clock is $O(m^{-1/2})$, by [Leen's synchronization theorem](../../../../sources/leen-2026-synchronization-rates.md) on its complete residue periods. Thus
$$
 \mathbb E(N\mid A_k)\le C_D (\log k)^{3/2}\sqrt{k/m}.                  \tag{4}
$$
All pricing uses the unselected leading-cell cap. No independence between a clock and its cell, or between distinct edges, is assumed. In the good graph, after equal endpoints are identified there are at most $N$ edges of cost $O(m)$ left. Its diameter in $M$ is $O(mN)$. Both original orbits are now at their own vertices at the same absolute clock $t_*$. For large $k$, $t_*<6k$. Markov's inequality using (4) for the remaining $6k$ gives (1).

At the earlier deadline $\gamma k+H$, take $H\ge C'_D\sqrt{k\log k}$ with a sufficiently large constant. For every $m$ in the stated range, $t_*\le\gamma k-(\gamma-1/4)m+C_D\sqrt{k\log k}\le\gamma k+H/2$. Thus (1) holds at the earlier deadline with its last term $\sqrt{m/k}$ replaced by $\sqrt{km}/H$. For the dyadic premise choose $1/(1+2\delta)<\theta<2\omega-1$ and select a good $m+1$ in a dyadic block at order $k^\theta$. The union cost and the Markov cost at $H=k^\omega$ each save a power. For the stated larger gaps choose $1/(1+2\delta)<\theta<(2\omega-1)/\lambda$ and the first good $j_i\ge k^\theta$. Then $m=j_i-1$ satisfies $k^\theta-1\le m\le Ck^{\lambda\theta}$; the lower bound pays the union cost and the upper bound pays the Markov cost.

## Crossing counts in every large shell

Write $Q_k(h)=N_k(h)/(2^k a_k)$. For an invariant coloring, a crossed pair lies in $A_k$. On such a pair, its colors are the colors of the two first $R$ sites. In the connected graph *before* the synchronous advance, each vertical link preserves color, so some horizontal edge crosses. Since doubling preserves color exactly, some lifted adjacent edge at rank $m+1$ also crosses. This gives the simpler inequality
$$
 Q_k(h)\le C_D k^{-D}+
 C_D(\log k)^{3/2}\sqrt{k/m}\,Q_{m+1}(h).                              \tag{5}
$$
For the visit-to-5 mark doubling also preserves color. All original arrows above 5 preserve it, and all row sites and pre-entrance sites are above 5. A color crossing outside $A_k$ would require an original visit to 5 by clock $k$ on at least one arm, or else any such common state has identical future visit labels. Its raw mass is exponentially small: a value through clock $k$ is at least $2^{o_k}$ with $o_k$ the total first-$k$ odd count, binomial on either complete residue period. Dividing by $a_k$ leaves (5) valid.

For (2), the rotation comparison in the [finite-window proof](../finite-rank-windows-detect-orbit-boundaries.md) gives a more direct quantitative bound. Doubling shows $N_i(h)\le N_j(h)$ for $i\le j$, since the lifted intervals share no edges. Set $i=j-3$, $N=N_j(h)$, and $F(x)=h(\lfloor2^{i+x}\rfloor)$ on the unit circle $0\le x<1$. The cited proof gives a positive lower bound $c_h$ for the mass of each color at every large rank, by lifting odd predecessors of one target in each color. For the actual visit mark use 5 and 85. The set where $F=1$ consists of at most $N+1$ arcs, counting the seam.

Let $S$ rotate by $\alpha=\log_2 3$ modulo one. The one-step comparison in that proof retains the actual bound $\|F\circ S-F\|_1\le C N/2^j$. In detail, for $z=2^{i+x}$ and $n=\lfloor z\rfloor$, compare $h(n)=h(2n)$ to $h(2n+1)=h(3n+2)$. From $3n+2$ take at most two adjacent steps to $\lfloor 3z\rfloor$. The rotated readout is $u=\lfloor3z/2^s\rfloor$, $s=1$ or $2$; it has the color of $2^s u$, at most three steps from $\lfloor 3z\rfloor$. Each edge used belongs to a shell of rank at most $j$ and at least $i$, and occurs for at most a bounded number of $n$. Each $n$-cell has length $O(2^{-i})$. All identities hold at these high sites for the visit mark too.

Take any reduced continued-fraction convergent $p/q$ of $\alpha$, and average $F$ over $q$ successive rotations. Starting at any $x$, these $q$ orbit points lie within $1/q$ of their corresponding points on a uniform $q$-grid, because $|\alpha-p/q|<1/q^2$. Thus their empirical mass on a single arc differs from its length by at most $C/q$, including the arc endpoints. The rotation average differs everywhere from $\int F$ by at most $C(N+1)/q$. Its $L^1$ distance to $F$ is at most $CqN/2^j$ by telescoping. Since $\|F-\int F\|_1\ge c_h$, it follows simultaneously for every such approximant that
$$
 N_j(h)+1\ \ge\ c'_h(1/q+q/2^j)^{-1}.                                   \tag{6}
$$
At the indicated ranks $2^j\asymp q^2$, this gives the square-root count. For all ranks choose consecutive convergent denominators $q_n\le2^{j/2}<q_{n+1}$. The [two-logarithm estimate](../../../../sources/bugeaud-2022-two-logarithms.md) gives $\|q_n\alpha\|_{\mathbb R/\mathbb Z}\ge c q_n^{-b}$ for an absolute $b$, while the convergent bound is less than $1/q_{n+1}$. Apply (6) to both denominators to obtain $N_j+1\ge c''_h\max(q_n,2^j/q_{n+1})\gg_h 2^{j/(b+1)}$. Every fixed $0<\varepsilon<1/(b+1)$ therefore works in (2).

The exponent in (2) is existential. The bound concerns the number of crossings out of $2^j$ starts; it permits an exponentially small crossing fraction. For the original additive controls $3x+d$, $d=5,7,13,61$, opposite divisibility by $d$ is preserved by their shortcut and gives a positive fraction of permanently disjoint neighbors. They fail the sparse finite premise. The [certificate](check_single_rank.py) checks the physical vertical links, one-shell lifts and common-clock propagation on literal finite paths. On the positive map it follows every required trajectory to 1 or 5 in thirteen consecutive shells. At rank 18 there are 16,986 visits-to-5 crossings among 262,144 adjacent starts. This finite count does not estimate the exponent in (2). [Receipt](check_single_rank.json)

Novelty undetermined relative to the wider literature. The graph comparison cited above permits an average over an interval of lower ranks, and the cited finite-window lower bound locates crossings somewhere in a long rank window. Both are used here with the single-shell lifting argument.
