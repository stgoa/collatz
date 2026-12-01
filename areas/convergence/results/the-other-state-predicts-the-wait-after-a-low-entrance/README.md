---
id: the-other-state-predicts-the-wait-after-a-low-entrance
kind: result
title: The other state predicts the wait for a finite meeting after a low entrance
status: written
claim: >
  For positive shortcut adjacent paths still disjoint when the first arm
  enters below a polynomial cutoff, restrict to all eventual meetings.
  At any later common clock before the first meeting, the opposing
  state's logarithmic height predicts the remaining independent-clock
  deadline to within O(sqrt(log(2X) log k)+log k), off conditional probability
  tending to zero. The same statement holds for an unresolved first
  entrance to 8. In both experiments a positive fraction has a square-root
  initial wait and an error of order at most k^(1/4) sqrt(log k).
authors:
  - Codex research team (GPT-6, directed by Santiago Armstrong)
created: 2026-12-01
depends_on: [disjoint-descent-stages-can-all-miss-before-a-true-meeting, first-uncounted-meetings-track-the-later-entrance]
assumes: [weaver-2026-first-passage-translated-intervals]
evidence: [explore_live_wait.py, explore_live_wait.json]
tags: [convergence, first-passage, coalescence, shortcut]
---

# The other state predicts the wait for a finite meeting after a low entrance

Use the positive shortcut $T(2v)=v$, $T(2v+1)=3v+2$, continued through 1. Take $n$ uniform in the integer octave $[2^k,2^{k+1})$ and start the arms at $n,n+1$. Write $M$ for the minimum of $\max(i,j)$ over common sites, with infinity allowed, $A=\{M>k\}$ and $P_A$ for its conditional law.

Fix $\varepsilon>0$ and set $R=\lfloor k^\varepsilon\rfloor$. Stop both arms at the common clock $U$ when the first arm enters $[1,R]$. Call that arm the winner, breaking ties in favor of arm 0. Retain the observable event $C=\{k\le U\le6k,\ M>U\}$. The second experiment takes $R=8$ and also requires that the winner's first entrance site be exactly 8. In either experiment let $X_s$ be the actual state at clock $s$ on the **other** arm identified at $U$.

Write $\gamma=(1-\log_2(3)/2)^{-1}$. There is a fixed $K$ (allowed to depend on $\varepsilon$ in the polynomial experiment) such that under $P_A(\cdot\mid C,M<\infty)$, with probability tending to one, every integer $U\le s\le M$ satisfies
$$
 \big|M-s-\gamma\log_2 X_s\big|
 \le K\big(\sqrt{\log_2(2X_s)\log_2 k}+\log_2 k\big).              \tag{1}
$$
The predictor uses the physical state at the observation clock. The outcome is the first intersection with **independent** clocks on the two full paths. All eventual-meeting components are included in the polynomial experiment. The selected probability $P_A(C,M<\infty)$ has a uniform positive lower bound. On a subset of uniformly positive mass there, $M-U$ and $\log_2 X_U$ are both comparable to $\sqrt k$, and the error at the initial observation is $O(k^{1/4}\sqrt{\log k})$.

A failure to enter by $6k$, or an earlier contact by $U$, produces no selected record. A permanent miss is a separate possible outcome. At $U$ it is equivalent to the two observed states lying in different eventual-meeting components. When the winner is at 8 this says exactly that $X_U$ never reaches 1. Formula (1) supplies a time estimate conditional on eventual contact. It supplies no bound on the mass of the infinite outcome. At any finite censor $d_k\ge6k$, (2) below gives $P_A(C,M>d_k)=P_A(C,M=\infty)+o(1)$. A finite record that has not met by the censor is counted as unresolved.

## Which entrance controls the true first meeting?

Fix a sufficiently large constant $b>\varepsilon$ and $H=\lfloor k^b\rfloor$. Write $t_w,t_o$ for the winner's and the other arm's respective first entrances to $[1,H]$. We use three bounds from the [first-uncounted-meeting result](../first-uncounted-meetings-track-the-later-entrance/README.md). The high entrances are $\gamma k+O(\sqrt{k\log k})$ on both arms off vanishing $P_A$-mass. For any sufficiently large fixed $R_*$, each arm first reaches $[1,R_*]$ within $C_0\log k$ more steps off $P_A$-mass $e(R_*)+o_k(1)$, where $C_0$ is fixed and $e(R_*)\to0$. For polynomial $R<H$, the same passage from $H$ to $R$ costs at most $C_0\log k$ outside a power-small error, and the paths before their own $H$-entrances avoid the whole forward orbit of $[1,R]$ outside a power-small error by increasing $b$.

On all *finite* records, the actual meeting satisfies
$$
       M\le\max(t_w,t_o)+O(\log k)                                    \tag{2}
$$
off vanishing $P_A$-mass. Indeed, the two $R_*$-landing sites lie in the same component and have finite meeting distance. Take the finite maximum of this distance over only the meeting pairs among all sites at most $R_*$. For each fixed $R_*$ absorb this maximum into one further $\log k$, let $k$ grow, then let $R_*$ grow. Thus one fixed coefficient works with vanishing exceptional mass, and $M<6k$ on the good finite records.

If a minimizing contact is uncounted (unequal clocks or unequal odd counts), the linked result gives $M\ge\max(t_w,t_o)-O(\log k)$ off vanishing $P_A$-mass. If the minimizing contact is counted, it occurs on both arms at the global clock $M>U$. The winner's state then lies on the forward orbit of $[1,R]$. For polynomial $R$ the pre-$H$ avoidance on the other arm forces $M\ge t_o$. For $R=8$ use avoidance for the larger polynomial cutoff $\lfloor k\rfloor$, which contains $[1,8]$.

Always $t_w\le U$. In the polynomial case $U\le t_o+C_0\log k$ since the other arm's first $R$-entrance is at or after $U$. In the first-8 case a finite contact puts both arms in the basin of 1. On the same fixed-$R_*$ argument as for (2), the other first visit to 1 is within $O(\log k)$ of $t_o$, by maximizing the first-1 clock only among convergent sites at most $R_*$. This visit is at or after $U$, since neither arm visited $[1,8]$ before $U$. Hence also $U\le t_o+O(\log k)$ here. Together these bounds give
$$
     |M-t_o|=O(\log k),\qquad
     0\le M-U=O(\sqrt{k\log k}).                                    \tag{3}
$$
For the second bound use $t_w\le U$ and the two high-entrance estimates. The argument so far has used errors measured against $P_A$ without dividing by the particular record at $U$.

## Recovering the clock from the opposing state

For each arm let $t_j$ be its first entrance to $[1,2^j]$ and $t_H$ its first $H$-entrance. Off vanishing $P_A$-mass, for both arms and simultaneously at every integer $2b\log_2 k\le j\le k/4$,
$$
  t_H-t_j=\gamma j+O\big(\sqrt{j\log k}+\log k\big).                \tag{4}
$$
All these entrances occur by $6k$ since $t_H$ does. For every specified first site $y\in(2^{j-1},2^j]$ the ordinary source probability of that entrance by $6k$ is at most $Ck^2/2^j$, by the [stage first-site estimate](../disjoint-descent-stages-can-all-miss-before-a-true-meeting/README.md). On the full interval of $N=2^{j-1}$ candidate sites use Weaver's theorem with exception parameter $u=B\log_2 k$ and depth $\log_2(y/(H+1))=j-\log_2 H+O(1)$. Choose the fixed $B$ large, then $b$ sufficiently larger. The depth belongs to the range $[0,\log_2N-u-1]$ and $u\le\tfrac12\log_2N$. Strict crossing below $H+1$ is integer entrance at or below $H$. The time error is $O(\sqrt{j\log k})$. The exceptional count at rank $j$ is $O(Nj^3 2^{-c u})$. Multiply by the site bound, sum over at most $k$ ranks and both arms, then divide by $P(A)\asymp k^{-1/2}$. This costs $o(1)$ and proves (4), including its $O(\log k)$ centering term. [Weaver, Theorem 1](../../../../sources/weaver-2026-first-passage-translated-intervals.md)

Consider any $U\le s\le M$ on the good finite records. If $s\ge t_o$, (3) gives $M-s=O(\log k)$. Also $X_s\le H2^{s-t_o}$ since a step increases height at most twofold. If $s<t_o$, set $d=t_o-s$. For $d\le D\log k$ with fixed $D$ use $X_s\le H2^d$, since a step decreases height at most twofold. These two cases give (1) with an $O(\log k)$ error.

Otherwise bracket $d/\gamma$ by integer levels $j_-,j_+$ at distance $B'\sqrt{d\log k}$ below and above, rounding outward. Choose $B'$ sufficiently large in terms of the error in (4), then $D$ sufficiently large that $j_-\ge\max(2b\log_2 k,d/(2\gamma))$ and $j_+\le2d/\gamma$. By (3), $d=O(\sqrt{k\log k})$, so $j_+<k/4$. Applying (4) on the other arm gives
$$
   t_{j_-}>s\ge t_{j_+},\qquad s-t_{j_+}=O(\sqrt{d\log k}).
$$
Thus $X_s>2^{j_-}$. Since its previous entrance at or below $2^{j_+}$ it has grown by at most a factor of two per step. This yields $\log_2 X_s=d/\gamma+O(\sqrt{d\log k})$ and $\log_2 X_s\ge d/(2\gamma)$. Together with (3) these bounds prove (1) simultaneously at all the claimed observation clocks.

For the first-8 experiment the [causal first-8 result](../disjoint-descent-stages-can-all-miss-before-a-true-meeting/README.md) supplies fixed positive $P_A$-mass on which $M-U$ is between two fixed positive multiples of $\sqrt k$. Its proof selects two first visits to 1 separated by $\Theta(\sqrt k)$, with both first-1 clocks within $O(\log k)$ of their own $H$ entrances and $M$ within $O(\log k)$ of the later first 1. On this same retained population the first polynomial $R$ entrances lie between the respective first $H$ and first 1. Hence their earlier entrance $U$ is within $O(\log k)$ of the earlier first 1 and again $M-U=\Theta(\sqrt k)$. This gives the stated denominator and permits division of all vanishing errors by it. Applying (1) on the retained population yields the initial height and error claims.

## Scope and finite check

The [exploration](explore_live_wait.py) replays two experiments on the same stratified starts with a common $12k$ censor. It measures the state of the other arm at $U$ and the genuine first deadline. At rank 1,024 there were 134 early survivors among 512 starts. With $R=k$, 72 were still unresolved at the observation. All 72 met by the censor. Their median wait was 330 steps, and the median signed difference between the wait and its prediction was about $-19.87$ steps. The fixed-8 experiment retained three observations on that same sample. These counts provide a finite check; the proof gives no numerical value of $K$. The four positive additive controls have $d=5,7,13,61$, where opposite divisibility forbids contact. The asymptotic estimates use the positive $3x+1$ map. [Generated measurements](explore_live_wait.json)
