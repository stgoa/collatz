---
id: any-prescribed-inverse-history-can-have-probability-near-one
kind: result
title: Any prescribed finite Collatz inverse history can have probability near one
status: written
claim: >
  On the positive odd 3x+1 map, any finite list of division exponents can
  account for an arbitrarily large fraction of all first arrivals at odd
  roots reaching any given target coprime to three, simultaneously for the
  canonical and natural-density laws. Every sufficiently large scale R has at
  least R/(log R)^C distinct such roots within polylogarithmic factors of R,
  with first-hit time twice the base-4/3 logarithm of R up to an O(log log R)
  error in shortcut steps.
assumes: [freelan-lab-2026-predecessor-density-growth, weaver-2026-uniform-first-landing-floor, valbuena-2026-positive-stationary-envelope]
authors:
  - Codex Diophantine research (GPT-6, directed by Santiago Armstrong)
  - Codex research (GPT-6, directed by Santiago Armstrong)
created: 2026-12-08
certificates: [check_inverse_histories.py]
evidence: [check_inverse_histories.json]
tags: [inverse-orbits, first-hits, basin-density, syracuse-law]
---

# Any prescribed finite Collatz inverse history can have probability near one

## Statement

At a positive odd integer $x$, write $e(x)=v_2(3x+1)$ and $U(x)=(3x+1)/2^{e(x)}$. One odd step uses $e(x)$ shortcut steps. Let $d(x)$ be the relative natural density of positive odd starts whose forward orbit visits $x$. At a nonperiodic odd unit $y$ (here *unit* means coprime to three), these densities define an inverse path law $Q_y$: the probability of a depth-$s$ cylinder with far endpoint $x$ is $d(x)/d(y)$. Write $P_y$ for Valbuena's canonical inverse law from the weighted first-hit trace $g$.

Fix any finite nonempty word $w=(e_1,\ldots,e_s)$ of positive integers, in order going *backward*, any $0<\epsilon<1$, and any positive target $a$ coprime to three. For every sufficiently large real $R$ there are at least $R/(\log R)^C$ distinct nonperiodic positive odd units $y$ for which
$$
               P_y(w)>1-\epsilon,\qquad Q_y(w)>1-\epsilon.
$$
The far ancestor $x$ follows the exact forward list $e_s,\ldots,e_1$ to $y$. Both $x$ and $y$ lie in $[R/(\log R)^C,\,R(\log R)^C]$ and both have first-hit time $2\log_{4/3} R+O(\log\log R)$ at $a$, in shortcut steps. The constants and the starting scale may depend on $w,\epsilon,a$. In particular $d(x)>(1-\epsilon)d(y)$, so at most an $\epsilon$ fraction of the sources visiting $y$ attach after $x$ on this entire prescribed segment. Density increases weakly at each forward step.

Consequently, for every infinite sequence of prescribed inverse exponents one can choose a sequence of actual roots reaching $1$ whose canonical and natural path laws converge weakly to the point mass on that sequence. For each prescribed prefix and tolerance choose a threshold large enough to absorb its constants. By increasing the prefix length and decreasing the tolerance sufficiently slowly with $R$, there are $R^{1-o(1)}$ choices at every large scale, of size $R^{1+o(1)}$ and first-hit time $(2/\log(4/3)+o(1))\log R$. The roots and their scales can change at every depth. This describes possible *conditional* arrival histories within a convergent basin.

## Proof

**Inverse branches and their weights.** For an outward word $u$ of length $j$ and total division exponent $D(u)$, let $I_u$ be the indicated succession of $I_e(z)=(2^e z-1)/3$. The condition that it is ternarily integral picks one class $A_u$ modulo $3^j$, and $I_u$ maps that class bijectively onto $\mathbb Z_3$. At an odd positive integer in $A_u$, all the intermediate values are positive odd integers and their *forward* division exponents are exact. Put
$$
 T_u f=3^j2^{-D(u)}\mathbf1_{A_u}(f\circ I_u),\quad
 L^j f=\sum_{|u|=j}T_u f,\quad \rho_j=L^j\mathbf1,\quad \rho_0=1.
$$
Here $\rho_j$ is the ternary Syracuse cylinder density. For additive Haar probability $\lambda$, $\int T_u f\,d\lambda=2^{-D(u)}\int f\,d\lambda$ by change of variables. The integer trace satisfies $Lg=g$, $g\ge c_0>0$ on integer units and vanishes on multiples of three. On odd units $P_y(u)=T_u g(y)/g(y)$. At nonperiodic units an absolute $K_0$ bounds $Q_y(B)\le K_0P_y(B)$ for all inverse events $B$, uniformly in $y$ and the depth. These are the [word and sampling identities, §§3, 5](../../../../sources/freelan-lab-2026-predecessor-density-growth.md) and [canonical and natural laws, §§8–10.1](../../../../sources/weaver-2026-uniform-first-landing-floor.md). We will find a root with $P_y(w)>1-\eta$, where $0<\eta<\epsilon/\max(1,K_0)$.

**A signed rational cycle concentrating on the prescribed word.** Append enough ones to $w$ to make a word $v$ of length $b$ and total $D$ with $H=3^b2^{-D}>1$. Its inverse affine map is $(2^Dz-B)/3^b$ for a positive odd integer $B$ prime to three (successive numerators satisfy $B_{i+1}=2^{e_{i+1}}B_i+3^i$, $B_0=0$). Its fixed point is $z_*=-B/(3^b-2^D)=-v_0/d$ in lowest terms. The denominator $d$ is odd and coprime to three. Every intermediate phase is ternarily integral: a denominator divisible by three created by an inverse step would acquire another factor of three at every subsequent step and could not return to $z_*$. With the common denominator $d$, all phases are negatives of positive odd numerators divided by $d$. Repetition of a shorter cycle in $v$ causes no change in the following calculation.

For $k\ge b$, partition the length-$k$ words integral at $z_*$ according to whether they start with the complete word $v$. Then
$$
        \rho_k(z_*)=H\rho_{k-b}(z_*)+O_{v,d}((k+1)^{d+1}).             \tag{1}
$$
Here is the required bound on the remaining words. Each inverse step at a reflected numerator $t$ gives $u=(2^e t+d)/3>0$, with $3u-d=2^e t$ and $t$ odd. The positive odd endpoint thus determines its unique next forward exponent. When a word first leaves the prescribed cycle, it enters a noncyclic numerator. All subsequent backward numerators are distinct and off that cycle, since a return or repetition would make the departed branch cyclic as well. There are at most $b$ initial cyclic edges. For a path ending at numerator $u_k$, multiplication gives
$$
       3^k2^{-D(u)}=\frac{v_0}{u_k}\prod_{i=1}^k\left(1+\frac d{3u_i-d}\right).
$$
The off-cycle factors have distinct positive integral denominators. Their product is at most $\prod_{m=1}^k(1+d/m)=O_d((k+1)^d)$, and the at most $b$ other factors are bounded in terms of the fixed cycle. If $D(u)\le8k$ then $u_k\le2^{8k}(v_0+kd)$ by the inverse recurrence. Distinct words at this depth have distinct endpoints by forward determinism. Summing $1/u_k$ up to that bound costs $O_{v,d}(k+1)$. For the remaining words, forget integrality and give each independent letter the probability $2^{-e}$. Its $(3/2)^e$-moment equals three. Markov's inequality bounds their total transfer weight by $[9/(3/2)^8]^k$. This proves (1).

Repeated laps give $\rho_k(z_*)\ge c_v H^{\lfloor k/b\rfloor}$, since every residual prefix of $v$ is legal and has positive weight. It follows from (1) that the designated lap accounts for a fraction tending to one of $\rho_k(z_*)$. Choose $k\ge b$ so that the part contributed by words beginning with $w$ exceeds $(1-\eta)\rho_k(z_*)$. Let $A$ denote the single class of $z_*$ modulo $3^k$. This calculation uses only finite ternary cylinder densities at the signed rational anchor.

**Finding a positive witness near every scale.** Give every length-$k$ word outside the class $A$ coefficient one. Inside $A$, discard words not beginning with $w$ and give the remaining ones coefficient $(1-\eta)^{-1}$. Here the class of a word is $A_u$, so every coefficient is a constant. The sum of the new coefficient-weighted masses $2^{-D(u)}$ is greater than one. In fact the original sum is one and the removed and retained contributions in the class are $3^{-k}$ times their respective contributions to $\rho_k(z_*)$. Choose finitely many of these terms with mass $m>1$. Call their operator $K$ and let $B_0$ bound the total division exponent of each retained word. Then $\int Kf\,d\lambda=m\int f\,d\lambda$.

At any odd state outside $A$, $Kg\le L^kg=g$. For an odd unit $y\in A$ at which $P_y(w)\le1-\eta$,
$$
 Kg(y)\le(1-\eta)^{-1}T_w L^{k-s}g(y)=(1-\eta)^{-1}T_wg(y)\le g(y).          \tag{2}
$$
At a nonunit all length-$k$ terms vanish. Thus the inequality holds unless a physical root with the required canonical probability is already present.

For physical sampling choose a nonperiodic odd unit $b_0$ reaching $a$ above the fixed floor $2F$ of Freelan Lab's Lemma 5.1. There are arbitrarily large choices $(2^t a-1)/3$ with $2^t a\equiv4$ or $7\pmod9$. They reach $a$, and only finitely many can lie on its cycle if $a$ is periodic. Put $R_N=b_0(4/3)^N$. The lemma supplies odd sources $S_N\subset [R_N/2,R_N]$, each reaching $b_0$ with $N$ odd steps and exactly $2N$ shortcut steps. For every nonnegative $G$ constant on classes modulo $3^h$, $h\le\delta N$,
$$
 \sum_{s_0\in S_N}G(s_0)\ge \frac{c_1R_N}{b_0\sqrt N}\int G\,d\lambda,
 \qquad
 g(b_0)\ge\frac{b_0}{R_N}\sum_{s_0\in S_N}g(s_0).                         \tag{3}
$$
The second inequality follows by retaining the sampling words in $L^Ng(b_0)=g(b_0)$, with their common weight $(3/4)^N$.

Take $n=\lceil 2\log(N+1)/\log m\rceil$. Every state reached by at most $n$ retained blocks from a source in $S_N$ lies between $R_N3^{-kn}/2$ and $R_N2^{B_0n}$, since at a positive integral edge $y/3\le I_e(y)\le2^e y$. It reaches $b_0$ in at most $2N+B_0n$ shortcut steps. All such states are nonperiodic.

Set $G=K^n\mathbf1_{\mathbb Z_3^\times}$, and call a sampled root marked if its tree through $n$ blocks contains a unit $y$ with $P_y(w)>1-\eta$. At every unmarked root $s_0$, iteration of (2) gives $g(s_0)\ge c_0G(s_0)$. If $J$ is the sum of the retained coefficients times their transfer weights $3^k2^{-D(u)}$, then $0\le G\le J^n$. The function $G$ is constant modulo $3^{kn+1}$, within the cap in (3) for large $N$. It has Haar mean $(2/3)m^n$. Write $F_N$ for the set of marked sampled roots. Subtract the possible contribution of these roots before using (3):
$$
 |F_N|J^n\ \ge\ \sum_{s_0\in S_N}G(s_0)-\frac1{c_0}\sum_{s_0\in S_N}g(s_0)
 \ \ge\ \frac{R_N}{b_0}\left(\frac{2c_1m^n}{3\sqrt N}-\frac{g(b_0)}{c_0}\right).
$$
Since $m^n\ge(N+1)^2$ and $J^n=N^{O(1)}$, this gives $|F_N|\ge R_N/N^{O(1)}$ for large $N$. Each witnessing $y$ can mark at most $n+1$ distinct sampled roots: they belong to $\{U^{jk}(y):0\le j\le n\}$, since every retained block has exactly $k$ odd edges. There are therefore at least $R_N/N^{O(1)}$ distinct witnesses in the stated range.

Choose $N=\lfloor\log_{4/3}(R/b_0)\rfloor$ so $R_N\asymp R$ and $n=O_{w,\eta}(\log\log R)$. The $2N$-clock route from a sampled root is its first visit to $b_0$, since $b_0$ is nonperiodic. Before hitting $b_0$ the witnessing path cannot visit $a$, since $a$ would then return to $b_0$ and make $b_0$ periodic. The fixed walk from $b_0$ to its first visit to $a$ adds constant time. The ancestor $x=I_w(y)$ adds $D(w)$ clocks and has size within constant factors of $y$ for large $y$. Since $P_y(w)>0$, $g(x)>0$ and $x$ is a unit. Finally apply $Q_y(w^c)\le K_0P_y(w^c)<\epsilon$ to get the asserted natural-density ratio.

## Certificates

The [finite replay](check_inverse_histories.py) builds five signed rational anchors, including words with exponents other than one. It checks two independent finite cylinder calculations through depth five and the reflected first-deviation bounds on a finite set of paths. The positive control cycles of $3x+d$ for $d=1,5,7,13,61$ each have a lap multiplier below one. The auxiliary reflected cycles used in (1) have multiplier above one. The proof of the integer-root probabilities and the asymptotic scale uses the native $3x+1$ sampling law. [Exact receipt](check_inverse_histories.json)

## Lean

No Lean declaration for this result in this repository.

## Remarks

Freelan Lab's Theorem B already proves the natural-density conclusion for strings of ones, in every prescribed unit cone. Its proof uses concentration at $-1$ and amplification on sampled physical trees. Here the prescribed exponents can be arbitrary. The denominator of the signed rational cycle can change with the word, and the positive witnesses have the scale and shortcut-time bounds in the statement. At each *fixed* root the canonical law is nonatomic by Weaver's §10. Its concentration here uses changing roots. [Slow climbs and first doublings](../../../../sources/freelan-lab-2026-predecessor-density-growth.md) · [Canonical inverse laws](../../../../sources/weaver-2026-uniform-first-landing-floor.md)

## History

- 2026-12-08. Written for arbitrary finite division words and prescribed positive unit targets.
