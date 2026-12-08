---
id: first-contact-entropy-on-a-fixed-orbit
kind: result
title: The first contact with any fixed odd orbit has uniformly bounded entropy
status: written
claim: >
  For positive odd-only 3x+1, count the first physical site where an ordinary odd
  octave start meets any designated whole forward orbit, giving noncontact one
  extra label. These laws have uniformly bounded Shannon and Rényi entropies
  for every fixed order above H₂(log₃2). They converge in total variation as
  the octave grows, uniformly over designated orbits. On a nonrepeating orbit
  the least start attaching beyond a specified index bounds its late-contact
  mass. Among convergent reference orbits a fixed positive mass can attach at
  arbitrarily late indices.
authors:
  - Codex structural lane (OpenAI; directed by Santiago Armstrong)
created: 2026-12-08
depends_on: [prescribed-distance-to-every-smaller-odd-start]
assumes: [weaver-2026-first-landing-power-bounds, leen-2026-brownian-collatz-orbits]
certificates: [check_first_contacts.py]
evidence: [check_first_contacts.json]
tags: [convergence, syracuse, entropy, first-passage, coalescence]
---

# The first contact with any fixed odd orbit has uniformly bounded entropy

Let $S(n)=(3n+1)/2^{v_2(3n+1)}$ on positive odd integers.
Fix the whole forward orbit $O=\{S^j(a):j\ge0\}$ of any positive odd $a$.
The first site on the path from $n$ belonging to $O$ is $J_O(n)$, with value
$\partial$ if the paths never meet. A start already in $O$ receives itself.
Draw $n$ uniformly from the odd integers in $[X,2X)$, $X\ge2$.
All clocks below are odd steps.

Put $h=H_2(\log_3 2)$, where $H_2$ is binary entropy. For each $h<s<1$,
the decreasingly sorted atom masses, including $\partial$, satisfy
$$
                       p_j\le C_s j^{-1/s}.                         \tag{1}
$$
The constant is independent of $X$ and $a$. In particular the Shannon entropy
and each Rényi entropy of order $\alpha>h$ are uniformly bounded.
For each $O$ there is a limiting law $\mu_O$, with total variation
convergence uniform in $O$. Both conclusions allow nonrepeating orbits,
periodic orbits and finite transients.

## The labels accessible from small starts

Write $E_R(n)$ for the first odd site at most $R$, allowing time zero and
assigning $\partial$ to failure. Set $J_O(\partial)=\partial$ and
$L_R=\{\partial\}\cup\{J_O(y):1\le y\le R,\ y\text{ odd}\}$. For integer
$2\le R\le X$, a discrepancy between $J_O(n)$ and $J_O(E_R(n))$ requires
either failure to reach $[1,R]$, or a landing in $O\cap[1,R]$. Indeed a
contact strictly before a finite landing puts the landing in $O$ by forward
closure. If the landing comes first, following its orbit gives the very same
first contact.

Weaver's first-landing bound on the whole marked set $A$ is
$F_R(|A|/R+R^{-g})$, with failure bounded separately by $F_RR^{-g}$,
$F_R=C\exp(C\sqrt{\log R})$ and $g=1-h+1/351$. It holds in every odd
octave with $X\ge R$. The number of distinct odd sites in $O\cap[1,R]$ is
$O_{s'}(R^{s'})$ for $s'>h$, by the orbit-sparsity estimate on the enclosing
shortcut orbit. Choose $h<s'<s$. The source bounds give
$$
 \Pr(J_O(n)\ne J_O(E_R(n)))\le C_s R^{s-1},
 \qquad \Pr(J_O(n)\notin L_R)\le C_s R^{s-1}.                     \tag{2}
$$
The same estimate applies if $a$ is chosen afresh for each octave.
[Odd-octave first landings, Theorem 1](../../../../sources/weaver-2026-first-landing-power-bounds.md)
and [orbit sparsity](../../../../sources/leen-2026-brownian-collatz-orbits.md).

A new label in $L_{2Q}\setminus L_Q$ has at least one distinct source in
$(Q,2Q]$. For dyadic $Q\ge2$ its endpoints are even, so (2) counts at most
$C_s Q^s$ such sources. Summing the geometric series and using monotonicity
gives $|L_R|\le K_s R^s$ for all $R\ge2$. The whole octave law is supported
on $L_{\lceil2X\rceil}$, of size at most $K_s(3X)^s$. For each sufficiently
large $j$ within that support take
$R=\lfloor(j/(4K_s3^s))^{1/s}\rfloor$. Then $2\le R\le X$,
$|L_R|\le j/2$, and $(j/2)p_j\le\Pr(J_O(n)\notin L_R)$.
Substitution in (2) proves (1). For $h<\alpha<1$, choose $s<\alpha$ and
sum $p_j^\alpha$ using (1). Monotonicity of Rényi entropy gives the bound
at order one and above.

For fixed $R$ the finite law of $E_R$ has a relative odd natural-density
limit, including failure. Subtracting the cumulative counts at $X$ and
$2X$ gives the same limit on octaves. Pushing this law through $J_O$ costs
at most the original total variation distance, independently of $O$.
Equation (2) therefore makes the octave laws uniformly Cauchy as $X\to\infty$,
first taking $R$ large. Completeness gives the claimed probability laws;
(1) passes to each limit. If the probability of finite contact is at least
$d>0$, conditioning on contact costs at most $1/d$ in the sorted atom
bound. For each fixed $O$ this applies in all sufficiently large octaves:
the predecessor basin of $S(a)$ has positive relative odd natural density
because $3\nmid S(a)$. [First-landing limits and predecessor densities,
Sections 4 and 6](../../../../sources/weaver-2026-first-landing-power-bounds.md)

## When is the attachment far along the reference orbit?

Suppose $a_i=S^i(a)$ are all distinct. Let $C=\{n:J_O(n)\ne\partial\}$,
$P(a_i)=\{n:S^t(n)=a_i\text{ for some }t\ge0\}$, and
$b_i=\min(C\setminus P(a_i))$. This set consists exactly of starts attaching
after position $i$ and contains $a_{i+1}$. It is forward closed. The sets
decrease to the empty set, so $b_i$ increases weakly to infinity. For
$2\le R\le\min(X,b_i-1)$ every such start fails to land below or at $R$,
giving
$$
            \Pr\{J_O(n)=a_j\text{ for some }j>i\}
                 \le F_RR^{-g}.                                    \tag{3}
$$
Thus the missing information for a clock bound is how fast the least
remaining seed $b_i$ grows with the reference index.

Even for proven convergent orbits there is no uniform clock-tail modulus
over reference starts. For every $L\ge1$ choose $a>5$ with $L$ successive
ascents followed by landing at $5$, then at $1$. The latter is at index
$L+2$. Every start visiting $85$ first meets this orbit at $1$: its last odd
predecessor of $1$ is $85$, whereas on the reference path it is $5$.
Any earlier common point would have the same last predecessor. The fixed
basin $P(85)$ has positive relative odd density. It supplies a positive
fraction in every sufficiently large octave with a common lower bound and
onset independent of $L$. [Prescribed odd target](../prescribed-distance-to-every-smaller-odd-start/README.md)
and [predecessor densities](../../../../sources/weaver-2026-first-landing-power-bounds.md).

Weaver's Section 6 studies the last parent of one target, encoded by its least
ancestor. The [common terminal law](../one-terminal-law-prices-ordinary-finite-meeting-bands.md)
chooses a site visited after descent. Here the label is the first physical
contact with the designated orbit and may precede descent.

## Certificate

The [checker](check_first_contacts.py) computes all odd starts in a finite
octave, verifies the containment behind (2) for every tested threshold and
replays the distinct incoming branches at $1$. It also tests the definition
of noncontact on actual $3x+d$ cycles for $d=5,7,13,61$. The estimates above
use the $d=1$ passage and sparsity inputs. [Exact receipt](check_first_contacts.json)
