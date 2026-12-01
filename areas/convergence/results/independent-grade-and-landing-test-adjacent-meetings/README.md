---
id: independent-grade-and-landing-test-adjacent-meetings
kind: result
title: An independent binomial rotation of one low integer tests adjacent meetings
status: written
claim: >
  For positive shortcut 3x+1, any fixed 0<beta<alpha<1 gives an independent
  one-integer test equivalent to a positive power saving on true 12k misses
  conditioned on disjointness through k. Draw a uniform low site coprime to
  three at rank floor(k^alpha)-1 and a shifted binomial grade. Rotate its
  log mantissa by this grade times log2(3), retain floor(k^beta) leading
  binary digits of the decoded source, and choose one target per resulting
  cell. A power saving on the best failure probability to visit that target
  in floor(k/4) low steps is equivalent to a power saving on the survivor
  fraction. The physical grade-site law and its independent proxy have
  two-way power bounds on arbitrary tests. Equivalently, two low starts
  separated in log phase by an independent centered binomial rotation and
  uniform jitter of order 2^(-h) must meet by floor(k/8) except on a
  power-small set. Decay in either low experiment remains open.
authors:
  - Codex research team (GPT-6, directed by Santiago Armstrong)
created: 2026-12-01
depends_on: [stopped-landing-measure-controls-adjacent-clocks, one-ordinary-entrance-clock-tests-adjacent-survivors]
assumes: [leen-2026-brownian-collatz-orbits, weaver-2026-uniform-first-landing-floor]
certificates: [check_rotation_capture.py]
evidence: [check_rotation_capture.json]
tags: [convergence, adjacent-orbits, first-passage, shortcut, conditioning]
---

# An independent binomial rotation of one low integer tests adjacent meetings

## Statement

Use $T(2u)=u$, $T(2u+1)=3u+2$. Choose $n$ uniformly in $[2^k,2^{k+1})$ on the integers. Let $M$ be the least $\max(i,j)$ with $T^i(n)=T^j(n+1)$, allowing infinity. The target is $r_k=\Pr(M>12k\mid M>k)$.

Fix $0<\beta<\alpha<1$. Put $m=\lfloor k^\alpha\rfloor$, $h=\lfloor k^\beta\rfloor$, $R=2^m$, $d=\log(4/3)$, $\theta=\log_2 3$ and $\mu=(k-m)\log 2/d$. Unsubscripted logarithms are natural. Use the following finite experiment.

1. Draw $Y$ uniformly on the integers in $(R/2,R]$ coprime to $3$. Independently draw $A=\lfloor\mu\rfloor-\lfloor k/2\rfloor+\operatorname{Bin}(k,1/2)$.
2. Set $u=\{\log_2 Y-A\theta\}$ on the unit circle. The cell index is $Q=\lfloor 2^h(2^u-1)\rfloor$. It is the index of the first $h$ variable binary digits of the decoded source. Equivalently, choose the unique integer $t$ for which $2^tY/3^A\in[2^k,2^{k+1})$ and read that source's cell.
3. A choice of one positive integer $z_Q$ per cell succeeds if the trace of $Y$ from clock zero through $\lfloor k/4\rfloor$ visits $z_Q$. Denote the least failure probability over all choices by $s_k$. The minimum is finite because only sites on these finitely many traces can improve the score.

Then
$$
 (\exists \delta>0:\ r_k=O(k^{-\delta}))
 \quad\Longleftrightarrow\quad
 (\exists c>0:\ s_k=O(k^{-c})).                                             \tag{1}
$$
There is also $\xi>0$ such that for each fixed $D>0$,
$$
 \Pr(M>12k)\le C_D(s_k+k^{-D})^\xi .                                       \tag{2}
$$
Thus $\sum_k s_k^\xi<\infty$ suffices for raw summability. The exponents may depend on the chosen $\alpha,\beta$ and can change in (1). This criterion tests one ordinary low orbit with an independent binomial draw. The cutoff can be any fixed positive power of $k$ in binary rank, however small.

There is a version using two actual low starting integers and no chosen targets. For $v\in[0,1)$, let $Y(v)$ be the least integer in $(R/2,R]$ coprime to three and at least $2^{m-1+v}$. Independently draw
$$
 V\sim{\rm Unif}[0,1),\qquad G\sim{\rm Bin}(2k,1/2)-k,\qquad
 W\sim{\rm Unif}[-2^{1-h},2^{1-h}].
$$
Let $b_k$ be the probability that the inclusive traces of $Y(V)$ and $Y(\{V+G\theta+W\})$ are disjoint through $L=\lfloor k/8\rfloor$ on each arm. Then
$$
 (\exists \delta>0:\ r_k=O(k^{-\delta}))
 \quad\Longleftrightarrow\quad
 (\exists c>0:\ b_k=O(k^{-c})).                                             \tag{2a}
$$
The raw bound (2) also holds with $b_k$ on the right. In particular, a bound on low integer pairs with this specified joint law can be used without fitting a target to a cell. This law describes a test for the rate. Equation (2a) makes no approximation claim about the two conditioned physical landings in total variation.

## Proof

**Joint comparison on individual grades.** From an ordinary high start let $y$ be its first shortcut site in $[1,R]$, and $a$ the number of odd departures through this crossing. For an odd start this equals the Syracuse step count to the first odd site $P\le R$, since the last descent to $P$ first passes $y=2^{\lfloor\log_2(R/P)\rfloor}P$. In the ordinary law $\nu$ omit failed passages. Write $\pi$ for the law of $(Y,A)$ above. For all events $E$ in the grade and site, uniformly in $E$,
$$
 \nu(E)\le C_D(\pi(E)+k^{-D})^\xi,\qquad
 \pi(E)\le C_D(\nu(E)+k^{-D})^\xi .                                         \tag{3}
$$
We prove this comparison directly because a central limit theorem for a single clock need not control tests at individual grades.

First take a uniform odd octave $[X,2X)$, where $\log_2 X=k-e$, $0\le e\le C_D\log k$. Write $\mu_X=\log(X/R)/d$. Let $x=X^{1/(1001/1000)}$. Leen's appendix *Joint relative passage* at $x$ represents the mass at odd clock $j$ and intermediate odd landing by weights $\Omega_X(j,v)$, up to relative $o(1)$ and additive $O_N(k^{-N})$ for each bounded nonnegative joint test. Use $v$ for its shell index, $P_v=\operatorname{Pass}_x(v)$ for the intermediate odd site, $\ell=\lfloor(\log x)^{4/5}\rfloor$ and $w_v=(2/d)D_\ell(v\bmod 3^\ell)/v$ for the base weight. Let $r_v$ be the remaining Syracuse clock from $P_v$ to the first odd site at most $R$, allowing zero. Discard failing continuations. Denote the final physical site by $y_v$, the unique lift of that final odd site into $(R/2,R]$. The total grade in the test is exactly $a=j+r_v$. The clock to the lifted physical site may end partway through the final even run. [Leen's main text and moderate-deviation appendix](../../../../sources/leen-2026-brownian-collatz-orbits.md)

For a nonnegative physical landing test $g\le1$ write $H_R(g)$ for Leen's functional after this lift. Twice applying *Relative landing law*, once at $x$ to the downstream test and once at $R$, gives
$$
 \sum_v w_v g(y_v)=(1+o(1))H_R(g)+O_N(k^{-N}).
$$
All errors of arbitrary order in $\log R$ can be priced at arbitrary inverse powers of $k$ since $m=\lfloor k^\alpha\rfloor$.

We need a set of intermediate paths that still has mass for *each tested final-site set*. Put $\rho_v=r_v+\ell+\log(2R/v)/d$ and $V_v=\sigma_J^2\log(2X/v)$ in Leen's notation. The proof of *One-window comparison*, at $x$ and terminal threshold $R$, compares each centered upper or lower clock tail tested by $g$ to the mixture of Gaussian tails with means $\rho_v$, variances $V_v$ and weights $w_v g(y_v)$. The relative error is $o(1)$ and the additive error is $O_N(k^{-N})$. The appendix theorem *Moderate deviations with clock–landing independence* bounds the two physical-source grade tails outside $\mu_X\pm B\sqrt k$ by $C e^{-cB^2}H_R(g)+O_N(k^{-N})$ for fixed $B\ge1$. On $\rho_v>B\sqrt k$ the corresponding upper Gaussian tail is at least $1/2$, and the lower tail does the same on $\rho_v<-B\sqrt k$. Choose a fixed sufficiently large $B$. Uniformly over these tests,
$$
 \sum_{|\rho_v|\le B\sqrt k} w_v g(y_v)\ \ge\ c_0 H_R(g)-O_N(k^{-N}).          \tag{4}
$$
This use of the joint tail estimate retains rare site sets.

For $1\le H\le K_0\sqrt{\log k}$ restrict $a$ to $I_H=\{a:|a-\mu|\le H\sqrt k\}$. On the intermediate paths retained in (4), each such $a$ gives a single $j=a-r_v$. Writing $b=j-\ell$, its displacement from $\bar n_v=\log(2X/v)/d$ is $a-\mu_X-\rho_v$. In particular $b\asymp k$, because $\log(2X/v)\asymp k$ at this intermediate cutoff. The range restriction on $j$ in the joint-passage theorem holds for large $k$, since the width is $(\log x)^{4/5}$ while the displacement of $\log(v/x)-d\ell$ is at most $(\log x)^{7/10}$. In the displayed kernel let $w=\log_2(2X3^b/v)$. Then $|w-2b|\le C(H+B+1)\sqrt k$. Choose the theorem's truncation constant after $K_0$ and $N$. The exact negative-binomial mass $\binom{\lfloor w\rfloor-1}{b-1}2^{-\lfloor w\rfloor}$ is at least $c e^{-C H^2}/\sqrt k$ by Stirling's inequality on this central range. Its maximum is at most $C/\sqrt k$ for every admissible $j$ in the original kernel. The phase factor $2^{-\{w\}}$ is between $1/2$ and $1$. Thus each retained weight lies between $c e^{-C H^2}w_v/\sqrt k$ and $Cw_v/\sqrt k$, and the upper bound needs no restriction on $\rho_v$.

Set $f_H(y)=\sum_{a\in I_H}{\bf1}_E(y,a)$ and $E_H=E\cap\{a\in I_H\}$. Test the joint theorem once with the full event. Sum the pointwise kernel estimates, then use (4) with $g=f_H/|I_H|$. This gives
$$
 {c e^{-C H^2}\over \sqrt k}H_R(f_H)-O_N(k^{-N})
 \le \nu_X(E_H)\le {C\over\sqrt k}H_R(f_H)+O_N(k^{-N}).                       \tag{5}
$$
The polynomial cost of undoing the normalization is absorbed by taking the input error order larger. Constants multiplying $H^2$ are independent of $N,K_0$; the required onset can depend on both. Leen's moderate-deviation theorem with $g=1$ also gives mass $O(e^{-cH^2}+k^{-N})$ beyond this grade band, including the $O(\log k)$ shift between $\mu_X$ and $\mu$. Failure to enter has arbitrary inverse-power mass by the minimum-tail corollary.

**Changing the site measure.** For tests $g\le1$ on the unit sites, extended by zero elsewhere, let $U$ be their uniform law. The [stopped-weight bound](../stopped-landing-measure-controls-adjacent-clocks/README.md) and relative landing comparison give $H_R(g)\le C\|g\|_{L^2(U)}+O_N(k^{-N})$. The normalization changes by only a constant upon restricting the uniform octave to units. All successful odd-source first landings are units since their final odd departure is positive and its numerator is $1\bmod 3$. In the other direction use [the uniform first-landing floor](../../../../sources/weaver-2026-uniform-first-landing-floor.md). At the two-octave source $(X'/4,X']$, with $X'$ sufficiently large, each odd unit at most $R$ has at least $cX'/R$ odd sources. Its physical lift runs bijectively over all the unit sites. Summing the count against $g$ and applying relative landing on each of the two octaves yields $H_R(g)\ge c\,\mathbb E_U g-O_N(k^{-N})$. The finitely many shell endpoints cost $O(1/X')$. This lower comparison is on tests; its additive error matters for individual sparse sets.

Each grade of $\pi$ in $I_H$ has probability between $c e^{-C H^2}/\sqrt k$ and $C/\sqrt k$. Its outside mass is $O(e^{-cH^2})$. By (5), the lower site comparison and the upper binomial atom bound,
$$
 \pi(E)\le C e^{C H^2}\nu_X(E)+C e^{-cH^2}+O_N(e^{C H^2}k^{-N}).
$$
For the reverse direction apply $\|f_H\|_2\le (|I_H|\,\mathbb E_U f_H)^{1/2}$, and use the lower binomial atom bound. This gives
$$
 \nu_X(E)\le C\big[(1+H)e^{C H^2}\pi(E)\big]^{1/2}+C e^{-cH^2}+O_N(k^{-N}).
$$
In each inequality put $H^2=1+\epsilon\log(1/(p+k^{-D}))$ with a fixed sufficiently small $\epsilon>0$ and $p$ the other probability, adjusting $H$ up to one when necessary. Choose $K_0$ and the input error order $N$ in terms of $D$. Both inequalities save a fixed power independently of $D$. For a general uniform high start strip its initial valuation $e$ at two. Values $e>C_D\log k$ cost $O_D(k^{-D})$. The upper comparison is uniform on the remaining odd octaves, and the reverse can use just the odd starts at $e=0$, of mass $1/2$. This proves (3), also for physical sites with a possible nonunit on an initial even-only crossing at exponentially small cost.

**Decoding the clock and the chosen target.** On the true ordinary $6k$-timely crossing let $\lambda$ be its physical clock. The affine product gives
$$
 2^\lambda y/3^a=n\exp(O(k/R)),\qquad 2^\lambda y/3^a\ge n,
$$
since every odd departure before entry exceeds $R$. Outside $O(k2^h/R)$ of the ordinary uniform starts, moving this far crosses neither a high cell boundary nor the shell endpoint. Thus the decoder returns both the correct physical clock and the true cell of $n$. The geometric first-entrance estimate places $\lambda$ in $\gamma(k-m)+O_D(\sqrt{k\log k})$ off $O_D(k^{-D})$, with $\gamma=2\log 2/d<5$. Hence $\lambda>k$ and $\lambda+\lfloor k/4\rfloor<6k$ there, with the actual separate budget on each arm. [Geometric first passage and tagged endpoint transfer](../one-ordinary-entrance-clock-tests-adjacent-survivors/README.md)

Apply (3) to the event that the low trace misses the target of its decoded cell. With a minimizing target choice this gives ordinary failure at most $C_D(s_k+k^{-D})^\xi$. The translated right arm costs an additional $O(2^{h-k})$ for a cell change or shell endpoint. If both arms succeed their traces share the selected site by $6k$, proving (2). To obtain a conditional power of $s_k+k^{-D}$, the failure mark from the physical first entrance is a test of the actual cell and time-$k$ endpoint when entry is after $k$. Apply the tagged endpoint estimate of the same node. The exceptional early or late entries stay power-small to arbitrary order after division by $\Pr(M>k)\asymp k^{-1/2}$.

Conversely suppose $r_k$ saves a power. Apply the converse of the one-clock test in that node at the *smaller* cutoff $2^h$. It supplies targets per leading-$h$ cell that an ordinary high path visits after its $2^h$ entrance and by $\gamma k+k^\omega$ outside a power-small set, for some fixed $\omega<1$. The first $R$ entrance precedes that smaller entrance. The visit therefore costs at most $\gamma m+k^\omega+O_D(\sqrt{k\log k})=o(k)$ additional clocks after reaching $R$. This is within $\lfloor k/4\rfloor$ for all sufficiently large $k$. Decode the high cell and use the reverse direction of (3) on the very same site-and-grade test. Its failure under the independent law saves a power. Optimizing the targets proves (1). The same proof works with any fixed low deadline $\lfloor c_1 k\rfloor$ for $0<c_1<6-\gamma$. In the forward direction this leaves enough time before $6k$, and in the reverse direction the actual post-entrance time needed is $o(k)$.

**From a target in a cell to a pair of low orbits.** Write $C_q=\{u:\lfloor 2^h(2^u-1)\rfloor=q\}$ for the cells on the circle. First use an angular version of the independent experiment. Draw $u$ uniformly, draw $A$ independently, and take low site $Y(\{u+A\theta\})$ with cell $q$ containing $u$. For every target assignment its failure probability compares in both directions, up to absolute constant factors and additive $O(2^h/R)$, with that of the integer experiment. In fact $v=\{u+A\theta\}$ is uniform given $A$. Consecutive unit integers are at most two apart, and the endpoint gap at $R/2$ is at least one, so every unit site has angular weight comparable to $1/R$. Rounding to $Y(v)$ moves the logarithm by $O(1/R)$ and the decoded cell changes only within this distance of one of the $2^h$ boundaries. This comparison is uniform in the low deadline.

Let $p$ be the miss probability by $L$ when one draws $q$ with weight $|C_q|$, draws $u_0,u_1$ independently uniformly in $C_q$, and draws independent grades $A_0,A_1$. The low starts are $Y(\{u_i+A_i\theta\})$. The joint density of $(u_0,u_1)$ is $1/|C_q|$ when both belong to $C_q$ and zero otherwise. Each cell has length between $2^{-h}/(2\log 2)$ and $2^{-h}/\log 2$ by differentiating $\log_2(1+x)$. Thus this density is bounded by an absolute constant times the density for $u_0$ uniform and $u_1=\{u_0+W\}$. This comparison holds for all sufficiently large $h$. For the latter pair, $V=\{u_0+A_0\theta\}$ is uniform and independent of both grades and $W$. The difference $A_1-A_0$ has exactly the law of $G$, since a reflected fair binomial is a fair binomial. Hence $p\le C b_k$.

Within each cell the two low starts in the experiment for $p$ are iid. Averaging over the first one gives a reference $y_*$ for which the second misses its trace with probability at most the cell's mean miss. Every trace that meets this reference by $L$ visits $T^L(y_*)$ by $2L$, by following their common tail. Choose this target separately in each cell. The angular failure at $2L$ is at most $p$, and the integer test then has $s_k\le C b_k+O(2^h/R)$ because $2L\le\lfloor k/4\rfloor$. Equations (1) and (2) give the forward bound from $b_k$ to the original misses.

For the converse suppose $r_k$ saves a power. Apply (1) with leading precision $h'=\lfloor k^{\beta/2}\rfloor$, the same low rank $m$, and low deadline $L$. Its converse supplies a target for each coarser cell. In the jittered experiment both $u_0$ and $u_1$ are marginally uniform and independent of their respective grades. Each angular low trace misses its assigned target by $L$ only on a power-small set. The segment from $u_0$ to $\{u_0+W\}$ crosses a coarser boundary on mass $O(2^{h'-h})$, by a union bound over those boundaries. Off these exceptions the two traces visit the same target in time. This proves (2a).

## Certificates

The [finite integer and binomial audit](check_rotation_capture.py) checks the decoder, finite optimal target scores, independent enumeration on small cases, and the four additive controls. Its [receipt](check_rotation_capture.json) distinguishes the synthetic experiment from measured true shell populations. At $k=12,m=6,h=3$, the positive map has five genuine late misses among 2,620 early survivors on the complete high shell. At $k=4096,m=16$ all 21,845 eligible low integers hit 1 within 203 steps, so the positive-map miss in each of the two synthetic tests is zero at these parameters. This last computation exhausts the low octave. The comparison constants in (3) are asymptotic.

## Remarks

**Circle formulation.** For each candidate $z$ put $f_z(v)={\bf1}\{Y(v)\text{ visits }z\text{ by }\lfloor k/4\rfloor\}$. Write $C_q=\{u:\lfloor2^h(2^u-1)\rfloor=q\}$ and define the circle operator
$$
 K_k f(u)=\mathbb E_A f(\{u+A\theta\}).
$$
The failure
$$
 1-\sum_q\max_z\int_{C_q}K_k f_z(u)\,du                                    \tag{6}
$$
also saves a power exactly under (1). On Fourier mode $j$, the operator acts by multiplication by
$$
 e^{2\pi i j(\lfloor\mu\rfloor-\lfloor k/2\rfloor)\theta}
       \left({1+e^{2\pi i j\theta}\over 2}\right)^k .
$$
Thus low-trajectory visit indicators are the only dynamical input to (6). Their capture by a single target per cell remains an open estimate.

For $3x+d'$ with $d'=5,7,13,61$, divisibility by $d'$ is invariant on each shortcut trace. At fixed grade, the preimage of a high bin under the phase rotation is at most two intervals in the low octave. Counting units modulo $3$ in each interval, the fraction also divisible by $d'$ is $1/d'$ up to $O_{d'}(1)$ endpoints in the corresponding counts. Summed over bins and averaged over grades, at least $1/d'-O_{d'}(2^h/R)$ of the synthetic mass misses any target assignment. For each bin a target can cover only one divisibility class. The two-low-site test also has a direct permanent obstruction. For each fixed first phase and binomial difference, the jitter samples the second phase on an arc of length $2^{2-h}$. The subset with $d'\mid Y(v)$ has length $|I|/d'+O_{d'}(1/R)$ in any phase interval $I$: over complete blocks of $3d'$ consecutive integers the gaps immediately preceding the two coprime classes modulo three have lengths one and two, and translating by three cycles uniformly through all residues modulo $d'$. Summation by parts with the logarithmic derivative $1/(y\log 2)$ and the two partial end blocks give the claimed error. Thus the conditional second divisibility probability is $1/d'+O_{d'}(2^h/R)$, and the first marginal's is $1/d'+O_{d'}(1/R)$. Opposite divisibilities force disjoint trajectories for all time on mass at least $2(d'-1)/(d')^2-O_{d'}(2^h/R)$. This agrees with the permanently split adjacent pairs on the controls. The positive-map passage inputs apply to $d'=1$. Novelty undetermined.
