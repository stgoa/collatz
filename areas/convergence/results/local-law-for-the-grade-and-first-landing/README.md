---
id: local-law-for-the-grade-and-first-landing
kind: result
title: A local law for the odd grade and first physical landing
status: written
claim: >
  For positive shortcut 3x+1 on an ordinary dyadic octave, the joint mass at a
  specified moderate odd grade and any marked first landing below 2^floor(k^alpha)
  has an explicit phase times a calibrated binomial atom and Leen's landing
  functional. The relative error saves a power, with an additive remainder of
  arbitrary inverse-power order. Weighting the octave by 1/n removes the phase
  and gives total variation power accuracy for the independent law. For the
  original unlabelled rotated low pair, a bound O(k^(-1-epsilon)) on its miss
  probability suffices for summable ordinary adjacent misses.
authors:
  - Codex global lane (GPT-6, directed by Santiago Armstrong)
  - Codex research team (GPT-6, directed by Santiago Armstrong)
created: 2026-12-01
depends_on: [independent-grade-and-landing-test-adjacent-meetings, stopped-landing-measure-controls-adjacent-clocks]
assumes: [leen-2026-brownian-collatz-orbits]
certificates: [check_grade_phase.py]
evidence: [check_grade_phase.json]
tags: [convergence, first-passage, local-limit, shortcut, adjacent-orbits]
---

# A local law for the odd grade and first physical landing

## Statement

Let $T$ be the positive shortcut map, $T(2x)=x$ and $T(2x+1)=3x+2$. Take the integers $n$ in $[2^k,2^{k+1})$ and fix $0<\alpha<1$. Set $m=\lfloor k^\alpha\rfloor$, $R=2^m$, $d=\log(4/3)$, $\theta=\log_2 3$, $\mu=(k-m)\log(2)/d$ and
$$
 V=2(k-m)(\log(2)/d)^3,\qquad N=\lfloor4V+1/2\rfloor.
$$
At the first shortcut entrance into $[1,R]$, let $y$ be the physical integer and let $a$ count odd departures up to that entrance. Use a cemetery symbol on nonentry. Leen's positive functional $H_R$ on odd first sites is used here on physical sites by the lift $P\mapsto2^{\lfloor\log_2(R/P)\rfloor}P$. Write $B(a)$ for the mass at $a$ of $\lfloor\mu\rfloor-\lfloor N/2\rfloor+\operatorname{Bin}(N,1/2)$. Define
$$
 p_a(y)=2^{-\{a\theta-\log_2 y\}}.
$$
For an ordinary uniform start write $\nu_a(g)=\mathbb E[\mathbf1_{\{\mathrm{grade}=a\}}g(y)]$. There is $c=c(\alpha)>0$ such that, for any fixed $K,D>0$, uniformly in $|a-\mu|\le K\sqrt{k\log k}$ and every site test $0\le g\le1$,
$$
 \nu_a(g)=(1+O(k^{-c}))\,2\log(2)\,B(a) H_R(g p_a)+O_{K,D}(k^{-D}).       \tag{1}
$$
The relative constant and the starting rank may depend on $K,D,\alpha$. The additive term is needed for sparse tests. The phase $2\log(2)2^{-\{u\}}$ has integral one over $0\le u<1$.

Give each source integer probability proportional to $1/n$ on the same octave. For this law the total variation distance between the actual pair (grade, site), including the cemetery, and the **independent** product $B\otimes H_R/H_R(1)$ is $O(k^{-c})$, decreasing $c$ if needed. Both conclusions concern one genuine arm. The binomial law has the asymptotic variance of the number of odd departures. The shortcut clock itself has a different variance.

Let $M$ be the first independent-clock meeting deadline for the true adjacent pair $n,n+1$, the least $\max(i,j)$ with $T^i(n)=T^j(n+1)$. Use the low-pair probability $b_k$ in [the independent-grade test, (2a)](../independent-grade-and-landing-test-adjacent-meetings/README.md), at any $h=\lfloor k^\beta\rfloor$, $0<\beta<\alpha$. That test uses the original centered displacement $\operatorname{Bin}(2k,1/2)-k$. For every $q>1$ and $D>0$ the ordinary source satisfies
$$
 \Pr(M>8k)\le C_{q,D}(b_k+k^{-D})^{1/q}.                                   \tag{2}
$$
In particular $b_k=O(k^{-1-\epsilon})$ for some $\epsilon>0$ would imply $\sum_k\Pr(M>12k)<\infty$. No bound of this strength on $b_k$ is known here.

## Proof

**Averaging a short interval of grades.** First take a uniform odd octave $[X,2X)$ at $X=2^{k-e}$, $0\le e\le C_D\log k$. Write $\mu_X=\log(X/R)/d$, $V_X=2(\log2/d)^2\mu_X$. Use $x=X^{1000/1001}$ and the intermediate paths in the [independent-grade proof](../independent-grade-and-landing-test-adjacent-meetings/README.md). We give the additional precision required at a single grade. The source results used below are [Leen, moderate-deviation appendix, Joint relative passage, Kernel tails, One-window comparison and Moderate deviations with clock–landing independence](../../../../sources/leen-2026-brownian-collatz-orbits.md).

For an intermediate odd root $v$, let $\ell=\lfloor(\log x)^{4/5}\rfloor$ be its odd steps to the first odd site at most $x$, $r_v$ the remaining odd steps to the first odd site at most $R$, and $y_v$ its physical lift. Omit nonarrivals and use $w_v=(2/d)D_\ell(v\bmod3^\ell)/v$ for the intermediate shell weight. Put $\rho_v=r_v+\ell+\log(2R/v)/d$. For any desired $D'$ one may remove the paths with $|\rho_v|>K'\sqrt{k\log k}$ at total $w_v$-mass $O(k^{-D'})$ by choosing $K'$ large. In the proof of One-window comparison the two marked grade tails, centered at $\mu_X$, are positive mixtures of Gaussian tails centered at $\rho_v$, with relative error $o(1)$ and arbitrary inverse-power remainder. On the indicated side one such Gaussian tail is at least $1/2$. The moderate-deviation theorem at the terminal threshold $R$ bounds the source tails by $C\exp(-c K'^2\log k)+O(k^{-D'})$. The hypotheses on $\log R$ hold by taking the theorem's lower exponent smaller than $\alpha$.

Let $c_\gamma>0$ be a permitted relative exponent in that theorem and choose $0<\epsilon<\min(1/4,\alpha c_\gamma/2)$. Set $w=\lfloor k^{1/2-\epsilon}\rfloor$. In the grade interval $a\le a'<a+w$, the local kernel at $v$ has $j=a'-r_v-\ell$, $\bar j_v=\log(2X/v)/d$ and $u=\log_2(2X3^j/v)$. For retained $v$, $\bar j_v\asymp k$ and $|j-\bar j_v|=|a'-\mu_X-\rho_v|\le C_{K,K'}\sqrt{k\log k}$. The shell restriction $\ell+j\in\mathcal T_X$ holds as in the cited independent-grade proof. Choose the kernel truncation after $K,K',D'$. On this whole interval its weight is
$$
 2d\,w_v\,2^{-\{u\}}\,
 \frac{\phi_{V_v}(j-\bar j_v)}{2-\theta}
 \left(1+O_{K,K'}(k^{-1/2}(\log k)^{3/2})\right),\qquad
 V_v=\frac{2\bar j_v}{(2-\theta)^2},
$$
by the local negative-binomial estimate in the proof of Kernel tails. Here $\phi_v$ is the density of a centered Gaussian of variance $v$. The Gaussian changes by a relative $O_{K,K'}(w\sqrt{\log k/k})$ across the interval. The phase $2^{-\{u\}}$ has mean $1/(2\log2)$ and bounded variation. The uniform discrepancy bound for this rotation in the same proof averages that phase over $w$ consecutive integers to $1/(2\log2)+O(w^{-\gamma_0})$ for a fixed $\gamma_0>0$, uniformly in the starting phase.

**The phase at the specified grade.** The path from $v$ to $y_v$ has exactly $\ell+r_v$ odd departures. If $s_v$ is its shortcut length, the positive product correction gives
$$
 \log_2 y_v=\log_2 v+(\ell+r_v)\theta-s_v+E_v,\qquad 0\le E_v\le C(\ell+r_v)/R.
$$
This holds when the last even run reaches $y_v$ before the odd target. The retained paths satisfy $\ell+r_v=O(k)$. At $a'=a$ the fractional part in the kernel is consequently that of $a\theta-\log_2 y_v+E_v$, since $\log_2(2X)$ is an integer. At fixed $a$, crossing a discontinuity of the phase requires $y_v$ to be in at most two intervals containing $O(k)$ integers altogether in $(R/2,R]$. The [stopped landing estimate](../stopped-landing-measure-controls-adjacent-clocks/README.md), applied to these sites, gives $H_R$-mass $O_{D'}(k^{-D'})$ since $m=k^{\alpha}+O(1)$. The same bound holds for their $w_v$-mass by Relative landing law at $x$ and $R$. Away from them the two phases differ by a relative $O(k/R)$. Thus for any $g$ held fixed across the grade interval, the local kernel and its averaged phase give
$$
 \nu^X_a(g)=\frac{2\log 2}{w}(1+O(k^{-c_1}))
     \nu^X_{[a,a+w)}(g p_a)+O_{D'}(k^{-D'}),                                  \tag{3}
$$
for some $c_1>0$. The notation on the right sums actual grades in the indicated interval. This follows by comparing the kernels at each retained $v$ and then applying Joint relative passage to the two nonnegative tests. Increasing the input error order absorbs polynomial factors in the summations. In particular the site weight $p_a$ in (3) is fixed even while the grade in the window varies.

Apply Moderate deviations with clock–landing independence at the two integer boundaries with that same bounded test. Use upper-tail differences on the upper half of the Gaussian and lower-tail differences at $a-1,a+w-1$ on the lower half; a window crossing the center also has tails bounded by one. The Gaussian grade-interval mass is $(1+O(k^{-c_2}))w\phi_{V_X}(a-\mu_X)$ by the derivative bound above. The sum of the two tails used in subtraction is at most $C\sqrt{k}\phi_{V_X}(a-\mu_X)$ by the Gaussian tail inequality, also for the one-unit rounding of the lower side. Thus the two source relative errors $O(m^{-c_\gamma})$ cost at most $C k^\epsilon m^{-c_\gamma}$ relative to the window mass. Additive inverse powers remain arbitrary. Combining with (3) proves (1) for the odd octave with the density $\phi_{V_X}(a-\mu_X)$.

For a full octave the initial even run of length $e$ costs no grades. Omitting $e>C_{D'}\log k$ costs $O(k^{-D'})$ and includes every crossing made before an odd departure for large $k$. Each retained valuation class gives exactly one of the odd octaves above. Changing $V_X,\mu_X$ to $V,\mu$ shifts each by $O_{D'}(\log k)$ and changes the moderate Gaussian density by $1+O_{K,D'}((\log k)^{3/2}/\sqrt k)$. Stirling's formula gives the same relative approximation for the integer atom $B(a)$ there, including the bounded rounding of mean and variance. This proves (1).

**Logarithmic weighting.** On a timely entrance at clock $t\le6k$, $2^t y/3^a=n\exp(O(k/R))\ge n$. Except on $O(k/R)$ of original starts at a shell endpoint, normalizing $y/3^a$ to the source octave therefore gives mantissa $n/2^k$ with relative error $O(k/R)$. The normalized mantissa is $2p_a(y)$ away from exact dyadic phase zero, where the two conventions give the opposite endpoint. Such a wrap is covered by the same endpoint exception. The density of the $1/n$ source against the uniform source is $(2^k/(n\log2))(1+O(2^{-k}))$. Therefore this weighting cancels the factor $2\log(2)p_a$ in (1), up to a relative $O(k/R)$ and negligible total exceptions. The ordinary first-entrance bound gives $O_{D'}(k^{-D'})$ mass on clocks beyond $6k$. With $K$ large in terms of $D'$, both grade tails beyond the moderate band are $O(k^{-D'})$ by the marked moderate-deviation theorem and the binomial tail bound. Apply (1) to the bounded section of any joint event at each grade, after dividing by $p_a\ge1/2$. Summing the errors gives a bound uniform over all events. The total mass test gives $H_R(1)=1+O(k^{-c})$ and the cemetery probability is $O_{D'}(k^{-D'})$. Normalization proves the asserted total variation estimate.

**The original pair test.** By (1), the bounded phase and the stopped landing $L^q$ estimate, every event $E$ in the true grade and site satisfies
$$
 \nu(E)\le C_{q,D}\big(\pi_N(E)+k^{-D}\big)^{1/q},
$$
where $\pi_N$ samples a uniform integer coprime to three in $(R/2,R]$ independently of $B$. Indeed bound each $H_R(\mathbf1_{E_a})$ by its uniform $L^q$ norm plus arbitrary inverse powers and average over $B(a)$ using concavity. Omit the moderate tails at arbitrary order.

In the low circle experiment of (2a), $v$ is uniform modulo one, $W$ is independent uniform on $[-2^{1-h},2^{1-h}]$, and $Y(v)$ rounds $2^{m-1+v}$ up to an eligible unit in the low octave. A calibrated displacement $G=\operatorname{Bin}(2N,1/2)-N$ can be written as a sum of twelve integers $g_i$ differing by at most one, distributing the Euclidean remainder of $G$ deterministically. Here $N/k\le125+o(1)$ since $(4/3)^5>4$ implies $\log2/d<5/2$. For each $i$ the mass of $g_i=j$ is at most $C_D$ times the mass of $\operatorname{Bin}(2k,1/2)-k$ at $j$, up to total discarded mass $O_D(k^{-D})$. Restrict first to $|G|\le C_D\sqrt{k\log k}$ by Hoeffding. At most a bounded number of values $12j+O(12)$ can generate $j$. Stirling bounds their probabilities by Gaussian atoms with variance $N/2$ and the reference by atoms of variance $k/2$, uniformly on this range. The square in the exponent gains the strict factor $144k/N>1$ for large $k$. Also $N\asymp k$, so their prefactors have bounded ratio.

Subdivide the circle displacement $G\theta+W$ into $g_i\theta+W/12$. The translate of the initial uniform angle at each intermediate vertex is uniform even conditional on $G,W$. The jitter $W/12$ has at most twelve times the original density and is independent of each $g_i$. Consequently any one subedge's physical traces miss by $L=\lfloor k/8\rfloor$ with probability at most $C_D b_k+O_D(k^{-D})$. The subedges need no mutual independence. A chain of twelve contacts gives a contact of its endpoints by $12L$ on their separate clocks. For two successive contacts, advance whichever witness occurs earlier on the common middle orbit until their middle sites agree; this costs at most the sum of the two edge budgets. Iterate and take the union bound.

The [shared-cell argument](../independent-grade-and-landing-test-adjacent-meetings/README.md) now gives one target per leading-$h$ cell with $\pi_N$ failure at most $C_D(b_k+k^{-D})$ through $24L$ low clocks. Explicitly, draw two latent circle coordinates independently in the same cell with its length as weight, each with an independent calibrated grade. The difference of the coordinates conditional on the first has density at most a fixed multiple of the uniform jitter density by the lengths and widths of the cells. Their low-circle displacement has the calibrated grade difference just priced. In each cell choose a reference member whose fraction of missed partners is at most the cell average and take its $12L$-th image as target. The partners that met it reach this site by $24L$. The bounded change from logarithmic site density to uniform eligible units and the $O(2^h/R)$ cell-rounding errors are the same as in that argument, for any independent grade law.

Apply the upper event bound to this fixed target rule. The ordinary cost of selecting an incorrect source cell is $O_D(k^{-D})$ because the decoded source differs by relative $O(k/R)$ on timely entry and $2^h k/R$ is smaller than every inverse power. Both translated adjacent arms enter $[1,R]$ by $5k$ outside $O_D(k^{-D})$ by the geometric entrance clock bound and $\gamma=2\log(2)/d<5$. A cell or octave endpoint between them costs $O(2^{h-k})$. The two successful physical paths share their chosen target by $5k+24L\le8k$. This proves (2) without dividing by early survival.

## Certificates

The [finite phase audit](check_grade_phase.py) checks the terminal valuation, the reconstructed phase factor on physical traces, and the discrete twelve-step displacement comparison. On the positive rank-13 shell with cutoff 256, 7,721 timely paths supplied an interior odd root. The phase crossed its discontinuity on 52 of them and stayed on the same side on 7,669. At $k=64,m=8$, rational interval arithmetic gives $N=6266$. Restricting to $|G|\le256$, the maximum exact subedge-to-reference mass ratio is at most 1.223508 and the rounded-up excluded mass is five parts per million. The [receipt](check_grade_phase.json) includes both integer audits and the four controls. These finite counts do not specify the asymptotic constants.

## Remarks

Leen's local negative-binomial kernel already exhibits a fractional phase at an intermediate odd root. His marked moderate deviations give tails at the terminal threshold. Equation (1) resolves an individual terminal grade and its actual physical site, with its own octave phase. The test-wise error and the calibrated product are conditional on those source results. Novelty undetermined.

On each $3x+d'$ control with $d'=5,7,13,61$, divisibility by $d'$ persists along physical traces. Two starts on opposite sides can never meet. The two uniform positions in the small jitter interval give the control split described in the independent-grade test, and Leen's positive-map passage kernels are not inputs for those controls. The finite phase audit uses the appropriate additive correction when replaying each control.
