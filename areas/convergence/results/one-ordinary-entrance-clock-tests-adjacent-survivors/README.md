---
id: one-ordinary-entrance-clock-tests-adjacent-survivors
kind: result
title: One ordinary entrance clock per start tests the adjacent survivor rate
status: written
claim: >
  For the positive shortcut map and each fixed 0<alpha<1, divide the
  rank-k shell by its first floor(k^alpha) variable bits. A one-arm
  statistic uses only the ordinary distribution of the first entrance
  clock per cell and tests one common site against every plausible
  landing integer at that clock. Its mean deficit at 6k saves a positive
  power exactly when the genuine conditional adjacent 12k miss does.
  Summability of these ordinary deficits suffices for summability of
  the raw adjacent misses. Decay of the deficit is open.
authors:
  - Codex research team (GPT-6, directed by Santiago Armstrong)
created: 2026-12-01
depends_on: [adjacent-savings-limit-individual-stopping-times, both-surviving-arms-reach-small-values, adjacent-rescue-forces-a-common-site-after-descent]
assumes: [leen-2026-brownian-collatz-orbits, leen-2026-synchronization-rates]
certificates: [check_ordinary_clock.py]
evidence: [check_ordinary_clock.json]
tags: [convergence, coalescence, first-passage, adjacent-orbits, shortcut]
---

# One ordinary entrance clock per start tests the adjacent survivor rate

## Statement

Use the positive shortcut map $T(2v)=v,\ T(2v+1)=3v+2$. Choose $n$ uniformly in $I_k=[2^k,2^{k+1})$ on the integers. The independent-clock meeting deadline $M$ for $n,n+1$ is the least $\max(i,j)$ with $T^i(n)=T^j(n+1)$, or infinity. Put $A_k=\{M>k\}$, $a_k=\Pr(A_k)\asymp k^{-1/2}$ and $r_k=\Pr(M>12k\mid A_k)$.

Fix $0<\alpha<1$, $m=\lfloor k^\alpha\rfloor$, $R=2^m$, $l=\lfloor m/3\rfloor$, $w=\lceil\log_2(2k)\rceil^2$. Divide $I_k$ into $R$ aligned cells of width $2^{k-m}$. For an **ordinary single start** uniform in cell $Q$, let $\mu_Q(t)$ be the law of its first entrance clock at or below $R$, with a cemetery on nonentry. The following finite test through an integer $k\le H\le12k$ only needs its histogram through $H-l$.

At cell left endpoint $x$ and each $k\le t\le H-l$, take the unique integer grade $a$, if available in $[0,t]$, with $2R/5\le qx<6R/5$, $q=3^a/2^t$. Form the consecutive set
$$
 J_Q(t)=[\lfloor qx\rfloor,\lfloor qx\rfloor+w]\cap(R/2,R]\cap\mathbb Z.
$$
For every $y\in J_Q(t)$ take its trace at inclusive clocks $l,\ldots,H-t$. Write $V_Q(t;H)$ for the intersection of those traces. An empty row, unavailable grade, missing clock or clock outside the specified range contributes the empty set. Define
$$
 d_{k,m}(H)=1-\frac{1}{R}\sum_Q \max_z
        \sum_t\mu_Q(t)\,\mathbf1_{\{z\in V_Q(t;H)\}}.                       \tag{1}
$$
Only one physical integer $z$ can be chosen per cell. The maximization is finite, as only visited sites can have positive weight. A counted clock represents *every* integer in its row, with its remaining time $H-t$. No adjacent sample or joint clock distribution enters (1).

For every fixed $D>0$ and all sufficiently large $k$,
$$
 \Pr(M>H)\le 2d_{k,m}(H)+O_{\alpha,D}(k^{-D}),\qquad
 \Pr(M>H\mid A_k)\le C(d_{k,m}(H)+O_{\alpha,D}(k^{-D}))^\eta              \tag{2}
$$
for an absolute $\eta>0$, uniformly in $H$ as above. Big-O terms inside a probability upper bound can be taken nonnegative. In particular a summable sequence of deficits at $6k$ suffices directly for summability of the ordinary adjacent $12k$ miss probabilities. A bound $d_{k,m}(6k)=O(k^{-1-\epsilon})$ would give $r_k=O(k^{-1/2-\epsilon})$.

Conversely, suppose that the mean of $r_j$ for $J\le j<2J$ is $O(J^{-\delta})$ over sufficiently large dyadic $J$, for some $\delta>0$. For every fixed
$$
 \max(3/4,(1+\delta)/(1+2\delta))<\nu<1
$$
the ordinary deficit at $H=\lceil\gamma k+k^\nu\rceil$ is $O(k^{-c})$ for some $c>0$, where $\gamma=(1-\tfrac12\log_2 3)^{-1}$. This implies the claimed equivalence at $6k$, since $\gamma<6$. The converse only gives an unspecified positive exponent. It does not give summability of the deficits.

## Proof

**Transferring a test with a retained cell.** For either $i=0,1$ put $v_i=n+i$. For every set $E$ of pairs (cell, positive integer), write $b_i=\Pr((Q(n),T^k(v_i))\in E)$. Uniformly when $m\le k/8$,
$$
 \Pr((Q(n),T^k(v_i))\in E\mid A_k)\le C b_i^\eta.                         \tag{3}
$$
Here is the modification of the [two-probe endpoint proof](../both-surviving-arms-reach-small-values/README.md). For $b_i\le1/k$ use $b_i/a_k\ll\sqrt{b_i}$ directly. In the other range keep that proof's two offsets $J<2^u$, with $u<k/4$, and the event $W_u$ of counted nonmerger through $u$. Extend the cell partition to adjoining integers. Outside the last $2^u+1$ integers of each cell, both probes and both original starts have the same tag. These strips have total ordinary mass $O(2^{u+m-k})$, so even after division by $a_k$ their contribution is exponentially small. This bound holds for the original $n$ for every choice of offsets.

For a uniform offset $0\le L<2^u$ use the shifted tag $Q(n+L)$. At each fixed $n+L$ in the interior of the shifted shell, the inverse interval of $2^u$ possible anchors sees exactly the fraction $\Pr(W_u)$, since $W_u$ depends only on their low $u$ bits. At the two shell ends the partial counts are at most the full period count. Thus the price of $W_u$ together with the tagged probe event is at most $\Pr(W_u)(b_i+O(2^{u-k}+2^{m-k}))$. The right-arm shift can cross a cell end or one shell endpoint, giving the last term. The tilted probes have the same polynomial likelihood costs as in the cited proof. The count ordering, label representation and three exceptional estimates there do not use the test $E$. The new exponential costs are absorbed for $b_i\ge1/k$. This proves (3), including null tests by the first case.

**Coverage of the candidate intervals.** For an ordinary arm let $y$ be its first site at or below $R$ and $t$ its clock. Except on $O_{\alpha,D}(k^{-D})$,
$$
 t=\gamma(k-m)+O_D(\sqrt{k\log k}),\qquad y\in J_Q(t)                     \tag{4}
$$
where the row calculation in (4) is understood without the horizon restriction. We detail the uniform error, since summability in (2) uses it. Apply the geometric first-entrance argument of the [release comparison](../adjacent-rescue-forces-a-common-site-after-descent/README.md) down through ranks $j$ to $\max(m,\lfloor7j/8\rfloor)$, starting at $k+1$. A stage starts in the octave at its current upper bound. In its first $j$ parity digits discard words with some centered odd-count prefix larger in absolute value than $C_D\sqrt{j\log k}$, or any consecutive block of $b=\lceil C_D\log k\rceil$ steps with multiplier $3^a/2^b>1/4$. Complete binary periods, a union over positions and the binomial tail give a discarded proportion $O_D(k^{-D-5})$ in each octave on increasing $C_D$. A good stage hits its next level $2^{j'}$ within $j$ clocks: otherwise its final log correction is $O(j/2^{j'})$, while its ideal loss is $j/\gamma+O_D(\sqrt{j\log k})>j-j'+2$ for large $k$. Total clocks are $O(k)$. At any one reached site and clock the original affine log correction before first entry is $O(k/2^j)$, and the original octave has ratio two against grade spacing three. The eligible sources have $O(1)$ grades, each in an interval of length $O(2^k k/2^j)$, including the integer endpoint cost. Thus the probability of first reaching any $s$ bad sites at that stage costs $O(k^2s/2^j)$ after summing the clocks. Charge only the first failed stage; the initial octave costs its ordinary fraction.

Along each residue class of pre-entry times modulo $b$, the physical height decreases at least twofold between successive indices of that stage. Its $b$-step correction is $O(b/2^{j'})$. All the heights in the class exceed $2^{j'}$, so the sum of their reciprocals is at most $2/2^{j'}$. Summing the $b$ classes and the decreasing integer ranks shows that the full log correction to $\log_2(3^a n/2^t)$ at first entrance is $O_D(\log k/R)$. The centered count errors sum to $O_D(\sqrt{k\log k})$ by geometric decrease. The site lies in $(R/2,R]$. The cell width times its true multiplier is at most a constant. Consequently the grade is the one selected by the enlarged ratio-three interval, and $0\le y-\lfloor qx\rfloor\le C_D\log k\le w$ eventually. These observations give (4). The calculation also applies to any cutoff rank $j\asymp k^\lambda$, $0<\lambda<1$ fixed.

Choose a maximizing site for each cell. Except on the ordinary deficit plus the error of (4), the ordinary start visits its assigned site between $k$ and $H$. This event can be read from the cell and its state at time $k$. The translated right arm has the same ordinary bound with $O(2^{m-k})$ extra, accounting for changed cells and shell ends. If both arms visit the chosen site, they meet by $H$. A union bound proves the raw inequality and (3) gives the conditional one.

**One site after the entrance on all nearby paths.** With an ordinary high source, outside $O_\alpha(m^{-c_0})$ for some $c_0>0$, every integer within distance $w$ of its true landing $y$ has the same image as $y$ after $l$ steps. For detail, mark those $l$-bit residues having a failed counted merger by $l$ on any adjacent edge between $y-w$ and $y+w$. The [synchronization bound on complete periods](../../../../sources/leen-2026-synchronization-rates.md) gives residue fraction $O(w/\sqrt l)$. To apply this at a stopped site, first use the ordinary octave $[X,2X)$, $X=2^{m+\lceil m/32\rceil}$. Its uniform parity prefix of length $s_0=\lfloor m/4\rfloor$ reaches $R$ except on $O(2^{-c_1m})$: its mean ideal loss exceeds $m/32+2$ by a positive multiple of $m$, and before first entry the log correction is $O(m/R)$. For each first-entry word of length $s\le s_0$, write the initial integer as $2^s h+e$. The first-entry inequalities give one interval of $h$, and its terminal site is affine in $h$ with odd slope. Its count in the marked residues has discrepancy at most $2^l$. Summing the disjoint word counts costs $O(2^{s_0+l}/X)$. Transfer the first-$R$ marked-site probability from $[X,2X)$ to $I_k$ by the [ordinary first-passage density comparison](../../../../sources/leen-2026-brownian-collatz-orbits.md), lemma Densities (b). The event is invariant above $R$ and each member enters $[1,R]$. On odd octaves of lower endpoint $Y$ with $Y^{1/(1001/1000)}\ge R$, summing the lemma's zero-frequency errors along geometric log scales costs $O((\log Y)^{-c_2})$, uniformly over the marked set. Initial halvings preserve the test. Discard valuations above $m/100$ on the moderate octave and $k/4$ on the high octave at exponentially small cost; the remaining odd octaves satisfy the required range. Since $w=O_\alpha((\log m)^2)$, this proves the assertion.

Under the dyadic power premise use the [ordinary radial comparison, equation (4)](../adjacent-savings-limit-individual-stopping-times/README.md) with $\max(3/4,(1+\delta)/(1+2\delta))<\omega<\nu$ and $g=\min(m,k^\omega)/2$. It gives a deterministic real rank $u\le g/3$. Outside ordinary mass $O(g^{-e})$ a start and its lower readout $\lfloor2^{u-k}(n+\xi)\rfloor$, with independent uniform $0\le\xi<1$, meet at respective clocks at most $\gamma(k-u)+O(k^\omega)$ and $O(k^\omega)$. Except in $O(2^{u-m})$ of the cells the lower readout throughout a whole cell equals $v_Q=\lfloor2^{u-k}x\rfloor$, by counting the lower boundaries. Choose a fixed $L=\lceil Ck^\omega\rceil$ exceeding the lower witness clock. All good starts visit $Z_Q=T^L(v_Q)$ by $\gamma k+O(k^\omega)$. Each shortcut step at most doubles its positive input, hence $Z_Q\le2^{u+L+2}$. By the clock estimate (4) for cutoff rank $\lceil u+L+2\rceil\asymp k^\omega$, every visit to $Z_Q$ is after $\gamma k-O(k^\omega)$ off $O_D(k^{-D})$ of starts. Also $t+l\le\gamma k+O(\sqrt{k\log k})$ by (4). Advance all sites $Z_Q$ by one deterministic $L'=\lceil C'k^\omega\rceil$ with $C'$ sufficiently large. Each good visit now lies after $t+l$ and before $\gamma k+k^\nu$ for all sufficiently large $k$.

By (4) and the neighborhood synchronization just proved, every candidate in the row has the physical state's image at burn $l$. Thus this one advanced $Z_Q$ is in $V_Q(t;H)$ for each good start. The ordinary deficit is at most the sum of the exceptions, a negative power of $k$ at each fixed $\alpha$. This proves the converse and supplies an explicit form of the sites witnessing it under the stated premise. No estimate for the unknown one-clock deficit itself follows unconditionally.

## Certificates

The [finite check](check_ordinary_clock.py) computes cell histograms, all row intersections and the best site using integer arithmetic. It checks the coverage-to-meeting implication on complete shells and samples larger shells with multiple ordinary starts per cell. The [receipt](check_ordinary_clock.json) separates the robust one-arm score from failures of the candidate intervals at these finite sizes. In the controls $3x+d$ for $d=5,7,13,61$ divisibility by $d$ persists along every shortcut path. One common site therefore cannot capture two physical starts on opposite sides of that invariant. The analytic synchronization and transport inputs above concern $d=1$. Novelty undetermined.

On the complete positive shell $k=12,m=6$, the robust test certified none of 4,096 ordinary starts by $6k$, even though only five actual adjacent pairs missed by $12k$. Requiring every site in a row is costly at this scale. At $k=1024,m=128$, all 48 positive-map records in four sampled cells received a certified site by $6k$. Each of the four controls gave zero certified hits in its 48 records at this rank. The site maximizations in these large samples use the sampled histograms. Those counts do not estimate the population deficit in (1).
