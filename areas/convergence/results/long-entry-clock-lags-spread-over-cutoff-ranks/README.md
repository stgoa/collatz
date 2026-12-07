---
id: long-entry-clock-lags-spread-over-cutoff-ranks
kind: result
title: A late adjacent miss spreads its entry-clock differences over many cutoff ranks
status: written
claim: >
  On genuine early survivors of positive shortcut 3x+1, except for a power-small
  absolute conditional mass, any pair missing through 12k spends at most a
  power-small fraction of the cutoff ranks between k/16 and k/8 in any
  one lag interval of radius k^(1/4-epsilon). The interval can be selected
  after observing the whole pair. On all survivors the same occupancy bound
  holds in the long-lag range around sqrt(k). This gives polynomially many
  distinguishable physical landing ratios on retained late misses and leaves
  the frequency of the late misses open.
authors:
  - Codex research team (GPT-6, directed by Santiago Armstrong)
created: 2026-12-01
depends_on: [short-first-entry-clock-lags-force-adjacent-meetings, common-clock-restart-before-adjacent-descent, surviving-adjacent-orbits-visit-one-prescribed-target]
assumes: [bugeaud-2022-two-logarithms, leen-2026-brownian-collatz-orbits]
evidence: [explore_lag_occupation.py, explore_lag_occupation.json]
tags: [convergence, first-passage, shortcut, adjacent-orbits, conditioning]
---

# A late adjacent miss spreads its entry-clock differences over many cutoff ranks

## Statement

Use the positive shortcut $T(2v)=v$, $T(2v+1)=3v+2$. Draw $n$ uniformly from the integers in $[2^k,2^{k+1})$. Let $M$ be the least inclusive deadline at which the traces of $n,n+1$ intersect at independent clocks, allowing infinity. Write $P_A$ for conditioning on $A=\{M>k\}$. For integer $m$, let $t_i(m)$ be the first clock with $T^{t_i(m)}(n+i)\le2^m$. Define the signed lag $\Delta_m=t_1(m)-t_0(m)$ only when both clocks are at most $12k$.

Let $I$ be the integers in $[k/16,k/8]$. Fix $0<\epsilon<1/8$, set $w=k^{1/4-\epsilon}$, $H_-=k^{1/2-\epsilon}$ and $H_+=k^{1/2+\epsilon}$. For each actual pair put
$$
 L(d)=|I|^{-1}\#\{m\in I:\Delta_m\text{ defined},\ |\Delta_m-d|\le w\}.
$$
There exist $\delta,C>0$ depending on $\epsilon$ such that
$$
 P_A\{\sup_{2H_-\le |d|\le 2H_+}L(d)>k^{-\delta}\}\le Ck^{-\delta},
 \qquad
 P_A\{M>12k,\ \sup_{d\in\mathbb R} L(d)>k^{-\delta}\}\le Ck^{-\delta}.    \tag{1}
$$
The supremum permits a different center for every pair, chosen with its entire trajectory available. Except for the same order of absolute probability, all the clocks in $I$ are available. Hence a retained late miss needs at least $k^\delta$ lag intervals of this radius to cover its cutoff ranks. The probability in (1) is normalized by early survival only. The result gives no bound for the proportion of exceptional pairs within an unknown smaller missed population.

## Proof

**Root and charts.** Partition $I$ into 256 consecutive integer blocks of equal length up to one. In any block $J$ with largest rank $m_0$, its length is $O(k)$ and at least a fixed positive multiple of $k$, and its span is at most $m_0/200+1$. We prove the occupation bound in each block; a finite union bounds the occupation proportion on $I$. We use the [short-lag theorem](../short-first-entry-clock-lags-force-adjacent-meetings/README.md). At any designated initial rank $m\in I$, orient the two paths by their earlier first entry, of value $y\in(2^{m-1},2^m]$, and let $h=|\Delta_m|$. Apart from $O(k^{-c_0})$ in the actual law $P_A$, the later first site is
$$
 x=\lfloor 3^a2^{-h}y\rfloor+d_0,\quad
 a\in\{\lfloor h\log_3 2\rfloor,\lfloor h\log_3 2\rfloor+1\},
 \qquad |d_0|\le C\log k.                                              \tag{2}
$$
The same result bounds the actual probability of any marked set of low $l\le m/2$ bits of either designated first site by $C(v^\theta+m^{-c_0})$ when the uniform residue fraction is $v$, for some fixed $\theta>0$. Use it before choosing the orientation, paying for both possibilities. We will mark a union over all allowed $h,a,d_0$. In this pricing the surrogate starts at time 0 from $y$ and at relative time $h$ from $x$. For actual successful charts these are the true integer starts and clocks.

**Predictable first entries.** Fix one chart with $H_-\le h\le3H_+$. Set $R=2^m$ and $l=\lfloor m/3\rfloor$. Work under a uniformly random $l$-bit residue of $y$; its positive representatives in $(R/2,R]$ all give $x\in[R/8,4R]$ for large $k$. At every global relative time $t\ge h$, the first $t$ low bits of $y$ determine the parity histories of both arms so far. Given these bits, either arm's next $s$ parities are fair independent bits as long as $t+s\le l$. Indeed at its own origin the second arm has odd slope $3^a$ in the quotient after fixing the first $h$ bits. Each stepped parity map retains an odd slope in the next binary quotient. This is a marginal assertion for each arm, with no independence between the arms.

For an arm at its own local time $j$ let $o_j$ count its odd steps and put $S_j=3^{o_j}2^{-j}$. For a lower cutoff $r=2^{m'}$ from $J$, define its proxy entry as the first time $RS_j\le r$, in global relative coordinates (add $h$ for the second arm). This is a stopping time on the low-bit filtration. Uniformly over all the subsequent cutoffs in $J$ below $m$, both proxies and the actual first clocks differ by at most $s=C_D\lceil\log k\rceil$ and all are below $l-4s$, outside a set of residue fraction $O_D(k^{-D})$ for every fixed $D$. Here the assertion covers all actual integer representatives of each retained residue. To verify it, write each physical value as $S_j v+B_j$ from its origin $v\in[R/8,4R]$. For any sufficiently small fixed $0<\alpha<1$, the affine recursion $B_{j+1}=(3^{e_j}B_j+e_j)/2$ with fair bits has bounded $\alpha$-moment at every deterministic local $j$. This follows by subadditivity and $(1+3^\alpha)/2^{1+\alpha}<1$. A union bound makes all $B_j$ up to $l$ at most one quarter the smallest tested cutoff, outside exponentially small mass. Conditional on initial $h$ bits, this applies to the second arm through its available $l-h$ steps.

Every length-$s$ word on either available path has multiplier at most $1/128$ except with $O_D(k^{-D})$ probability by Hoeffding and a union bound. Sandwich both the proxy and the actual first entry between the first local crossings of $RS_j\le 8r$ and $RS_j\le r/8$. The first times for these two barriers differ by at most $s$ once the first is at least $s$ clocks before the horizon. Both loose barriers have been crossed well before $l-5s$ with exponentially high probability: at local time $\lfloor m/4\rfloor$ the mean logarithmic decrease is $(1-\tfrac12\log_2 3)m/4$, whereas the whole testing span is at most $m/200+1$ bits. Apply a binomial deviation at this deterministic time, and use $h=o(m)$. This proves the uniform comparison. When an origin is already below the loose barrier its first clock is zero, with the same bound.

**One trial and its repetition.** Choose distinct levels $m=m_0>m_1>\cdots>m_p$ in one block $J$ with adjacent gaps greater than $12H_+$. First suppose their actual lags are all within $2w$ of the initial signed lag, with $H_-\le h\le3H_+$. Orient by the initial earlier entry. At each of the $p$ lower cutoffs the same arm enters first, since $2w<h$. For the fixed chart write $\sigma$ for the earlier arm's proxy entry there. The other proxy must then fall in
$$
 [\sigma+h-2w-2s,\ \sigma+h+2w+2s].
$$
On retained paths $\sigma\ge h$ because even repeated halvings need at least $m_0-m_1$ clocks to cross the first rank gap for the proxy. At time $\sigma+j$, a first proxy crossing of the other arm requires $RS_{\sigma+j-h}\in(r/2,r]$: one shortcut multiplier is at least $1/2$. Given the low bits at $\sigma$, the other arm's odd count increment in the next $j$ positions is binomial $(j,1/2)$. At most two integer counts put the endpoint in this factor-two interval. Truncate the trial at $l$; if a required time exceeds the horizon it cannot qualify. The conditional chance of any allowable later crossing is bounded by
$$
 C(w+s+1)/\sqrt h\le C_\epsilon k^{-\epsilon/2}.                       \tag{3}
$$
The last inequality uses $h\ge H_-$ and $s=O_D(\log k)$. Each trial decides success or failure by $\min(l,\sigma+h+2w+2s)$, after discarding a missing earlier proxy. The successive earlier proxy times differ by at least the respective rank drops minus one, because one multiplier cannot drop by more than a factor of two. Thus the next earlier crossing comes after the preceding trial's decision, and iteration of (3) bounds the uniform low-bit fraction for all $p$ successes by $(C_\epsilon k^{-\epsilon/2})^p$. The comparison failure already discarded is charged once per chart. The inclusion used here is one-sided: the proxy tests can accept additional histories.

There are $O(H_+\log k)$ charts (2). Choose $p$ fixed so $p\epsilon/2>2$, and $D$ large. Mark their entire union under the uniform $l$-bit law **before** transferring to the physical first site. The marked fraction is $O_\epsilon(k^{-c_1})$ for some $c_1>0$. The first-site estimate and the two choices of orientation therefore give $O_\epsilon(k^{-c_2})$ under $P_A$, uniformly over all such tuples of cutoffs. The same proof also covers $h$ between $H_-$ and $3H_+$ when subsequent true lags are in intervals of radius $O(w)$ about their initial lag.

**Sampling cutoff ranks.** Draw $p+1$ ranks uniformly and independently from $J$, independently of the trajectories, then sort them. The chance of any two being within $12H_+$ is $O_p(H_+/|J|)$. On a fixed pair, the chance that all the ranks fall in its maximizing long-lag interval is $L_*^{p+1}$, where $L_*$ is the first supremum in (1) computed on this block. In that case the initial absolute lag lies in $[H_-,3H_+]$ and all the other signed lags differ from it by at most $2w$. The previous deterministic-tuple estimate shows that $E_A L_*^{p+1}=O_\epsilon(k^{-c_3})$. Markov's inequality with a smaller positive exponent on all 256 blocks gives the first bound in (1).

At an individual rank the short-lag theorem gives $P_A(M>12k,|\Delta_m|\le3H_-)=O_\epsilon(k^{-c_4})$. Averaging over $I$ and applying Markov controls the mass of these small lags on each retained late miss. For the other end, the [common-clock estimate](../common-clock-restart-before-adjacent-descent/README.md), equation (3) and its geometric stage proof, gives a simultaneous height error $O_D(\sqrt{k\log k})$ through first entrance at a polynomial threshold, except on $O_D(k^{-D})$ under $P_A$. At the first crossing the overshoot costs at most one bit. Consequently all first clocks in $I$ occur at $\gamma(k-m)+O_D(\sqrt{k\log k})$, where $\gamma=(1-\tfrac12\log_2 3)^{-1}$. All are below $12k$, and no lag above $H_+$ occurs for large $k$ on this event. Together these estimates prove the second bound.

## A shorter interval of ranks

At a fixed $m\in[k/16,k/8]$, take every lower integer rank $m-r$ for $0\le r\le\lfloor\sqrt k\rfloor$. For each of the two true first sites at $m$, inspect its next $s=\lceil 10\sqrt k\rceil$ parity bits. Under the uniform low-bit law their centered odd-count partial sums have maximum absolute value at most $b k^{1/4}$ except on $C\exp(-cb^2)$, by maximal Hoeffding. The offset recursion from the proof bounds all affine intercepts by $2^{m/4}$ except on exponentially small mass. For every retained representative in $(2^{m-1},2^m]$, the first crossing clocks of all these lower levels, measured from that site, are $\gamma r+O(1+b k^{1/4})$. Indeed the maximum inequality bounds the ideal log height at every clock by its mean plus this error; at clock $s$ the mean decrease exceeds $2\sqrt k$, and at the first crossing the true overshoot is at most one bit. Before these crossings the intercept bound changes the logarithm by $o(1)$, since the physical threshold is at least $2^{m-\sqrt k}$. Levels reached at time zero obey the same estimate. The marked low-bit transfer and the availability of the initial clocks give, for every fixed $b\ge1$ as $k\to\infty$,
$$
 P_A\left(\max_{0\le r\le\sqrt k}|\Delta_{m-r}-\Delta_m|>C(1+b k^{1/4})\right)
 \le C e^{-c b^2}+O(k^{-c}),                                           \tag{4}
$$
counting a missing clock as a failure. Constants are independent of the chosen comparable rank, with large-$k$ onset allowed to depend on $b$.

This local upper scale occurs on a positive population with a genuine long lag. The [prescribed-target result](../surviving-adjacent-orbits-visit-one-prescribed-target/README.md) gives conditional probability bounded below that both first visit 1 within $C_0\sqrt k$ of $\gamma k$, with unequal first times differing by at least $\sqrt k$. The short-lag proof, equation (3), gives physical equality at a common global clock by $\min_i t_i(m)+x\sqrt m+\lfloor m/4\rfloor+O(1)$ on $|\Delta_m|\le x\sqrt m$, apart from mass $C x^\theta+o(1)$. Its deadline precedes both first visits by a positive multiple of $k$ on the height estimate above. Such equality would force the first visits to coincide. Taking $x>0$ sufficiently small preserves a fixed positive mass with $|\Delta_m|\ge c\sqrt k$. The upper bound $|\Delta_m|\le C_1\sqrt k$ costs arbitrarily little by taking $C_1$ large: the [uniform-topology first-passage law](../../../../sources/leen-2026-brownian-collatz-orbits.md) bounds the ordinary centered clock at this comparable threshold by $O_{\Pr}(\sqrt k)$. Its minimum is tight, so the cap is inactive with probability tending to one. A pre-$k$ entry here has exponentially small probability since at any $t\le k$ the physical value is at least $2^{k-t}3^{o_t}\ge 2^{o_k}$ and $o_k$ is binomial. The single-arm future-test comparison therefore transfers tightness to $P_A$. Finally take $b$ large in (4). On the resulting positive population the whole shorter rank interval has lag inside one $O(k^{1/4})$ band, and the original paths meet by $6k$. This short-interval conclusion concerns actual converging paths and does not assert a lower bound on the number of full misses.

## The corresponding landing ratios

On a retained late pair put $y_i(m)=T^{t_i(m)}(n+i)$. The product identity on each pre-entry path implies
$$
 y_1(m)/y_0(m)=(1+1/n)3^{a(m)}2^{-\Delta_m}\exp(O(k\,2^{-m})),
$$
where $a(m)$ is its signed odd-count difference. Indeed every prior odd departing value exceeds $2^m$. By the [two-logarithm separation bound](../../../../sources/bugeaud-2022-two-logarithms.md), two such multipliers with different lags and clocks at most $12k$ differ in relative size by at least $c k^{-B}$ for some absolute finite $B$. The factor $1+1/n$ is common at every cutoff. After a fixed increase of $B$, any one relative interval of width $k^{-B}$ contains physical ratios from at most one signed lag, at large $k$. By (1), even a family of $k^{\delta/2}$ such intervals selected for the particular pair covers at most $k^{-\delta/2}$ of its cutoff ranks.

This is a restriction on repeated visits to the same lag or landing ratio across a fixed positive fraction of all ranks between $k/16$ and $k/8$. It allows lags to vary by amounts $o(\sqrt k)$ across shorter spans. It supplies no pointwise rate for the true miss probability itself. The new probability estimate relies on positive-map first-site transfer and the short-lag theorem. On the four additive controls $3x+d$, $d=5,7,13,61$, opposite divisibility already forces permanent separation for some neighbors. Novelty undetermined.

The [stratified exploration](explore_lag_occupation.py) uses literal first occurrences, including the possibility of a cycle. At rank 4,096, 39 of 256 sampled adjacent pairs survived through that clock and all 39 met by the full deadline. On all 257 cutoffs, 23 surviving pairs had lag identically zero; one other pair attained 141 distinct signed lags. The six previously selected positive full misses are replayed separately. The first rank-96 witness had seven available cutoffs and five distinct signed lags from −615 through −604; the other rank-96 witness had no available pair of clocks in this rank interval by the deadline. The four additive controls retain their actual missed paths. None of these finite counts estimates the asymptotic power. [Generated receipt](explore_lag_occupation.json)
