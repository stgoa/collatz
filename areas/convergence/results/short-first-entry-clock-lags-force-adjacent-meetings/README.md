---
id: short-first-entry-clock-lags-force-adjacent-meetings
kind: result
title: Short first-entry clock lags force adjacent paths to meet except on a controlled survivor set
status: written
claim: >
  On genuine positive shortcut 3x+1 survivors at rank k, the mass of full
  12k misses whose two first-2^m clocks differ by at most x sqrt(m) is
  O(x^eta + m^-c), uniformly for B log₂ k ≤ m ≤ k/8 and 0 ≤ x ≤ 1.
  Averaged over m in [N,2N], the same form of bound holds for a strictly
  positive absolute lag on the whole survivor population. For growing
  power ranks the signed lag itself is exactly readable from O(log k)
  significant landing bits whenever both clocks are present.
authors:
  - Codex research team (GPT-6, directed by Santiago Armstrong)
created: 2026-12-01
depends_on: [leading-digits-and-entry-clocks-test-true-meetings]
assumes: [leen-2026-synchronization-rates, leen-2026-brownian-collatz-orbits, bugeaud-2022-two-logarithms]
certificates: [check_landing_phase.py]
evidence: [check_landing_phase.json]
tags: [convergence, coalescence, shortcut, adjacent-orbits, first-passage]
---

# Short first-entry clock lags force adjacent paths to meet except on a controlled survivor set

Let $T(2v)=v$, $T(2v+1)=3v+2$. For $n$ uniform on $I_k=[2^k,2^{k+1})$ put $v_i=n+i$ for $i=0,1$. Write $M$ for the least $s$ for which the two inclusive traces through $s$ intersect, allowing independent witness clocks, and $M=\infty$ for forever disjoint traces. Use $\Pr_A$ for probability given $M>k$. At $R=2^m$ let $t_i$ be the first time $T^{t_i}(v_i)\le R$. Write $\Delta_m=t_1-t_0$ when both clocks are at most $12k$, leaving it undefined otherwise. Every event below that compares $\Delta_m$ to a number requires both clocks.

There are absolute $B,C,c,\eta>0$ such that, for $B\log_2 k\le m\le k/8$ and $0\le x\le1$,

$$
 \Pr_A(M>12k,\ |\Delta_m|\le x\sqrt m)\le C(x^\eta+m^{-c}).               \tag{1}
$$

For integer $B\log_2 k\le N\le k/16$ the whole survivor population satisfies

$$
 \frac1{N+1}\sum_{m=N}^{2N}\Pr_A(0<|\Delta_m|\le x\sqrt N)
       \le C(x^\eta+N^{-c}).                                                \tag{2}
$$

Both clocks occur by $6k$ off $O(m^{-c})$ conditional mass in this range. A zero lag in (2) can persist after synchronization. Equation (1) bounds an absolute fraction of early survivors. The share of the actual late misses in a given lag band still depends on their unknown total frequency.

## Two sequences from the earlier landing site

We use three ingredients from the [first-entry comparison](../leading-digits-and-entry-clocks-test-true-meetings/README.md). First, except on $O(m^{-c_0})$ conditional mass, both clocks occur by $6k$ and both sites $y_i$ have the form

$$
 y_i = v_i3^{o_i}2^{-t_i}2^{E_i},\qquad R/2<y_i\le R,\quad 0\le RE_i\le C_0\log m,
$$

where $o_i$ counts odd departures. Second, a bad first-site test defined on $b\le m/2$ low binary digits, of uniform residue fraction $d$, costs at most $C(d^\theta+m^{-c_0})$ on either specified actual arm, for some $0<\theta\le1$. Indeed on the moderate source $[X,2X)$, $X=2^{m+\lceil m/50\rceil}$, a crossing word of length $s\le3m/10$ leaves one interval of possible quotients in its $2^s$-cylinder. Its endpoint varies with odd slope, giving error at most $2^b$ per word. The marked probability is at most $d+O(2^{3m/10+b}/X+2^{-c_1m})$, including late entry. The first-site law comparison and conditional single-arm bound in that proof transfer this single test, with constants independent of the chosen residues. Third, the [uniform neighboring-pair estimate](../../../../sources/leen-2026-synchronization-rates.md) bounds by $C/\sqrt l$ the fraction of $l$-bit residues with no counted merger through $l$ from $z,z+1$. A counted merger is a common-clock common state with equal odd counts. Its presence by $l$ depends only on these residues and implies equality at all later common clocks.

Orient a particular pair with its earlier site $y$ and later site $y'$, breaking ties arbitrarily. If the lag is $h=|\Delta_m|$, the displayed product identity and $|v_1/v_0-1|\le2^{-k}$ give

$$
 y'=3^a2^{-h}y+O(\log m),\qquad a=o_{\rm later}-o_{\rm earlier}.
$$

For $A_h=\lfloor h\log_3 2\rfloor$, only $a=A_h,A_h+1$ can occur. Indeed $3^{A_h}2^{-h}\in(1/3,1]$, while the actual multiplier lies in $(1/2-o(1),2+o(1))$. Reducing the grade by one gives a multiplier at most $1/3$; increasing it by two gives one greater than $3$.

Fix integers $H,l\ge1$ with $H+l\le m/2$. Build two sequences of integer centers, one for each $c\in\{0,1\}$, at relative clocks $0\le h\le H$,

$$
 C_{h,c}=\left\lfloor 3^{A_h+c}y/2^h\right\rfloor .
$$

At every center mark a failure if any adjacent pair inside its radius-four interval has no counted merger by $l$. Under uniform low bits of $y$, fix $y\bmod2^h$. Each such pair's left member is an affine function of the remaining quotient with odd slope $3^{A_h+c}$. Its failure costs $O(1/\sqrt l)$. All these tests together cost $O((H+1)/\sqrt l)$ and use at most $H+l$ bits. The two initial centers are $y,3y$. They agree after $l$ steps off a further $O(1/\sqrt l)$ residue fraction. To see this, discard $v=v_2(y)>l/2$ and write $y=2^v u$. Both paths shed $v$ factors of two. For odd $u$, $T(u)=T(3u+1)$, and $3u,3u+1$ have a counted merger by $l-v$ except on $O(1/\sqrt l)$ of the remaining uniform odd residue classes. This certificate uses only $l$ bits, including the test excluding the large valuations; on retained physical sites $u$ is positive.

For either sequence let $e=A_{h+1}-A_h\in\{0,1\}$. Choose the center or its successor with parity $e$. Its image under $T$ is within three of the next center, by applying $3^e/2$ to the two unrounded center values and adding the shortcut constant $e/2$. This supplies a true step between the two successive intervals. On success, every horizontal interval agrees at a common relative burn of $l$. Advancing all its vertices from row $h$ to the global relative clock $H+l$ preserves that equality and respects each true step. Thus $T^{H+l-h}(C_{h,c})=T^{H+l}(y)$ for all rows and both sequences.

Finally apply a separate marked-site test to $y'$: mark failure of any of the $O(\log m)$ adjacent pairs within $C_2\log m$ of it to merge by $l$, with $C_2$ bounding the error in the affine formula. This costs $O(\log m/\sqrt l)$ on uniform low bits. It identifies its true state with the correct center's state after that burn. Each of the two orientations and marked-site tests can be priced on its specified marginal before selecting the orientation. No independence of the arms, their lower bits or their entry times is required. It follows that, except on conditional mass

$$
 C\left(\left[(H+\log m)/\sqrt l\right]^\theta+m^{-c_0}\right),             \tag{3}
$$

any two available clocks with lag at most $H$ give *physical common-clock equality* by $\min(t_0,t_1)+H+l$. Taking $l=\lfloor m/4\rfloor$ gives (1), by the already established entry deadline and absorption of powers of $\log m$ into a smaller error exponent. Real apertures are rounded down; $H=1$ also covers zero lag.

For (2), when the lag is nonzero the first physical common-clock equality must come strictly after the earlier landing, since earlier synchronization would make these first clocks identical. In one step the running minimum of the two paths can decrease by at most a factor of two. Thus among all the levels $2^m$ it first crosses at most one new level per step, starting above $2^{2N}$. For each pair, at most $H+l+1$ such first-crossing clocks lie in the window of that length ending at its first synchronization. Pairs that never synchronize contribute none of the successes in (3). Averaging therefore bounds the left side of (2) by $C((H+l+1)/N+[(H+\log N)/\sqrt l]^\theta+N^{-c_0})$. Set $v=(H+\log(2N))/\sqrt N$, $H=\max(1,\lfloor x\sqrt N\rfloor)$. For small $v$ take $l=\lfloor N v^{2\theta/(2+\theta)}/4\rfloor$ and otherwise use the trivial bound one. This proves (2) after decreasing $c,\eta$.

## Reading the signed time difference from integers

This arithmetic part holds deterministically for each fixed positive odd additive $d$ in shortcut $3x+d$. Assume both true first entries exist by $D=12k$. For $C_d=(1+d/[3(R+1)])^D$, every product correction on a single arm lies in $[1,C_d]$: each odd departure before first entry exceeds $R$. Suppose the observed landing ratio $y_1/y_0$ is in a positive interval $[L,U]$. Enumerate $-D\le h\le D$ and retain precisely those with $3^a2^{-h}$ in

$$
 [L/((1+2^{-k})C_d),\ U C_d]
$$

for some integer $a$. This includes the true signed lag. For one arm with observed $y_i/v_i\in[L,U]$ retain $0\le t\le D$ using $[L/C_d,U]$. These are ambiguity sets for the stated observations and multiplicative error bound.

Let $G_N=\min_{1\le q\le N,p\in\mathbb Z}\exp(|q\log2-p\log3|)$. If the upper/lower ratio of the expanded interval is strictly smaller than $G_{2D}$, there is at most one signed lag. The corresponding one-clock threshold is $G_D$. Two distinct clocks in such an interval would give a smaller ratio of powers. For fixed $d$ and $m=\lfloor k^\alpha\rfloor$, $0<\alpha<1$, the [two-logarithm lower bound](../../../../sources/bugeaud-2022-two-logarithms.md) gives $G_{2D}-1\ge cD^{-K}$ for absolute effective $c,K>0$; the nearest power of three has $|p|=O(D)$. Meanwhile $C_d-1=O_d(k/2^m)$. Hence a sufficiently large constant times $\log k$ significant binary digits of the ratio, or of both integers forming it, recover the exact clock under the stated timely-entry promise. The arithmetic statement does not infer an unobserved landing from missing data.

The minimizing $(p,q)$ is the last continued-fraction convergent of $\log_3 2$ with denominator at most $N$. Indeed it and the next convergent form a unimodular basis. A competitor with positive denominator less than the next denominator is a multiple of the first or has nonzero coefficients of opposite signs. The two convergent errors have opposite signs, so in the second case their magnitudes add to at least the first error. The certificate encloses each logarithm by rational partial sums with an explicit geometric tail and uses integer powers for the gap comparison.

## Finite checks and scope

The [standard-library certificate](check_landing_phase.py) counts all clock candidates in the expanded intervals, using a conservative rational upper bound for $C_d$. Its [receipt](check_landing_phase.json) separates deterministic SHAKE samples from six previously selected large-shell misses. Each start has two literal full traces, stopped at first repetition or the inclusive $12k$ deadline. Across ranks 64, 128, 256, 512, 1024, 2048 and 4096, 3,040 starts on the five maps give 2,681 actual early survivors. For $m=\lfloor k^{3/4}\rfloor$ all have both clocks. The signed interval has a unique candidate for 2,551, and both separate one-clock intervals are singletons for 2,553. All 249 positive-map survivors in these ordinary samples have unique signed and separate decodings at that cutoff. None misses the full deadline. On the six [selected positive misses](../subdiffusive-windows-for-adjacent-meeting-deadlines/check_large_shell_meetings.json) the exact signed lags are $-456,-681,626,-442,-572,434$, each uniquely certified. At rank 4096 the closest spacing for the signed range uses $(q,p)=(50508,31867)$; eighteen fractional significant bits suffice to resolve the spacing itself before accounting for the observation intervals. At the smaller $m=\lfloor\sqrt k\rfloor$ the receipt records the larger ambiguity sets.

The probabilistic comparison uses the positive-map synchronization and first-site laws. The four control maps admit forever-disjoint neighbors distinguished by divisibility by $d$; their finite phase calculations use their own additive constant. The leading-digit comparison decodes a landing site from a clock and then follows its path. Here the signed lag can be read in the reverse direction; the two sequences bound genuine misses on short lags and yield the full-population rank average. Novelty undetermined.
