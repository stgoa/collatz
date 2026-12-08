---
id: harmonic-descent-within-arbitrary-sets-of-odd-units
kind: result
title: Repeated descent within any marked set of odd units
status: written
claim: >
  Under the cited uniform first-landing estimate, for the positive 3x+1 map
  and any marked set of odd integers coprime to three, the reciprocal sum of marked starts up to X which fail to make k
  successive marked drops by factors strictly exceeding B within the first
  O(log(2X)) ordinary steps is O(k(1+log B)), uniformly in the set, X,
  k and B. The selected sites are strict odd records. For marks restricted
  to a band [X,X exp(w)] the same bound holds with a deadline O(1+w).
  For odd Gaussian norms coprime to three this yields repeated
  marked descent within O(log a) steps at relative harmonic density one
  whenever k(a)(1+log B(a)) is o(sqrt(log a)). At logarithmic density
  one among all positive starts, an odd Gaussian norm coprime to three
  below n exp(-f(n)) is reached in O(log n) ordinary steps, for each
  nonnegative f(n)=o(sqrt(log n)).
depends_on: [algebraic-norm-starts-sample-the-full-collatz-future]
assumes: [weaver-2026-uniform-first-landing-floor, matomaki-radziwill-short-interval-norms]
authors:
  - OpenAI Codex research sessions (GPT-6, directed by Santiago Armstrong)
created: 2026-12-08
certificates: [check_marked_descent.py]
evidence: [check_marked_descent.json]
tags: [marked-orbits, first-hits, descent, harmonic-density]
---

# Repeated descent within any marked set of odd units

## Statement

Let $A$ be any subset of the positive odd integers coprime to 3. Use the ordinary map $C(n)=3n+1$ for odd $n$ and $C(n)=n/2$ otherwise. For $a\in A$, a chain of $k$ marked drops by a factor $B\ge1$ is a list of times

$$
 0=t_0<t_1<\cdots<t_k,\qquad C^{t_i}(a)\in A,\qquad
 C^{t_i}(a)<C^{t_{i-1}}(a)/B\quad(1\le i\le k).
$$

Require each selected site after $a$ to be a **strict odd record**: it is smaller than every odd site seen since time zero. Other marked or unmarked visits are allowed between the listed times. Write $F_A(X,k,B;L)$ for the set of $a\in A$, $a\le X$, with no such record chain ending by ordinary time $L$. Assume the timed first-landing estimate in Weaver’s Theorem 14, including its joint valuation inputs. There are absolute constants $C_0,C_1>0$ such that, for $X\ge2$, integer $k\ge1$, and $B\ge1$,

$$
 \sum_{a\in F_A(X,k,B;\,\lceil C_0\log(2X)\rceil)}\frac1a
 \ \le\ C_1 k(1+\lceil\log_2 B\rceil). \tag{1}
$$

The logarithmic deadline is for the entire chain. More generally, assign $k_a\ge1$ and $B_a\ge1$ separately to each mark. When summing the failures in an arbitrary $S\subseteq A\cap[1,X]$, the right side may be replaced by $C_1\sup_{a\in S}k_a(1+\lceil\log_2 B_a\rceil)$. An empty $S$ has zero cost. In particular the reciprocal sum of starts with **no eventual** chain, over all heights, satisfies the same bound for fixed $k,B$.

**A band well above 1.** Restrict the marks to $A\cap[X,Xe^w]$. Then the right side of (1) bounds failures with a deadline of $\lceil C_3(1+w)\rceil$ ordinary steps for an absolute $C_3$, uniformly in $X\ge2$, $w\ge0$. All selected marks belong to the band. The orbit stays at least $X$ through the last selected mark, although an intermediate state can exceed the top of the band. For the odd Gaussian norms coprime to 3, uniformly for $2\le w\le\log X$ and $X$ sufficiently large, the relative harmonic weight of failures in the band is at most

$$
 O\!\left(\frac{k(1+\log B)\sqrt{\log X}}w\right). \tag{2a}
$$

In particular, if $w=\sqrt{\log X}\,\omega(X)\le\log X$ with $\omega(X)\to\infty$, a harmonic fraction tending to one makes any prescribed $k$ drops by factors $B$ with $k(1+\log B)=o(\omega(X))$, in $O(w)$ ordinary steps. For instance $w=(\log X)^{2/3}$ allows $k=o((\log X)^{1/6})$ drops with $B=2$.

For example, let $A$ be the odd sums of two integer squares coprime to 3. Given any integer-valued $k_a\ge1$ and real $B_a\ge1$ with

$$
 k_a(1+\log B_a)=o(\sqrt{\log a})\qquad(a\to\infty,\ a\in A), \tag{2}
$$

there is an absolute $C_2$ for which a relative-harmonic-density-one set of $a\in A$ makes its prescribed $k_a$ drops within $\lceil C_2\log(2a)\rceil$ ordinary steps. Relative harmonic density here normalizes $\sum_{a\le X}1/a$ over the selected starts by $\sum_{a\in A,\ a\le X}1/a$. Both the number of drops and their factors may grow.

There is also a directed conclusion for **all positive starting integers**. For any fixed nonnegative function $f(n)=o(\sqrt{\log n})$, a set of logarithmic density one visits some odd Gaussian norm coprime to three below $n\exp(-f(n))$ within $O(\log n)$ ordinary steps. The same holds at relative harmonic density one among all odd Gaussian norms, including multiples of three.

## Proof

For $a\in S$ set $R(a)=2^{\lceil\log_2 a\rceil}$, so $R(a)/2<a\le R(a)<2a$. Choose a common source scale $Y=2C_* X$, where $C_*$ is the scale constant in Weaver's Theorem 14. For each $a$, that theorem supplies at least $cY/R(a)$ positive odd integers in $(Y/4,Y]$ whose first odd site at or below $R(a)$ is $a$. We retain the witnesses satisfying the theorem's equation (41). Their number of odd departures is

$$
 J=\frac{\log(Y/R(a))}{\log(4/3)}
   +O(\sqrt{\log(Y/R(a))}+1)
$$

and their number of shortcut steps is

$$
 D=\frac{2\log(Y/R(a))}{\log(4/3)}+\log_2(R(a)/a)
   +O(\sqrt{\log(Y/R(a))}+1).
$$

Their ordinary arrival time is $D+J$. Since $0\le\log_2(R(a)/a)<1$, all these arrivals take place by $L=\lceil C_0\log(2X)\rceil$ with one absolute $C_0$. This first-landing input applies also to periodic targets. [Weaver, Theorem 14, equations (40)–(41)](../../../../sources/weaver-2026-uniform-first-landing-floor.md)

For each failed $a\in S$, count the incidences with its retained sources. A single source witnesses at most one $a$ per dyadic cutoff, since the first landing there is unique. Order all its witnessed failures by decreasing cutoff. Their sites appear in that order at strictly increasing times: the first landing for cutoff $R$ is above $R/2$, hence above every later cutoff, and every earlier odd site was above $R$.

Let $a_0$ be its first witnessed failure and put $q=1+\lceil\log_2 B_{a_0}\rceil$. If two witnessed levels are $q$ positions apart in the ordered list, the later cutoff is at most $2^{-q}$ times the earlier cutoff. Their landing values $u,v$ therefore satisfy $v\le R(u)/2^q<u/B_{a_0}$. If the list had more than $k_{a_0}q$ entries, its entries numbered $0,q,2q,\ldots,k_{a_0}q$ would give the required chain starting at $a_0$. Each selected later site $v$ is a strict odd record: every earlier odd site on the source path exceeded $R(v)\ge v$. The last site is reached within $L$ ordinary steps even from the original source, hence within $L$ from $a_0$. This contradicts the failure defining $a_0$. Each source is consequently counted at most $\sup_{a\in S}k_a(1+\lceil\log_2 B_a\rceil)$ times. Sum the lower counts $cY/R(a)>cY/(2a)$ and divide by $Y$ to prove (1) and the variable-parameter version. Every eventual failure is a failure at each finite deadline, so the bound passes to the infinite sum.

For a band, choose $Y=2C_*Xe^w$. Then $X\le R(a)<2Xe^w$, so (41) bounds $J+D$ by $C_3(1+w)$. The same incidence proof applies. The selected final mark is the first odd landing below its cutoff, which is at least $X$. Intermediate even states in an odd-to-odd segment are multiples of its final odd state; thus the entire orbit through the last mark stays at least $X$. We will also use the variant with different factors $B_{a,1},\ldots,B_{a,k_a}$ for the successive drops. At the earliest failed site, choose the listed positions by successive index increments $1+\lceil\log_2 B_{a,i}\rceil$. This replaces the bound per source by the supremum of the sums of these increments.

For Gaussian norm values in $[Z,2Z)$, the count is of order $Z/\sqrt{\log Z}$. Removing values divisible by 2 or 3 preserves that order. Indeed, multiplying or dividing an even Gaussian norm by 2 preserves representability, and norms divisible by 3 are exactly nine times the set of norms, since $-1$ is a quadratic nonresidue modulo 3. In the Landau–Ramanujan asymptotic the corresponding inclusion–exclusion therefore retains the factor $(1-1/2)(1-1/9)=4/9$. Partial summation gives

$$
 \sum_{a\in A,\ a\le X}1/a\ \asymp\ \sqrt{\log X}. \tag{3}
$$

The two-squares count also follows from the quadratic norm estimates in Matomäki and Radziwiłł, §1.3. [Norm-value estimates](../../../../sources/matomaki-radziwill-short-interval-norms.md)

Each complete octave in $[X,Xe^w]$ contributes harmonic weight of order $1/\sqrt{\log X}$ for $w\le\log X$. For $w\ge2$ the interval contains $\gg w$ complete dyadic octaves and is covered by $O(w)$ such octaves. This gives total marked weight $\asymp w/\sqrt{\log X}$ uniformly, proving (2a).

Partition the starts into bands $e^{2^j}\le a<e^{2^{j+1}}$. In each use (1) with $X=e^{2^{j+1}}$ and the sup of the products over that band. The deadline there is at most $\lceil C_2\log(2a)\rceil$ for one absolute $C_2$. By (2) the exceptional reciprocal mass in band $j$ is $o(2^{j/2})$. The geometric sum of these bounds through a full or partial final band is $o(\sqrt{\log X})$. Division by (3) proves the assertion.

**Ordinary starts and all odd Gaussian norms.** We use the norm sampling result at source octave $[X,2X)$ and shortcut clock $t=\lceil(\log\log X)^9\rceil$. It compares the joint law of $J_t=(T^t(n),o_t(n))$ in total variation, with $o_t$ the accumulated odd-departure count. Its proof applies also to the odd Gaussian norms and to their ternary units, as follows. For $d=1,2,9,18$, let $A_d(n)$ be the count of all Gaussian norms in $(n/d,(n+H)/d]$, with the short length $H$ of that proof. The counts of odd Gaussian norms and odd ternary-unit Gaussian norms in $(n,n+H]$ are respectively $A_1-A_2$ and $A_1-A_2-A_9+A_{18}$. Apply Matomäki–Radziwiłł's estimate at $X/d$ with length $H/d$. Passing to integer endpoints changes a count by at most two and the map $n\mapsto\lfloor n/d\rfloor$ has multiplicity at most $d$. The prime products at $X/d$ and $X$ have ratio tending to one for each fixed $d$. Each $A_d$ therefore has the same normalized mean absolute approximation used by the sampling proof, with mean asymptotic to $1/d$ times the mean for $A_1$. The two differences retain positive mean factors $1/2$ and $4/9$, respectively. The identical uniform-pair coupling then puts the three $J_t$ laws, for ordinary starts, odd Gaussian starts, and odd ternary-unit Gaussian starts, within $o(1)$ in total variation of each other. [Norm sampling proof](../algebraic-norm-starts-sample-the-full-collatz-future/README.md)

Take $X=2^j$ and put $g_j=j^{1/4}+\sup_{X\le n<2X}f(n)$. This is $o(\sqrt j)$ and eventually exceeds $t\log2$. Test whether the path visits $A$ below $X\exp(-g_j)$ within $L_j=\lceil C_2\log(4X)\rceil$ ordinary steps. All shortcut states through $t$ are at least $X/2^t$, and every extra ordinary state during those steps is still larger than its preceding odd state. Hence this test is a function of $J_t$ using the remaining ordinary budget $L_j-t-o_t$. On $A$ the preceding harmonic result for one drop with $B_a=2\exp(g_j)$ implies that the failures up to $2^J$ have reciprocal sum $o(\sqrt J)$. Indeed, $a/B_a<X\exp(-g_j)$ and the available $L_j$ covers the per-start deadline.

Write $p_j$ for the failure proportion among $A$ in the $j$th octave. The marked count there is of order $2^j/\sqrt j$ and $1/n$ varies by at most a factor of two. Thus $\sum_{j\le J}p_j/\sqrt j=o(\sqrt J)$. The $o(1)$ total-variation error preserves this estimate when $p_j$ is replaced by the odd Gaussian failure proportion or by the ordinary one. Odd Gaussian values have octave counts of order $2^j/\sqrt j$, so this proves relative harmonic density one for them. For ordinary starts use $\sum_{j\le J}p_j\le\sqrt J\sum_{j\le J}p_j/\sqrt j=o(J)$ with the ordinary proportions: each octave contributes at most $p_j$ to the reciprocal failure sum. Partial final octaves obey the same bounds by monotonicity. Any successful visit in the test is below $n\exp(-f(n))$ and occurs by $O(\log n)$ ordinary steps.

The band result has an ordinary-start counterpart when $w$ absorbs the initial synchronization clock. Put $t_*=\lceil(\log\log(2Xe^w))^9\rceil$ and retain $2\le w\le\log X$. Inside each complete dyadic octave $[Z,2Z)$ of the band, test for $k$ marked odd records in $[X,Xe^w]$ by $\lceil C_3(1+w)\rceil$ ordinary steps. Require the first to be below $Z/\max(B,2^{t_*})$, and the later records to drop successively by factors exceeding $B$. By the low threshold on the first mark, this is a test on $J_{t(Z)}$, with $t(Z)=\lceil(\log\log Z)^9\rceil$. A later odd site below this threshold is a strict record of the full path exactly when it is one from the shared state onward. For a successful tested start every selected mark, including the first, is below the preceding start or selected mark by a factor exceeding $B$.

On the unit Gaussian marks, band chains with first factor $2^{t_*+1}B$ and remaining factors $B$ pass this test. The unequal-factor incidence bound charges their total failed reciprocal weight by $O(t_*+k(1+\log B))$ on the entire band. Within each complete octave, (1) of the norm sampling result changes the unweighted failure proportion by $o(1)$ between the three start laws. Weighting by $1/n$ changes estimates of a nonnegative proportion by at most a factor two within that octave. Each such octave has ordinary harmonic weight $\asymp1$ and marked harmonic weight $\asymp1/\sqrt{\log X}$. The at most two partial end octaves cost $O(1/w)$ in relative harmonic weight for each law. It follows that ordinary starts, and likewise all odd Gaussian starts, fail the band test on a relative harmonic fraction at most

$$
 O\!\left(\frac{(t_*+k(1+\log B))\sqrt{\log X}}{w}\right)+o(1).
$$

This gives the same $w=(\log X)^{2/3}$ example for both additional populations. The shorter band criterion (2a) on unit Gaussian marks needs no initial synchronization cost.

## Certificates

The [finite checker](check_marked_descent.py) enumerates first odd landings from a common source interval, records their ordinary clocks, and verifies the per-source count of failed marked levels for fixed and moving parameters on $3x+1$ and the four $3x+d$ controls. It tests the existence of a decreasing subsequence of visits. The [exact receipt](check_marked_descent.json) records the finite scopes. The uniform lower counts and clock estimate come from Weaver's theorem.

## Remarks

Novelty beyond the comparisons below is undetermined.

The order of the uniform cost in (1) is sharp when $B\ge2$. Take as marks all odd integers coprime to 3 in $[1,B^k]$. No mark can undergo $k$ drops by factors strictly greater than $B$ while staying positive. Their reciprocal sum is $\frac13 k\log B+O(1)$ by the two unit classes modulo 6. The ternary-unit assumption matters for arbitrary marks: if $A$ is instead the set of odd multiples of three, every positive-time odd iterate of each $a\in A$ is coprime to 3. Then all marks fail even their first marked drop and their reciprocal sum diverges.

Wren's predecessor floor bounds the reciprocal sum of an antichain of odd units by counting disjoint predecessor sets. Here two failed starts can lie on the same forward path. The first-landing condition and the number of cutoff levels a single source can witness replace that disjointness. [Wren, antichain corollary](../../../../sources/wren-2026-fixed-valuation-syracuse-atoms.md)

The Gaussian conclusion concerns the forward orbit of the sampled mark. It permits exceptional marks, including 1, and establishes neither natural density one in individual octaves nor descent from every marked start. For instance, the marked norms in the octaves $[e^{4^j},2e^{4^j})$ have finite total reciprocal weight by the Gaussian counting estimate even though they fill each selected octave. The first-landing estimate used here concerns $3x+1$. On each control map $3x+d$, $d=5,7,13,61$, the odd site $d$ is fixed by the odd-only map since $3d+d=4d$. With the single mark $d$ this genuine cycle contributes a finite exception of weight $1/d$, consistent with the scope of the estimate.
