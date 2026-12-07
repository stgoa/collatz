---
id: repeated-canonical-targets-on-genuine-survivor-towers
kind: result
title: Eventually meeting neighbors share targets prescribed at many lower ranks
status: written
claim: >
  For positive shortcut 3x+1 condition on genuine disjointness of adjacent
  traces through rank k. Given any fixed unbounded set of ranks, as k tends
  to infinity within it, the conditional mass of eventually meeting pairs
  jointly visiting fewer than q prescribed lower-rank targets tends to
  zero, for every fixed q. The native ranks belong to the same set and lie
  between any fixed minimum and sqrt(k). All visits occur in the original
  interval from k through the drift clock plus twice k/log2(k+2), with
  integer rounding specified below. With the fixed-target density inputs, a
  polynomial-cardinality menu from any unbounded set achieves fixed accuracy
  on every sufficiently large high rank. Different native ranks can select the
  same physical site. No rate or exclusion of permanently disjoint pairs follows.
authors:
  - Codex research team (GPT-6, directed by Santiago Armstrong)
created: 2026-12-01
depends_on: [both-surviving-arms-reach-small-values, surviving-adjacent-orbits-visit-one-prescribed-target]
assumes: [leen-2026-synchronization-rates, leen-2026-brownian-collatz-orbits, wren-2026-fixed-valuation-syracuse-atoms]
evidence: [explore_tower_targets.py, explore_tower_targets.json]
tags: [convergence, adjacent-orbits, coalescence, first-passage, shortcut]
---

# Eventually meeting neighbors share targets prescribed at many lower ranks

## Statement

Use the positive shortcut $T(2z)=z$, $T(2z+1)=3z+2$, continued through 1. Draw $n$ uniformly from the integers of $I_k=[2^k,2^{k+1})$. Let $M(x,y)$ be the least $t$ for which the two traces through $t$ share a site, at possibly different clocks, and set it to infinity if no such site exists. Write $M=M(n,n+1)$ and $A_k=\{M>k\}$.

Set $\gamma=(1-\log_2(3)/2)^{-1}$, $L_k=\lceil k/\log_2(k+2)\rceil$ and $D_k=\lfloor\gamma k+2L_k\rfloor$. For each native rank $m\le\sqrt k$, retain the leading cell endpoint $x=2^{k-m}\lfloor n/2^{k-m}\rfloor$. At the prescribed clock $h=\lfloor\gamma(k-m)\rfloor$, choose the unique integer $a$ with
$$
 2^{m+1}/5\le 3^a 2^{-h}x<6\cdot2^m/5.
$$
Use $p=\lfloor 3^a2^{-h}x\rfloor$ and $Z_{k,m}=T^{L_k}p$. Say that this rank succeeds if **both** actual source paths visit this one integer during $[k,D_k]$. Each arm uses its own clock. The target is fixed by the leading digits of $n$.

Let $\mathcal K$ be any fixed unbounded subset of the positive integer ranks. For integers $q,m_0\ge1$ let $N_k$ count successful ranks $m\in\mathcal K\cap[m_0,\sqrt k]$. Then
$$
 \lim_{k\to\infty,\ k\in\mathcal K}\Pr(M<\infty,\ N_k<q\mid A_k)=0.             \tag{1}
$$
Consequently $\Pr(N_k<q\mid A_k)=\Pr(M=\infty\mid A_k)+o(1)$. The same holds conditioned further on eventual meeting, in the sense that $N_k\to\infty$ in probability for each fixed $m_0$. The denominator for this last conditioning stays bounded below by the [prescribed-target result](../surviving-adjacent-orbits-visit-one-prescribed-target/README.md). One may take $\mathcal K$ to be all ranks, or an arbitrarily sparse fixed sequence. The statement supplies no uniform modulus as $\mathcal K,q,m_0$ vary.

There is also a finite-menu bound using the target-density inputs below. For any $0<\varepsilon<1/2$, $q,m_0\ge1$ and any unbounded set $S$ of available native ranks, one can fix a single list of at most
$$
 C\varepsilon^{-B}\bigl(q+\log(2/\varepsilon)\bigr)                        \tag{3a}
$$
distinct elements of $S$ greater than $m_0$, for absolute $B,C$. At **every** sufficiently large integer $k$, the conditional mass of finite meetings with fewer than $q$ jointly successful ranks in this fixed list is at most $\varepsilon$. Here $k$ need not belong to $S$. The final high-rank onset involves finite physical meeting times with no uniform numerical bound.

## Proof

**A common sampling measure.** If (1) fails, take an offending subsequence in $\mathcal K$, then thin it so that $k_{j+1}\ge k_j^2$ and $k_0\ge\max(32,m_0)$. Use a single real $\xi$ uniform on $[1/2,3]$ under a measure $Q$. Set
$$
 g_i=2\lfloor\gamma k_i/2\rfloor,\quad W_i=2^{g_i}3^{-g_i/2}=2^{g_i/\gamma},
 \qquad Y_i=\lfloor W_i\xi\rfloor .
$$
The ratio $W_i/2^{k_i}$ lies in $(3/4,1]$. The entire physical octave and its unit cells lie inside the support of $W_i\xi$. Conditioning $Q$ on $Y_j\in I_{k_j}$ gives the exact ordinary octave law at this index, and the conditioning event has probability bounded below absolutely. Write $\mu_j$ for the further conditioning on $A_{k_j}(Y_j)$. All histories below use the same $\xi$ while each high-rank pair has its own true $\mu_j$ law.

**What the leading digits can price.** Let $F_j(c)$ mean that $Y_j$ visits a specified site $c$ during $[k_j,\lfloor\gamma k_j+L_{k_j}/3\rfloor]$. It is a test on $T^{k_j}Y_j$. If $D$ is any event determined by $(Y_i)_{i<j}$, there are absolute $C,c_0,\eta>0$ such that for $j\ge1$
$$
 \mu_j(F_j(c)\cap D)\le C Q(F_j(c)\cap D)^\eta+C e^{-c_0 k_{j-1}},
 \qquad
 \mu_j(D)\le C Q(D)+C e^{-c_0 k_{j-1}}.                              \tag{2}
$$
Here $c_0$ is independent of the target. To see this take the first $b=2k_{j-1}\le k_j/8$ mantissa bits in the high octave. Each such cell corresponds to a $\xi$ interval of length $O(2^{-b})$. The cells touching any jump of $\lfloor W_i\xi\rfloor$, $i<j$, have total ordinary probability $O(2^{-b}\sum_{i<j}2^{k_i})=O(2^{-k_{j-1}})$. Include cells touching a jump at an endpoint. Everywhere else the tag fixes the entire history. Conditional mass of any union of tag cells is at most a constant times its ordinary mass: $A_k$ implies counted nonmerger through $k-b$, a low-bit event independent of the leading tag, of probability $O((k-b)^{-1/2})$, while $\Pr(A_k)\asymp k^{-1/2}$. Counted merger means equal state and equal accumulated odd count at the same clock. This argument remains uniform for arbitrarily fast growth of $k_j$. Ordinary probabilities on the high octave are at most a constant times the corresponding $Q$ probabilities.

For the first inequality use the [single-arm endpoint bound](../both-surviving-arms-reach-small-values/README.md), retaining the leading tag in the test. In its proof the two translated starts $n+J$ have $0\le J<2^u$, $u<k/4$. A change of tag costs at most the mass of the last $2^u$ integers per leading cell, exponentially small even after conditioning. For an independent uniform shift, fix the output $n+J$: its tag and its time-$k$ endpoint are now both fixed. Apart from the octave ends the eligible inputs cover a full period for counted survival through $u$. Thus the source-product estimate in that proof remains valid for the joint tag and endpoint; the tilted-shift density bounds and the merger estimates are the same. For an ordinary event of mass $v\le1/k$ direct conditioning already costs at most $C\sqrt k v\le C\sqrt v$. Together this gives $C v^\eta+Ce^{-c_0 k}$ for any tagged endpoint test, decreasing $\eta$ if necessary. Replacing $D$ by its tag approximation gives (2).

**Comparison of the actual integer targets.** For $i<j$, the target at $k=k_j,m=k_i$ has starting integer
$$
 p=\lfloor 2^e3^fY_i\rfloor+d,\qquad e=g_j-g_i-h,\qquad f=a-(g_j-g_i)/2,     \tag{3}
$$
with $|e|,|f|,|d|$ bounded absolutely. Indeed the multiplier $3^a2^{-h}$ is of order $2^{k_i-k_j}$. Replacing the high cell endpoint by $W_j\xi$ costs $O(1)$ after multiplication. The definition of $g_i$ bounds $e$, and both the resulting center and $Y_i$ are of order $2^{k_i}$, which bounds $f$ and then the rounding error $d$.

Outside a set $B_i$ depending only on $Y_i$ of $Q$-probability $O(k_i^{-1/2})$, **every** integer map in the resulting finite family has $M(Y_i,\lfloor2^e3^fY_i\rfloor+d)\le Ck_i$. For details, each unit edge misses counted merger by clock $\lfloor k_i/4\rfloor$ with ordinary probability $O(k_i^{-1/2})$ by the [complete-period synchronization bound](../../../../sources/leen-2026-synchronization-rates.md). Any intermediate floor of a fixed rational multiple plus bounded shift has bounded point multiplicity on comparable integer octaves, so the same estimate prices that edge. A factor of two has an exact one-step meeting. For multiplication by three connect $v$ and $3v$ via $2v,2v+1,3v+2$ and two unit steps, using $T(2v)=v$ and $T(2v+1)=3v+2$. For division correct to the nearest lower multiple by at most two unit steps and reverse the multiplicative edge. Multiply the numerator first, then successively divide by the denominator factors and finally shift; nested integer divisions implement the exact floor. The meeting distance obeys the triangle inequality: advance the earlier of the two contacts on their common middle orbit until its later contact clock. A finite union proves the claim even when the actual map is selected using $Y_j$. By (2), for $j>s$,
$$
 \mu_j\!\left(\bigcup_{s\le i<j}B_i\right)
 \le C\sum_{i\ge s} k_i^{-1/2}+C e^{-c_0k_{j-1}}.                    \tag{4}
$$

**A finite list of actual common sites.** Fix a cutoff $R$. By the [two-arm first-entrance estimate](../both-surviving-arms-reach-small-values/README.md), apart from conditional mass $e(R)+o_k(1)$ with $e(R)\to0$, both true first entries into $[1,R]$ have clocks $\gamma k+O(\sqrt{k\log k})$. If the two original paths ever meet, their futures after these entries still intersect. For each of the finitely many pairs of such entries with intersecting futures, choose one genuine common site $c$; the chosen finite contact clocks have a finite maximum depending on $R$. Thus on the retained finite-meeting population both paths visit one of a fixed finite set $S_R$ of sites within $[k,\lfloor\gamma k+L_k/3\rfloor]$ at all sufficiently large $k$. Call these events $G_j(c)$ at $k=k_j$. They imply $F_j(c)$.

If $G_j(c)$, $F_i(c)$ and $B_i^c$ all hold, use the actual $O(k_i)$ meeting of $p$ and $Y_i$. If its site precedes the specified visit to $c$ on the $Y_i$ orbit, then $p$ visits $c$ within $O(k_i)$. If its site follows that visit, it is at most $Ck_i$ steps down the forward path of $c$. In both cases $Z_{k_j,k_i}=T^{L_{k_j}}p$ is on the forward path of $c$, at a distance at most $L_{k_j}+Ck_i$ from it, since $k_i\le\sqrt{k_j}=o(L_{k_j})$. Each high arm can therefore reach $Z_{k_j,k_i}$ during $[k_j,D_{k_j}]$. This reasoning works for a common site in any component, even when its forward path never repeats.

**Counting first successes on the shared measure.** Fix $s$ and $q$. For each site $c$ let $D_j(c)$ be the event that fewer than $q$ of $F_i(c)$ occurred for $s\le i<j$. On every $\xi$, at most $q$ indices $j\ge s$ satisfy $F_j(c)\cap D_j(c)$. Consequently $\sum_{j\ge s}Q(F_j(c)\cap D_j(c))\le q$. Inequality (2) now gives $\mu_j(G_j(c)\cap D_j(c))\to0$ for each fixed $c$. Sum over $S_R$ and apply (4). On this subsequence the limsup conditional mass in (1) is bounded by $e(R)+C\sum_{i\ge s}k_i^{-1/2}$. Send $s$ and $R$ to infinity. This contradicts the choice of the offending subsequence and proves the all-rank statement.

### A fixed finite menu for all large high ranks

Choose a fixed integer $R\le C\varepsilon^{-B}$ sufficiently large that the two first-entry exceptions above cost at most $\varepsilon/4$ for large $k$. This is possible because their bound at a fixed cutoff is $C\exp(C\sqrt{\log R}) R^{-g\eta}$ for fixed $g,\eta>0$. Each $y\le R$ reaches an odd $u\le2R$ coprime to 3 in $O(1+\log R)$ steps: strip all powers of two, and if the remaining odd is divisible by 3, apply its odd shortcut and strip powers of two again.

For every such unit, the set $P_u$ of initial points that ever visit $u$ has natural density $d_u\ge c/R$. Existence is Leen's *Every target* corollary; the uniform floor is Wren's Theorem 1, using odd $u$ so that shortcut and ordinary visits agree. The latter source takes its joint Syracuse mixing estimate as an external input. [Density of a fixed target](../../../../sources/leen-2026-brownian-collatz-orbits.md) · [Uniform predecessor floor](../../../../sources/wren-2026-fixed-valuation-syracuse-atoms.md)

For an arbitrary native rank $m$ put $W(m)=2^{g(m)}3^{-g(m)/2}$, $g(m)=2\lfloor\gamma m/2\rfloor$, and let $f_m(u)=1_{P_u}(\lfloor W(m)\xi\rfloor)$. As $m\to\infty$, the average of $f_m(u)$ on every fixed real interval of positive length in $[1/2,3]$ tends to $d_u$ by subtracting cumulative counts at its endpoints. Approximation by finite unions of intervals gives the same limit on any fixed measurable set of positive $Q$-mass. In particular, on any unbounded native sequence, almost every $\xi$ samples $P_u$ infinitely often. Indeed a positive-mass set avoiding $P_u$ at all later ranks would contradict the interval approximation when tested on itself. This holds simultaneously for every fixed countable collection of units.

Select $N=\lceil C R(q+\log(2R/\varepsilon))\rceil$ native ranks in $S$. At each selection there are only finitely many atoms determined by the previous selected labels at all units $u\le2R$. Choose the next rank so large that on every positive-mass atom each unit has conditional chance at least $c/(2R)$ of being visited. Also require the ranks to grow at least by squaring and their inverse square roots to sum to less than a sufficiently small multiple of $\varepsilon$. For each unit the probability of fewer than $q$ successes in $N$ trials is at most $\exp(q-c'N/R)$: at each step the conditional mean of the factor $\exp(-f_m(u))$ is at most $1-c'/R$. A union over the at most $2R$ units makes the total exceptional $Q$-mass less than an arbitrarily small constant times $\varepsilon$ by enlarging $C$. Different units can be dependent.

One can specify sufficient spacing without finding those atoms. Leen's proof of the lemma *Densities*, part (b), at zero frequency gives ordinary cumulative counts $d_u X+O(X(\log X)^{-c_1})$ uniformly when $\log X\gg1+\log(2R)$. Indeed the test $P_u$ is invariant above $u$, and all its members enter $[1,u]$. Comparing two odd octave source logarithms in $[b,\alpha b]$ to the same intermediate threshold $\exp(b/\alpha)\ge u$, where the source has fixed $\alpha>1$, costs $O(b^{-c_1})$ uniformly in the test. Telescoping over the larger logarithms gives the same error to the limit. For an ordinary octave remove even factors $2^v$ first; $v> (\log_2 X)/4$ has exponentially small probability in $\log X$. Summing dyadic octaves down to $\sqrt X$ gives the cumulative bound after changing absolute constants. Thus for any interval of $\xi$, its unnormalized integral of $f_m(u)-d_u$ is $O(m^{-c_1})$. After the last selected rank $m'$, the weight $\exp(-\sum f_{m_i}(u))$ is piecewise constant in $[0,1]$ on $O(2^{m'})$ intervals by counting their floor boundaries. Multiplying its integral by the next factor therefore incurs an additive error at most $C2^{m'}m^{-c_1}$ beyond the ideal factor $1-(1-e^{-1})d_u$. Initialize the first rank sufficiently large, and take each next integer of $S$ above
$$
 \exp\bigl(C(m'+q+\log(2NR/\varepsilon))\bigr).
$$
Then the $N$ additive errors, even after multiplying by $e^q$ and summing over all units, cost at most $\varepsilon$ times any specified absolute constant. This gives an alternative selection rule, with existential constants. For an arbitrary sparse $S$ its next available element may lie arbitrarily far above the displayed threshold.

With this finite menu fixed, use $b=2\max m_i$ leading mantissa bits at any sufficiently large high rank $k$. The coarse-tag bound in (2) charges the exceptional native labels and the union of the low comparison failures (3) by $O(\varepsilon)$ under the true high survivor law. The ambiguous floor cells cost $O(2^{-\max m_i})$. Choose the constants in the preceding steps to make the sum at most $\varepsilon/2$. The comparisons (3) apply to these native-high pairs regardless of membership of $k$ in $S$.

On any retained finite-meeting high pair let $y,z\le R$ be its two first entries. The paths from $u=u(y)$ and $z$ meet at some pair of clocks bounded by $H_R$, a fixed finite maximum over all such intersecting pairs. There are also only finitely many native starts across the selected menu. Among those that ever visit the specified unit, the finite first-visit times have a finite maximum $H_{\rm menu}$. If a native sample visits $u$ and its comparison (3) succeeds, for all sufficiently large $k$ its prescribed target can be written $T^{L_k+d}u$ with $|d|\le H_{\rm menu}+C\max m_i$. This follows by aligning the $O(m_i)$ native meeting with the finite visit to $u$ on the same intermediate orbit, in either time order. Increasing $k$ puts $L_k+d>H_R$. Both low sites thus reach the target within $L_k+O_{R,\mathrm{menu}}(1)$ steps. Their high source clocks are $\gamma k+O(\sqrt{k\log k})$, so both visits fit in $[k,D_k]$. Every retained pair has at least $q$ such ranks. This proves (3a).

If two components exist, choose an odd unit on a forward path in each. On almost every common-real sample the native histories represent **both** components infinitely often by the same density argument. Seeing many native representatives alone cannot determine that the two high orbits choose the same component.

## Remarks

For a tower $k_{j+1}=k_j^2$, a recent finite menu is also possible in rank average. For fixed $q$ the limsup over $N$ of the average for $L\le j<N$ of the conditional probability of eventual meeting and fewer than $q$ captures among the last $L$ native ranks tends to zero as $L\to\infty$. Partition the $N$ indices into blocks of length $L$. On each $\xi$ at most $q$ successes per block occur with fewer than $q$ earlier successes in the preceding $L$ ranks. Hence the mean $Q(F_j(c)\cap D_j(c))$ for this moving history is at most $q(1+N/L)/N$. Concavity in (2) bounds the corresponding mean conditional error by $C[q(1+N/L)/N]^\eta+o_N(1)$. For fixed $L$, the probability of any comparison failure among those ranks vanishes as $j\to\infty$ by (4). Sum over the fixed $S_R$, take $N\to\infty$, then $L\to\infty$, then $R\to\infty$. Here the tested widths have the explicit exponents $2^{-1},\ldots,2^{-L}$.

The ordinary single-arm tower comparison in the parallel fixed-clock construction motivates (3). The additional steps here condition the original pair on true early disjointness and cover every finitely meeting component. Multiple captured ranks may prescribe the same site: in the component of 1 the construction can repeatedly return 1 and 2. The probability of permanently disjoint neighbors given $A_k$ remains unknown. Novelty undetermined.

In a [deterministic replay](explore_tower_targets.py) of 256 common-real strata at ranks 8, 64 and 4,096, 136 top starts lay in the required octave and 27 of their true adjacent pairs survived through 4,096. The original paths of 22 of those pairs met by the prescribed deadline. Fourteen pairs visited both selected targets at native ranks 8 and 64, and seven of those fourteen visited the **same** target selected twice. The finite deadline left five pairs' eventual status unresolved. With $3x+d$ for $d=5,7,13,61$, paired starts of opposite divisibility by $d$ cannot share a site; the exploration checks this on every such sampled pair. The probabilistic inputs of the theorem concern $d=1$. [Generated receipt](explore_tower_targets.json)
