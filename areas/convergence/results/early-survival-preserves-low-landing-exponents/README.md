---
id: early-survival-preserves-low-landing-exponents
kind: result
title: Early adjacent survival preserves power exponents for single-arm low landings
status: written
claim: >
  For positive shortcut 3x+1, in a full rank-k shell condition on the two
  adjacent traces being disjoint through k on separate clocks. At the
  first entrance to a cutoff of binary rank floor(k^alpha), 0<alpha<1,
  any event on the grade and site of either specified arm costs at most
  k^epsilon times its ordinary one-arm probability, up to arbitrary
  inverse-power error. Consequently every power bound on the rotated
  low-pair miss transfers to any strictly smaller power on the genuine
  conditional 8k miss. A low-pair exponent above one half would give
  direct summability. A rate for the low-pair miss is open.
authors:
  - Codex research team (GPT-6, directed by Santiago Armstrong)
created: 2026-12-01
depends_on: [extra-ternary-digits-of-a-syracuse-offset, local-law-for-the-grade-and-first-landing, both-surviving-arms-reach-small-values]
assumes: [leen-2026-brownian-collatz-orbits]
certificates: [check_progression_endpoints.py]
evidence: [check_progression_endpoints.json]
tags: [convergence, adjacent-orbits, first-passage, shortcut, conditioning]
---

# Early adjacent survival preserves power exponents for single-arm low landings

## Statement

Use $T(2v)=v,\ T(2v+1)=3v+2$. Choose $n$ uniformly from the integers of $[2^k,2^{k+1})$. For $n,n+1$ write $M$ for the least $\max(i,j)$ such that $T^i(n)=T^j(n+1)$, or infinity, and put $A_k=\{M>k\}$. Fix $0<\alpha<1$ and let $R=2^{\lfloor k^\alpha\rfloor}$. For $i=0,1$, let $Z_i$ be the pair consisting of the number of odd departures and the first physical shortcut site in $[1,R]$ for the arm from $n+i$. Use a cemetery state on nonentry. Let $\nu$ be the ordinary, unconditioned distribution of $Z_0$.

For every $\epsilon,D>0$ there is a constant such that, uniformly in every set $E$ of grade-site pairs and the cemetery and for each **specified** $i$,
$$
 \Pr(Z_i\in E\mid A_k)\le C_{\alpha,\epsilon,D}k^\epsilon \nu(E)
                            +O_{\alpha,\epsilon,D}(k^{-D}).                 \tag{1}
$$
This inequality concerns a full joint mark on one arm. Knowing an actual source's leading cell and remaining time can be implemented in this mark by the decoder in the [local law](../local-law-for-the-grade-and-first-landing/README.md), outside its stated small exceptions.

Fix also $0<\beta<\alpha$. Let $b_k$ be the [rotated low-pair miss probability, equation (2a)](../independent-grade-and-landing-test-adjacent-meetings/README.md), with $h=\lfloor k^\beta\rfloor$ and cutoff rank $m=\lfloor k^\alpha\rfloor$. These two actual low orbits each have $\lfloor k/8\rfloor$ shortcut steps and may arrive at a common site at different clocks. For every $\epsilon>0$, $q>1$ and $D>0$,
$$
 \Pr(M>8k\mid A_k)\le C_{\alpha,\beta,\epsilon,q,D}\,
                     k^\epsilon(b_k+k^{-D})^{1/q}+O(k^{-D}).               \tag{2}
$$
In particular if $b_k=O(k^{-s})$, $s>0$, then $r_k(12)=\Pr(M>12k\mid A_k)=O(k^{-s'})$ for every $0<s'<s$. For $s>1/2$ choose $1/2<s'<s$. Since $\Pr(A_k)\asymp k^{-1/2}$, the raw $12k$ misses are then summable. The low-pair inequality required for this consequence remains open.

## Forgetting an initial arithmetic progression

We first compare integer states, before any stopping at $R$. Use the odd-only Syracuse map $S(x)=(3x+1)/2^{v_2(3x+1)}$ for this portion of the argument. Fix $0<\lambda<1$, $l\le k^\lambda$ and an arbitrary residue $r\bmod 3^l$. Let $x$ be uniform on odd integers of $[X,2X)$ in that residue, where $2^{0.9k}\le X\le 2^{1.1k}$. Compare this law with an ordinary uniform odd integer in the same octave. Take $b=\lfloor k/100\rfloor$. For the first $b$ odd departures let $t$ be the sum of their binary valuations and $v=S^b(x)$. The two laws of $(t,v)$ have total variation difference $O_{\lambda,D}(k^{-D})$ for every $D$, uniformly in $r,l,X$ in these ranges.

Here is the count. For a word $a=(a_1,\ldots,a_b)$ of positive valuations with total $t$, write
$$
 S^b(x)=3^b 2^{-t}x+F_b(a),\qquad
 F_b(a)=\sum_{j=1}^b3^{b-j}2^{-(a_j+\cdots+a_b)}.
$$
Its offset satisfies $0<F_b<3^b$. Let $P_j(t,z)$ be the joint geometric-word mass at this total and offset $z\bmod 3^j$, where the letters have mass $2^{-a_i}$. Word reversal leaves this joint law unchanged. Each word of total $t$ has mass $2^{-t}$. An odd endpoint $v$ lifts integrally to the prescribed progression exactly when
$$
 F_b(a)\equiv v-3^b2^{-t}r\pmod {3^{b+l}}.
$$
Indeed $x=2^t(v-F_b(a))/3^b$. The congruence forces integrality at every inverse odd step: reduce the equation modulo three to perform the last step and then iterate. Since $v$ is odd and every exponent is positive, each integral inverse is odd and has the required forward valuation. On the interior interval
$$
 I_t=[3^b2^{-t}X+3^b,\ 2\cdot3^b2^{-t}X)
$$
every such lift is positive and in the octave. Thus the number of sources reaching this $v,t$ is $2^tP_{b+l}(t,v-3^b2^{-t}r)$. In the ordinary odd octave it is $2^tP_b(t,v)$.

The two source denominators are $X/(2\cdot3^l)+O(1)$ and $X/2+O(1)$. In an odd interval of length at most $3^b2^{-t}X$ each residue modulo $3^{b+l}$ occurs at most $X2^{-t-1}3^{-l}+1$ times. For $t\le3b$ this main count is exponentially large in $k$. Consequently the summed absolute difference of the two normalized interior laws is bounded, up to a constant and exponentially small denominator errors, by
$$
 \sum_t\sum_{z\bmod3^{b+l}}
   |P_{b+l}(t,z)-3^{-l}P_b(t,z\bmod3^b)|.
$$
The translation used above is a multiple of $3^b$ at each fixed total, so it permutes terms without changing the uniform lift in this expression. The [oversampled offset estimate](../extra-ternary-digits-of-a-syracuse-offset/README.md) bounds the sum by $O_{\lambda,D}(k^{-D})$ on central totals. In applying it one may use any exponent strictly between $\lambda$ and one to absorb $b=\lfloor k/100\rfloor$. Outside $|t-2b|\le C_D\sqrt{b\log b}$ the two geometric measures have total mass $O_D(k^{-D})$ by the negative-binomial tail.

For $t\le3b$ the only endpoints omitted by the common interior belong to two strips of length $O(3^b+1)$. Counting each candidate odd endpoint against every possible word with total at most $3b$ gives at most $O(3^b2^{3b})$ source/word choices up to polynomial factors. Even after dividing by the smaller source denominator this is exponentially small. Lastly, odd residues modulo $2^{3b+1}$ are exponentially close to uniform on each actual odd octave or ternary progression, since their period count is $\gg X/(2^{3b+1}3^l)$. They decide whether the first $b$ valuations have total at most $3b$: a full word below the cap occupies one odd binary cylinder. Its complementary probability is the geometric upper tail plus an exponential error, hence exponentially small in $b$. This proves the comparison of the full integer output and the spent clock.

## What a fixed prefix does to the first low site

Set $u=\lfloor k^\lambda\rfloor$. In either arm fix its low $u$ binary digits. They determine the first $u$ shortcut parities, including the odd departure count $s$. The remaining quotient runs through the consecutive high binary integers. Its physical state at clock $u$ forms a progression of stride $3^s$ in an interval with underlying octave scale $X_0=2^{k-u}3^s$. Replacing the exact interval by $[X_0,2X_0)$ changes its uniform distribution by exponentially little. Indeed the affine intercept is at most $(3/2)^u$ up to an absolute factor, by the all-odd recurrence, and the translated original octave differs by at most its one endpoint. Here the intercept is the difference between the actual state and $3^s2^{-u}(n+i)$. Rounding either endpoint costs at most one progression site, of relative mass $O(3^s/X_0)=O(2^{u-k})$. This and the intercept divided by the full width $X_0=2^{k-o(k)}$ are exponentially small. Every state up to this clock is at least $2^{k-u}$.

Strip the initial powers of two from that progression. Valuations $e>C_D\log k$ have mass $O_D(k^{-D})$ since the stride is odd and the progression has $2^{k-u}+O(1)$ terms. At any retained $e$ the odd part is uniform in an odd progression of modulus $3^s$ in $[X,2X)$, $X=2^{-e}X_0$. Apply the comparison above to its first $b$ Syracuse steps. Outside exponentially small mass, $t\le3b$; all these iterates and their intervening shortcut sites exceed $R$ because they are at least $2^{-3b}X$. From the coupled integer $v$ the rest of the low passage is deterministic. Exactly $b$ odd departures have elapsed since this odd start under both laws. It follows that the law of total grade and site for the prefix equals that from an ordinary odd octave $[X,2X)$ with the initial $s$ grades restored, to $O_D(k^{-D})$ on arbitrary events. This coupling costs no conditioning on a later trajectory.

Compare this last ordinary law with $\nu$. Call the prefix typical when
$$
 |2s-u|\le C_D\sqrt{u\log k}.
$$
Put $d=\log(4/3)$, $\theta=\log_2 3$, $\mu=\log(2^k/R)/d$ and $V=2(\log 2/d)^2\mu$. At a total grade $a$ the odd-source Gaussian in the [marked local law](../local-law-for-the-grade-and-first-landing/README.md) has center $s+\mu_X$ and variance $V_X=2(\log 2/d)^2\mu_X$, with $\mu_X=\log(X/R)/d$. The odd-octave proof there works at real $X$ of this size. Leen's input allows real source scales, and the phase in that proof before specializing to a dyadic octave is $2^{-\{\log_2(2X/y)+(a-s)\theta\}}$. With this $X$ it is exactly $2^{-\{a\theta-\log_2 y\}}$, the phase in the unconditioned shell. The cutoff $R$ is the same for the landing functional. In addition
$$
 s+\mu_X-\mu=(2s-u-e)\log(2)/d,\qquad |V_X-V|=O(u+e).
$$
On every fixed moderate band $|a-\mu|\le K\sqrt{k\log k}$ the ratio of the two Gaussian densities is $1+O_{\lambda,K,D}(k^{-c_\lambda})$ for some $c_\lambda>0$. Expanding the log ratio costs $O((u/k)\log k+\sqrt{u/k}\log k+k^{-1/2}(\log k)^{3/2})$. Stirling's estimate gives the same comparison to the calibrated binomial atom. The odd-octave local law's relative errors stay power-small here: its intermediate source has log scale comparable to $k$, and $\log R$ is comparable to $k^\alpha$. Choosing $K$ after the requested error order also discards both grade tails at that order. Sum the relative marked comparisons against the sections of $E$ over integer grades, increasing the input order for the additive errors. The cemetery costs an arbitrary inverse power on both laws. Uniformly over typical prefixes and the two named arms this proves
$$
 \left|\Pr(Z_i\in E\mid \text{prefix})-\nu(E)\right|
        \le C k^{-c}\nu(E)+C_Dk^{-D},                                    \tag{3}
$$
with $c>0$ depending on $\alpha,\lambda$ and constants allowed to depend on $D$.

## Applying early survival

Let $W_u$ be counted nonmerger of the adjacent pair through $u$: equality at the same clock is counted when both cumulative odd counts also agree. It depends only on the low $u$ bits of $n$, equivalently on those of $n+1$, and $A_k\subseteq W_u$. The established [survival comparison](../both-surviving-arms-reach-small-values/README.md) gives $\Pr(W_u)\ll u^{-1/2}$ and $\Pr(A_k)\asymp k^{-1/2}$. The low binary residues in the high octave are uniform on each arm. The associated length-$u$ parity word is uniformly distributed, by the triangular parity coding, so the probability of an atypical $s$ is $O_D(k^{-D})$ after choosing $C_D$. Weight (3) by $W_u$ on each typical prefix, and bound all atypical prefixes by their full ordinary mass. Divide by $\Pr(A_k)$ and increase all error orders before the division. This gives (1) with $k^{(1-\lambda)/2}$ in place of $k^\epsilon$. Choosing $\lambda$ sufficiently close to one gives the stated exponent. No assertion of independent landings on the two genuine arms is needed.

For (2), the [calibrated pair-test proof](../local-law-for-the-grade-and-first-landing/README.md) assigns a target per leading cell. Its ordinary failure mark $E$ is determined by the grade and physical landing: decode the cell, then test whether its target occurs on the low trace by $24\lfloor k/8\rfloor$. That proof bounds $\nu(E)$ by $C_{q,D'}(b_k+k^{-D'})^{1/q}$. Each actual arm enters by $5k$ off ordinary mass $O_{D'}(k^{-D'})$, and decoding and translated-cell errors have the same arbitrary-power bound. These exceptions can be divided by $\Pr(A_k)$ directly. Apply (1) separately to the two named failure marks and take a union bound, choosing input orders as large as needed. When both marks succeed the arms share a site by $8k$. This proves (2).

On the controls $3x+d'$ with $d'=5,7,13,61$, opposite divisibility by $d'$ prevents meetings at every deadline. A positive fraction of adjacent starts have this property and the parent rotated test has a positive limiting lower bound. The passage law and counted-survivor normalization used here apply to $d'=1$. Novelty undetermined.

## Certificates

The [exact progression audit](check_progression_endpoints.py) computes the joint output law on each odd progression and on the whole octave. It independently reconstructs the inverse-word counts on the prescribed total slices, including both word-dependent boundary strips. The total variation distances use all totals, including those outside the inverse-word audit. Twelve finite progression settings and eleven complete high shells are recorded in the [receipt](check_progression_endpoints.json). At positive rank 16 and ternary depth one, the progression-size-weighted mean total variation distances after one, seven and twenty odd iterations are respectively $357913941/536870912$, $58193425/134217728$ and $184748459/1073741824$. These clocks illustrate finite arithmetic and are distinct from the asymptotic choice $b=\lfloor k/100\rfloor$.

On the same positive high shell, all 65,536 adjacent pairs, the 44,544 pairs satisfying $W_8$, and the 40,295 genuine $A_{16}$ survivors give distinct denominators. The respective counts whose left arm first reached $[1,256]$ at a site equal to $1\bmod3$ by clock 192 are 32,550, 22,097 and 20,066. All three populations contain the same 72 pairs missing through 192. These finite counts verify the selection definitions. They do not estimate the constants in (1) or (2).
