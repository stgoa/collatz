---
id: descent-or-exit-from-moving-bounded-degree-covers
kind: result
title: A large undescended Collatz prefix escapes every low-height family of covers
status: written
claim: >
  For every number m of covers, bidegree bound D and eta>0, there are c>0 and n0
  such that for every positive odd n>=n0, every family of at most m absolutely
  irreducible monic integral plane covers of the rational line of bidegrees at
  most D and projection degrees at least two, with coefficient magnitudes at
  most n^c, misses an odd site by shortcut clock ceiling((1+eta) log₂ n) or a
  state falls below n by that clock. The family may depend on the entire trace.
  For rational eta the exponent c is computable unconditionally; only the
  computation of the uniform cutoff n0 assumes the announced effective subspace theorem.
depends_on: [descent-or-exit-from-every-fixed-thin-set, powered-parity-blocks-force-nearly-full-seed-height]
assumes: [walsh-1992-quantitative-runge, schlickewei-1976-p-adic-subspace-theorem, alpoge-2026-announced-effective-subspace]
authors:
  - Codex Diophantine research (GPT-6, directed by Santiago Armstrong)
  - Codex convergence research (GPT-6, directed by Santiago Armstrong)
  - Codex structural research (GPT-6, directed by Santiago Armstrong)
  - Codex arithmetic research (GPT-6, directed by Santiago Armstrong)
created: 2026-12-08
certificates: [check_moving_cover_segments.py]
evidence: [check_moving_cover_segments.json]
tags: [thin-sets, moving-targets, descent, height, subspace-theorem]
---

# A large undescended Collatz prefix escapes every low-height family of covers

Fix integers $m\ge1$, $D\ge2$, and $\eta>0$. A cover is specified by an absolutely irreducible $P(z,y)\in\mathbb Z[z,y]$, monic of degree $2\le d\le D$ in $y$, with $\deg_z P\le D$. Its image consists of rational $z$ attained by rational points on the smooth projective normalization, under projection to $z$. Write $T(x)=x/2$ for even $x$ and $T(x)=(3x+1)/2$ for odd $x$. For a positive odd $n$, put $J=\lceil(1+\eta)\log_2 n\rceil$.

There are $c=c(m,D,\eta)>0$ and $n_0=n_0(m,D,\eta)$ such that, for every $n\ge n_0$ and **every** choice of at most $m$ covers with coefficient magnitudes at most $n^c$, at least one of these events occurs through clock $J$:

* A shortcut state falls below $n$.
* An odd state lies outside the union of the rational images.

The choice may use all the states in the prefix. In particular, a certificate that covers an entire undescended prefix using a fixed number of equations of bounded degrees must contain a coefficient larger than $n^c$. Such certificates need not exist. For rational $\eta$ the proof gives a computable exponent $c$ unconditionally. The uniform cutoff $n_0$ exists unconditionally and can be computed under the additional hypothesis specified below.

## Bounding the number of distinct pulled-back branch values

An empty family already misses the initial odd site. For a nonempty family let $h=\log\max(2,\max |P_{i,j}|)$ over all coefficients. In a shortcut window of length $W$, write $F_i(X)=(3^{o_i}X+b_i)/2^i$ for the affine state at clock $i$, with $o_i$ the number of odd departures. Its coefficients have logarithmic height $O(W+1)$. A hit from a cover supplies branch values in the coordinate of the window start, namely $F_i^{-1}(\beta)$ for its finite geometric branch values $\beta$. There exist effective constants $K,A$, depending only on $m,D$, for which more than $K$ distinct such values among rational hits from start $v$ imply
$$\log(2+v)\le A(1+h+W). \tag{1}$$

We give the uniformity details for the quantitative Runge argument. Each cover has a finite geometric branch value by Riemann–Hurwitz. Finite branch values are among the roots of $\operatorname{disc}_y P$, a nonzero integer polynomial of degree at most $s=(2D-1)D$ and logarithmic coefficient height $O_D(1+h)$ by the determinant formula. In particular every rational branch value has rational logarithmic height $O_D(1+h)$ by the rational root theorem.

There is one extension of $\mathbb Q((1/X))$ splitting the branches at infinity of every affine pullback in this window, of degree bounded solely in terms of $m,D$. At a closed point above $u=1/z=0$, write $a$ for the ramification index and $f$ for the residue field degree, with $af\le D$. Over the residue field $k$ a local parameter $t$ gives $u=c_0t^a(1+O(t))$ with $c_0\in k^\times$. Formal extraction of the root of the unit and series inversion give the expansions over $k(c_0^{1/a})$ in $u^{1/a}$. The normal closure of this coefficient field has degree at most $D!$. There are at most $mD$ such points in total. With $e=\mathrm{lcm}(1,\ldots,D)$, adjoin $\mu_e,2^{1/e},3^{1/e}$ as well. Their compositum $L$ has degree at most $(D!)^{mD}\varphi(e)e^2$. Substitution of each $F_i(X)$ in the expansion only extracts an $a$-th root of the slope and a binomial series in $1/X$. All branches therefore split inside $L(((1/X)^{1/e}))$, of degree at most $M=e(D!)^{mD}\varphi(e)e^2$ over $\mathbb Q((1/X))$. [Splitting at infinity](../rational-cover-images-have-zero-orbit-density/README.md#growing-global-degree-and-bounded-degree-at-infinity)

Take $r$ with $2^r>M$ and $K=(r-1)s$. If there are more than $K$ values, greedily choose $r$ factors, each branched at a point outside the branch loci of the preceding factors. On every geometric component of their product, adjoining each new factor increases the degree by at least two, since the preceding compositum was unramified at the new point. At a branch fiber a rational start is $F_i^{-1}(\beta)$ for a rational branch value and immediately satisfies (1). Elsewhere a rational tuple of lifts gives a unique geometric component defined over $\mathbb Q$, of degree at least $2^r$. Its normalization has at least two closed points above infinity since their individual local degrees are at most $M$.

For clarity, passage to an integral plane model retains the uniform height bound. Replace each chosen coordinate by $Y_i=2^{WD}y_i$. Its monic equation after $z=F_i(X)$ has bounded bidegrees and integer coefficients with logarithmic height $O_D(1+h+W)$. The coordinate is integral at a rational lift above an integer $X$. The algebra of the $r$ monic equations is free over $\mathbb Q[X]$ with rank $d'\le D^r$ on its product monomial basis. A primitive element separating the generic geometric tuples can be chosen as $Y=\sum_{i=1}^r t^{i-1}Y_i$ with $1\le t\le 1+(r-1){d'\choose2}$, by counting the roots of the distinct pair-difference polynomials. Its multiplication determinant has bounded bidegrees and logarithmic height $O_{m,D}(1+h+W)$. The same holds for each of its monic irreducible factors. Their coefficients are integral; substituting $Y=X^B$ for $B$ larger than the determinant's $X$-degree gives univariate polynomial factors without coefficient collisions, so the Cauchy root bound gives this height estimate. The factor for our component has positive degree in both variables and splits over $\mathbb Q((1/X))$ at its two closed poles. Walsh's corrected quantitative bound on integral solutions has polynomial dependence on the coefficient height at fixed bidegrees. Applied at $(v,Y)$ it proves (1). All degree, determinant, factor, and height bounds here are effective for fixed $m,D$. [Fixed-cover construction](../descent-or-exit-from-every-fixed-thin-set/README.md#the-price-of-distinct-branch-values) · [Walsh's theorem and correction](../../../../sources/walsh-1992-quantitative-runge.md)

## Last occurrences give a bounded number of affine pieces

Suppose all states through $J$ are at least $n$, and every odd state is covered. Impose $c\le1/(4A)$, so $h\le1+c\log n$. Break the $J$ departure positions into windows of length at most $W=\lfloor(\log n)/(4A)\rfloor$, taking $A\ge1$ in (1). There are $O_{m,D,\eta}(1)$ windows. Each starts at $v\ge n$. For large $n$ inequality (1) is impossible, so at most $K$ pulled-back branch values occur per window.

Choose one finite branch $\beta$ for each cover. Mark each covered odd departure at index $i$ of the window by the pair $(\beta,F_i^{-1}(\beta))$ from any witnessing cover. There are at most $mK$ colors. From the first remaining odd departure jump to the **last** departure of its color, then process that last odd step and the even steps up to the next odd departure or the window end. Repeat. No processed color will be used again as a starting color, so this takes at most $mK$ iterations. An initial even run is included separately.

When the jump goes from $i$ to $j>i$, the intervening affine action fixes $\beta$ because its endpoint pullbacks agree. That nonempty word has slope $3^q/2^{j-i}\ne1$ and a unique rational fixed point with odd denominator, so $\beta$ is rational and 2-integral. The odd step after the jump has fixed point $-1$ and a run of even steps has fixed point $0$. A singleton color requires only these latter pieces. Thus over the entire prefix there are at most $R=O_{m,D,\eta}(1)$ nonempty segments, each with a rational 2-integral fixed center $c_l$ of logarithmic height $O_D(h+1)$. The number $R$ is bounded effectively from the color and window counts. With $o_t$ now counted from the original start and $u_t=2^t3^{-o_t}$, each segment $[p,q]$ gives the exact identity
$$u_q x_q-u_p x_p=c_l(u_q-u_p). \tag{2}$$
No period bound or external classification of rational cycles enters (2).

## Fixed forms on weighted unit coordinates

For a prefix of length $j$ satisfying (2) in at most $R$ segments, suppose $n\le 2^{(1-\epsilon)j}$ for fixed $0<\epsilon<1$. Set $\lambda=\epsilon/(8(R+2))$. In $[(1-\epsilon/2)j,(1-\epsilon/4)j]$ choose a gap $(a,a+\lambda j)$ free of segment boundaries. Telescoping (2) gives $u_j x_j=n+\sum_l c_l(u_q-u_p)$. Keep the terms at times $t\le a$ on the right and call their sum, including $n$, $F$. For the segment beginning at $p$ that contains the gap we obtain
$$F=u_p(x_p-c_l),\qquad v_2(F)\ge a+\lambda j. \tag{3}$$
The valuation follows from the omitted terms and $u_jx_j$, since every original center is 2-integral. We will choose $c$ small enough that $x_p\ge n$ exceeds the absolute value of any center for large $n$, so $F\ne0$.

Write the truncated form as $F=n+\sum_i b_i u_{t_i}$, omitting zero coefficients. The weights $b_i$ are sums or differences of at most two centers, after collecting equal endpoint times. They are 2-integral and have total logarithmic height $B=\sum_i h(b_i)\le L(1+h)$ for an effective constant $L=L(m,D,R)$. Put $Y_i=b_i u_{t_i}$ and use the seed and the $Y_i$ as coordinates. The initial form $F$ now has **fixed** coefficients equal to one. Every coordinate other than $n$ is a rational multiple of an $S$-unit, where $S=\{\infty,2,3\}$. Enlarge $R$ once if necessary to bound the number of coordinates as well.

For any surviving list $X$ of $d\ge2$ coordinates, at least one $Y_i$ survives. If $\|X\|_v$ is the maximum coordinate norm and $H(X)=\prod_v\|X\|_v$ is its projective height, then
$$e^{-B}\le\prod_{p\notin S}\|X\|_p\le e^B,\qquad H(X)\le 6^j e^B. \tag{4}$$
Outside $S$ the seed is integral and $|Y_i|_p=|b_i|_p$. Multiplying all local numerator/denominator bounds for the $b_i$ proves the first assertion; one surviving $Y_i$ suffices for the lower bound. For the second, the unweighted coordinate list has height at most $6^j$ by clearing powers of three. Multiplying its coordinates by the selected weights increases height by at most $e^B$.

Take the coordinate forms at $\infty$ and 3; at 2 replace one coordinate row by $F$. Whenever the seed is present its coefficient in $F$ will stay one, and we replace that row. With only weighted units, replace a coordinate $Y_l$ having nonzero coefficient in $F$. These are independent frames. In the first case the raw product of their evaluations in absolute value is $n|n|_3|F|_2\prod_i\prod_{v\in S}|b_i|_v$. In the second it is $|F/Y_l|_2\prod_i\prod_{v\in S}|b_i|_v$. Here the products range over surviving weights, and $v_2(Y_l)\le a+B/\log2$. Since $n\le 2^a$ and $\prod_{v\in S}|b_i|_v\le e^{h(b_i)}$, in both cases the raw product is at most $2^{-\lambda j}e^{2B}$. Dividing at each place by the $d$ local sup norms gives, by (4),
$$\prod_{v\in S}\prod_{l=1}^d\frac{|L_{v,l}(X)|_v}{\|X\|_v}
 \le H(X)^{-d}\exp[-\lambda j\log 2+(d+2)B]. \tag{5}$$

Choose the coefficient exponent $c>0$ small enough that for all sufficiently large $n$ we have $(R+2)B\le\lambda j\log2/2$, with $j=J$, and all segment centers have height less than $\log n$. This choice depends only on the displayed effective bounds since $h\le 1+c\log n$ and $\log n\le j\log2$. Together with (4), (5) is then at most $H(X)^{-d-\delta}$ for some fixed $\delta>0$. For example use $\delta=\lambda\log2/[2(\log6+1)]$, after also requiring $B\le j$. On any infinite sequence of such lists with nonzero $F$ and a fixed rational form for $F$, $h(F/Y_i)\ge\lambda j\log2-B$ while $h(F/Y_i)\le\log H(X)+O_F(1)$. This gives $\log H(X)\to\infty$.

If an unbounded sequence of starts violated the theorem, fix its coordinate count along a subsequence. The classical rational subspace theorem for the three places puts these vectors in finitely many proper rational hyperplanes. To use its integral statement, scale each vector to primitive integral coordinates. The normalized product and projective height are unchanged, and the product of the local sup norms over the three places then equals the height. Multiplication by its $d$th power gives the required unnormalized integral inequality, with any smaller positive exponent if strict inequality is required. Choose one containing an infinite subsequence and eliminate a coordinate with nonzero coefficient in its relation. Eliminate the seed if possible. Substitution then leaves the seed coefficient equal to one whenever it survives. The surviving $Y_i$ retain their original weights and heights; only the coefficients of $F$ change, to **fixed rationals** along this subsequence. The actual value and valuation of $F$ are unchanged. Thus (4) and (5) apply again at each dimension $d\ge2$, with the same $B$ bound. In dimension one a remaining seed gives $F=n$, whose valuation is at most $a$. A remaining weighted unit gives $F=c_1Y_i$ with fixed $c_1\ne0$ and $v_2(F)\le a+B/\log 2+v_2(c_1)$. Both contradict (3) along the unbounded subsequence. [Classical subspace theorem](../../../../sources/schlickewei-1976-p-adic-subspace-theorem.md)

Take $\epsilon=\eta/(1+\eta)$ so that $n\le 2^{(1-\epsilon)J}$. The contradiction proves the asserted uniform cutoff. For rational $\eta$, the preceding choices give a computable positive exponent $c$. This argument does not bound the heights of the successive fixed hyperplanes, so it gives no algorithm for the uniform cutoff $n_0$.


## Effective constants under the announced statement

For rational $\eta>0$, suppose the announced single-point effective subspace theorem holds. Then one can compute a valid pair $c,n_0$ from $m,D,\eta$, including the uniform cutoff. All constants in (1) are computable from this format. First impose $h\le1+c\log n$, $c\le1/(4A)$, and make $n_0$ large enough that $A(1+h+W)<\log n$ and $W\ge(\log n)/(8A)$. The number of windows, the number of pieces per window, and hence $R$ are now effectively bounded independently of $c,n$.

In (3), the initial form has a common denominator and numerator bounds with logarithmic sizes $B_0\le C_R(1+h)$. This follows by multiplying the bounded list of rational center denominators. The explicit hyperplane-elimination estimate for boundedly many pieces uses only (2), (3) and this coefficient bound. In dimension $d$ the reported single-point theorem either bounds $h(X)$ by an explicit multiple of $1+B$, or supplies a relation of height at most $4^d(d+1)^2(1+B)$. Substitution multiplies $1+B$ by at most $2+4^R(R+2)^2$ after enlarging $R$ to bound the coordinate dimension. The comparison $h(F/u)\ge\lambda j\log2$ and at most $R$ substitutions therefore give $j\le C_{m,D,\eta}(1+h)$ with computable $C_{m,D,\eta}$ unless (3) vanishes at a segment entrance. Each center has rational logarithmic height $\le C_D(1+h)$ with computable $C_D$. Choose $c$ still smaller so that $C_D(1+h)<\log n$ and $C_{m,D,\eta}(1+h)<J$ for all sufficiently large $n$, and increase $n_0$ accordingly. Both alternatives are then excluded. The public archive contains a theorem statement with a proof placeholder. [Explicit elimination bounds](../powered-parity-blocks-force-nearly-full-seed-height.md#eliminating-exceptional-hyperplanes) · [Announced statement and status](../../../../sources/alpoge-2026-announced-effective-subspace.md)

## Examples and scope

The fixed family $y^2=z+1$ and $y^2=6(z+1)$ belongs to this class. For $n=2^{2k}-1$, its images contain all states through clock $2k-1$, when none is below $n$. Thus even allowing tiny coefficients, no uniform logarithmic time coefficient less than one suffices. This follows from $x_j+1=2^{2k-j}3^j$, square for even $j$ and six times a square for odd $j$. At $n=360443$ the finite certificate also chooses one quadratic from two observed sites. The five quadratics assigned to its first fifteen shortcut departures produce six colors and just two last-occurrence groups. The four resulting pieces satisfy (2). It replays the known $3x+d$ cycle controls as well. A bounded cycle can have all odd phases covered; the theorem concerns large starts for $d=1$. [Certificate](check_moving_cover_segments.py) · [Receipt](check_moving_cover_segments.json)

The fixed-thin-set result allows an arbitrarily complicated family chosen once. Here the family can change at every start within the stated degree, count and coefficient bounds. Applying the theorem at future minima on a hypothetical nonrepeating orbit would force every cover of each such undescended prefix to exceed one of those bounds. We do not know that a single such prefix must be covered, and the theorem does not force unrestricted descent. Novelty undetermined. [Fixed-set result](../descent-or-exit-from-every-fixed-thin-set/README.md)
