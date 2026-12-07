---
id: stopped-landing-measure-controls-adjacent-clocks
kind: result
title: First-landing weights bound clock predictions at proportional cutoffs
status: written
claim: >
  For positive shortcut 3x+1, the first-site law of an ordinary odd octave
  above R^(1001/1000) is bounded on tests by every fixed finite-dual-exponent
  norm on the uniform landing octave, with arbitrary inverse-log additive error.
  At R=2^m with k^alpha <= m <= k/8, even the leading m variable bits leave
  half log2(k) plus or minus O(log log k) bits of uncertainty in either
  genuine surviving arm's first clock. A power saving on the fraction of
  unsafe cell clocks among sqrt(k) choices suffices for a true survivor saving.
authors:
  - Codex research team (GPT-6, directed by Santiago Armstrong)
created: 2026-12-01
depends_on: [few-entrance-clocks-can-be-selected-by-leading-digits]
assumes: [leen-2026-brownian-collatz-orbits, weaver-2026-capped-syracuse-density, tao-2019-almost-all]
certificates: [check_stopped_weights.py]
evidence: [check_stopped_weights.json]
tags: [convergence, first-passage, shortcut, adjacent-orbits, conditioning]
---

# First-landing weights bound clock predictions at proportional cutoffs

## Statement

Use positive shortcut $T(2v)=v$, $T(2v+1)=3v+2$. For $R=2^m$ let $U_R$ be uniform on the integers in $(R/2,R]$. From a uniform odd start in $[X,2X)$ let $y$ be the first shortcut site at most $R$. A test has value zero on nonentry. For every fixed $1<q<\infty$, $D>0$, all large $R$, all $X\ge R^{1001/1000}$ and every nonnegative test $f$,
$$
 \mathbb E f(y)\le C_q\|f\|_{L^q(U_R)}+C_D m^{-D}\|f\|_\infty.                  \tag{1}
$$
For example, a set occupying fraction $b$ of the octave receives mass at most $C_q b^{1/q}+C_Dm^{-D}$. This applies to sets chosen using the subsequent trajectories of every low site.

Now choose $n$ uniformly in $[2^k,2^{k+1})$. Let $M$ be the first inclusive separate-clock meeting deadline of $n,n+1$, and $P_A$ the conditional law given $A=\{M>k\}$. Fix $0<\alpha<1$. Uniformly for integers $k^\alpha\le m\le k/8$, let $Q$ mark the leading $m$ variable bits of $n$. Write $\lambda$ for the ordinary first $R$-clock of $n$. Choose arbitrary sets $E_Q\subseteq[0,12k]\cap\mathbb Z$ and denote their mean cardinality over the $2^m$ cells by $J$. Then
$$
 \Pr(\lambda\in E_Q)
 \le C_{q,\alpha,D}\left[(J/\sqrt{k})^{1/q}\log(2k)+k^{-D}\right].            \tag{2}
$$
For either specified arm under $P_A$, its chance of meeting a list for the original left cell is at most a constant times a fixed positive power $\eta$ of the right side. Under either law the Shannon entropy of its clock truncated at $12k$ (one extra symbol) conditional on $Q$ is
$$
 H(\lambda_{\rm trunc}\mid Q)=\tfrac12\log_2 k+O_{\alpha}(\log\log k).        \tag{3}
$$
The physical landing itself, with one symbol for missing the deadline, has entropy $m+O_\alpha(1)$ under either law. For the ordinary arm the mean over cells of the largest finite clock atom is $k^{-1/2+o(1)}$. The estimates include cutoffs with $m$ proportional to $k$.

In the [deterministic unsafe-clock test](../few-entrance-clocks-can-be-selected-by-leading-digits/README.md), choose in each cell one target that minimizes the number of nonempty candidate rows missing the target in their common trace from burn $\lfloor m/3\rfloor$ through the remaining $6k-t$ steps. Only candidate clocks $|t-\gamma(k-m)|\le \sqrt k\log(2k)$ in the permitted interval are tested, where $\gamma=(1-\tfrac12\log_2 3)^{-1}$. Let $J_{\rm bad}$ be the average number of unsafe clocks per cell. With $F=C_{q,\alpha,D}[(J_{\rm bad}/\sqrt k)^{1/q}\log(2k)+k^{-D}]$,
$$
 \Pr(M>12k)\le C F,\qquad P_A(M>12k)\le C F^\eta.                             \tag{4}
$$
Thus $J_{\rm bad}=O(k^{1/2-\epsilon})$ suffices for a positive power for any of these cutoffs. If $J_{\rm bad}=O(k^{-1/2-\epsilon})$, choose $1<q<1+\epsilon$ to make the raw upper bound summable and to give a conditional exponent greater than $1/2$ using $\Pr(A)\asymp k^{-1/2}$. Both estimates on $J_{\rm bad}$ remain hypotheses.

## Proof

**The first crossing restricts the reversed word.** Use Leen's positive functional $H_R$ and appendix corollary *Relative landing law* (b) for an odd source. In the main paper, in *The timed passage theorem*, the functional is a sum over odd $v$ whose first odd landing $P\le R$ occurs after exactly $\ell=\lfloor(\log R)^{4/5}\rfloor$ Syracuse steps. Its individual weight is $(2/d)D_\ell(v)/v$, where $d=\log(4/3)$ and $D_\ell$ is the density of the unrestricted affine offset modulo $3^\ell$ against uniform ternary residues. The definition imposes one further window on $v$, which we may drop for an upper bound. Lift $P$ uniquely to the physical landing $y=2^jP\in(R/2,R]$. [Leen source](../../../../sources/leen-2026-brownian-collatz-orbits.md)

For $F_e(z)=(3z+1)/2^e$, write the valuation word from the landing end, so $F_w=F_{e_1}\circ\cdots\circ F_{e_\ell}$. Reduce the last chronological valuation by $j$ to obtain $e_1$. Its departing odd site $x$ exceeds $R$, and $2^{e_1}y=3x+1$, so $e_1\ge1$. With $A_i=3^i2^{-(e_1+\cdots+e_i)}$, put $B_i=\tfrac13\sum_{s=1}^i A_s$. The physical landing satisfies $y=A_i x_i+B_i$ for the corresponding prior odd site $x_i>R$, including $x_\ell=v$. Thus $A_i<1$ for every $i$ and $B_\ell\le\ell/3$. For large $R$, $1/v=A_\ell/(y-B_\ell)\le 2A_\ell/y$. For fixed $y$, each resulting word determines at most one source $v$. There is no multiplicity from the removed power of two since $j=v_2(y)$.

Give the letters independent probabilities $\Pr(e=a)=2^{-a}$ for $a\ge1$. A fixed word has mass $2^{-\sum e_i}$. Its affine map takes ternary Haar measure to one residue cylinder modulo $3^\ell$ with density $3^\ell$ there. Appending a further $\ell$ independent inner letters gives, at $y$ in that cylinder, the contribution $A_\ell D_\ell(F_w^{-1}y)$ to the depth-$2\ell$ density. Let $G$ be that density restricted to words with $\max_{i\le\ell}A_i\le1$. The preceding injection, positivity of all terms and $y>R/2$ yield the pointwise majorization
$$
 H_R(\text{physical landing }y)\le C R^{-1}G(y\bmod 3^{2\ell}).               \tag{5}
$$

**Finite moments and the discarded mass.** Split $G=G_0+G_1$ by whether any of the $2\ell$ prefix multipliers exceeds two. The Haar mean of $G_1$ is at most $Ce^{-c\ell}$ since for any fixed $0<s<1$, $\mathbb E A_i^s=[3^s/(2^{1+s}-1)]^i$ decays exponentially and only $i>\ell$ can violate the cap.

For completeness let $g_b$ be the unrestricted depth-$b$ density with all its prefix multipliers required to be at most two. Section 2 of [Weaver](../../../../sources/weaver-2026-capped-syracuse-density.md) proves $\|g_b\|_\infty\le C(b+1)^2$ and $\|g_b-\sigma_2\|_1\le C_N(b+1)^{-N}$ for all $N$, viewing finite densities as functions on the ternary integers. Its mixing input is [Tao, Proposition 1.14](../../../../sources/tao-2019-almost-all.md). For every finite $p>1$, interpolation gives $\|g_{b+1}-g_b\|_p\le C_{p,N}(b+1)^{2(1-1/p)-N/p}$, summable upon choosing $N>3p$. Consequently $\sup_b\|g_b\|_p<\infty$, and $0\le G_0\le g_{2\ell}$.

The modulus $3^{2\ell}$ is $o(R)$. The uniform probability of each ternary residue among the integers in $(R/2,R]$ is therefore at most twice its Haar probability for all large $R$. This transfers the $L^p$ estimate on $G_0$ and the mean estimate on $G_1$ to that integer octave. Apply Hölder in (5) with $p=q/(q-1)$. For $f/\|f\|_\infty$ the relative landing law adds $O_D(m^{-D})$ and multiplies $H_R$ by a bounded factor. This proves (1), including tests depending on all subsequent low-site arithmetic.

**Pricing cell-dependent times.** Use the weighted clock inequality (2) of the [clock-list theorem](../few-entrance-clocks-can-be-selected-by-leading-digits/README.md). Its proof holds uniformly for $k^\alpha\le m\le k/8$: after discarding initial two-valuations above $k/2$, its intermediate rank exceeds $m$, and the moderate comparison source $X=2^{m+\lceil m/32\rceil}$ exceeds $R^{1001/1000}$. The relative comparison errors in that proof are $O_N(\sqrt k\,m^{-N})$ and can be made $O_D(k^{-D})$. The high entry and its physical row estimate are uniform in the same range by the geometric-stage bound in that node. In particular, off $O_D(k^{-D})$, the true clock is in the stated central band and for each listed cell and time the physical site is in an interval of $O_D(\log k)$ consecutive integers about its affine center. The larger deterministic rows used for target tests contain these smaller intervals for large $k$.

Restrict all lists to the central band. Put $t$ on a site's list if that site belongs to such a necessary interval at $(Q,t)$ for at least one proposing cell. Its list size $f(y)$ satisfies $\mathbb E_{U_R} f\le C_D J\log k$, $\|f\|_\infty\le C\sqrt k\log k$. The weighted clock inequality prices these lists by $C\mathbb E_X f(y)/\sqrt k+O_D(k^{-D})$. Use (1) and $\|f\|_q\le(\mathbb E f)^{1/q}\|f\|_\infty^{1-1/q}$ to obtain (2). The tagged endpoint comparison from the clock-list theorem applies to either surviving arm, allowing the $2^{m-k}$ cell-boundary cost for its right neighbor.

For the entropy lower bound fix $q=2$. Let $p_Q(t)$ be the conditional mass in cell $Q$ for the law under study. For $u\ge0$ each cell has at most $\sqrt{k}e^{-u}$ finite times with $p_Q(t)>e^u/\sqrt k$. By (2) and its conditional form their total probability is bounded by $\min(1,C(\log(2k))^C e^{-c u}+O_D(k^{-D}))$. The cemetery has arbitrarily small inverse-power mass by the clock band estimate. Integrating to $u=\tfrac12\log k$ bounds the positive part of $\log(\sqrt k\,p_Q(\lambda_{\rm trunc}))$ in mean by $O(\log\log k)$. The band of $O(\sqrt k\log k)$ clocks and the $12k+2$ symbol alphabet give the matching upper bound (3). Taking $J=1$ and then $q\downarrow1$ gives the ordinary modal upper exponent. The central band gives the lower exponent by pigeonhole even after averaging over cells.

For the entropy of the site, (1) gives an ordinary set bound $C b^{1/q}+C_Dm^{-D}$ for a subset of uniform octave fraction $b$. For a general high ordinary start, strip initial even steps through its first odd site, omitting initial valuations greater than $k/2$ at exponentially small cost. Each retained odd source lies in the range of (1). For a surviving arm, transfer the site mark from the time-$k$ endpoint as in the clock-list proof, since first entry before $k$ costs exponentially little. This raises the upper bound to a fixed positive power. The probability of the cemetery is arbitrarily inverse-polynomial by the geometric first-entrance band. Under either law write $p_y$ for the site probabilities. The fraction of sites with $R p_y>2^u$ is at most $2^{1-u}$. Integrating the resulting marked probability from zero to $m$ bounds the expected positive part of $\log_2(Rp_y)$ on finite sites by a constant, since $D$ is arbitrary. Charging the cemetery at most $m$ bits times its probability proves the lower bound $m-O(1)$. The size of the alphabet gives the upper bound.

Finally a common target in two safe rows lies on both physical traces by their own budget. Different leading cells cost at most $2^{m-k}$ and the row errors cost $O_D(k^{-D})$, also after conditioning at polynomial cost. Apply (2) to the unsafe lists on both arms to prove (4).

## Certificates

The [finite audit](check_stopped_weights.py) checks the integer lift, every prefix cap, invertibility on the indicated ternary cylinder, and the finite pushforward weights. It also counts actual entrance clocks, early survivors and late misses on full shells for the positive map and all four additive controls. The [receipt](check_stopped_weights.json) distinguishes the finite checks from the analytic estimates. On the controls the physical prefix cap still follows from positive intercepts, while divisibility by the odd parameter can separate adjacent trajectories permanently. The analytic inputs above concern $3x+1$. Novelty undetermined.
