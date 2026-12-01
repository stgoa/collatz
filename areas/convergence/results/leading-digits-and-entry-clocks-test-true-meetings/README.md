---
id: leading-digits-and-entry-clocks-test-true-meetings
kind: result
title: Leading digits and two entrance clocks determine the adjacent meeting test up to a power error
status: written
claim: >
  For positive shortcut 3x+1, condition on disjointness of two adjacent
  rank-k paths through k. Given their first entrance clocks below or at 2^m
  and the top m variable bits of the common source, explicit integer paths
  reproduce the true independent-clock 12k meeting decision outside O(m^-c)
  conditional mass, uniformly for B log₂ k ≤ m ≤ k/8. For m=floor(k^α)
  this is a positive power of k for every fixed 0<α<1. No power bound on
  the miss probability itself follows without estimating the resulting test.
authors:
  - Codex research team (GPT-6, directed by Santiago Armstrong)
created: 2026-12-01
depends_on: [both-surviving-arms-reach-small-values, common-clock-restart-before-adjacent-descent]
assumes: [leen-2026-brownian-collatz-orbits, leen-2026-synchronization-rates]
certificates: [check_decoded_paths.py]
evidence: [check_decoded_paths.json]
tags: [convergence, shortcut, coalescence, first-passage, adjacent-orbits]
---

# Leading digits and two entrance clocks determine the adjacent meeting test up to a power error

Take the positive shortcut $T(2x)=x$, $T(2x+1)=3x+2$. Let $M$ be the first independent-clock meeting deadline for $v_0=n,v_1=n+1$, with value infinity for disjoint forward paths. Draw $n$ uniformly on the integer octave $I_k=[2^k,2^{k+1})$, and write $\Pr_A$ for its law given $A=\{M>k\}$.

There are absolute $B,c,C>0$ with the following property. At any integer $B\log_2 k\le m\le k/8$, set $R=2^m$ and $l=\lfloor m/3\rfloor$. Record the first clocks $t_i$ when the two paths reach $[1,R]$. Keep every entrance for which $t_i+l\le12k$. Give a missing entrance its own symbol. Also record the top $m$ variable binary digits of $n$ after its leading 1. These determine the single integer
$$
 n_* = 2^{k-m}\lfloor n/2^{k-m}\rfloor .
$$

For each available $t_i$, choose the unique integer $0\le a_i\le t_i$, if it exists, satisfying
$$
 \frac{2R}{5}\le 3^{a_i}n_*/2^{t_i}\le R,
 \qquad p_i=\lfloor 3^{a_i}n_*/2^{t_i}\rfloor .
$$
The ratio of the ends is less than 3. In logarithmic coordinates the two decoded numbers come from one circle rotation. At clock $t$, set $z_t=t\log_3 2+\log_3(R/n_*)$. The unrounded candidate at the largest grade allowed by the upper endpoint is $R3^{-\{z_t\}}$, where braces denote fractional part. Its two observed phases differ by $(t_1-t_0)\log_3 2$ modulo one. The integer comparisons above avoid rounding the logarithms. Starting from the two integers $T^l(p_i)$, look for a shared value with respective inclusive budgets $12k-t_i-l$. Write $D=1$ for a miss. On missing or undefined data assign $D=1$.

Without assuming convergence or any decay of the adjacent miss fractions,
$$
 \Pr_A\big(D\ne {\bf1}_{\{M>12k\}}\big)\le C m^{-c}.                 \tag{1}
$$
More precisely, if $y_i=T^{t_i}(v_i)$ are the two actual first landing sites, then, off this order of exceptional mass, **both** identities $T^l(p_i)=T^l(y_i)$ hold at their respective clocks. Thus the replacement also preserves eventual component labels on this event. The rule needs neither $y_i$ nor either trajectory's odd count as observed data.

For any fixed $0<\alpha<1$ take $m=\lfloor k^\alpha\rfloor$. Then $r_k(12)=\Pr_A(D=1)+O(k^{-c\alpha})$. In particular the existence of some positive power bound for the compressed test and for the original $r_k$ are equivalent. The two clocks are taken on the *actual* conditioned adjacent pair. Their joint distribution with the leading digits remains to be controlled. The error in (1) is an absolute probability among early survivors and can exceed the frequency of their late misses.

## A first-entry test on a shorter source octave

Use the integer powers of two $U=2^{m+\lfloor m/100\rfloor}$ and $X=2^{m+\lceil m/50\rceil}$. The distribution of the first site at or below $U$, including a cemetery on nonentry, differs by $O(m^{-c_0})$ in total variation between an ordinary start on $I_k$ and an ordinary start in $[X,2X)$. This also holds for the shifted large octave $I_k+1$.

Here is the needed uniformity. For an arbitrary subset of $[1,U]$, the event that the first entry falls there is invariant under all shortcut steps above $U$. Each member enters $[1,U]$. The ordinary $3x+1$ clock has the same first site, since its extra state at an odd step exceeds the departing value. In [Leen's lemma *Densities*, proof of part (b)](../../../../sources/leen-2026-brownian-collatz-orbits.md), the zero-frequency first-passage comparison is uniform over such bounded indicator tests. For real odd octaves of lower endpoint $Y$ it gives error $O((\log Y)^{-c_0})$ to their common limiting value whenever $Y^{1/(1001/1000)}\ge U$ and $Y$ is sufficiently large. Indeed on logarithmic scales $b\le b'\le(1001/1000)b$ the two probabilities differ by $O(b^{-c_0})$; sum over the successive geometric scales. Including the cemetery follows by complementation. For $[X,2X)$ discard integers with initial dyadic valuation exceeding $m/500$, at an exponentially small cost. All remaining odd octaves satisfy the required lower bound on $Y$, and initial halvings cannot reach $U$. The same decomposition on $I_k$ may discard valuations above $k/4$ because $m\le k/8$. The one-endpoint shift costs $2^{-k}$. This proves the asserted comparison.

For the rest of this section take a uniform integer $w\in[X,2X)$. Put $s_0=\lfloor 3m/10\rfloor$ and $L=\lfloor m^{1/8}\rfloor$. Except on $O(m^{-D_0})$ for any specified fixed $D_0$, the true path has reached $[1,R]$ by $s_0$ and its logarithmic correction up to that visit satisfies
$$
 R\sum_{v\text{ an odd departure before first }R}\log_2(1+1/(3v))
 \le C_{D_0}\log m.                                                       \tag{2}
$$
The first $s_0$ parity bits are exactly fair independent bits on this complete binary octave. If no entry has occurred by $s_0$, the accumulated correction is at most $C s_0/R$. Its endpoint has logarithm $\log_2 w-s_0+(\log_2 3)o_{s_0}+O(s_0/R)$ where $o_{s_0}$ is the odd count. The fair mean reduction is $(1-(\log_2 3)/2)s_0$, which exceeds $m/50+2$ by a fixed multiple of $m$ for large $m$. A binomial tail bounds nonentry by $O(2^{-c_1 m})$.

For (2), take $b=\lceil C_{D_0}\log m\rceil$. On each consecutive subword of length $b$ through clock $s_0$, its multiplicative factor $3^o/2^b$ is at most $1/4$ outside an exponentially small binomial probability in $b$. A union over the at most $s_0$ subwords costs $O(m^{-D_0})$. For any such subword before the first $R$-entry, adding its logarithmic correction $O(b/R)$ still decreases the physical value by at least a factor of two. Partition the pre-entry indices by their residue modulo $b$. In each class all values exceed $R$ and decrease by at least a factor of two between successive terms. Their reciprocals sum to at most $2/R$. Since $\log_2(1+1/(3v))\le C/v$, (2) follows.

At the actual first $R$ site $y$, there is also a synchronous equality
$$
 T^l(z)=T^l(y)\quad\text{for every integer }|z-y|\le L                         \tag{3}
$$
outside probability $O(m^{-c_2})$. To prove it, mark the $l$-bit residues of $y$ for which some neighboring pair with left member between $y-L$ and $y+L-1$ fails a counted merger through $l$. A counted merger has the same state, clock and accumulated odd count. For two consecutive starts the failure predicate is periodic modulo $2^l$ by the parity dictionary and affine formula. The [ordinary finite-residue synchronization estimate](../../../../sources/leen-2026-synchronization-rates.md) and a union bound give marked residue fraction $O(L/\sqrt l)$. Outside the mark all the indicated final states agree. For large $m$ all starts used here are positive.

The first site is sampled on a stopped trajectory. For a specified parity word of length $s\le s_0$, its initial values are $2^s q+d$ with fixed $d$. Each intermediate state increases affinely with $q$, so imposing the source octave, all prior states above $R$, and the final state at or below $R$ leaves one interval of integer $q$. Its endpoint values are $3^a q+T^s(d)$ for fixed odd count $a$. The multiplier $3^a$ is odd, hence every complete block of $2^l$ quotients has the marked fraction just computed. Each word incurs an additive discrepancy at most $2^l$ in the marked count. The accepted intervals over all first-entry words are disjoint as sets of starts. Summing over lengths costs $O(2^{s_0+l}/X)$ in probability, exponentially small in $m$. Adding late entry proves (3).

## Recovery on the genuine surviving pair

Define a bad test from a first $U$ site if its future fails to enter $[1,R]$, its positive logarithmic correction from that site to the first $R$-entry exceeds $C_{D_0}(\log m)/R$, or that landing fails (3). Include the cemetery. By the preceding argument its probability for the moderate source is $O(m^{-c_2})$. On a successful moderate path the correction after the $U$-entry is bounded by the full nonnegative correction in (2). Transfer the *one bounded test* by the common first-entry law. On the ordinary large octave it costs $O(m^{-c_3})$.

The true conditional law requires a further step. Before clock $k$, an entry at or below $U$ forces $o_k(v_i)\le\log_2 U$: at each $j\le k$, $T^j(v_i)\ge2^{k-j}3^{o_j(v_i)}\ge 2^{o_k(v_i)}$. Either ordinary arm has a complete $k$-bit parity period, so this event is exponentially small in $k$ even after division by $\Pr(A)\asymp k^{-1/2}$. The bad future test can consequently be read on the time-$k$ state, with that negligible error. The [conditional single-arm comparison, equation (1)](../both-surviving-arms-reach-small-values/README.md) bounds its probability on each specified arm by a fixed positive power of its ordinary probability. Both tests therefore succeed off $O(m^{-c})$ conditional mass. No independence of the two arms is used.

Fix a sufficiently large polynomial cutoff $P$ of the size used in the [common-clock restart proof, equation (7)](../common-clock-restart-before-adjacent-descent/README.md). The actual $P$ entrances occur by $5.5k$ with a power-small conditional exception. Choose the absolute $B$ large enough that $(R/2)2^{-l}>P$ and $R k/U\le1$ throughout the indicated range. An earlier $U$-entry then occurs by $5.5k$ on each arm. All prior states exceed $U$, so the correction from the true start up to this entry is at most $Ck/U$. With the good future test this gives a total correction $E_i$ to the $R$-entry satisfying $0\le R E_i\le C\log m$.

Now $R/2<y_i\le R$ and $y_i=3^{o_{t_i}}2^{-t_i}v_i 2^{E_i}$. Both true sources satisfy $0\le v_i-n_*\le2^{k-m}$. Consequently the true odd count is eligible for the decoder when $m$ is sufficiently large: replacing $v_i2^{E_i}$ by $n_*$ changes the ratio by $1+O((\log m)/R)$. The unique choice $a_i$ equals $o_{t_i}$ and the rounded value has $0\le y_i-p_i\le C\log m<L$. By (3) their physical states at clock $l$ agree, and all their subsequent paths agree at equal relative times.

It remains to check the lower ends of the two witness-clock intervals. In the proof of (7) of the common-clock result, $M_P$ denotes the least deadline with both witness clocks at or after their respective actual $P$-entries. It proves, off a power-small conditional exception, that $M\le6k$ gives $M_P\le11.5k$, and for finite $M>6k$ one has $M\le M_P\le M+O(\log k)$. Its cited subdiffusive-window estimate puts power-small conditional mass on $|M-12k|\le k^{1/3}$. Hence actual and $P$-restricted tests at the exact $12k$ deadline agree outside a power-small exception. After reaching $R$ an arm remains above $P$ through its next $l$ steps, since one step can at most halve a value. Restricting each witness to clocks at or after $t_i+l$ lies between the unrestricted and the $P$-restricted tests. It gives the same decision on the good event. The physical equalities (3) now give exactly the two decoded budgets in (1). Permanent component agreement needs only the physical equalities.

## Information left in the two integer corrections

Define a missing site's record to be its clock's cemetery symbol. Given the retained bits and clocks, the true pair of recorded landing sites has bounded conditional Shannon entropy under $\Pr_A$, uniformly in the displayed range. In particular the remaining information about the integer sites after observing the bits and times is $O(1)$ bits on average. This does not require the two corrections to be independent.

Here are quantitative bounds for that assertion. For an available clock put $J_i=y_i-p_i$ and otherwise put $J_i=0$. At every available clock the crude total correction is $O(k/R)$, since all preceding states exceed $R$ and the clock is at most $12k$. Consequently the exact grade is eligible, $0\le J_i\le Ck$, even without a good-site restriction, for sufficiently large $k$.

The moderate-source argument has an exponential version. In that source write $S_j=-j+(\log_2 3)o_j$ for the ideal walk from the fair prefix. Before the first $R$-entry and through $s_0$, $\log_2 T^j(w)$ differs from $\log_2 X+S_j$ by less than two, using $w/X\in[1,2)$ and the crude correction $O(m/R)$. Thus time spent in any octave $[2^v R,2^{v+1}R)$ is bounded by the number of visits of the ideal walk to a corresponding interval of fixed width. The latter count has an exponential tail uniformly in the interval and the starting position. Indeed extend the fair prefix independently. For small $\lambda>0$ its increment has exponential moment $\mathbb E e^{\lambda(S_1-S_0)}<1$ by negative mean. After a visit, a fixed sufficiently long run of even bits puts the walk below the interval by a fixed distance; the exponential supermartingale bounds the probability of returning from there strictly below one. During that run there are at most its length many further visits. The strong Markov property at successive groups of visits gives the exponential tail.

For $b\ge0$ sum the exceptional probabilities that the occupation in octave $v\ge0$ exceeds $C(1+b+v)$. Their sum is $O(e^{-c b})$. Weighting the occupation counts by $2^{-v}$ shows that $R$ times the full logarithmic correction is $O(1+b)$, with additional moderate-source exception $O(2^{-c m})$ for not landing by $s_0$. Transport just the post-$U$ correction as a bounded first-site test, separately for each $b$ with the same constants. On an available clock the pre-$U$ term times $R$ is at most $CkR/U\le C$. The time-$k$ conditioning argument above therefore gives
$$
 \Pr_A(J_i>C(1+b))\le C e^{-cb}+Cm^{-c}.                                 \tag{4}
$$

To control the small error in (4) at very large carries, the set of $U$-landing sites in $(U/2,U]$ from which the $R$-entry takes more than $s_0$ further steps has relative size $O(2^{-c_4m})$. This is the same complete-period binomial estimate used for the moderate source, starting in the octave $(U/2,U]$, which is even closer in logarithmic height to $R$. If an available $R$-clock is observed, its $U$-landing occurred by $12k$. The [finite-time first-site counting estimate (2)](../common-clock-restart-before-adjacent-descent/README.md) therefore charges the bad set by $C k^{5/2}2^{-c_4m}$ after conditioning on $A$. Take $B$ larger so that this is $O(k^{-2})$. On the other sites $J_i\le C(1+s_0)\le Cm$ by positivity of the correction and the separate pre-$U$ bound. Consequently $\mathbb E_A\log(1+J_i)\le C$: integrate (4) on $J_i\le Cm$, where its constant error costs only $O(m^{-c}\log(2+m))$, and use $J_i\le Ck$ on the $O(k^{-2})$ remainder. Comparison to the probability proportional to $(1+j)^{-2}$ on nonnegative integers gives $H_A(J_i)\le C$. The recorded sites are recovered from their clocks, the leading bits and the two corrections, whose joint entropy is at most the sum of their entropies.

## Finite checks and controls

The [integer replay](check_decoded_paths.py) computes actual survivors, both entrance clocks, the dyadic lower endpoint of their common mantissa cell, exact integer grades and both true and decoded traces. The [receipt](check_decoded_paths.json) gives the tested widths and ranks and distinguishes missing clocks, incorrect decisions and genuine positive-map misses. At rank 1024 with 128 retained bits, all 34 positive-map survivors in the deterministic sample had the correct decision; only eight had both physical tips already equal at the prescribed burn. On six independently selected genuine positive-map misses at ranks 80, 88 and 96, using $m=\lfloor k/8\rfloor$ gave four correct decisions and two false meetings. Three of the four correct misses had an unavailable clock. The asymptotic constants are not numerically evaluated. In the controls $3x+d$ for $d=5,7,13,61$, divisibility by $d$ is preserved. Neighbors on different sides cannot synchronously merge; estimate (3) uses specific positive $3x+1$ arithmetic. The same integer rules are evaluated on the controls as finite comparisons. Novelty undetermined.
