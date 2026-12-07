---
id: disjoint-descent-stages-can-all-miss-before-a-true-meeting
kind: result
title: Successive disjoint descent stages can all miss before a genuine meeting
status: written
claim: >
  Among positive shortcut adjacent starts in binary rank k whose traces
  are disjoint through k, a fixed positive fraction has no contact over
  order log k successive disjoint passages on each orbit, yet both arms
  reach 1 within O(log k) steps of their own last polynomial entrance and
  synchronize by 6k. The sum of the conditional meeting probabilities in
  the successive stages given failure so far stays bounded, even within
  the population that truly meets by 6k. A positive fraction is still
  unresolved when the first arm enters at 8. On those records joint
  visits to 5 are impossible, while a positive fraction first meets a
  square-root number of clocks later.
authors:
  - Codex research team (GPT-6, directed by Santiago Armstrong)
created: 2026-12-01
depends_on: [surviving-adjacent-orbits-visit-one-prescribed-target, first-uncounted-meetings-track-the-later-entrance]
assumes: [weaver-2026-first-passage-translated-intervals]
evidence: [explore_stage_contacts.py, explore_stage_contacts.json]
tags: [convergence, first-passage, coalescence, conditioning, shortcut]
---

# Successive disjoint descent stages can all miss before a genuine meeting

Use the positive shortcut $T(2v)=v$, $T(2v+1)=3v+2$. Choose $n$ uniformly from the integers in $[2^k,2^{k+1})$ and put $v_0=n$, $v_1=n+1$. Write $M$ for the least $\max(p,q)$ with $T^p(v_0)=T^q(v_1)$, assigning infinity for disjoint full paths. Write $P_A$ for probability conditioned on the genuine early miss $A=\{M>k\}$. A counted meeting also requires the two clocks and their accumulated odd-input counts to agree.

## The stage experiment

Fix $D>0$. Choose a sufficiently large constant $B=B_D$ and put $L_0=\lfloor k/2\rfloor$. Keep halving with $L_{i+1}=\lfloor L_i/2\rfloor$ while this is at least $B\log_2 k$. Let $m$ be the last index and $R_i=2^{L_i}$. There are $m=\log_2 k-\log_2\log_2 k+O_D(1)$ stages. The last cutoff is between $k^B$ and $2k^{2B}$. Let $t_{a,i}$ be the first clock at which arm $a$ enters $[1,R_i]$. Stage $i<m$ inspects the sites at clocks
$$
     t_{a,i}\le j<t_{a,i+1}\qquad(a=0,1)
$$
on the respective arms. Its success event $S_i$ is any intersection of those two sets, allowing independent arrival clocks. Declare a test incomplete and unsuccessful when either of its ending entrances has failed to occur by $6k$. Half-open clock intervals give genuinely disjoint tests along each arm.

Set $\gamma=1/(1-\log_2(3)/2)$. Except on $O_D(k^{-D})$ conditional mass, all stages are complete and, on both arms,
$$
\begin{aligned}
 t_{a,0}&=\gamma k/2+O_D(\sqrt{k\log k}),\\
 t_{a,i+1}-t_{a,i}&=\gamma(L_i-L_{i+1})+O_D(\sqrt{L_i\log k}).
\end{aligned}                                                       \tag{1}
$$
In particular all tests start after the early observation at clock $k$. They cover $\gamma k/2+O_D(\sqrt{k\log k})$ consecutive steps on each arm. Taking $B$ larger than the squared error constant ensures that each passage itself has length comparable to $L_i$.

There are $c>0$ and $C_D<\infty$ such that, at every sufficiently large rank, at least $c$ of the actual $A$-population has **all** the following properties:

- The clock estimates (1) hold and the full paths strictly before the respective $t_{a,m}$ are disjoint. Even a comparison between two different stages would give no contact.
- Each arm first reaches 1 between $t_{a,m}$ and $t_{a,m}+C_D\log k$, using its own clock. The two arms are simultaneously at 1 by $6k$.
- The arms never meet at an equal clock with equal accumulated odd counts.

For either $P=P_A$ or $P=P_A(\cdot\mid M\le6k)$, define
$$
 h_i=P(S_i\mid S_0^c\cap\cdots\cap S_{i-1}^c).
$$
Then $\sum_{i<m}h_i\le -\log c$, so the mean conditional success probability over the stages is $O_D(1/\log k)$. Under either law, **conditional on all $m$ observed failures**, the probability that both arms visit 1 within $C_D\log k$ further steps after their own last entrances is at least $c$. Thus a final test at the actual polynomial entrance retains a positive chance of success. The preceding stages do not each furnish such a chance.

## Proof

**How long the individual passages take.** The genuine early survival mass is comparable to $k^{-1/2}$ by the survivor estimate used in the [prescribed-target result](../surviving-adjacent-orbits-visit-one-prescribed-target/README.md). Apply Weaver's uniform passage theorem to the original complete interval on each arm. In an interval of $N$ integers it estimates the first time below $x2^{-d}$ by $\gamma d+O(\sqrt{L u})$, simultaneously for $d\le L-u-1$, where $L=\log_2N$. At most $CNL^3 2^{-c_1u}$ starts are exceptional for $u$ between an absolute constant and $L/2$. Use $N=2^k$, $u=K_D\log_2 k$ and $d=\log_2(x/(R_i+1))$ for all cutoffs. Strict crossing below $R_i+1$ is the desired integer entrance. Take $K_D$ large and $B$ larger still. The exceptional fractions remain $O_D(k^{-D})$ after conditioning. In particular (1) holds at the first entrance, and all cutoffs are reached by $6k$. [Weaver's Theorem 1](../../../../sources/weaver-2026-first-passage-translated-intervals.md)

For the later durations we price exceptional sites at the actual first entrance. For either ordinary shell marginal, every $y\le R_i$ has probability at most $Ck^2/R_i$ of being the first $R_i$-site by $6k$. Indeed, with entrance clock $s$ and odd count $b$, the shortcut product gives
$$
 x=y2^s3^{-b}e^{-E},\qquad 0\le E\le 2k/R_i.
$$
All prior sites exceed $R_i$. For fixed $y,s$ at most one $b$ fits the input octave since $2\exp(2k/R_i)<3$. Its possible input integers lie in an interval of length $O(2^k k/R_i)$, plus one for endpoint rounding. Sum over $s\le6k$, using $R_i\le 2^k$. The same reasoning applies to the right endpoint of the shifted shell. Conditioning costs at most $C\sqrt k$.

The entrance $y$ lies in $(R_i/2,R_i]$, because a step can decrease by at most a factor of two. Apply Weaver's theorem to these $N=R_i/2$ consecutive sites with $u=K_D\log_2 k$ and $d=\log_2(y/(R_{i+1}+1))=L_i-L_{i+1}+O(1)$. The range $0\le d\le\log_2 N-u-1$ holds by the cutoff choice. The number of exceptional sites is $O(R_i L_i^3 2^{-c_1u})$. Multiply by the first-site cap, take a union over both arms and $O(\log k)$ stages, and increase $K_D$ as needed before fixing $B$. This proves (1). Summing the square-root errors in geometrically decreasing $L_i$ gives the stated total duration.

**A real meeting after all the tests.** The prescribed-target result gives fixed positive $P_A$-mass on which both arms reach 1 at the same global clock by $6k$ and never have a counted meeting. Fix a sufficiently large absolute $b_0$ before choosing $B_D$, as in the [two-logarithm bound for uncounted contacts](../first-uncounted-meetings-track-the-later-entrance/README.md) and set $H=\lfloor k^{b_0}\rfloor$. Every uncounted witness through $12k$ requires at least one arm already to have crossed $H$ at its own witness clock. This deterministic bound follows by comparing the two shortcut products at a common site. Before either crosses $H$ the logarithmic form in $2,3$ for unequal times or counts would have absolute value at most $2^{-k}+4k/H$, below its polynomial lower bound. Choose $B>b_0+2$. Both prefixes before the last cutoff stay above $H$ and end by $6k$ outside the exception in (1). Neither a counted nor an uncounted contact can occur anywhere in their Cartesian product.

For the final clocks, the absolute $b_0$ can be chosen large enough to apply the preceding first-site argument with fixed error $o(1)$ to one further passage from $R_m$ down to $H$. Here $L_m=O_D(\log k)$, $u=K\log_2 k$ with absolute $K$, and $d=\log_2(y/(H+1))$. The cost of this passage is $O_D(\log k)$ on both arms. The [passage from $H$ to fixed small sites](../first-uncounted-meetings-track-the-later-entrance/README.md) then puts both arms below any sufficiently large fixed $R_*$ within $C\log k$ further steps outside conditional mass $e(R_*)+o(1)$ with $e(R_*)\to0$. Choose $R_*$ so this costs less than half the prescribed-target mass. All the selected paths reach 1. Among the finitely many sites at most $R_*$ that do reach 1, the maximum of the first-1 clocks is finite. Enlarging $C_D$ absorbs this fixed delay. The choices retain a fixed $c>0$ at all large ranks.

This population belongs to $\{M\le6k\}$. Its probability stays at least $c$ under either law in the statement. The product $\prod_{i<m}(1-h_i)$ equals the probability all tests fail and hence is at least $c$. Taking logarithms proves the sum bound with no independence assumption. The same population is contained in the intersection of all stage failures and the final quick visits to 1. Dividing by the probability of those failures gives the last conditional lower bound.

## A genuinely unresolved pair at the first small entrance

Let $U$ be the earlier of the two first entrances to $[1,8]$, using infinity when both fail. Select arm 0 on an equal-time tie. Define $C$ by $k\le U\le6k$, entrance site 8 on the selected arm, and $M>U$. This event is observable from the two original paths through the common clock $U$. In particular it retains only pairs that still have no genuine contact by then.

There are constants $p,c_1,c_2>0$ such that $P_A(C)\ge p$ on every sufficiently large rank. Given $A$ and $C$, the probability that both paths ever visit 5 is exactly zero. Yet with conditional probability at least $p$,
$$
 U+c_1\sqrt k<M\le U+c_2\sqrt k
$$
and the paths synchronize at 1 by $6k$. Thus on these genuinely unresolved records, a target with a positive rescue probability under $P_A$ can already be excluded. The positive result concerns the actual first meeting at independent clocks.

To prove this, apply the prescribed-target theorem at 85 in the early band, with the first visits of equal parity and separated by at least $\sqrt k$. The path from 85 is $85,128,64,32,16,8,4,2,1$. A path visiting 85 cannot ever visit 5: the future of 5 misses 85 and the future of 85 misses 5. The other possible first entrances to $[1,8]$ are 5, 6 and 7, all of which subsequently visit 5. Therefore each selected arm first enters at 8 exactly three steps before its first visit to 1. Write $f_a$ for those first-1 clocks, eight beyond the respective first-85 clocks. Their gap is between $\sqrt k$ and a fixed multiple of $\sqrt k$, and their parity agrees. At the later first 1 the paths also have a permanent count difference: the first-1 product argument in the prescribed-target result gives its magnitude as $(\log_3 2-1/2)|f_1-f_0|+O(\log k)$. Its error uses the harmonic sum over the distinct states preceding a first visit to 1. A previous counted meeting would have persisted.

Repeat the fixed-small-cutoff comparison in the proof above with the positive mass of this 85 population. On a retained fixed positive fraction, $f_a$ lies within $C'\log k$ after the corresponding first $H$ entrance. At a minimizing contact before both first visits to 1, both remaining times to 1 are identical. At least one witness clock has passed its own $H$ entrance by the two-logarithm argument, so that common remaining time is at most $C'\log k$. If a minimizing contact occurs at or after either first 1, its value is 1 or 2; the first 2 on either path is one step before its first 1. In all cases
$$
 \max_a f_a-C'\log k-1\le M\le\max_a f_a .
$$
Since $U=\min_a f_a-3$, the claimed positive population is in $C$ and has its first genuine contact in the stated window. Dividing its $P_A$-mass by $P_A(C)\le1$ proves the conditional lower bound. For *every* history in $C$, the winning arm cannot have seen 5 before its first small entrance and cannot see 5 on the forward orbit of 8. This proves the zero conditional probability without using the selected 85 population for that last assertion.

## Scope and evidence

The result concerns actual independent-clock contacts between first entrances. It allows a positive chance of a later rescue at a single low cutoff. It gives no upper rate for the remaining true misses through $12k$ and assumes no global convergence.

The [exploration](explore_stage_contacts.py) records first entrances, cross-stage contacts, and counts of never-counted pairs whose two arms synchronize at 1 by $6k$. Its finite cutoffs are specified directly because the analytic exponent $B_D$ has no numerical value here. At rank 1,024 there were 65 genuine early survivors among 256 stratified starts. All 65 met by 6,144. With cutoff ranks 512, 256, 128, 64, 32 and 16, 32 pairs still had disjoint full prefixes through the stage intervals. All 17 pairs certified to synchronize at 1 by the deadline with a permanent count difference were among these 32. Their individual first-1 clocks were 27 to 181 steps beyond the respective last entrances. The script also computes the four positive additive controls $d=5,7,13,61$, where opposite divisibility by $d$ forces permanent separation. [Finite stage records](explore_stage_contacts.json)

In a separate rank-64 sample of 4,096 stratified starts, 2,100 were genuine early survivors. Of these, 125 were still unresolved when the first arm entered at 8. Among those 125, 102 met by clock 384, and none had both visited 85 by then. A targeted search produced a separate exact example, $n=24252407856950679195$. At clock 231 the two states were 9,206,699,324 and 8. The first genuine meeting had deadline 302 at site 803. The first visits to 85 occurred at clocks 310 and 226, and the first visits to 1 at 318 and 234. At clock 318 both states were 1, with odd counts 160 and 149. The exploration replays this witness separately from the sample.

## History

2026-12-01. Written to test iteration of the positive fixed-target rescue after earlier stage failures.
