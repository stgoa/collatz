---
id: few-entrance-clocks-can-be-selected-by-leading-digits
kind: result
title: Leading digits cannot select a small list containing the low entrance clock
status: written
claim: >
  For positive shortcut 3x+1, let m=floor(k^alpha) for fixed 0<alpha<1.
  At most J prescribed clocks per leading-m-bit cell on average capture
  the ordinary first-2^m clock by 12k with probability at most
  O_D(J sqrt(m/k) (log k)^(5/2) + k^(-D)) for every fixed D.
  A fixed positive power of the bound applies to either true surviving
  arm. A deterministic count of unsafe clocks per cell consequently
  bounds missed meetings with the original separate deadlines.
authors:
  - Codex research team (GPT-6, directed by Santiago Armstrong)
created: 2026-12-01
depends_on: [one-ordinary-entrance-clock-tests-adjacent-survivors]
assumes: [leen-2026-brownian-collatz-orbits]
certificates: [check_clock_lists.py]
evidence: [check_clock_lists.json]
tags: [convergence, first-passage, adjacent-orbits, shortcut, concentration]
---

# Leading digits cannot select a small list containing the low entrance clock

## Statement

Use the positive shortcut $T(2v)=v$, $T(2v+1)=3v+2$. In the integer shell $I_k=[2^k,2^{k+1})$ let $n$ be uniform. Fix $0<\alpha<1$, $m=\lfloor k^\alpha\rfloor$ and $R=2^m$. Divide the shell into $R$ equal aligned cells $Q$ according to the leading $m$ variable bits. For an ordinary start $n$ let $\lambda$ be its first clock in $[1,R]$ and $y$ the site, with a cemetery on nonentry. All deadlines include their endpoints.

Give every cell any set $E_Q\subseteq\{0,\ldots,12k\}$ of clock indices. The lists may depend on the whole deterministic map. Set $J=R^{-1}\sum_Q |E_Q|$. For every fixed $D>0$, uniformly over the lists,
$$
 \Pr\{\lambda\in E_{Q(n)}\}
 \le C_{\alpha,D}\left[J\sqrt{m/k}\,(\log k)^{5/2}+k^{-D}\right].       \tag{1}
$$
Thus the mean, over all cells, of the largest atom at any finite clock through $12k$ saves a power for **every** fixed $\alpha<1$. The same holds for the next several most likely clocks when their count is $O(k^{(1-\alpha)/2-\epsilon})$ with $\epsilon>0$. The lists can be different in every cell. Conditioning on the two actual adjacent paths through $k$ being disjoint changes the right hand side of (1) to at most a constant times a fixed positive power of it, for either specified arm and the original left cell. This does not assert a pointwise bound at each cell.

The bound gives a conditional Shannon entropy estimate. Record the first clock through $12k$ and a single symbol if none is available, calling the result $L_k$. Under either the ordinary or the genuine survivor law, for each specified arm,
$$
 \left(\tfrac{1-\alpha}{2}-o(1)\right)\log_2 k
 \ \le\ H(L_k\mid Q(n))\ \le\
 \left(\tfrac12+o(1)\right)\log_2 k.                                      \tag{6}
$$
Indeed select each cell's $J=\lfloor k^{(1-\alpha)/2-\epsilon}\rfloor$ most probable finite clocks under the law under consideration, for $0<\epsilon<(1-\alpha)/2$. The list bound makes their total probability $o(1)$, and (4) of the preceding node bounds the missing clock probability by $o(1)$. Every finite outcome outside the selected list has conditional probability at most $1/J$ at its own cell. Its entropy contribution gives the lower bound after letting $\epsilon$ decrease. The same first-entrance estimate puts the clock in a band of $O(\sqrt{k}\log k)$ values off superpolynomially small probability for this cutoff, also after conditioning by $a_k\asymp k^{-1/2}$. The entire finite alphabet has $12k+2$ elements, giving the upper bound. In particular leading digits can account for at most $(\alpha/2+o(1))\log_2 k$ bits of clock information.

A sharper upper bound uses ordinary starts of just $m+\lceil m/32\rceil+1$ binary digits. It retains their **landing sites only**. For a set $\mathcal T(y)$ of clocks prescribed for each possible site $R/2<y\le R$, let $w$ be uniform on odd integers in $[X,2X)$, $X=2^{m+\lceil m/32\rceil}$. Let $y_R(w)$ be its first shortcut site at or below $R$. In the expectation below give zero weight on nonentry. Uniformly over these site-indexed lists,
$$
 \Pr\{\lambda\in\mathcal T(y),\ \lambda\le12k\}
 \le \frac C{\sqrt k}\ \mathbb E_{w}|\mathcal T(y_R(w))\cap[0,12k]|
       +O_{\alpha,D}(k^{-D}).                                              \tag{2}
$$
It suffices to compute the expectation through $\lfloor m/4\rfloor$ steps, putting zero on later entries. The constant in the main term is absolute for all sufficiently large $k$ at fixed $\alpha$. Lists may be empty. In particular (2) uses their *weighted sizes*, which can be much smaller than their maximum.

Here is a direct application to missed meetings. In each cell choose one target integer $z_Q$. Enumerate the times $|t-\gamma(k-m)|\le\sqrt{k}\log(2k)$ in $[k,6k-\lfloor m/3\rfloor]$, where $\gamma=(1-\tfrac12\log_2 3)^{-1}$. Form the [candidate row and the intersection of all its traces](../one-ordinary-entrance-clock-tests-adjacent-survivors/README.md) with the remaining $6k-t$ clocks. Count a time as unsafe if its row is nonempty and this intersection omits $z_Q$. Minimize the number of unsafe times over the one target per cell, then take the mean count $J_{\rm bad}$ over the $R$ cells. This is a deterministic computation with all candidate starts at most $2^m$. It uses **no high-shell path or entrance-time histogram**. With $P_k=\Pr(M(n,n+1)>12k)$ for actual independent-clock meetings, and $r_k=P_k/\Pr(M(n,n+1)>k)$,
$$
 P_k\le C_{\alpha,D}\left[J_{\rm bad}\sqrt{m/k}\,(\log k)^{5/2}+k^{-D}\right],
 \quad
 r_k\le C_{\alpha,D}\left[J_{\rm bad}\sqrt{m/k}\,(\log k)^{5/2}+k^{-D}\right]^\eta.   \tag{3}
$$
Here $\eta>0$ is absolute. For example, $J_{\rm bad}=O(k^{(1-\alpha)/2-\epsilon})$ gives a power saving for $r_k$. Summability of the right hand side for $P_k$ gives the original summability target. Bounding $J_{\rm bad}$ sufficiently strongly remains open.

## Proof

**The terminal weight of a clock list.** We use Leen's appendix theorem *Joint relative passage* and both parts of the corollary *Relative landing law*. Its clock is the Syracuse clock, which counts odd departures in the shortcut trajectory. Its positive source is uniform on the odd integers of a specified real octave. [Source and original mathematical text](../../../../sources/leen-2026-brownian-collatz-orbits.md)

Condition on the initial valuation $e=v_2(n)$, omitting $e>k/2$ at exponentially small cost. The odd part is uniform on the odd octave $[Y,2Y)$, $Y=2^{k-e}$. Set $\rho=1001/1000$ and $x=Y^{1/\rho}$. For all large $k$ this intermediate level exceeds $R$. At its first odd entrance let $P$ be the odd site, $j$ the number of Syracuse steps and $U$ the corresponding number of shortcut steps from the initial odd part $v$. On the central $j$-range in Leen's theorem,
$$
 U=j\log_2 3+\log_2(Y/P)+O(1).
$$
Indeed the omitted terms are $\log_2(v/Y)\in[0,1)$ and a nonnegative log correction $O(j/x)$ from odd departures above $x$, with $j=O(k)$. Frequencies outside that range in a successful passage cost $O_A(k^{-A})$ for arbitrary fixed $A$, by the same theorem with the indicator of that event.

If $P>R$, its forward path gives the remaining shortcut time $s(P)$ and landing $y(P)$ at $R$, whenever it enters. If $P\le R$, the first shortcut crossing was on the last halving run ending at $P$, and $s(P)=-\lfloor\log_2(R/P)\rfloor$, $y(P)=2^{-s(P)}P$. Thus $\lambda=e+U+s(P)$ on every retained crossing. For fixed $P$ each permitted value of $\lambda$ allows only $O(1)$ possibilities for $j$. Use these necessary possibilities as the bounded joint test in Leen's theorem. For each kernel index $M$ there is a nonnegative weight $\mathsf w_M$, an odd landing $P_M$, and a kernel in $j$ bounded by $C\mathsf w_M/\sqrt k$. The last assertion follows from the maximum atom of the sum of $j-\ell\asymp k$ independent geometric variables in the displayed kernel $\Omega_Y(j,M)$. Consequently the required probability is at most
$$
 Ck^{-1/2}\sum_M \mathsf w_M f(P_M)+O_A(k^{-A}),
 \qquad f(P)=|\mathcal T(y(P))\cap[0,12k]|,                               \tag{4}
$$
with $f=0$ on failure. This bound retains one weight for each intermediate site.

By definition the sum in (4) is $H_x(f)$. Apply part (a) of the relative landing corollary to $f/(12k+1)$. It bounds $H_x(f)$ by an absolute constant times the original expectation of $f$ at the first odd $x$-landing, plus $O_A(k^{1-A})$. That expectation is the same test at the final shortcut $R$-landing of the ordinary odd source. In general the first shortcut $R$-site from an odd start above $R$ equals $2^{\lfloor\log_2(R/P')\rfloor}P'$, where $P'$ is the first **odd** site at or below $R$. Thus we can apply part (b) at threshold $R$ to this bounded function of $P'$. Sources $Y$ and $X$ both exceed $R^\rho$ for large $m$. Their expectations of the normalized function compare via the single $H_R$ with bounded multiplicative factors and additive $O_A(m^{-A})$. Undoing the normalization and then dividing by $\sqrt k$ costs $O_A(\sqrt k\,m^{-A})$. Choose $A$ large enough in terms of $D,\alpha$. All estimates are uniform in the retained $e$. This proves (2), with its finite truncation justified below. This use of the relative, arbitrarily precise *additive* remainder matters for growing lists.

**Bounding the moderate-source measure.** Apart from $O_F(m^{-F})$ mass for any fixed $F>0$, the first $R$ clock of the odd moderate source is at
$$
 s=\gamma\log_2(X/R)+O_F(\sqrt{m\log m})
$$
and the landing differs by $O_F(\log m)$ from its unrounded multiplicative term $3^a w/2^s$. To check this, take the first $s_0=\lfloor m/4\rfloor$ parity bits. They are fair complete binary periods before restriction to odd starts, which costs at most a factor two. On failure of entrance by $s_0$, the ideal mean drop $s_0/\gamma$ exceeds $\log_2(2X/R)$ by a positive multiple of $m$, while the whole absolute log correction is $O(m/R)$. Such failure costs $O(2^{-cm})$. Up to first entry the centered odd-count prefixes are $O_F(\sqrt{m\log m})$ off $O_F(m^{-F})$ by the binomial tail. Every consecutive block of $\lceil C_F\log m\rceil$ steps has multiplier at most $1/4$ off the same exceptional mass. Group the pre-entry indices by their residue modulo this block length. In each group successive heights decrease by at least a factor two since while above $R$ the block log correction is $O_F(\log m/R)$. The sum of inverse heights is $O_F(\log m/R)$ across these groups. The affine log formula, using $R/2<y\le R$, now gives the assertions.

At any specified good $s,y$ the source is in $[X,2X)$ and the grade spacing is three, so at most a bounded number of grades $a$ are possible. For each, $w$ lies in an interval of length $O_F(X\log m/R)$, including its integer endpoint. There are $O_F(\sqrt{m\log m})$ good times. The part of the moderate-source first-site measure on good starts therefore has mass at each $y$ at most
$$
 C_F\sqrt m\,(\log m)^{3/2}/R.                                             \tag{5}
$$
The remainder has total mass $O_F(m^{-F})$. When pricing (2) it costs at most $O_F(\sqrt k\,m^{-F})$. This proves (5) in the form needed for arbitrary simultaneous lists, without charging the remainder once per site.

**A cutoff of subpolynomial binary rank.** More generally fix $0<\epsilon<1$ and $D>0$. If $B_{\epsilon,D}\log_2 k\le m\le k/8$, set $u=\max(m,\lceil k^\epsilon\rceil)$. The bound (1) below follows with $\sqrt{u/k}$ in place of $\sqrt{m/k}$ and an $O_{\epsilon,D}(k^{-D})$ remainder. To see this, transport the weighted test in (4) at the intermediate odd cutoff $z=2^u$ to a source of binary rank $u+\lceil u/32\rceil$. For large $k$, $R\le z<x$. The first odd $z$ site determines the downstream first shortcut $R$ site, including the possible dyadic lift if it is already at or below $R$. Both sources exceed $z^\rho$. The normalized relative-landing remainder is $O_A(u^{-A})$, giving any specified power of $k$ after undoing the normalization. At that moderate source run the same geometric stages as in [the first-entrance estimate](../one-ordinary-entrance-clock-tests-adjacent-survivors/README.md#proof), starting at its octave upper rank, stopping at $m$, and using error parameters in $\log k$ throughout. The total number of steps is $O(u)$, stage exceptions cost $O_D(k^{-D-2})$ after increasing the marking exponent, the time window has width $O_D(\sqrt{u\log k})$, and the additive landing carry is $O_D(\log k)$. Indeed the per-stage fair-word marks and their original-source costs have only polynomial factors in $u\le k$; taking $B_{\epsilon,D}$ large pays for the clipped bottom stage. Restriction to odd starts costs a factor of two. The per-site good mass is therefore $O_D(\sqrt u\,(\log k)^{3/2}/R)$ by the same interval count as (5). The high-source grade and logarithmic carry also hold down to this $m$ by the same stages from $k$. This gives the claimed uniform variant upon summing the lists below. In particular, if $m/\log k\to\infty$ and $m=k^{o(1)}$, the mean largest finite atom is $k^{-1/2+o(1)}$ in the ordinary shell, and the entropy is $(\tfrac12+o(1))\log_2 k$ under either law. Take $\epsilon$ arbitrarily small in the upper estimate. For the matching ordinary lower bound the central band of $O(\sqrt{k}\log k)$ clocks contains $1-o(1)$ ordinary mass.

**From leading cells to integer sites.** At the original high first entrance, except on $O_{\alpha,D}(k^{-D})$, the cell left endpoint $b$ and actual time $t$ give the unique grade with $2R/5\le3^a b/2^t<6R/5$. The landing lies between its floor and that floor plus $C_D\log k$. This is the [geometric first-entry estimate, equation (4)](../one-ordinary-entrance-clock-tests-adjacent-survivors/README.md#proof), including the logarithmic carry proved there. For every listed $(Q,t)$ place $t$ in $\mathcal T(y)$ at each integer $y$ in this interval and in $(R/2,R]$. Ignore unavailable grades. Then
$$
 \sum_y|\mathcal T(y)|\le C_D(\log k) R J.
$$
Apply (2) followed by (5), taking $F$ sufficiently large. This proves (1). The same computation allows pricing the union of feasible row sites at each clock directly under the moderate-source empirical measure of (2), without its pointwise relaxation (5).

The event of a first $R$-entrance before time $k$ has exponentially small mass for either high arm: all values through $k$ are at least $2^{o_k}$ where $o_k$ is the total number of odd departures in the first $k$ steps, binomial on the complete parity period. Indeed $T^j(n)\ge2^{k-j}3^{o_j}$ and $o_k-o_j\le k-j$. Thus list membership can be read from the cell and the actual time-$k$ endpoint outside this exception. Apply the [tagged endpoint transfer, equation (3)](../one-ordinary-entrance-clock-tests-adjacent-survivors/README.md#proof) to either arm. Translating the ordinary right start across its neighbor's cell boundary costs at most $2^{m-k}$. This proves the conditional assertion.

For (3) the true entrance lies in its finite band and its indicated row off $O_{\alpha,D}(k^{-D})$, since the chosen half width exceeds any fixed multiple of $\sqrt{k\log k}$ eventually. The whole band lies between $k$ and $6k-\lfloor m/3\rfloor$ for large $k$. Each successful time in a cell certifies a visit to the chosen site by $6k$ on every actual row member. A miss requires one unsafe time, a failed inclusion or different cells for the two starts. Apply the ordinary and conditional list bounds and a union bound. This proves (3).

## Certificates

The [literal checks](check_clock_lists.py) compare first passages against single shortcut steps, count coincidences of entrance clocks inside leading cells, and check candidate lists on all four additive controls as well as $3x+1$. Their [receipt](check_clock_lists.json) distinguishes complete finite histograms from stratified samples. The arithmetic inequalities above carry the asymptotic claim. On the controls, divisibility by $d$ is invariant and separates a positive fraction of adjacent pairs forever. Novelty undetermined.

At $k=4096$, $m=16=k^{1/3}$ the certificate proves **zero unsafe clocks in every one of the 65,536 leading cells**. It checks all 32,768 possible low sites. Their maximum first-1 time is 214, attained at 52,527. Since $3^5<2^8$, $\gamma<5$, and the whole chosen drift band ends by clock 21,232. Each candidate has at least 3,344 clocks left before $6k$. An earlier visit to 1 recurs every two steps, so the burn does not invalidate the common target 1. An actual numerical upper bound for $r_{4096}$ would also require a numerical bound on how many high-shell paths fall outside the certified clock and landing conditions. The asymptotic constants in (3) have not been evaluated.
