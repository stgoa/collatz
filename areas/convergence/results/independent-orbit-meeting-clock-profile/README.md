---
id: independent-orbit-meeting-clock-profile
kind: result
title: The first meeting of two independent starts has a Gaussian clock profile
status: written
claim: >
  For the positive 3x+1 shortcut map, sample independent odd starts from two
  octaves whose scales tend to infinity. The probability of a common site
  before separate standardized deadlines s and t tends to S times Φ(s)Φ(t),
  where S is the eventual meeting probability. At the two central deadlines
  the limit is S/4. Attainment of 1/4 is equivalent to all positive starts
  reaching 1 under the cited predecessor-density floor.
depends_on: [first-contact-entropy-on-a-fixed-orbit, coalescence-probability-decodes-the-orbit-partition]
assumes: [leen-2026-brownian-collatz-orbits, weaver-2026-first-landing-power-bounds, weaver-2026-uniform-first-landing-floor]
authors:
  - Codex clock, structural and arithmetic research sessions (OpenAI, directed by Santiago Armstrong)
created: 2026-12-08
certificates: [check_central_clocks.py]
evidence: [check_central_clocks.json]
tags: [coalescence, first-passage, convergence, stopping-time]
---

# The first meeting of two independent starts has a Gaussian clock profile

Use the unabsorbed positive shortcut map $T(n)=n/2$ for even $n$ and $T(n)=(3n+1)/2$ for odd $n$. Draw $x$ and $y$ independently and uniformly from the odd integers in $[X,2X)$ and $[Y,2Y)$. The clocks start separately. A meeting by deadlines $h,k$ means $T^i(x)=T^j(y)$ for some $0\le i\le h$ and $0\le j\le k$.

Let $\Phi$ be the standard normal distribution function. For natural logarithms set
$$
  \lambda=\log(4/3),\qquad \mu=2/\lambda,\qquad
  \sigma^2=2(\log 3)^2/\lambda^3,\qquad
  H_X(s)=\lfloor\mu\log X+s\sigma\sqrt{\log X}\rfloor .
$$
Write $C$ for a component consisting of all starts whose paths eventually intersect a given path. Let $d_C$ be its relative natural density among positive odd starts and let $S=\sum_C d_C^2$. For every fixed real $s,t$,
$$
  \lim_{X,Y\to\infty}
  \Pr\{x,y\text{ meet by } H_X(s),H_Y(t)\}
                    =S\,\Phi(s)\Phi(t).                                  \tag{1}
$$
The scales need no relationship. In the same octave, the common deadline gives $S\Phi(t)^2$. For equal source scales, conditional on ever meeting, the first deadline by which both paths have reached some common site has the centered and scaled limit law of the maximum of two independent standard normals.

## The clock to the minimum and the component

Let $m(x)$ be the smallest value of the entire path, and $\tau_*(x)$ its first shortcut time. A positive integer path always has an attained minimum, which is odd. Leen's *Fate–clock invariance principle* and *Arithmetic progressions* theorem give the joint limit of the standardized minimum clock and the minimum itself on odd inputs. Its first coordinate is standard normal and independent of the discrete limiting minimum $M$. The constants are those in Leen's equation for the shortcut clock. Subtracting the prefix counts through $X$ from those through $2X$ gives the same limit on an odd octave. Replacing $\log x$ by $\log X$ changes the center by $O(1)$ and the scale by a factor tending to one. [Leen, §§1.1–1.4, main theorem and progression theorem](../../../../sources/leen-2026-brownian-collatz-orbits.md)

The component of $x$ is the component of $m(x)$. Since the minimum takes values in the discrete positive integers and its limiting masses sum to one, its laws are tight and converge in total variation. Applying the component label gives $d_C=\Pr\{M\in C\}$ and $\sum_Cd_C=1$. Independent sampling now gives an eventual meeting probability tending to $S$. It also gives, for any fixed integer $a$ and either sign,
$$
 \Pr\{C(x)=C(y),\ \tau_*(x)\le H_X(s)\pm a,\ \tau_*(y)\le H_Y(t)\pm a\}
                \longrightarrow S\Phi(s)\Phi(t).                          \tag{2}
$$
Indeed the two joint minimum-clock laws converge to independent copies, and the equal-component event depends only on the discrete coordinates. The normal law gives zero mass to either deadline boundary. Equation (2) concerns actual orbit minima. A common site could in principle be visited much earlier on either path.

## Ruling out early high meetings

For integer $R\ge2$, let $L_R(x)$ be the first **odd** site at most $R$, or $\partial$ on failure. Write $A_R(x)$ for its shortcut arrival time, with value infinity on failure. Fix an entire deterministic shortcut path $O$. If $x$ intersects $O$ at a time strictly before $A_R(x)$, then $L_R(x)$ belongs to $O\cap[1,R]$ or the landing fails. This uses forward closure of $O$ and also covers a first intersection at an even site.

Put $h=H_2(\log_3 2)$, where $H_2$ is binary entropy in bits, and $g=1-h+1/351$. For each $h<\theta<1$, the uniform sparsity estimate gives $|O\cap[1,R]|\le C_\theta R^\theta$. Weaver's marked first-landing bound for odd octaves of scale $X\ge R$ is $F_R(|A|/R+R^{-g})$, with failure bounded by $F_R R^{-g}$, where $F_R=C\exp(C\sqrt{\log R})$. Consequently
$$
 \Pr\{L_R(x)=\partial\ \text{or } x\text{ intersects }O
                         \text{ strictly before } A_R(x)\}
   \le e_R:=F_R(C_\theta R^{\theta-1}+2R^{-g})\longrightarrow0.           \tag{3}
$$
The bound is uniform in $O$. Conditional on the other independently sampled start, (3) applies to its whole path. Applying it to both arms costs at most $2e_R$. [Weaver 102, Theorem 1](../../../../sources/weaver-2026-first-landing-power-bounds.md) · [Uniform first contact with an entire designated orbit](../first-contact-entropy-on-a-fixed-orbit/README.md)

Outside this exceptional event both first odd landings exist. Every meeting occurs at or after the respective landing on each arm. For fixed $R$ the shortcut time between the landing and the global minimum is at most a finite $B_R$, the maximum time to the minimum of the finitely many odd starts at most $R$. Before the landing all earlier odd sites exceed $R$, and any earlier even site continues by halving to an odd site no larger than itself. Hence the minimum of the path from the landing really is the minimum of the full path.

For every pair of odd sites at most $R$ that eventually meet, choose one shared site with its two finite shortcut arrival times. Increasing $B_R$ to also bound all those times is possible, regardless of the behavior of the other pairs. If $C(x)=C(y)$ and both minimum clocks fall at least $B_R$ before the proposed deadlines, the two chosen landing paths meet by the deadlines. In the opposite direction, if a meeting occurs by the deadlines and (3)'s exceptional event is absent, each minimum clock is at most its deadline plus $B_R$. Sandwich the desired probability between the two sides of (2) with $a=B_R$, allowing error $2e_R$ on each side. First let both source scales grow for fixed $R$, then let $R$ grow. This proves (1). No bound on how quickly the landing pairs meet is needed for the limit.

## The central quarter and a positive-map control

At $s=t=0$ the limit equals $S/4$, so $1/4$ is a sharp benchmark. It is attained precisely when all positive starts reach 1. Indeed $P(1)$ has positive density, and any start avoiding 1 has an odd successor prime to three in another component. The uniform lower bound for the predecessor density of this successor gives that component positive density. Thus any such start would imply $S<1$. Conversely, if all starts reach 1 there is a single component. In particular a limiting lower bound of $1/4$ at these two central deadlines would suffice. A measured frequency in a finite octave does not give that limiting lower bound. [Positive predecessor density, Weaver 12, Theorem 14](../../../../sources/weaver-2026-uniform-first-landing-floor.md)

The positive-density predecessor basins of 5 and 85 show why successive meeting attempts can be dependent. A pair in $P(5)\times P(85)$ has distinct last odd parents of 1, since $3\cdot5+1=16$ and $3\cdot85+1=256$. Its first common odd site is 1. The shortcut paths $5,8,4,2,1$ and $85,128,64,32,16,8,4,2,1$ first coincide at 8. A shared site before either odd parent would force that parent to occur on the other path, incompatible with the distinct last odd parents. Hence all proposed encounters above 8 fail together on this fixed positive-probability class. Its pairs eventually meet with certainty. [Positive measure of the two predecessor arms](../first-contact-entropy-on-a-fixed-orbit/README.md)

Earlier harmonic summability estimates allow dependent source pairs and control finite meeting bands. Equation (1) gives the central transition for independent source draws. The precontact bound does not cover adjacent, translated or otherwise coupled starts by conditioning on their partner. The theorem yields neither the value of $S$ nor an effective finite-scale error, and the source leaves a slow-side upper moderate-deviation bound at the minimum open. [Earlier ordinary meeting bands](../one-terminal-law-prices-ordinary-finite-meeting-bands.md) · [Leen's moderate-deviation scope](../../../../sources/leen-2026-brownian-collatz-orbits.md)

## Exact finite checks

The [certificate](check_central_clocks.py) measures the central fraction in three dyadic octaves. For odd starts in $[2^{16},2^{17})$, the deadline is 77 shortcut steps on each arm. Exactly 467,202,964 of the 1,073,741,824 ordered pairs have met. This finite fraction exceeds one quarter. Equation (1) concerns the limit as the octaves grow and supplies no finite error bound.

To count the pairs, the script verifies that the observed undirected edges form a forest after identifying repeated visits and duplicate edges. The intersection of two path traces in a forest is connected whenever it is nonempty. The number of its vertices minus the number of its edges is therefore the meeting indicator. Summing over the two source samples gives the exact count, including unequal deadlines. The script cross-checks literal pairs on smaller samples and verifies the two branches above. [Finite receipt](check_central_clocks.json)

By the [component-probability decoder](../../../decidability/results/coalescence-probability-decodes-the-orbit-partition/README.md), if the least failing positive odd start is $m$, then the central limiting fraction falls short of one quarter by at least an absolute constant divided by $m$. This estimates the signature of a single failure in the limiting statistic.

## History

- 2026-12-08. Written for independent odd samples and separate shortcut deadlines.
