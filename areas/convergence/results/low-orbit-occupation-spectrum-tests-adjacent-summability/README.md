---
id: low-orbit-occupation-spectrum-tests-adjacent-summability
kind: result
title: The Fourier spectrum of finite low-orbit occupations tests adjacent summability
status: written
claim: >
  For positive shortcut 3x+1 and fixed 0<beta<alpha<1, average the visit
  counts of each low start in the rank floor(k^alpha)-1 octave over an even
  block between k/16 and k/8. An explicit weighted Fourier energy of these
  single-orbit profiles saves a power exactly when the genuine adjacent
  12k miss fraction conditioned on disjointness through k saves a power.
  The raw 12k miss is bounded by every fixed power strictly below one of
  this energy plus an arbitrary inverse-power error. Energy decay faster
  than k^(-1) by a fixed power would give summability. Such decay is open.
authors:
  - Codex research team (GPT-6, directed by Santiago Armstrong)
created: 2026-12-01
depends_on: [independent-grade-and-landing-test-adjacent-meetings, stopped-landing-measure-controls-adjacent-clocks]
assumes: []
certificates: [check_rotation_occupation.py]
evidence: [check_rotation_occupation.json]
tags: [convergence, adjacent-orbits, fourier, shortcut, first-passage]
---

# The Fourier spectrum of finite low-orbit occupations tests adjacent summability

## Statement

Let $T(2v)=v$ and $T(2v+1)=3v+2$. For $n$ uniform on the integers of $[2^k,2^{k+1})$, let $M$ be the least $\max(i,j)$ such that $T^i(n)=T^j(n+1)$, allowing infinity. Put $r_k=\Pr(M>12k\mid M>k)$. All traces use independently timed visits.

Fix $0<\beta<\alpha<1$, $m=\lfloor k^\alpha\rfloor$, $h=\lfloor k^\beta\rfloor$, $\theta=\log_2 3$, and $R=2^m$. Set $J=\lfloor k/16\rfloor$, $N=2\lfloor k/32\rfloor$, $L=\lfloor k/8\rfloor$; take $k\ge32$. For $0\le v<1$ let $Y(v)$ be the least integer in $(R/2,R]$ coprime to three and at least $2^{m-1+v}$. Let $c_v(z)$ count the visits to $z$ by $Y(v)$ at the clocks $J,\ldots,J+N-1$. Define a unit vector indexed by positive integers $z$ and $1\le t\le N$,
$$
 F(v)_{z,t}=N^{-1/2}\mathbf1_{\{c_v(z)\ge t\}},
 \qquad
 \widehat F(j)=\int_0^1 F(v)e^{-2\pi i jv}\,dv.
$$
Each $k$ uses only finitely many coordinates. One low trajectory determines each vector. Define
$$
 D_k=\sum_{j\in\mathbb Z}
 \left[1-\cos^{2k}(\pi j\theta)\,
    \operatorname{sinc}(2\pi j\,2^{1-h})\right]\|\widehat F(j)\|_2^2,
 \qquad \operatorname{sinc}(x)=\frac{\sin x}{x},\quad \operatorname{sinc}(0)=1. \tag{1}
$$
The series converges absolutely by Parseval. Then, for every $0<\eta<1$ and $P>0$,
$$
 \Pr(M>12k)\le C_{\alpha,\beta,\eta,P}\,(D_k+k^{-P})^{1-\eta}.             \tag{2}
$$
Moreover $D_k=O(k^{-c})$ for some $c>0$ if and only if $r_k=O(k^{-\delta})$ for some $\delta>0$. In particular, if $D_k=O(k^{-1-\epsilon})$ then the raw misses are summable and $r_k=O(k^{-1/2-\epsilon'})$ for every $0<\epsilon'<\epsilon$. Here we used $\Pr(M>k)\asymp k^{-1/2}$ from the [adjacent low-site comparison](../independent-grade-and-landing-test-adjacent-meetings/README.md) and its dependencies. These are implications. No such upper estimate on $D_k$ is established.

## Why the spectrum prices actual independently timed meetings

Draw $V$ uniformly on the circle, $G\sim\operatorname{Bin}(2k,1/2)-k$ and $W$ uniformly on $[-2^{1-h},2^{1-h}]$, all independently. Set $V'=\{V+G\theta+W\}$. For any two deterministic trajectories the inner product of their vectors is $\sum_z\min(c_v(z),c_{v'}(z))/N$. Therefore $1-\langle F(v),F(v')\rangle$ equals the total variation distance of their empirical site distributions, with repetitions included. Fourier expansion and independence give exactly
$$
 D_k=\mathbb E\left[1-\langle F(V),F(V')\rangle\right].                    \tag{3}
$$
Indeed the characteristic function of $G\theta$ at $j$ is $\cos^{2k}(\pi j\theta)$, and the uniform shift supplies the sinc factor. If the entire two traces miss through $L$, their occupation supports are disjoint and the distance in (3) is one. If they meet at two clocks $i,j\le u\le J$, matching the deterministic common tail pairs at least $(N-|i-j|)_+$ of their block observations. Their distance is then at most $\min(1,u/N)$. Once both have reached the positive $1,2$ cycle before $J$, both empirical distributions are exactly equal because $N$ is even.

Under a power saving for $r_k$, the converse proof of the adjacent low-site comparison gives a common target per coarser cell of precision $h'=\lfloor k^{\beta/2}\rfloor$. The actual post-entrance clocks used there are bounded by $\gamma m+k^\omega+O(\sqrt{k\log k})$ for a fixed $\omega<1$, with $\gamma=2\log 2/\log(4/3)$. Thus there is $u=\lfloor k^\lambda\rfloor$, $\max(\omega,\alpha,1/2)<\lambda<1$, by which the two angular low samples hit the same target except on a power-small set. This uses the same inverse grade-site test as in that proof, and $O(2^{h'-h})$ for the shift to cross a coarser cell. The preceding inequality gives $D_k=O(k^{-c})$. In the other direction the original two-low miss probability is at most $D_k$ by disjointness, so the parent equivalence applies.

## Preserving the exponent in the raw bound

We record how to avoid a fixed loss from the width of the auxiliary binomial in (2). With all other parameters fixed, put $d=\log(4/3)$, $\mu=(k-m)\log 2/d$, and for any fixed positive integer $B$ draw
$$
 A_B=\lfloor\mu\rfloor-\lfloor Bk/2\rfloor+\operatorname{Bin}(Bk,1/2).
$$
Let $\pi_B$ draw this grade independently of a uniform unit site $Y$ in $(R/2,R]$. Signed grades cause no problem for log-phase decoding. Let $\nu$ be the true high shell's one-arm subprobability on successful first-entrance grades and physical landing sites at $R$. For any $\eta>0$ there is a fixed $B=B(\eta)$ such that for every joint test event $E$ and $P>0$,
$$
 \nu(E)\le C_{\eta,P}\,(\pi_B(E)+k^{-P})^{1-\eta}.                        \tag{4}
$$

To verify the constants, fix $q>1$. In the proof of the [joint comparison, equation (5)](../independent-grade-and-landing-test-adjacent-meetings/README.md), take the upper bound on the band $I_H=\{|a-\mu|\le H\sqrt k\}$ and its omitted true mass $O(e^{-c H^2}+k^{-P'})$. The stopped landing bound holds for this $q$, giving
$$
 \nu(E)\le C_q k^{-1/2}
   |I_H|^{1-1/q}\big(\mathbb E_U f_H\big)^{1/q}
      +C e^{-c H^2}+O_{P'}(k^{-P'}),
 \qquad f_H(y)=\sum_{a\in I_H}\mathbf1_E(y,a).
$$
Here $U$ is the uniform measure on unit sites and the source valuations beyond $C_{P'}\log k$ cost $O(k^{-P'})$. Any polynomial factors from normalizing $f_H$ are absorbed by increasing the input order. For $1\le H\le K\sqrt{\log k}$ the central binomial atom bound gives each grade in $I_H$ probability at least $c(Bk)^{-1/2}e^{-C H^2/B}$ in $\pi_B$. One can use an absolute $C$ by Stirling on $|a-\mu|/(Bk)=o(1)$, with the onset depending on $B,K$. Consequently the first term is at most $C_{q,B}(1+H)^{1-1/q}e^{C H^2/(qB)}\pi_B(E)^{1/q}$. Put $p=\pi_B(E)+k^{-P}$ and use $H^2=1+(2/c)\log(1/p)$ for small $p$. Choose $q$ close to one, then $B$ large enough that $1/q-2C/(cqB)>1-\eta$. The strict slack absorbs the power of $1+H$. Choose $K,P'$ after $P$, and enlarge the final constant for large $p$. This proves (4).

Let $D_{B,k}$ denote (3) using the difference of two independent $A_B$'s. The sole change in (1) is from $\cos^{2k}$ to $\cos^{2Bk}$. For $0\le x\le1$ and $-1\le s\le1$ we have $1-sx^B\le B(1-sx)$. For $s\ge0$ use $1-x^B\le B(1-x)$, and for $s<0$ use $x^B\le x$. Thus $D_{B,k}\le B D_k$ with the same actual post-burn profiles.

Choose two independent angular origins uniformly in the same source cell, with cell weights given by their lengths. The joint law of the two origins is bounded by a constant times the uniform angular jitter law before adding two independent grades, by the cell-length estimate of the parent result. Their miss through $L$ therefore has probability at most $C D_{B,k}$. In each cell choose a reference low trajectory whose miss against a second draw is bounded by that cell's average. Each low draw meeting the reference through $L$ visits $T^L$ of the reference by $2L$. Rounding the angular draw to unit integers costs a bounded change of density and an additive $O(2^h/R)$ in the mean target failure. Apply (4) to this integer site-and-grade failure. Except on the errors in the parent decoder, each real arm reaches its selected site by $6k$. The two adjacent starts share a cell outside ordinary mass $O(2^{h-k})$. A union bound on the two arms and $D_{B,k}\le B D_k$ give (2).

## The remaining estimate

The multiplier deficit in (1) is comparable, with absolute constant factors, to
$$
 \min\{1,\ k\|j\theta\|_{\mathbb R/\mathbb Z}^{\,2}
                         +j^2 2^{-2h}\}.
$$
For the cosine factor use $\sin^2(\pi j\theta)\asymp\|j\theta\|^2$ and $1-(1-x)^k\asymp\min(1,kx)$. For $|2\pi j2^{1-h}|\le1$, $1-\operatorname{sinc}(2\pi j2^{1-h})$ is comparable to the square of its argument. Elsewhere the sinc is bounded away from one, uniformly in its positive and negative lobes. This proves the comparison. Thus the missing dynamical bound is on the Fourier energy of the **actual finite occupation profiles** at frequencies outside the low, nearly resonant modes, together with the displayed weights inside them. Estimating the binomial multiplier alone does not bound this energy.

For the positive $3x+d$ shortcut controls $d=5,7,13,61$, disagreement of the two divisibility indicators persists for all time. On that event the occupation supports are disjoint. The lower bound in the [low-pair control argument](../independent-grade-and-landing-test-adjacent-meetings/README.md) gives $D_k\ge 2(d-1)/d^2-O_d(2^h/R)$, independently of the chosen burn. The positive-map passage comparisons used in (2) are specific to $d=1$. Novelty undetermined.

## Certificates

The [integer grid audit](check_rotation_occupation.py) uses the exact centered-binomial weights, nearest-grid uniform jitter and literal shortcut iterates on all five maps. The [receipt](check_rotation_occupation.json) records the full-window miss probability, post-burn disjointness and mean post-burn occupation distance separately. For the positive map the following are finite grid probabilities rounded to six decimals.

| $k$ | $m$ | $h$ | Angular grid size | Miss through $L$ | Mean occupation distance | Upper bound on continuum error |
|---:|---:|---:|---:|---:|---:|---:|
| 64 | 5 | 2 | 26,600 | 0.247277 | 0.722020 | 0.001250 |
| 256 | 8 | 3 | 53,200 | 0.445668 | 0.647678 | 0.004939 |
| 4,096 | 64 | 5 | 512 | 0.005996 | 0.275457 | 1 |

To see the error bound, let $S$ be the number of unit sites in the low octave and $K$ the grid size. Couple the continuous uniform base angle to its nearest grid point and independently round the uniform jitter. Each rounding has error at most $1/(2K)$, and rounding $\theta$ to $p/K$ adds $|G||\theta-p/K|$ on the second arm. Both unrounded angles are marginally uniform even conditional on $G$. A changed low integer requires crossing one of the $S$ angular boundaries. The union bound is at most $S(3/K+2\mathbb E|G|\,|\theta-p/K|)$ for any statistic between zero and one. Here $\mathbb E|G|=k\binom{2k}{k}4^{-k}$ by telescoping the binomial sum. The checker verifies its enclosing bounds for $\log_2 3$ by integer powers. The smallest grid's rectangle counts are checked by literal double sums.

At $k=4096,m=64$ the convergence-to-continuum bound in the table is vacuous. A separate positive lower bound uses genuine angular cells. Every unit cell has length at least $1/R$, by the logarithmic derivative on the octave. Both endpoints of a cell represented by a given grid angle are within $16/R$ of it, using the maximum gap of two. For each distinct pair of disjoint low traces whose two grid phases have circular distance less than $2^{1-h}-32/R$, both full rectangles of nearby native angles are attainable when $G=0$. The checker finds 103 such unordered pairs on the positive map. Their disjoint rectangles and the mass $\binom{2k}{k}4^{-k}$ give a continuum miss probability strictly greater than $2^{-126}$ at these finite parameters. In contrast, the [parent low-octave certificate](../independent-grade-and-landing-test-adjacent-meetings/check_rotation_capture.json) places every unit at $k=4096,m=16$ on the $1,2$ cycle by clock 203, before the burn at 256. Thus its true continuum occupation distance is zero. Neither comparison gives a rate over growing shells.

A separate count at $k=4096,m=27,h=5$ excludes finite-grid approximation entirely. In the integer interval $[94{,}392{,}191,96{,}792{,}191]$, the checker computes the first visit to 1 for all 1,600,001 eligible sites. It finds 147,418 unordered pairs whose first-1 clocks differ by more than 512. For starts above two a meeting through 512 would give a difference of at most 512: at an off-cycle meeting both share the same remaining time to 1, and at a cycle meeting both first-1 clocks are at most 513 and at least one. All native phase rectangles of the interval fit within the jitter width when $G=0$, as the exact endpoint power comparison in the certificate verifies. Their contribution to the continuum miss probability exceeds $1.15420\cdot10^{-12}$. This lower bound concerns a single rank and does not conflict with asymptotic power decay.
