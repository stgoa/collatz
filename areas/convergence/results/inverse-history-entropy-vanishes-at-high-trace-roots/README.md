---
id: inverse-history-entropy-vanishes-at-high-trace-roots
kind: result
title: Logarithmic inverse histories have vanishing entropy at high-trace roots
status: written
claim: >
  At positive odd 3x+1 roots y with g(y)/y bounded below, the joint Shannon
  entropy of the first j canonical inverse valuation letters tends to zero
  uniformly for j at most log base 3/2 of y plus a fixed constant. This holds
  also for the natural arrival law at nonperiodic roots. A three-percent
  split at a shorter depth on forward-nondescending roots would suffice
  for convergence. The same upper bound on each word probability at the
  ceiling of log base 3/2 of the root would also suffice.
depends_on: [periodic-sites-have-a-uniform-normalized-trace-gap, primewise-integrality-without-an-integer-cycle]
assumes: [weaver-2026-first-landing-power-bounds, weaver-2026-uniform-first-landing-floor, valbuena-2026-positive-stationary-envelope, barina-2025-convergence-2-71, faulconer-2026-total-logarithmic-cycle-gap, rhin-1987-irrationality-measure]
authors:
  - Codex arithmetic lane (OpenAI; directed by Santiago Armstrong)
  - Codex structural and Diophantine research lanes (OpenAI; directed by Santiago Armstrong)
created: 2026-12-08
certificates: [check_ancestor_codes.py]
evidence: [check_ancestor_codes.json]
tags: [inverse-orbits, entropy, basin-density, first-passage]
---

# Logarithmic inverse histories have vanishing entropy at high-trace roots

On positive odd integers use the unabsorbed map $U(x)=(3x+1)/2^{v_2(3x+1)}$. Let $u(y)=g(y)/y$, where $g$ is Valbuena's canonical first-hit trace. At an odd root $y$ coprime to three, the canonical inverse law $P_y$ gives the parent of exponent $e$ probability $3\,2^{-e}g((2^ey-1)/3)/g(y)$ when the parent is integral. Let $W_j$ be its first $j$ exponents in reverse chronological order. At nonperiodic roots also consider the natural first-arrival law $Q_y$. A word whose far endpoint is $x$ has $Q_y$-probability $d_x/d_y$, where $d_x$ is the relative natural density of odd starts visiting $x$. [Canonical and natural inverse laws, §§8–10.1](../../../../sources/weaver-2026-uniform-first-landing-floor.md)

Fix $\epsilon>0$ and any real $C_0$. As $y\to\infty$ among these roots with $u(y)\ge\epsilon$, uniformly in all integers $0\le j\le\log_{3/2}y+C_0$,
$$
          \mathsf H_{P_y}(W_j)\longrightarrow0,\qquad
          \max_w P_y(W_j=w)\longrightarrow1 .
$$
The entropy is in nats for the whole block of $j$ letters. Both conclusions hold for $Q_y$ at nonperiodic roots. The maximizing word can depend on $y$. In particular the results apply at [every sufficiently large periodic root](../periodic-sites-have-a-uniform-normalized-trace-gap/README.md) for one absolute trace threshold. By the trace criterion, an unbounded sequence above some fixed positive threshold exists exactly when there is a divergent orbit or infinitely many cycles. On the ancestors of a fixed unit target, $u(y)\to0$. That setting admits [arbitrary prescribed histories with probability near one](../any-prescribed-inverse-history-can-have-probability-near-one/README.md). Here the lower bound on $u(y)$ controls the entropy contributed by all other histories.

## Endpoint probabilities and cycles

At a given root and depth the endpoint $x$ specifies the whole word by its deterministic forward trajectory. If the division sum is $D$, its canonical probability satisfies
$$
    3^j2^{-D}\frac{g(x)}{g(y)}
       =\frac{u(x)}{u(y)}
          \prod_{i=0}^{j-1}\frac{3U^i x}{3U^i x+1}
       \le\frac{u(x)}{u(y)}.
$$
At a nonperiodic endpoint $u(x)\le C d_x$ for an absolute $C$, since the weighted first-hit factor is at most one. This applies even when its target $y$ is periodic. At a periodic target there is exactly one cyclic endpoint for each depth. [Trace normalization](../../../../sources/valbuena-2026-positive-stationary-envelope.md)

For a primitive odd cycle of length $q$ and division sum $D_C$, the probability of following a complete lap backward is $\lambda_C=3^q2^{-D_C}<1$, by telescoping the trace. The sum of $-\log\lambda_C$ over the distinct positive cycles is finite, so $\lambda_C\to1$ uniformly outside finitely many cycles. Also $2^{D_C}=\prod_{x\in C}(3+1/x)\le4^q$. Expanding the affine return at $y$ gives $(2^{D_C}-3^q)y$ as a sum of $q$ positive terms, each at most $3^q2^{D_C}$. The integral factor on the left is positive, whence $y\le q12^q\le 2^{5q}$. For $j=O(\log y)$, the cyclic prefix has probability at least $\lambda_C^{\lceil j/q\rceil}\to1$. This gives modal concentration at periodic roots. [Aggregate cycle-gap proof](../../../cycles/results/primewise-integrality-without-an-integer-cycle/README.md)

For clarity about overlaps, an odd source that visits an off-cycle depth-$j$ endpoint of a periodic $y$ must do so during the $j$ steps preceding its first visit to $y$. Two such distinct endpoint visits at times $i<i'$ entail visits to $y$ at $i+j,i'+j$, so $q\mid i'-i$. The multiplicity is at most $1+\lfloor j/q\rfloor$. The bound $y\le2^{5q}$ makes this multiplicity at most an absolute constant for all sufficiently large $y$ in the stated range of depths. At a nonperiodic $y$ all its depth-$j$ endpoint basins are disjoint, for otherwise $y$ would recur.

## The most probable history

For an off-cycle endpoint $x$, write $m(x)$ for the least positive odd start that visits $x$, allowing $x$ itself. For a threshold $R\ge2$, write $\operatorname{Pass}_R(v)$ for the first odd state at most $R$ on the forward path from $v$, including the initial state and allowing failure. Weaver's first-landing theorem and its limiting law give the following absolute bound. For any set $E$ of finite labels, the upper probability of landing in $E$ or failing is at most
$$
    C\exp(C\sqrt{\log R})\bigl(|E|/R+R^{-g_0}\bigr),
        \qquad g_0=1-H_2(\log_3 2)+1/351>0.
$$
This also bounds relative natural densities of finite unions of odd-start events included in those landings. [First-landing set estimate, Theorem 1](../../../../sources/weaver-2026-first-landing-power-bounds.md)

Consider nonperiodic $y$. The inequality $U(v)+1\le(3/2)(v+1)$ improves by a factor of at least $2/3$ whenever $v_2(3v+1)\ge2$, since then $U(v)+1\le(3v+5)/4\le v+1$. Every fixed positive odd start $v$ has infinitely many such steps. A run of $t$ letters equal to one forces $2^t\mid v+1$ at the start of the run. Thus $(U^t v+1)/(3/2)^t\to0$ for each fixed $v$. If a bounded site could reach unbounded $y$ within $j\le\log_{3/2}y+C_0$, a fixed such $v$ would do so at unbounded times $t$ with $(y+1)/(3/2)^t\ge(3/2)^{-C_0}$. This contradicts the limit. Consequently, for every fixed $R$, eventually every intermediate site from any depth-$j$ endpoint through $y$ exceeds $R$. If $m(x)>R$, an odd start visiting $x$ cannot have landed before reaching $x$. Its first landing is therefore $\operatorname{Pass}_R(y)$, including possible failure. Disjointness and the endpoint probability bound show
$$
       P_y\{m(x)>R\}\le C_\epsilon R^{-a}
$$
for any fixed $0<a<\min(g_0,1/2)$ and all sufficiently large $y$ depending on $R$. One may sum over finite endpoint subsets and then take the supremum.

All other endpoints lie on the forward paths of the finitely many odd starts at most $R$. Outside a finite set, this union consists of disjoint nonrepeating tails and individual whole cycles. Indeed two paths that meet share their subsequent trajectory, and an eventually periodic path has a finite initial segment. Every $U^j$ is injective on this retained union, simultaneously in $j$. Since the endpoints all tend to infinity, at most one retained endpoint can map to $y$ at this depth. Taking $y\to\infty$ and then $R\to\infty$ proves modal concentration.

## A uniform moment for an injective endpoint code

For the same range of $j$, give the possible cyclic endpoint the label $V=0$, and each other endpoint $x$ the label $V=m(x)$. The positive odd source $m$ visits every endpoint with label $m$. The overlap bound thus gives at most $M$ possible endpoints for each label, with $M$ absolute for large $y$. Include an ordinal from $1$ through $M$ (order the endpoints by their value) in the code. The code is now injective for the whole word. We prove, uniformly for $R\ge2$ and sufficiently large $y$,
$$
                    P_y(V>R)\le C_{\epsilon,C_0}R^{-a_1}              \tag{1}
$$
for some absolute $a_1>0$.

A source visiting $x$ with $m(x)>R$ may first enter $[1,R]$ strictly between $x$ and $y$. Every such site belongs to
$$
              B=\{b\le R:\ b>0\text{ odd},\ U^i(b)=y
                                        \text{ for some }0\le i\le j\}.
$$
The only remaining label is $\operatorname{Pass}_R(y)$, including possible failure. We show $|B|\le C_{C_0} R^{1-\eta}$ with an absolute $\eta>0$ by using a second cutoff $r=\lfloor R^{1/64}\rfloor$. Bounded $R$ is absorbed in the constant.

The starts $b<\sqrt R$ cost at most $\sqrt R$. Of the remaining members of $B$, first count those that reach $y$ before making any visit to $[1,r]$. Their first-$r$ label equals $\operatorname{Pass}_r(y)$. Apply the singleton or failure bound in the octaves $(R/2,R],(R/4,R/2],\ldots$ down to $\sqrt R$. All source scales used exceed $r$ for large $R$, and their lengths sum to at most $R$. This costs $O(R r^{-a})$ for fixed $0<a<\min(g_0,1/2)$.

For each remaining $b\ge\sqrt R$, its first odd site at most $r$ occurs at some odd clock $t$ before or at its chosen visit to $y$. Growth from this site gives
$$
         y+1\le (r+1)(3/2)^{j-t},\qquad
         t\le\log_{3/2}(r+1)+C_0 .
$$
Put $l=\lfloor(\log_2 R)/3\rfloor$. Every one of the first $l$ shortcut steps stays above $r$, since a shortcut step reduces a positive integer by at most a factor of two. Thus at most $t$ of the first $l$ shortcut letters can be odd. Since $1/\log_2(3/2)<2$, for sufficiently large $R$ the displayed upper bound for $t$ is at most $l/8$. Each shortcut parity word of length $l$ specifies one residue modulo $2^l$: toggling the next unread input bit toggles the next parity after the fixed prefix, whose numerator slope is odd. The number of permitted residues is at most
$$
            \sum_{h\le l/8}{l\choose h}
                \le 4^{l/8}(5/4)^l\le 2^{3l/4}.
$$
Counting full and partial periods through $R$ costs $O(R\,2^{-l/4})$. Together the three counts give the claimed power saving for $|B|$. This argument places no upper bound on the odd exponents after the first crossing.

Apply the first-$R$ landing set estimate to $B$, the possible singleton from $y$, and failure. Each source occurs in the off-cycle basins at most $M$ times. Summing the individual probability bound $C d_x/\epsilon$ over finite sets of endpoints and taking the supremum proves (1), with $a_1$ any fixed positive number smaller than both $g_0$ and $\eta$. The factor $\exp(C\sqrt{\log R})$ is absorbed by the strict inequality.

In particular $\mathbb E(1+V)^\beta\le C_{\epsilon,C_0,\beta}$ for any fixed $0<\beta<a_1$. Let $s$ be the mass outside a modal word. On that event the conditional moment is at most $C_{\epsilon,C_0,\beta}/s$. Gibbs' inequality against the probability proportional to $(1+v)^{-1-\beta}$ times the uniform law of the $M$ ordinals, followed by Jensen's inequality for $\log((1+V)^\beta)$, bounds the conditional entropy by $C_{\epsilon,C_0,\beta}(1+\log(1/s))$. Modal concentration gives $s\to0$, so the joint entropy, at most the binary entropy of $s$ plus $s$ times this last bound, also tends to zero. On nonperiodic roots Weaver's uniform full-path comparison $Q_y\le C P_y$ gives the same modal concentration and moment bound under $Q_y$. [Path-law comparison, §10.1](../../../../sources/weaver-2026-uniform-first-landing-floor.md)

## A sufficient three-percent test for convergence

Consider just the positive odd units $y>2^{71}$ whose first $(\lceil\log_2 y\rceil)^2$ odd steps all stay at or above $y$. Suppose that **at each such root**, every canonical word of length $j=\lfloor(\log_2 y)/32\rfloor$ has probability at most $0.97$. Under this unproved hypothesis, every positive integer reaches 1.

Indeed, a nonrepeating positive odd orbit tends to infinity. Its successive tails have arbitrarily large minima, and no such minimum ever drops below itself. The normalized trace on this orbit tends to a strictly positive limit, by the [component trace theorem](../periodic-sites-have-a-uniform-normalized-trace-gap/README.md). Modal concentration at those minima contradicts the hypothesized ceiling. For an additional cycle, [Bařina's published finite verification](../../../../sources/barina-2025-convergence-2-71.md) puts its least odd site above $2^{71}$. That site is a unit and passes the forward test. [Faulconer's total-gap theorem](../../../../sources/faulconer-2026-total-logarithmic-cycle-gap.md), using the same verification floor, gives $-\log\lambda_C<0.023835$. Since $j<q$, the probability of following the cyclic prefix is at least $\lambda_C\ge1+\log\lambda_C>1-0.023835>0.97$. This excludes even one additional cycle under the hypothesis. These external numerical bounds enter only this implication.

The same ceiling at every odd unit above the verified floor is sufficient as well. If the unrestricted test instead uses any fixed word length, arbitrarily large convergent roots violate that fixed-depth test. The [prescribed-history construction](../any-prescribed-inverse-history-can-have-probability-near-one/README.md) with target 1 produces examples reaching 1 within $O(\log y)$ shortcut steps, so every sufficiently large such example drops out under the forward test.

## A three-percent test at the full logarithmic depth

Suppose that for **every positive odd integer $y>2^{71}$ coprime to three**, each canonical inverse word of length $J(y)=\lceil\log_{3/2}y\rceil$ has probability at most $0.97$. Then every positive integer reaches 1. This ceiling is open. It uses only the root and its inverse law, with no test on future iterates.

An escaping odd orbit consists of ternary units after its first step. Its normalized trace tends to a positive limit, so the theorem with $C_0=1$ gives word probabilities tending to one along that orbit. For a nontrivial primitive cycle, write $m$ for its least odd member, $q$ for its odd period and $D$ for its division sum. We show $J(m)\le q$. The cycle product gives $D\le 2q$ and
$$
 (2q)^{-13.3}\le D\log 2-q\log 3
   =\sum_{x\in C}\log(1+1/(3x))< q/(3m),
$$
where the first inequality is [Rhin's two-logarithm bound](../../../../sources/rhin-1987-irrationality-measure.md) with height $D$. Thus $m<(2q)^{15}$. For $q\ge1024$ we have $(2q)^{15}<(3/2)^q$. At $q=1024$ the left side is $2^{165}$ and the right side exceeds $2^{512}$. The logarithm of their ratio in the order right over left has derivative $\log(3/2)-15/q>0$ thereafter.

For $1\le q<1024$, let $A_q$ be the smallest power of two above $3^q$. Since $2^D\ge A_q$, the logarithmic gap is at least $\log(A_q/3^q)\ge(A_q-3^q)/A_q$. Hence $m<qA_q/[3(A_q-3^q)]$. The [exact integer check](check_ancestor_codes.py) gives a largest floored bound of $330{,}911$, at $q=971$. All these candidate minima are inside [Bařina's verified range](../../../../sources/barina-2025-convergence-2-71.md).

Consequently any additional cycle has $m>2^{71}$ and $J(m)\le q$. Its prescribed backward prefix contains the full-lap event, so its probability is at least $\lambda_C>1-0.023835>0.97$ by [Faulconer's aggregate bound](../../../../sources/faulconer-2026-total-logarithmic-cycle-gap.md). This contradicts the proposed ceiling. The implication also holds if the full-depth ceiling is required only on the forward-nondescending roots in the preceding section. In the escaping case use arbitrarily large successive tail minima, and in the periodic case use the cycle minimum.

For any fixed nonempty inverse block $w$ of length $r$ and division sum $D_w$, write $I_w(y)=(2^{D_w}y-b)/3^r$ and $F(y)=(2^{D_w}-3^r)y-b$. Since $F(I_w(y))=2^{D_w}F(y)/3^r$, an integral path repeating this block $t$ times requires $3^{rt}\mid F(y)$. For $t=\lfloor J(y)/r\rfloor$ the divisor grows faster than $y$, while $|F(y)|=O_w(y)$. Thus at large $y$ only the block's single fixed point could qualify. In particular, fixed repeating blocks cannot produce an unbounded family of violations. The [convergent climbs with power-small density gains](../polynomially-small-basin-gains-during-logarithmic-ascents.md) have a highly probable exponent-one history at a smaller multiple of their logarithmic height.

## Scope and finite checks

Weaver's Theorem 9 gives positive upper frequencies for each finite word along the infinite canonical chain at every fixed root. Section 6 of the first-landing paper bounds one-step entropy using the least ancestor. Here the growing depth requires counting all possible intermediate first entrances before the remote endpoint reaches the root. The limit supplies an absolute depth coefficient and allows the onset to depend on the trace threshold and desired error. [Fixed-root word theorem](../../../../sources/weaver-2026-uniform-first-landing-floor.md) · [One-step coding theorem](../../../../sources/weaver-2026-first-landing-power-bounds.md)

The [finite checker](check_ancestor_codes.py) replays 31,581 first-landing inclusions from positive odd seeds through 255 and verifies periodic multiplicity on the positive map and all four additive controls. In the genuine segment $19,29,11,17,13$, no odd start at most 15 visits 29. The path from 19 first enters that range at 11, while the path from 17 enters at 13. These checks use finite paths. The entropy and trace comparisons use the stated external inputs for $3x+1$. [Exact receipt](check_ancestor_codes.json)

## History

- 2026-12-08. Written for the unabsorbed positive odd map and its canonical inverse law.
- 2026-12-08. Added the unscreened sufficient criterion at $\lceil\log_{3/2}y\rceil$ and the exact small-period check.
