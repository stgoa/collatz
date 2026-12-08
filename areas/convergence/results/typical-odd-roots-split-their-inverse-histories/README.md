---
id: typical-odd-roots-split-their-inverse-histories
kind: result
title: The largest genuine backward word has power-small mean on physical octaves
status: written
claim: >
  For the positive odd 3x+1 map, at depth floor(10^(-5) log base two of X)
  the mean of the largest canonical inverse word probability over all odd
  ternary units in (X,2X] is O(X^(-eta)) for an absolute eta>0. The same
  estimate holds for the natural inverse law over the nonperiodic roots
  with the sum normalized by X. It applies at every larger depth, including
  the ceiling of log base 3/2 of the individual root.
assumes: [weaver-2026-first-landing-power-bounds, weaver-2026-uniform-first-landing-floor, weaver-2026-small-gains-at-first-doublings, weaver-2026-capped-syracuse-density]
authors:
  - Codex research and arithmetic sessions (OpenAI; directed by Santiago Armstrong)
created: 2026-12-08
certificates: [check_modal_transfer.py]
evidence: [check_modal_transfer.json]
tags: [inverse-orbits, natural-density, entropy, first-passage]
---

# The largest genuine backward word has power-small mean on physical octaves

Let $U(x)=(3x+1)/2^{v_2(3x+1)}$ on positive odd integers. Write $P_y$ for the canonical probability law on backward odd paths from a positive odd integer $y$ coprime to three. Denote the largest probability of an individual word of $r$ division exponents by $M_r(P_y)$. There are countably many words at each depth, and this maximum is attained. At a nonperiodic root write $Q_y$ for the inverse law from natural first-arrival densities. Set $r=\lfloor10^{-5}\log_2 X\rfloor$. For some absolute $\eta>0$ and all sufficiently large $X$,
$$
 \frac1X\sum_{\substack{X<y\le2X\\ y\ {\rm odd},\ 3\nmid y}} M_r(P_y)
   +\frac1X\sum_{\substack{X<y\le2X\\ y\ {\rm odd},\ 3\nmid y\\ y\ {\rm nonperiodic}}}
             M_r(Q_y)
 \ \ll\ X^{-\eta}.                                                     \tag{1}
$$
The normalization by $X$ is equivalent up to absolute constants to averaging the first summand over odd units in the octave. At all but $O(X^{1-\eta/2})$ odd units the largest canonical word probability is at most $X^{-\eta/2}$, by Markov's inequality. Every longer word is contained in its initial cylinder, so on the same roots this applies simultaneously at all depths at least $r$, including $J(y)=\lceil\log_{3/2}y\rceil$. The [full-depth criterion](../inverse-history-entropy-vanishes-at-high-trace-roots/README.md) requires the bound at every eligible root. The proof of (1) allows exceptional starting values and uses no assumption of Collatz convergence or of abc.

## Choose roots with a short forward passage

Put $M=2X$, $L=\lfloor X^{1/1000}\rfloor$, and $m=M^{0.99}$. All but $O(X^{1-\eta_0})$ odd integers in $(X,2X]$ reach an odd label at most $L$ in $H=O(\log X)$ odd steps for an absolute $\eta_0>0$. Indeed, the certification bound of Weaver's paper 102, equations (13) and (18), has at most $O(2^K K(1+\log L)^2 L^{-g})$ failures in binary rank $K$, where $g=1-H_2(\log_3 2)+1/351>0$ and $H_2$ is binary entropy. A certified shortcut crossing takes $O(K)$ steps, and removing powers of two at that crossing reaches the odd label. The octave meets at most two full or partial binary ranks with $2^K\asymp X$. Take an integer $H$ bounding these passage clocks. [First-passage certification and time bounds](../../../../sources/weaver-2026-first-landing-power-bounds.md)

Discard also every such root admitting any positive odd ancestor at most $m$, at **any** distance. To count the discard, fix one start and one odd label $a\le L$. On its forward orbit, at most $2H+1$ distinct sites first reach $a$ in at most $H$ steps. Before its first visit to $a$ these are within $H$ positions of that visit. Any later sites that reach $a$ lie on its cycle, and there are at most $H+1$ such cycle sites. Thus the second discard costs $O(mL(H+1))=O(X^{1-\eta_1})$ for an absolute $\eta_1>0$. Write $\mathcal S$ for the retained positive odd unit roots. Every $y\in\mathcal S$ is nonperiodic: on a cycle the visited low label itself would be an ancestor. Every trajectory reaching $y$ stays strictly above $m$ until that visit, including on the shortcut clock, since the odd part of a smaller intermediate site would be a forbidden ancestor. Moreover, any trajectory visits at most $H+1$ members of $\mathcal S$. After the first such member it reaches a label at most $L$ within $H$ odd steps, and that label cannot be an ancestor of another member.

## Count visits with an arbitrarily chosen incoming word

For each $y\in\mathcal S$, independently select a word $w_y$ of $r$ genuine incoming odd exponents with positive natural probability. Write $x_y$ for its far endpoint. These integers may be arbitrarily large compared with $X$. Let $d(v)$ be the relative natural density of odd starts visiting $v$. The natural cylinder has probability $d(x_y)/d(y)$, the canonical probability of any cylinder is at most a fixed multiple of its natural probability, and $d(y)\gg1/y$ on units. Thus it suffices to prove
$$
                    \sum_{y\in\mathcal S}d(x_y)\ll X^{-\eta_2}        \tag{2}
$$
with an absolute $\eta_2>0$, uniformly in the selection. Choose a maximizing word for $Q_y$ to obtain both assertions of (1). The discarded roots have individual probabilities at most one. [Density floor and full-path comparison, §§8–10 and 13](../../../../sources/weaver-2026-uniform-first-landing-floor.md)

Set $W=\lceil M^{1.004}\rceil$. The left side of (2) is the limiting mean of the number of selected $x_y$ visited by an odd source. After its first landing at an odd $b\le W$, count each subsequent visit to a selected $y$, including a visit at time zero, if either it is less than $r$ odd steps from $b$, or its last $r$ exponents read backward form $w_y$. Denote the resulting count by $N(b)$. A visit to $x_y$ produces a visit to $y$ after $r$ odd steps. If the first landing cuts through those steps the first condition grants the visit. Otherwise the whole suffix is observed. Failure to land contributes zero because all $y\le W$. We always have $0\le N\le H+1$. Applying the first-landing set bound to the integer superlevels of $N$ gives
$$
 \sum_{y\in\mathcal S}d(x_y)
 \ \ll\ e^{C\sqrt{\log W}}
      \left(\frac1W\sum_{\substack{b\le W\\b\ {\rm odd}}}N(b)
                            +(H+1)W^{-g}\right).                     \tag{3}
$$
This passage uses a finite source test even when $x_y>W$. [Uniform first-landing set estimate, Theorem 1](../../../../sources/weaver-2026-first-landing-power-bounds.md)

## Price the observed suffix at a finite height

Partition the top of $[1,W]$ into octaves $[Y,2Y)$ down to $Y\ge M^{1.001}$; integer rounding or an endpoint contributes the same bounds. The omitted bottom costs $O((H+1)M^{-0.003})$ in the average in (3). Fix a retained octave, with its uniform odd input $b$. Put $j=\lfloor\tfrac12\log_2Y\rfloor$ on the shortcut clock. Two events can be discarded with probability $O(X^{-a})$ for an absolute $a>0$.

* A selected root is visited after $j$ shortcut steps. All preceding shortcut states exceed $m$. If the first $j$ departures have $u\le0.6j$ odd departures, the product identity puts the final state at most $2Y\,3^u2^{-j}\exp(j/(3m))<m$, since $1.004(1/2+0.3\log_2 3)<0.99$.
* A selected root is visited by $j$ with fewer than $r$ preceding odd departures. Even the fastest descent from $Y$ to $M$ needs $\ell=\lceil\log_2(Y/M)\rceil$ shortcut steps. Here $r<\ell/4$ and $\ell<j$ for sufficiently large $X$, so at most $\ell/4$ of the first $\ell$ departures can have been odd.

In each case the indicated tail has a power saving: the first $j$ shortcut parities on this octave differ in total variation by $O(2^j/Y)$ from fair bits with the initial bit fixed odd, by the parity-residue bijection. The binomial tail at a fixed distance from one half is exponentially small in $j$ or $\ell$, both bounded below by positive multiples of $\log X$. Multiply the discarded probability by $H+1$. [Finite parity window and true height product, paper 202, §4](../../../../sources/weaver-2026-small-gains-at-first-doublings.md)

Consider a remaining hit at $y$, after $h+r$ odd steps. Let $v$ be the first $h$ exponents read backward from $x_y$. For any word $w$ put $\Omega_w=3^{|w|}2^{-D(w)}$, where $D(w)$ is its total valuation. The actual height satisfies
$$
 y=b\,\Omega_v\Omega_{w_y}\exp(\Delta),\qquad 0\le\Delta\le j/(3m).
$$
Since $X<y\le2X$ and $Y\le b<2Y$, each such tuple satisfies $1/Y\le4\Omega_v\Omega_{w_y}/X$ at large $X$. For fixed $y,w_y,v$, the integer $b$ is uniquely reconstructed by the inverse branches $I_e(z)=(2^e z-1)/3$. Each hit can therefore be charged its pair of words; summing over more legal words increases the upper bound. The total $\Omega_v$ over length-$h$ words integral at $x_y$ is the ternary cylinder density $\rho_h(x_y)$, with $\rho_0=1$. We obtain an upper bound on the mean from remaining hits of
$$
 \frac{C}{X}\sum_{0\le h\le j-r}\ \sum_{X<y\le2X} V_{h,r}(y),\qquad
 V_{h,r}(z)=\sup_{|w|=r}\mathbf1_{w\ {\rm integral\ at}\ z}
                    \Omega_w\,\rho_h(I_w z).                        \tag{4}
$$
The last sum includes all integer residues. The supremum accounts for the word at each individual root being chosen after observing its actual inverse law.

## Average the supremum over ternary residues

A fixed $r$-letter word is integral on one coset modulo $3^r$, and $I_w$ maps that coset onto $\mathbb Z_3$, taking its conditional uniform measure to Haar probability. This follows by composing the affine branches with leading coefficients $2^e/3$. Each summand inside $V_{h,r}$ is constant on classes modulo $3^{h+r}$. As $3^{h+r}\le3^j<X$ for large $X$, the physical mean over $(X,2X]$ is at most twice its Haar mean, by counting complete and partial periods of a nonnegative function.

Take $p=3/2$. The finite $\rho_h$ have uniformly bounded $L^p$ norm by the full Syracuse density moment bound. Writing $dz$ for normalized ternary Haar measure, the nonnegative sum bounds the $p$th power of the supremum:
$$
 \int V_{h,r}^p\,dz
 \le \|\rho_h\|_p^p\,3^{-r}\sum_{|w|=r}\Omega_w^p
 =\|\rho_h\|_p^p\left(\frac{3^{p-1}}{2^p-1}\right)^r .             \tag{5}
$$
The last base $\theta=\sqrt3/(2^{3/2}-1)$ is strictly below one. Hölder's inequality bounds (4) by $O((j+1)\theta^{r/p})$. This is power-small in $X$ because $r=\lfloor10^{-5}\log_2X\rfloor$. [Full density moment and finite conditional expectations](../../../../sources/weaver-2026-capped-syracuse-density.md) · [Integer inverse-word transfer](../../../../sources/weaver-2026-uniform-first-landing-floor.md)

The estimate applies uniformly to each retained octave. Weight their means by the octave lengths in (3). The lower-octave, exceptional-parity and first-landing errors are each a negative power times at most $O(\log X)$, and $\exp(C\sqrt{\log W})=X^{o(1)}$. This proves (2), hence (1) with a sufficiently small positive $\eta$.

## Scope and checks

Paper 202 prices visits that bypass a specific ascent; here the observable allows the most likely word to vary arbitrarily with each physical root and sums its true predecessor density. The [logarithmic-ascent construction](../polynomially-small-basin-gains-during-logarithmic-ascents.md) exhibits near-concentration in selected convergent trees at a shorter logarithmic depth. Novelty beyond the cited work is undetermined. A hypothetical escaping orbit from a fixed seed would have that seed as an ancestor of all its later sites. The removal of roots with low ancestors can therefore discard its entire tail. The universal 97% ceiling remains open.

The [certificate](check_modal_transfer.py) checks finite residue pushforwards, moments, affine word weights, and the rule for an incoming path cut by the first landing. It includes genuine trajectories in the additive controls. Its [receipt](check_modal_transfer.json) concerns finite identities; the mean bound uses the analytical estimates above.

## History

- 2026-12-08. Written for canonical path probabilities on physical octaves of positive odd roots.
