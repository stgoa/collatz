---
id: horizontal-steps-in-the-one-rank-meeting-graph
kind: result
title: A narrow path prices the one-rank meeting graph, and its horizontal steps are necessary
status: written
claim: >
  For positive shortcut 3x+1 a single path through the one-rank graph removes
  a factor log k from both graph costs, at an additive O(m^-c) landing error.
  With positive probability among actual surviving adjacent pairs, every route
  between their entrance rows takes at least c sqrt(k) leftward unit steps.
  On that same population one route has at most C sqrt(k/m) horizontal steps
  with distinct endpoints after synchronous advancement. No saving is proved
  for the true misses on those remaining steps.
authors:
  - Codex research team (GPT-6, directed by Santiago Armstrong)
created: 2026-12-01
depends_on: [one-rank-tests-higher-adjacent-orbit-meetings, leading-digits-and-entry-clocks-test-true-meetings, surviving-adjacent-orbits-visit-one-prescribed-target, one-surviving-arm-reaches-small-values]
assumes: [leen-2026-synchronization-rates, bugeaud-2022-two-logarithms]
certificates: [check_horizontal_steps.py]
evidence: [check_horizontal_steps.json]
tags: [convergence, shortcut, adjacent-orbits, first-passage, coalescence]
---

# A narrow path prices the one-rank meeting graph, and its horizontal steps are necessary

Take the positive shortcut $T(2z)=z$, $T(2z+1)=3z+2$, continued through 1. For uniform integers $n$ in $[2^k,2^{k+1})$, let $M$ be the least independent-clock deadline at which the paths of $n,n+1$ intersect, allowing infinity. Put $A_k=\{M>k\}$ and $r_k=\Pr(M>12k\mid A_k)$. Write $\gamma=(1-\tfrac12\log_2 3)^{-1}$ and $R=2^m$. A horizontal step goes left or right by one integer within a single row. A vertical edge is a physical shortcut arrow to the next row. A route can traverse all edges in either direction.

## Bounds on the actual conditioned pair

There are absolute $B,c,C>0$ such that for large $k$ and $B\log_2 k\le m\le k/8$,
$$
 r_k\le C m^{-c}+C\sqrt{\log k}\left(\sqrt{k/m}\,r_{m+1}+\sqrt{m/k}\right).              \tag{1}
$$
The [one-rank theorem](../one-rank-tests-higher-adjacent-orbit-meetings/README.md) allows an arbitrarily small polynomial error in $k$ but pays an additional factor $\log k$ in both displayed graph costs. Its bound and (1) are both available. The single lower-rank conditional miss $r_{m+1}$ remains unknown.

For each sequence $B\log_2 k\le m=o(k/\log k)$ there are positive absolute constants $p,c_1,C_1$ such that the following holds on conditional $A_k$-mass at least $p$ for all sufficiently large $k$. Both original starts visit 1 by $6k$. Orient the graph from the earlier actual first-$R$ entrance to the later one. **Every** route between the two true row vertices takes at least $c_1\sqrt k$ leftward unit steps. On these same pairs, **one** route has at most $C_1\sqrt{k/m}$ horizontal steps whose endpoints differ after its row is advanced to a common clock, specified below. Vertical edges identify exact states at that clock. Thus a long route in the integer graph and a small number of surviving horizontal differences occur together on genuine trajectories. These assertions quantify different operations on the same route; they give no lower bound on the count after advancement.

## A conserved quantity on all vertical edges

Use the cell anchor $x=2^{k-m}\lfloor n/2^{k-m}\rfloor$ from the one-rank theorem. At each consecutive integer time $t$ set $Q_t=x3^{a_t}/2^t$, choosing the unique integer $a_t$ with $2R/5\le Q_t<6R/5$, and put $z_t=\lfloor Q_t\rfloor$. The row contains all integers within $W$ of $z_t$, with $W=\lceil C_0\log k\rceil$ for a sufficiently large fixed constant. Include every physical vertical between consecutive rows. Put $e_t=a_{t+1}-a_t\in\{0,1\}$. Then $Q_{t+1}/Q_t=3^{e_t}/2$. A wrong-parity arrow misses the next row because its leading center differs from $Q_{t+1}$ by $Q_t\ge 2R/5$, whereas all row deviations and the odd additive term cost $O(W+1)=o(R)$.

For any fixed first row $t_*$, define
$$
 F(t,u)=R(u/Q_t-1)-\sum_{h=t_*}^{t-1}\frac{R e_h}{2Q_{h+1}}.
$$
If $(t,u)$ and $(t+1,v)$ are joined vertically, $v=(3^{e_t}u+e_t)/2$, which proves the exact identity $F(t+1,v)=F(t,u)$. Going left within a row reduces $F$ by $R/Q_t\le5/2$, and going right increases it. Take any two vertices at rows $t_0<t_1$, with $\Delta=t_1-t_0$. At either endpoint $|R(u/Q_t-1)|\le(5/2)(W+1)$. Also $\sum_{h=t_0}^{t_1-1}e_h=\Delta\log_3 2+\log_3(Q_{t_1}/Q_{t_0})>\Delta\log_3 2-1$. Each odd contribution is at least $5/12$. Telescoping over any route, including routes that leave the interval and return, shows that its number of **leftward** steps is at least
$$
 (\Delta\log_3 2-1)/6-2(W+1).                                             \tag{2}
$$
The additive $+1$ in the odd update determines the sign. With no horizontal edges a vertical component can span only $O(W)$ rows.

## One path through all candidate times

Let $\mathcal T$ contain the consecutive times within $C_2\sqrt{k\log k}$ of $\gamma(k-m)$. The one-rank entrance estimate puts both true entrance rows there outside $O(k^{-2})$ conditional probability. At every row except the last take $p_t=z_t$ or $z_t+1$ with parity $e_t$, taking $p_t=z_t$ on the last row. Traverse the exact arrow from $p_t$ and then walk to $p_{t+1}$ in the next row. This uses a bounded number of horizontal edges per row, because $|T(p_t)-z_{t+1}|\le3$. Their left endpoints lie among a fixed finite list $z_{t+1}+d$ with bounded integer $d$, independently of the two observed entrance clocks.

At an actual first-$R$ clock $t$ the [leading-digit result](../leading-digits-and-entry-clocks-test-true-meetings/README.md), equations (2)–(3) and their conditional transfer, gives the following off $O(m^{-c})$ conditional mass. The actual landing $y$ has $0\le y-z_t\le C\log m$ and all integers within $m^{1/8}$ of $y$ agree with it after $l=\lfloor m/3\rfloor$ shortcut steps. The two grade rules agree here because the narrower successful decoder interval sits inside the ratio-three interval. Both true clocks are before $6k$ on the entrance event. The horizontal interval joining $y$ to $p_t$ therefore lies in its row, and every edge on it becomes an equality after $l$ steps. This pays for the two endpoint intervals at their actual stopping times. It avoids charging a whole width-$W$ interval to every possible row.

Advance each row $t$ by $t_{\rm end}-t$ steps with $t_{\rm end}=\max\mathcal T+l$. Every vertical now identifies identical states. Each potential horizontal connector edge lifts by a common $2^d$, $1\le d\le3$, to a bounded string of actual adjacent edges in rank $m+1$, as in the one-rank proof. For each fixed row and candidate displacement, each such lifted start has conditional mass $O(2^{-m})$ before selecting an actual clock. A union bound and $\Pr(A_{m+1})\asymp m^{-1/2}$ show that some connector lacks a true $O(m)$ meeting bound with probability at most $C |\mathcal T| r_{m+1}/\sqrt m$. Let $N$ count connectors whose advanced tips differ. The same complete-residue pricing with the [counted synchronization bound](../../../../sources/leen-2026-synchronization-rates.md) gives $\mathbb E(N\mid A_k)\le C|\mathcal T|/\sqrt m$. Indeed if every lifted edge has agreed synchronously by $d+l$, its two unlifted ends agree by $l$ and remain equal. These two estimates apply to any deterministic subinterval of the rows, with its own right endpoint and final $l$ steps. No conditional independence between connectors is used.

After contraction of equal tips, the meeting distance between any two advanced path vertices is $O(mN)$ outside the true-edge exception, by the triangle inequality for the separate-clock distance. The advanced true endpoints lie at their original absolute clock $t_{\rm end}<6k$. Markov's inequality at a remaining budget $6k$ proves (1).

## Actual separated entrances

The [prescribed-target construction](../surviving-adjacent-orbits-visit-one-prescribed-target/README.md) gives fixed $p_0,b_0>0$ and a subset of conditional mass at least $p_0$ on which both starts first reach 1 within $b_0\sqrt k$ of $\gamma k$ and their two first-1 clocks differ by at least $2\sqrt k$. These first visits give true meetings by $6k$ for large $k$.

Fix $H=2^{\lceil B_0\log_2 k\rceil}\le R$ with $B_0$ a sufficiently large constant and increase $B$ accordingly. Starting at each actual first $R$ site, repeat the one-rank proof's $7/8$-rank stages down to $H$, using the original probabilities for first landing in each marked set. At most $O(k)$ total clocks are used up to these stages, and the original-site price is $O(k^2s/V)$ for $s$ bad sites at threshold $V$. The $j$-bit binomial prefix marks at each stage of rank $j$ cost any prescribed power of $k$ by choosing $B_0$ and their deviation constant large enough. Summed centered odd counts cost $O(\sqrt{m\log k})$ over these geometric ranks. The terminal and initial logarithmic heights differ from their cutoff ranks by at most one, and the total positive log correction is $O(k/H)$. The shortcut logarithm identity now gives, for each arm outside an $O(k^{-2})$ conditional exception,
$$
 t_H-t_R=\gamma(m-\log_2 H)+O(\sqrt{m\log k}+1).
$$
For fixed $L_0$ the [certified short passages](../one-surviving-arm-reaches-small-values/README.md) from $H$ down to $[1,L_0]$ cost $O(\log k)$ on both arms apart from conditional mass $e(L_0)+o_k(1)$, where $e(L_0)\to0$. This follows by applying the [two-arm marginal comparison](../both-surviving-arms-reach-small-values/README.md) to the ordinary bad first-site test, whose ordinary cost is $O(\exp(C\sqrt{\log L_0}) L_0^{-g})$ there for a fixed $g>0$. A pre-$k$ visit to $H$ is exponentially rare on either arm. Among the finitely many sites at most $L_0$ whose paths reach 1 the additional first-1 time has a finite maximum. Choose $L_0$ so the exceptional mass is below $p_0/8$, then take $k$ large. On the resulting true target population both entrance clocks lie within $C_3\sqrt k$ of $\gamma(k-m)$ and their difference is at least $\sqrt k$, because $\sqrt{m\log k}+\log k=o(\sqrt k)$.

Take this deterministic $C_3\sqrt k$ row band for the common advancement in the second statement. The expectation estimate now gives $\mathbb E(N\mid A_k)\le C\sqrt{k/m}$. Markov with a sufficiently large constant and the two endpoint synchronization bounds discard less than another $p_0/2$. On the remaining population the route using the center connectors between the actual times, with the two short endpoint intervals, has at most $C_1\sqrt{k/m}$ nonidentified horizontal edges. Inequality (2) applies even to paths that could use all the other verticals or go outside this shorter time band. On these examples at most $O(m^{-1/2})$ of the unavoidable order-$\sqrt k$ horizontal steps on the exhibited route can remain unequal after its common advancement.

If also $\sqrt k=o(m)$, one of the remaining horizontal differences has a genuine large native deadline. The two original first-1 clocks in the construction lie in $\gamma k\pm b_0\sqrt k$, while $t_{\rm end}=\gamma(k-m)+O(\sqrt k)+\lfloor m/3\rfloor$ precedes both. At every advanced vertex mark the remaining time to its first 1, clipped at $12k$ and taking this cap on paths that never reach 1. The marks of the two actual endpoint tips differ by at least $2\sqrt k$. Along the exhibited path all verticals and all identified horizontal tips have zero mark difference. With at most $C_1\sqrt{k/m}$ unequal tips, one connector has a mark difference at least $c_2\sqrt m$. No candidate comes close to 1 during its advancement: it starts above $R/3$ and takes at most $m/3+O(\sqrt k)<m/2$ steps. If just one endpoint of that connector reaches 1, the two adjacent inputs are permanently disjoint. Otherwise both reach 1, and their original first-1 times differ by at least $c_2\sqrt m$, because both clocks used for the advance are the same and clipping cannot enlarge a difference.

In the finite alternative the original connector's independent-clock meeting deadline is at least $\gamma m-C_4\sqrt{m\log m}$ on a still uniformly positive share of the high-rank population. In fact all candidate connector ends have their first entrance below or at $m^{B_1}$ after that lower time outside conditional mass $O(\sqrt k\,m^{-3})=o(1)$. Apply the one-rank polynomial-cut clock bound on the bounded number of integer octaves containing the rows, using their per-site probability cap $C2^{-m}$ and summing over $O(\sqrt k)$ connectors. Choose a fixed $B_1$ sufficiently large. Before both such entrances, a common value at clocks $i,j\le6m$ would give, with $a$ the difference of the odd counts and $b=i-j$,
$$
 |a\log 3-b\log 2|\le O(2^{-m}+m^{1-B_1}).
$$
Here the sources are adjacent and all preceding states exceed $m^{B_1}$. The [two-logarithm lower bound](../../../../sources/bugeaud-2022-two-logarithms.md) excludes $(a,b)\ne(0,0)$ for this fixed $B_1$, since the coefficients are $O(m)$. Equal clocks and equal states before 1 would give equal first-1 times. This proves the claimed native deadline in the finite case; an edge whose deadline is already greater than $6m$ satisfies it as well. The estimate leaves open whether the connector still misses through $12m$.

For an odd additive control $3x+d$, the same graph identity holds with $d e_h$ in its sum. The probabilistic synchronization and prescribed-target inputs used above concern $d=1$. Divisibility by $d=5,7,13,61$ persists and gives permanently separated neighbors. The [finite certificate](check_horizontal_steps.py) checks all physical graph links in its test instances and computes the actual minimum number of leftward moves by a directed zero-one shortest path. At rank 512, two true surviving starts in the certificate entered the chosen cutoff 306 steps apart. Among all routes in the finite graph the minimum was 90 leftward steps. The specified center path used 227 horizontal steps in total and had 120 unequal advanced endpoints. These are literal finite counts with $m=48$. See the [receipt](check_horizontal_steps.json). The analytic lower bound counts physical horizontal moves before advancement; the status of their surviving meeting distances remains open. Novelty undetermined.
