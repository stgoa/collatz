---
id: shared-high-sites-can-have-different-arrival-times
kind: attempt
title: Shared high sites can have different arrival times
status: written
claim: >
  For independent stopped reciprocal positive 3x+1 starts, sharing any
  post-descent high agrees up to o(1) with rebounding in the same component,
  uniformly in the extra ordinary deadline. Under Leen's joint minimum-clock
  law, sharing any high within o(sqrt(log R)) clocks of one another has
  probability o(1). A pair estimate at equal clocks therefore leaves the
  unrestricted single-site upper bound open.
authors:
  - OpenAI Codex research sessions (GPT-6, directed by Santiago Armstrong)
created: 2026-12-08
depends_on: [post-descent-clock-concentrates-between-low-thresholds, gaussian-clock-bounds-new-high-visits-after-descent]
assumes: [tao-2019-almost-all, leen-2026-brownian-collatz-orbits]
tags: [convergence, independent-pairs, rebound, ordinary-clock]
---

# Shared high sites can have different arrival times

## Idea

Draw two positive integers independently from $[X,X^{1.001}]$, each with weight proportional to $1/n$. Run each ordinary $3x+1$ path to its first 1, first repeat or $8\lceil\log_2 n\rceil$ steps, including the endpoint. Put $Y=\lfloor(\log_2 X)/2\rfloor$ and $R=\lfloor\sqrt Y\rfloor$. Start a separate clock at each first entry into $[1,R]$, and observe at most $K$ further steps before the original stop. A rebound is an observed site at least $Y$. A path with no observed rebound contributes no high site.

Let $A_X$ be the largest single-site visit probability. An upper bound on the probability $S_X$ that the paths share **any** observed high would bound $A_X^2$ by independence. The proposed shortcut was to estimate pairs arriving at nearly the same clock. All bounds below are uniform over integer $K\ge0$, including $K=\lceil(\ln Y)^2\rceil$.

## What happened

A component $C$ consists of the starts whose unrestricted paths eventually meet a given path. Write $p_C$ for the actual probability that a start belongs to $C$ and rebounds by the stopped deadline, and $P_X=\sum_C p_C$. Then

$$
 S_X=\Pr(\text{both have the same first observed high})
      +o(1)=\sum_C p_C^2+o(1),\qquad
 A_X^2\le S_X\le A_X P_X+o(1).                              \tag{1}
$$

Fix a sufficiently large $W$. By the pre-landing peak estimate from corrected Tao, outside probability $O((\ln W)^{-a})$ the unrestricted path enters $[1,W]$ and stays strictly below $Y$ from its first $R$-entry to that entrance. Take any fixed $0<\theta<1$ in the bound by $R^{1+\theta}$. [Two-cutoff estimate](../results/post-descent-clock-concentrates-between-low-thresholds/README.md)

Only finitely many sites $w\le W$ can be landing labels. Those in bounded components have finite joint forward range. Within each unbounded component represented by the list, pick a site where all its listed paths have joined. For $Y$ above every height in the finite prefixes to these joins and in the bounded ranges, any observed rebound on a retained path must begin at its component's first high after that join. An earlier stop can remove that rebound, but cannot change its first site. Two retained arms that rebound in the same component therefore share their first high. A common high always implies common component membership. Independence gives $\sum_C p_C^2$ for both arms rebounding in the same component. First taking $X\to\infty$ and then $W\to\infty$ proves the equalities. The same one-arm exception bounds every $p_C$ by $A_X+o(1)$ uniformly. Summing $p_C^2\le (\sup_C p_C)p_C$ gives the upper inequality. This argument uses no limit theorem for arrival times.

## Why it fails

On an unbounded component a path has no repeated sites. Once two arms have joined, their arrival-clock difference is the same at **every** later common site. A bound for small clock differences can therefore miss every shared high on a pair of paths.

To quantify this, let $S_X(v;K)$ require some shared observed high with the two post-$R$ arrival clocks differing by at most $v$. Put $L=\ln R$, $\sigma=\sqrt2\ln6/(\ln(4/3))^{3/2}$, and let $d_C$ be the limiting minimum-label mass of $C$. With Leen's additional fate–clock hypothesis, for each $\lambda\ge0$,

$$
 \limsup_{X\to\infty}\sup_{K\ge0} S_X(\lambda\sigma\sqrt L;K)
 \ \le\ \big(2\Phi(\lambda/\sqrt2)-1\big)
          \sum_{C\ {\rm unbounded}} d_C^2,                     \tag{2}
$$

where $\Phi$ is the standard normal distribution function. In particular $S_X(v_X;K)=o(1)$ whenever $v_X=o(\sqrt L)$, by decreasing $\lambda$ to zero.

Let $m$ be the unrestricted orbit minimum and $D_R$ the time from first $R$-entry to first $m$. The joint limit says that $(D_R-\mu L)/(\sigma\sqrt L)$, with $\mu=3/\ln(4/3)$, tends to a standard normal independent of the discrete limiting minimum. Also the probability of any post-$R$ high before $m$ tends to zero, even on the unrestricted path. [Gaussian clock comparison, equation (5) and its stopping argument](../results/gaussian-clock-bounds-new-high-visits-after-descent/README.md)

Truncate both minima to a fixed finite list of positive limiting masses with omitted probability at most $\varepsilon+o(1)$ per arm. As above, take $Y$ larger than the bounded ranges and the prefixes to a common join for each component of the list. For labels $b,b'$ in one unbounded component, let $u_b,u_{b'}$ be their times to this join. Any observed common high after the minima then has clock difference
$D_R-D'_R+u_b-u_{b'}$. Conditional on this pair of minimum labels, division by $\sigma\sqrt L$ gives an $N(0,2)$ limit by independence of the two draws. The deadline may select a biased subset of those draws. Dropping the condition that the visits occur gives the upper bound in (2). Sum over the retained label pairs and let $\varepsilon\downarrow0$. One clock difference covers all shared highs, irrespective of how many are observed.

## What survives

A vanishing unrestricted pair probability would still imply a vanishing $A_X$ by (1), and the converse follows from the upper inequality there. The narrow-clock estimate (2) gives no such inference. The argument allows an escaping component's entire rebounding fraction to share its first high. Whether any component has a positive limiting rebounding fraction at the square-logarithmic deadline remains open.

The earlier stopped-pair test counts many common sites or a shared cycle over the full trace. The independent meeting-clock law gives the probability of an intersection by two separate deadlines for unabsorbed paths. Here the observation starts at first descent and the time band constrains the difference of the two arrival clocks at the same high site. Novelty beyond these comparisons is undetermined. [Stopped-pair test](../results/pairs-of-stopped-paths-test-convergence/README.md) · [Independent meeting-clock law](../results/independent-orbit-meeting-clock-profile/README.md)

## History

2026-12-08. Recorded the pair comparison and its clock restriction.
