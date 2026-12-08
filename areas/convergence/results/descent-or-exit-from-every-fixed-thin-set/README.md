---
id: descent-or-exit-from-every-fixed-thin-set
kind: result
title: A large odd start must descend or leave any fixed thin set
status: written
claim: >
  For each Serre-thin E in Q and each eta>0, every sufficiently large positive
  odd n under the unabsorbed shortcut 3x+1 map has, by ceiling((1+eta) log₂ n)
  steps, a state smaller than n or an odd state outside E. Every positive orbit without
  repeated states has a non-thin set of odd values, and only finitely many
  positive cycles can have all their odd states in E. Only the optional computation
  of a uniform threshold and full cycle list assumes the announced effective subspace theorem.
depends_on: [rational-cover-images-have-zero-orbit-density, powered-parity-blocks-force-nearly-full-seed-height]
assumes: [walsh-1992-quantitative-runge, schlickewei-1976-p-adic-subspace-theorem, serre-1992-thin-sets, alpoge-2026-announced-effective-subspace]
authors:
  - Codex Diophantine research (GPT-6, directed by Santiago Armstrong)
  - Codex structural research (GPT-6, directed by Santiago Armstrong)
  - Codex arithmetic research (GPT-6, directed by Santiago Armstrong)
created: 2026-12-08
certificates: [check_thin_set_windows.py]
evidence: [check_thin_set_windows.json]
tags: [thin-sets, descent, rational-covers, runge, subspace-theorem]
---

# A large odd start must descend or leave any fixed thin set

## Statement

Let $T(x)=x/2$ for even $x$, and $T(x)=(3x+1)/2$ for odd $x$, including the positive cycle $1,2$. Fix a Serre-thin set $E\subset\mathbb Q$ and $\eta>0$. For all sufficiently large positive odd $n$, one of the following occurs by shortcut clock $J=\lceil(1+\eta)\log_2 n\rceil$, counting the initial site at clock zero:

* A state is smaller than $n$.
* An odd state lies outside $E$.

Consequently the odd values of every positive orbit with no repeated state form a **non-thin** subset of $\mathbb Q$. Every tail of that orbit has infinitely many odd states outside each prescribed thin set. Only finitely many positive cycles have all their odd states in $E$. The theorem leaves open the behavior of trajectories after they leave the specified set.

Here thin means contained in a finite union of rational images of degree-at-least-two covers and a finite set. One can work with finite maps $\pi:C\to\mathbb P^1$ from smooth projective geometrically integral curves over $\mathbb Q$. Completing and normalizing an integral curve changes the possible images at only finitely many omitted or singular points. If an integral source splits geometrically, its rational points are in the intersections of its distinct conjugate components, again a finite exception on a curve. A nontrivial cover has a finite geometric branch value: ramification over infinity alone contributes at most $\deg\pi-1$, insufficient for the Riemann–Hurwitz formula. Examples include any finite union of images $c\mathbb Q^d+\beta$ with rational $c\ne0$, $\beta$ and integer $d\ge2$. [Serre's definition](../../../../sources/serre-1992-thin-sets.md)

## Proof

### The price of distinct branch values

For each fixed finite family of covers there are constants $K,C$ with the following property. If rational hits from the family in a shortcut window of length $W$ supply more than $K$ distinct finite branch values in the starting coordinate, the positive integer start satisfies
$$\log(2+n)\le C(W+1).$$
Here the value attached to a branch value $\beta$ at clock $i$ is $F_i^{-1}(\beta)$, where $F_i(X)=(3^{a_i}X+c_i)/2^i$ on the given word. Both affine coefficients have logarithmic height $O(W+1)$ by the integer recurrence for the word.

Let $s$ be the maximum number of finite branch values of one cover. The bounded splitting field at infinity in the rational-cover window theorem works simultaneously for this finite family: take the compositum of the finitely many coefficient fields and the least common multiple of their ramification indices. All affine slopes are products of powers of 2 and 3. Thus a single local field at infinity contains every completed factor, with degree bounded by a constant $M$ independent of $W$. [Splitting at infinity](../rational-cover-images-have-zero-orbit-density/README.md#growing-global-degree-and-bounded-degree-at-infinity) Choose $r$ with $2^r>M$ and put $K=(r-1)s$. More than $K$ distinct branch values allow us to select $r$ factors in order, each introducing a new branch value. On each geometric component of their product the global degree is at least $2^r$. Each closed pole of $X$ on a geometrically integral component defined over $\mathbb Q$ has local degree at most $M$, so there are at least two closed poles. If $n$ is a branch value of one retained factor, $n=F_i^{-1}(\beta)$ for one of finitely many fixed $\beta$, giving the height bound directly. Otherwise a rational tuple lies on a unique geometric component, defined over $\mathbb Q$.

For each fixed cover choose a primitive function-field generator integral over $\mathbb Z[z]$, where $z$ is its projection. One obtains it from any primitive generator by multiplying by a polynomial in $\mathbb Z[z]$ clearing the denominators of its monic equation. Its minimal equation $P(z,Y)$ is monic in $Y$ with integer polynomial coefficients. For each retained index replace $z$ by $F_i(X)$ and multiply the generator by $D=2^{W\max\deg_z P}$, the maximum taken over the fixed models. The new monic equation $P_i(X,Y)=D^{\deg_Y P}P(F_i(X),Y/D)$ has integer coefficients, bounded bidegrees and coefficient logarithmic heights $O(W+1)$. Each new coordinate $Y_i$ takes an integer value at the rational lift above $n$, since it is regular there and integral over $\mathbb Z[X]$.

Over $\mathbb Q[X]$ the algebra given by these $r$ separate monic equations is free on the product monomial basis. Its generic degree $d$ is bounded. Among the integers $1\le t\le 1+(r-1){d\choose2}$, some $t$ makes $y=\sum_i t^{i-1}Y_i$ separate the geometric generic tuples (here $i=1,\ldots,r$ indexes the retained factors). Each pair gives a nonzero polynomial of degree at most $r-1$ in $t$. The characteristic polynomial of multiplication by $y$ has bounded bidegrees and coefficient logarithmic heights $O(W+1)$ by its fixed-size determinant. The monic irreducible factor $G(X,Y)$ defining the chosen component has the same bounds. Indeed these factors have coefficients in $\mathbb Z[X]$ by integral closedness. Substitute $Y=X^B$ with $B$ larger than the fixed $X$-degree of the characteristic polynomial. No coefficients of that polynomial or its factors collide. A univariate integer polynomial of bounded degree and height $H$ has integer factors of height at most $(2+H)^{O(1)}$ by the Cauchy root bound and the elementary symmetric formulas.

Separation makes $y$ primitive on the component. Its two closed poles of $X$ imply that $G$ has at least two irreducible factors over $\mathbb Q((1/X))$, equivalently at least two rational conjugacy classes of Puiseux expansions at infinity. Walsh's Theorem 1(1), with the 1995 correction, bounds $\log(2+|X|)$ by $O_{\deg G}(1+\log(2+H(G)))$ for every integral pair on this plane model. Apply it to the pair $(n,y)$ just constructed. The $X$-degree is positive because the component is geometrically integral, the generator is primitive and the geometric degree over the $X$-line exceeds one. [Quantitative Runge theorem and correction](../../../../sources/walsh-1992-quantitative-runge.md)

### Most odd sites must follow a finite graph

Choose one finite branch value $\beta$ from each cover, retaining each distinct value once. Fix a parity word for a window. At a covered odd site $v=T^i(n)$ attach the chosen $\beta$ of any witnessing cover. If the same $\beta$ gives the same pullback point at indices $i<j$, the intervening affine map $G=(3^q X+c)/2^{j-i}$ fixes $\beta$. Consequently $\beta=c/(2^{j-i}-3^q)$ is rational, with odd denominator, and
$$3^q(T^i(n)-\beta)=2^{j-i}(T^j(n)-\beta).$$
In particular $T^i(n)\equiv\beta\pmod{2^{j-i}}$ in $\mathbb Z_2$. Two 2-adic inputs congruent modulo $2^m$ have the same next $m$ departure parities by induction on $m$. The actual 2-adic map therefore takes $\beta$ back to itself along this intervening word. At $\beta=-1/3$ this is impossible because its first step is 0, which remains 0.

Let $B$ be the finite set of chosen rational, 2-adically odd branch values other than $-1/3$. For each $\beta\in B$ put $a_\beta=v_2(3\beta+1)\ge1$ and $S(\beta)=(3\beta+1)/2^{a_\beta}$. Choose $k\ge1$ so that distinct elements of $B$ differ modulo $2^k$, that $k>a_\beta$ for every $\beta$, and that $S(\beta)$ differs modulo $2^{k-a_\beta}$ from every $\gamma\in B$ other than $S(\beta)$. All quantities here are defined by finite rational arithmetic.

Call an odd site good if it is congruent modulo $2^k$ to some $\beta\in B$. A covered odd site that fails this test is bad. For a fixed chosen branch at bad sites, any one pullback point occurs at most $k$ times. Indeed nonrational branches, branches with even denominator, and $-1/3$ cannot repeat their pullback; for a remaining 2-adic integer branch the equality above forbids two such times separated by $k$ or more. This also treats even branches since each marked site is odd. With $b$ chosen values, each point accounts for at most $bk$ bad occurrences. The preceding height bound gives constants $K',C$ for which more than $K'$ bad sites in a length-$W$ window from $n$ implies $\log(2+n)\le C(W+1)$.

At a good site $v\equiv\beta\pmod{2^k}$, the true division exponent $v_2(3v+1)$ is $a_\beta$, and the next odd site agrees with $S(\beta)$ modulo $2^{k-a_\beta}$. If it too is good, its branch center is exactly $S(\beta)$. Consecutive good odd sites thus trace the finite directed graph on $B$ with the single possible edge $\beta\to S(\beta)$. A run of good sites has at most $|B|$ transient vertices, followed, if it continues, by repetitions of one graph cycle and a partial lap. Each good odd jump has shortcut word $1\,0^{a_\beta-1}$.

It follows that any shortcut window with all odd sites covered and a bounded number of bad sites has a word consisting of a bounded number of powers from a fixed finite dictionary. The dictionary contains the two single letters and the concatenated jump words of every graph cycle, and may include all their rotations. Each bad jump uses a single 1 and a possibly long power of 0. Initial or terminal fragments of an even run cost one power of 0, and partial graph laps have bounded length. These bounds depend only on the covers, $k$, and the number of bad sites.

### The fixed-dictionary height estimate

For any fixed finite dictionary of nonempty binary words, integer $r$, and $0<\epsilon<1$, take an actual length-$j$ shortcut trace from $n\le2^{(1-\epsilon)j}$ consisting of at most $r$ powers from that dictionary. For all sufficiently large $j$ some powered piece begins on a true cycle whose period is at most its generator length. We recall the qualitative argument so the Diophantine input is explicit. [Fixed-dictionary proof](../powered-parity-blocks-force-nearly-full-seed-height.md#the-fixed-dictionary-comparison) · [Classical subspace theorem](../../../../sources/schlickewei-1976-p-adic-subspace-theorem.md)

Write $u_t=2^t3^{-o_t}$ for the inverse slope up to clock $t$, where $o_t$ counts odd departures. For a generator $B$ its affine action has a fixed rational point $c_B$ of odd denominator. Across a powered piece from $p$ to $q$, $u_q x_q-u_p x_p=c_B(u_q-u_p)$. Set $\lambda=\epsilon/(8(r+2))$. In $[(1-\epsilon/2)j,(1-\epsilon/4)j]$ choose a gap of width $\lambda j$ with no join in its interior, with left endpoint $a$. Such a gap exists by counting joins. Truncate the telescoping identity at the left of the gap, retaining unit terms from joins $t\le a$ and the seed $n$. This rational linear form $F$ equals $u_p(x_p-c_B)$, for the piece covering the gap and its first site $p$. The omitted terms and $u_jx_j$ have 2-adic valuation at least $a+\lambda j$. If $F=0$, the generator fixes its true integer starting site, giving the stated cycle.

Otherwise $v_2(F)\ge a+\lambda j$. In any sequence with $j\to\infty$ we can fix the piece list and the form on a subsequence. Use coordinate forms at $\infty$ and 3, and at 2 replace the $n$-coordinate by $F$, whose seed coefficient is one. On the vector of $n$ and the surviving $u_t$ (including $u_0=1$ for the constant), the product of form values at these three places is at most $2^{-\lambda j}$, since $n\le2^a$ and the units have product one. All coordinates are $S$-integers, and each surviving list of dimension at least two contains an $S$-unit, so its projective height is the product of the local sup norms at these places. The affine height is at most $6^j$; clearing powers of three shows this directly. The classical subspace theorem places these vectors in finitely many proper hyperplanes. Fix one hyperplane along an unbounded subsequence and eliminate a coordinate with nonzero coefficient, eliminating $n$ whenever possible. If $n$ survives its coefficient in $F$ stays one. If only units survive, replace a coordinate with nonzero coefficient in $F$ at 2; the product is now $|F/u_t|_2\le2^{-\lambda j}$. The height bound persists. Repeating reduces to dimension one: a remaining seed gives $F=n$ of valuation at most $a$, and a remaining unit gives $F=c u_t$ for a fixed nonzero rational $c$ with valuation at most $a+v_2(c)$. Both contradict $v_2(F)\ge a+\lambda j$ for large $j$. This argument uses only the published qualitative subspace theorem.

### Descent or exit

Suppose every site through clock $J$ is at least $n$ and every odd site is in $E$. Take $n$ above all positive integers in the fixed finite exceptional set, so every odd site is covered. Split the $J$ departure positions into contiguous windows of length at most $W=\lfloor c\log n\rfloor$, choosing $c>0$ small enough that $C(W+1)<\log n$ for all sufficiently large $n$. The number of windows is bounded in terms of $E$ and $\eta$. Each starts at a state at least $n$ and hence has at most $K'$ bad odd sites. Their concatenation has at most a fixed number of powered pieces from the same finite dictionary.

Apply the fixed-dictionary estimate with $j=J$ and $\epsilon=\eta/(1+\eta)$. Its height condition follows from the ceiling in $J$. Since $J\to\infty$, a piece must start on a cycle of bounded period. Only finitely many states lie on cycles of any fixed bounded period: each parity word has a unique rational fixed point because $3^q\ne2^l$ for $l>0$. Their heights are bounded independently of $n$, contradicting the assumption that all sites are at least $n$. If the covering family is empty, a sufficiently large initial site already lies outside $E$. This proves the time bound.

On a positive orbit with no repeated state all states are distinct and tend to infinity. There are arbitrarily large odd sites $n$ which minimize their entire subsequent odd tail. Every intervening even state is a power of two times the next odd state, so the same lower bound holds on the shortcut tail. The descent alternative is impossible there, giving arbitrarily late exits from $E$. A cycle contained in $E$ on all odd phases has a bounded odd minimum by the same argument. Each such minimum determines just one positive cycle, proving finiteness.

## Consequence for a specified family

For a given positive odd start and an explicit union consisting of a finite exceptional set and the rational images of the specified finite covers, one can decide whether the entire odd orbit stays in that union. Test each odd state for membership and for repetition. Membership is decidable by finding rational points in a finite, zero-dimensional fiber. An exit certifies a negative answer and a repeated state with no previous exit certifies a positive one. An infinite run without either outcome would be an orbit with no repeated state inside a thin set. This argument requires membership to be tested for the specified union; an arbitrary subset of such a union need not have decidable membership.

**Optional effective uniform bound, conditional on the announced effective subspace theorem.** For an explicitly given union and rational $\eta>0$, the strengthened powered-word estimate gives a computable threshold in $n$. The fixed cover equations determine the infinity field and its degree, the fixed-size determinant height bounds and Walsh’s constants by algebraic number arithmetic. The graph, $k$, and $K'$ are finite computations. With $C$ rounded upward, choose rational $0<c<1/(4C)$ and increase the initial cutoff until $W\ge c\log n/2$. This bounds the number of windows explicitly in terms of $c,\eta$. For each window there are at most $K'+1$ good runs, each with at most $|B|$ transient vertices, one powered lap and at most $|B|+1$ partial-lap or truncated jumps, each jump of length at most $\max(\{1\}\cup\{a_\beta\})$. These counts bound both the piece count and the total generating length in the effective powered-word theorem. The maximum height of a cycle of bounded period is computable by enumerating its finite list of parity words. Taking $\eta=1$ therefore bounds the least odd site of every cycle contained on the odd clock in this specified union. From each odd candidate below the cutoff, apply the unconditional exit-or-repeat procedure, retaining and deduplicating contained cycles. This conditional enumeration uses the announced effective subspace statement. The descent-or-exit theorem and the pointwise decision procedure above use the classical theorem. [Announced statement and publication status](../../../../sources/alpoge-2026-announced-effective-subspace.md) · [Effective powered-word estimate](../powered-parity-blocks-force-nearly-full-seed-height.md#eliminating-exceptional-hyperplanes)

## Sharpness and controls

The coefficient of $\log_2 n$ cannot be reduced below one, even for the single fixed thin set
$$E=\{t^2-1:t\in\mathbb Q\}\ \cup\ \{6t^2-1:t\in\mathbb Q\}.$$
For $n=2^{2k}-1$ the shortcut states $x_j=2^{2k-j}3^j-1$ are odd and at least $n$ for $0\le j\le2k-1$, by the literal odd-step recurrence. For even $j$, $x_j+1$ is a square. For odd $j$, it is six times a square. Every displayed site belongs to $E$ through clock $\log_2(n+1)-1$. This shows why even a rational periodic branch value, here $-1$, must be handled in the proof.

The finite certificate replays the shortcut phases, the odd jump words and concrete examples. For a fixed positive $3x+d$ cycle, its finite list of odd states is itself a thin set; a sufficiently large starting-value threshold can coexist with all its phases. Tests on the $d=5,7,13,61$ controls compare their actual dynamics. The theorem is stated only for $d=1$. [Certificate](check_thin_set_windows.py) · [Receipt](check_thin_set_windows.json)

The earlier cover result obtains density zero for covers with two distinct finite geometric branch values. A single translated power can have just one such value, and a union can join several different rational branch orbits. The present argument handles both, giving an exit on the same individual trajectory or an actual descent. Non-thinness concerns visits outside each fixed set and gives no positive lower density of such visits. Novelty undetermined. [Fixed-cover density result](../rational-cover-images-have-zero-orbit-density/README.md)
