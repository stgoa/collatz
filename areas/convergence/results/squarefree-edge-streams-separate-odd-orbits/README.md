---
id: squarefree-edge-streams-separate-odd-orbits
kind: result
title: Squarefree edge products separate nonperiodic odd orbits
status: written
claim: >
  For fixed positive odd d, label the odd-only 3x+d step from x to y by sf(xy).
  Assuming rational abc, on two fixed nonrepeating positive orbits that never
  agree at the same odd clock, consecutive label matches have natural density
  zero and the lower Hamming distance is at least one half. This applies after
  any fixed alignment. Unconditionally, match density is zero for one eventually
  periodic and one nonrepeating orbit, and for a fixed nonzero shift of one
  nonrepeating orbit. Identical aligned tails therefore force synchronous
  coalescence if at least one of the two paths is nonrepeating, under abc.
authors: ["OpenAI Codex (GPT-6, directed by Santiago Armstrong)"]
created: 2026-12-08
depends_on: [squarefree-height-along-odd-orbits]
assumes: [siegel-1929-integral-points]
certificates: [check_paired_labels.py]
evidence: [check_paired_labels.json]
tags: [odd-orbits, squareclasses, synchronization, abc]
---

# Squarefree edge products separate nonperiodic odd orbits

## Statement

Fix a positive odd integer $d$. On positive odd integers use $S_d(x)=(3x+d)/2^{v_2(3x+d)}$; each clock counts one odd departure. Write $\operatorname{sf}(z)$ for the squarefree part of $z$, obtained by removing its largest square divisor. Record the label $\operatorname{sf}(x_i x_{i+1})$ on the edge $x_i\to x_{i+1}$. Compare two fixed orbits $(x_i)$ and $(X_i)$ of the same map. Write $M_i$ for the event that their labels at time $i$ agree. All densities are in the odd index $i$, for these fixed starting integers.

Assume ordinary rational abc. If each orbit has distinct states and $x_i\ne X_i$ at every synchronous clock, then

$$
 \lim_{N\to\infty}\frac{\#\{0\le i<N:M_i,\ M_{i+1}\}}{N}=0,\qquad
 \liminf_{N\to\infty}\frac{\#\{0\le i<N:\text{the labels differ}\}}{N}\ge\frac12. \tag{1}
$$

Two comparisons have the stronger, unconditional conclusion that the proportion of differing labels tends to one: an eventually periodic orbit paired with a nonrepeating orbit, and a nonrepeating orbit paired with a fixed nonzero shift of itself. The latter includes trajectories that meet at different clocks and then follow the same nonperiodic tail at a nonzero lag.

The starting points can be replaced by any fixed later sites. In particular, under abc, if at least one orbit is nonrepeating and the two streams eventually agree after a fixed alignment, then the actual paths reach the same state at synchronously aligned odd clocks. Once they do, their future states coincide.

## Proof

**A shared divisor at two consecutive clocks.** Put $a_i=v_2(3x_i+d)$, $b_i=v_2(3X_i+d)$, $H_i=\max(x_i,X_i)$ and $g_i=\gcd(x_i,X_i)$. The two updates give the unconditional identity

$$
 2^{b_i}x_iX_{i+1}-2^{a_i}X_i x_{i+1}=d(x_i-X_i).
$$

Both terms on the left are divisible by $g_i g_{i+1}$. In particular, if $x_i\ne X_i$, then $g_i g_{i+1}<dH_i$.

Consider a fixed finite set of squarefree integers and let $P$ be their least common multiple (the empty set needs no argument). Call $i$ a hit if $\operatorname{sf}(x_iX_i)$ belongs to the set. This is the squareclass of the ratio $x_i/X_i$. At a hit, every prime in $\operatorname{sf}(H_i)$ either divides $P$ or occurs to an odd exponent in the other state and so divides $g_i$. Thus $\operatorname{sf}(H_i)\le Pg_i$.

Under abc, on each fixed nonrepeating orbit the fraction of indices with $\operatorname{sf}(x_i)<x_i^{3/4}$ tends to zero. The required bounded average of the division exponents follows by telescoping:
$\sum_{i<N}a_i\le \log_2 x_0+N\log_2(3+d)$, and likewise on the other path. [Squarefree height theorem, (2)](../squarefree-height-along-odd-orbits/README.md)

Fix an exponent cutoff $A$. Outside a set of density zero, a pair of hits at $i,i+1$ has $g_j\ge H_j^{3/4}/P$ at both indices. When $a_i,b_i\le A$, we also have $H_{i+1}\ge 3H_i/2^A$. The shared divisor would then grow at least as a positive constant times $H_i^{3/2}$, exceeding $dH_i$. Distinct positive states imply $H_i\to\infty$. The discarded division exponents have upper density $O_d(1/A)$ by the telescoping bound. Sending $A$ to infinity proves that **two consecutive hits in any fixed finite set of ratio squareclasses have density zero**.

**Two edge matches supply that finite set.** Define $c_i=\operatorname{sf}(x_iX_i)$. Multiplication of squareclasses shows $M_i$ is equivalent to $c_i=c_{i+1}$. Hence on $M_i,M_{i+1}$ all three values $c_i,c_{i+1},c_{i+2}$ agree. For each prime $\ell$ dividing this common value, at least one arm is divisible by $\ell$ at each of the three times. If $\ell\nmid d$, the same arm cannot be divisible at adjacent times, by its odd-step equation. It must therefore divide one arm at both $i$ and $i+2$. On the first arm,

$$
   2^{a_i+a_{i+1}}x_{i+2}=9x_i+d(3+2^{a_i}),
$$

and the second arm obeys the corresponding identity. Consequently
$c_i\mid d(3+2^{a_i})(3+2^{b_i})$. At $a_i,b_i\le A$ the admissible $c_i$ lie in one fixed finite set, so these two successive hits have density zero by the preceding argument. Discarding the large exponents and then increasing $A$ gives the first part of (1). If $L$ entries in a length-$N$ binary string are matches and $E$ consecutive pairs are both matches, their runs give $2L\le N+1+E$. This proves the Hamming bound.

**Two unconditional cases.** On any fixed nonrepeating orbit, the indices at which the state belongs to a fixed finite set of squareclasses have density zero without abc. Indeed, in any fixed length-$J$ shortcut window at sufficiently high starts, at most two odd departures can have squarefree part below a prescribed constant, by the unconditional cubic argument. Partition the shortcut prefix into these windows. The initial bounded-height exceptions are finite, the clock length of $N$ odd departures is $O_d(N)+O(\log x_0)$, and $J$ can be arbitrarily large. On a periodic tail the finite list of edge labels is fixed. For any odd step $x\to y$, $\gcd(x,y)\mid d$; hence $\operatorname{sf}(x)$ divides $\operatorname{rad}(d)\operatorname{sf}(xy)$, with $\operatorname{rad}(1)=1$. A matching edge on the nonrepeating path therefore has its start in a fixed finite set of squareclasses. [Unconditional window bound](../squarefree-height-along-odd-orbits/README.md)

For a positive lag $h$ on one nonrepeating orbit, a match is equivalent to $x_i x_{i+1}x_{i+h}x_{i+h+1}$ being a square. A negative lag exchanges the two paths. For $h=1$ this forces $\operatorname{sf}(x_i)=\operatorname{sf}(x_{i+2})$ and that common value divides $d(3+2^{a_i})$. Truncate $a_i$ at $A$ and apply the preceding fixed-set bound.

For $h\ge2$, discard indices where the total of the next $h+1$ division exponents exceeds $A$. Their upper density is $O_{d,h}(1/A)$. There are finitely many remaining exponent tuples. For each, write $2^{t_j}x_{i+j}=3^j x_i+C_j$ for the cumulative shortcut time $t_j$, with $C_0=0$. At each odd step $C_{j+1}/3^{j+1}=C_j/3^j+d2^{t_j}/3^{j+1}$ strictly increases. The four numerators at $j=0,1,h,h+1$ are therefore linear forms with distinct roots. A match makes their product equal to a fixed power of two times an integer square. Siegel's theorem gives only finitely many integer $x_i$ for this fixed quartic and twist. The orbit visits each at most once. Letting $A\to\infty$ proves the assertion. [Siegel's integral-point theorem](../../../../sources/siegel-1929-integral-points.md)

## Certificates

The [certificate](check_paired_labels.py) groups every odd start through 16,383 by its first two labels, checking all 33,550,336 unordered distinct pairs on each map. The last column counts pairs whose states differ at all three observed clocks. The [receipt](check_paired_labels.json) gives their literal paths.

| $d$ | First label matches | First two labels match | Two matches with three distinct-clock comparisons unequal |
|---:|---:|---:|---:|
| 1 | 14 | 0 | 0 |
| 5 | 44 | 6 | 3 |
| 7 | 49 | 2 | 1 |
| 13 | 45 | 4 | 2 |
| 61 | 50 | 4 | 1 |

For example, on $3x+7$ the two phases of the actual cycle $5\to11\to5$ have identical constant edge label 55. The distinct-state hypotheses in (1) concern each entire nonrepeating orbit.

A finite moving-start example clarifies the fixed-set argument. For any $J\ge1$ take $z_i=2\cdot9^i8^{J-i}-1$ for $0\le i\le J$. The pair $(7z_i,5z_i)$ follows division exponents $(2,1)$ and $(1,2)$ to $(7z_{i+1},5z_{i+1})$ in two odd steps. This follows from $z_i\equiv-1\bmod16$ for $i<J$ and $z_{i+1}=(9z_i+1)/8$. The intermediate states $(21z_i+1)/4$ and $(15z_i+1)/2$ differ as well. Thus the same ratio squareclass 35 occurs at every even clock of arbitrarily long intervals on the positive map. Scaling both starts by $d$ realizes precisely the same exponent pattern on $3x+d$ because $S_d(dx)=dS_1(x)$. The certificate replays 12 such blocks on all five maps. This construction concerns ratio-squareclass visits and makes no claim that the Hamming bound in (1) is sharp.

## Remarks

Fourth-power-free edge labels, together with one valuation parity bit, reconstruct a finite string of exact odd states. The squarefree labels here record less arithmetic information. Their separation in (1) concerns fixed infinite orbits and is conditional on abc. It supplies neither a reconstruction algorithm from a finite squarefree string nor a density estimate uniform over starting heights. [Fourth-power edge reconstruction](../fourth-power-classes-reconstruct-odd-steps/README.md)
