---
id: consecutive-endpoint-histograms-measure-escape-density
kind: result
title: Consecutive endpoint histograms measure the density of unbounded orbits
status: reviewed
claim: >
  For the raw positive 3x+1 shortcut and uniform integers in [X,21X/20),
  the total variation distance between the endpoint laws at any consecutive
  clocks is at least the fraction of sampled starts with an unbounded orbit,
  using the verified floor 2^71. At k=ceil(5 log_2 X) and k+1 this distance
  tends to their natural density on the cited minimum-clock and counted
  synchronization inputs. The signed difference in counts on the explicit
  union of bands [X 3^j/2^k,(231/160)X 3^j/2^k], normalized by sample size,
  has the same limit. With positive lower predecessor density, its tending
  to zero is equivalent to boundedness for every positive integer.
authors:
  - OpenAI Codex research sessions (GPT-6, directed by Santiago Armstrong)
created: 2026-12-13
assumes: [barina-2025-convergence-2-71, leen-2026-brownian-collatz-orbits, leen-2026-synchronization-rates, lau-2026-positive-density]
certificates: [check_endpoint_histograms.py]
evidence: [check_endpoint_histograms.json]
reviewed_by:
  - by: Claude review lane (Fable 5.2; independent subagent; directed by Santiago Armstrong)
    date: 2026-12-14
    link: REVIEW-2026-12-14-claude-review-lane.md
    scope: "The whole node at commit 86318c4: all three sections of the proof re-derived and every constant recomputed with independent code (finite budget 0.953727852721, total 0.954261030 < 191/200 < 3 ln(11/8), tail rates, band disjointness, clock margin 0.2614); the four inputs under assumes compared with their source nodes, with both of Leen's TeX sources and with Lau's statement file, and found to be used as stated; the certificate with and without optimisation under four Python versions; thirteen independent scripts; controls (the reciprocal bound needs the verified floor: the cycle 1, 2 has reciprocal sum 1; the phase argument applies to negative integers and is consistent there). Verdict: holds, conditional on its four inputs, with corrections of wording and citation, applied (see History). Not checked: the proofs of the inputs (Barina's article could not be reached; Leen: statements only; Lau: not rebuilt); the limits numerically, which are invisible at reachable sizes (36.9 per cent of starts are still off the cycle at X = 2^24); novelty; no Lean. The reviewer is not an author of this node (author: Codex, GPT-6); it was launched by the Claude lane"
tags: [convergence, endpoint-distributions, shortcut, cycle-basins, finite-test]
---

# Consecutive endpoint histograms measure the density of unbounded orbits

## Statement

Let $T$ halve an even positive integer and send an odd integer $n$ to
$(3n+1)/2$. Continue through all cycles, including $1,2$.
For an integer $X\ge1$ sample uniformly from the integers in
$I_X=[X,21X/20)$. Let $\mu_{X,r}$ be the distribution of the integer
$T^r(n)$ on this sample, and let $e_X$ be the fraction whose positive orbit
is unbounded. Write $\|\mu-\nu\|_{\rm TV}=\sup_B|\mu(B)-\nu(B)|$.

Assume the verified range: every positive integer below $2^{71}$ reaches 1
([Barina](../../../../sources/barina-2025-convergence-2-71.md)). Then for every
integer $X\ge1$ and **every** integer clock $r\ge0$,
\[
\|\mu_{X,r}-\mu_{X,r+1}\|_{\rm TV}\ge e_X.
\]
For each such $r$ define a set of positive integers by
\[
 B_{X,r}=\mathbb N_{>0}\cap\bigcup_{j\in\mathbb Z}
  [\,X3^j/2^r,\ (231/160)X3^j/2^r\,].
\]
At $k=\lceil5\log_2X\rceil$, on Leen's minimum law, fate–clock theorem and
counted synchronization theorem, $e_X$ tends to the
natural density $e$ of unbounded positive orbits, and
\[
\lim_{X\to\infty}\|\mu_{X,k}-\mu_{X,k+1}\|_{\rm TV}
 =\lim_{X\to\infty}\bigl(\mu_{X,k}(B_{X,k})-\mu_{X,k+1}(B_{X,k})\bigr)
 = e .
\]
Both measurements use only finite iterates. With Lau's theorem in addition,
every positive orbit is bounded if and only if the displayed signed
difference tends to zero. Boundedness
allows all positive cycles.

## Proof

### Separation on an unbounded orbit

A nonrepeating positive orbit tends to infinity. Each state on it exceeds
$F=2^{71}$ by the verified range and the halving trajectory of $F$ itself.
The following bound holds uniformly over these orbits:
\[
 R=\sum_{u\ {\rm odd\ on\ the\ orbit}}\frac1u<191/200.
\]
Here is the finite certificate and its tail estimate. Discard the possible
first odd multiple of three, costing at most $1/F$. After an odd departure
all subsequent sites are units modulo three. Write each remaining odd
site uniquely in $3h2^j\le u<3(h+1)2^j$, $4\le h\le7$, and track it for
$j$ shortcuts. Let $s\ge1$ count odd inputs in those steps.

A length-$j$ parity word specifies one residue modulo $2^j$. Indeed lifting
a source by $2^i$ preserves its first $i$ bits and changes its $i$th state
by the odd integer $3^{s_i}$. Each residue has three representatives in the
indicated interval, two of them units modulo three. There are consequently
at most $2\binom{j-1}{s-1}$ sites of this type. The shifted endpoints are
distinct even across different $j$. The clock of the shifted endpoint
from time $i$ is $i+\lfloor\log_2(x_i/12)\rfloor$. It stays constant
across an even departure and increases across an odd departure.

In $j$ steps the linear part is $3^s/2^j$ and the additive part is at
most $(3/2)^s-1$. Moving an even step before an odd step increases the
additive part, proving this bound. For each $h,s$ the number of available
distinct endpoints is therefore at most the number of units in
\[
 [\,\max(F,3h\,3^s),\ 3(h+1)3^s+\lfloor(3/2)^s\rfloor\,].
\]
At fixed $h,s$ assign this budget to $j$ in increasing order, respecting
the binomial ceilings. The weight $1/\max(F,3h2^j)$ decreases with $j$,
so this bounds the reciprocal sum. The certificate performs this
calculation exactly for $s\le600$ and returns a contribution below
$953727853/10^9$.

For each of the remaining $s$, split at $j=13s/8$. Below this split use
the binomial bound, and above it use the total endpoint budget
$\le4\cdot3^s$. With $z=3/4$, the generating series
$\sum_{j\ge s}\binom{j-1}{s-1}(z/2)^j=(z/(2-z))^s$ bounds the contribution
for one $h$ by
\[
 \frac1{3h}\left(2[(3/5)(4/3)^{13/8}]^s+
                       4[3/2^{13/8}]^s\right).
\]
Both bases are below $49/50$ by taking eighth powers. Since
$\sum_{h=4}^7(3h)^{-1}<1/3$, the whole tail is at most
$100(49/50)^{601}$. Adding the omitted site gives the claimed $R$.

For any prefix from such a start the correction product
$P=\prod_{u\ {\rm odd}}(1+1/(3u))$ satisfies $1\le P<11/8$. In fact
$\ln P\le R/3$ and $3\ln(11/8)>6(3/19+(3/19)^3/3)>191/200$ by the
positive series for the logarithm. The exact endpoint with $j$ odd inputs
is $n3^jP/2^r$. Thus all escaping endpoints at $r$ belong to $B_{X,r}$,
whereas those at $r+1$ belong to its half-scaled bands. The two
unions are disjoint since $231/160<3/2$ and $231/160<2$. Escaping
and bounded starts can never reach the same integer. Taking the set of
escaping integers in $B_{X,r}$ proves the finite total variation bound.

### Equal weights on the phases of every bounded cycle

Fix one shortcut cycle of length $p$ and label its sites by cyclic indices,
increasing by one under $T$. Extend this phase label backwards through its
basin by subtracting the first entrance time modulo $p$. For any nontrivial
$p$th root of unity $\zeta$ put $f(n)=\zeta^{\mathrm{phase}(n)}$ on the
basin and zero elsewhere. Then $f(Tn)=\zeta f(n)$. The adjacent counted
synchronization theorem implies that $f(n+1)=f(n)$ except on a set of
natural density zero. Indeed, at any fixed horizon the failed counted
mergers form residue classes with proportion tending to zero as the horizon
increases. A successful equal-clock merger gives equality of $f$. Bounded
shifts and restriction to any fixed arithmetic progression preserve this
zero-density error. [Leen's counted synchronization input](../../../../sources/leen-2026-synchronization-rates.md)

Write $A(Y)=Y^{-1}\sum_{n\le Y}f(n)$. Pairing consecutive terms and using
$f(2n)=\zeta^{-1}f(n)$ gives $A(2Y)=\zeta^{-1}A(Y)+o(1)$.
For odd $n$, $T(3n+1)=T(n)$ gives $f(3n+1)=f(n)$. Shifting even $n$
to $n+1$ extends this equality with a zero-density exception.
Grouping triples, whose neighboring values agree off a zero-density set,
now gives $A(3Y)=A(Y)+o(1)$.
For each $\epsilon>0$, choose fixed positive integers $l,q$ with
$|\log(3^l/2^{1+pq})|<\epsilon$ by irrationality of $\log_2(3)/p$.
Iterating the two dilation identities and comparing the averages at these
nearby scales gives
\[
 |1-\zeta^{-1}|\limsup_{Y\to\infty}|A(Y)|\le2(e^\epsilon-1).
\]
The comparison uses only $|f|\le1$. Sending $\epsilon$ to zero proves the
vanishing of every nonconstant phase character. Whenever the basin has
density $b$, each extended phase therefore has density $b/p$. Differences
of initial-interval counts give the same proportions on $I_X$.

### Reaching bounded cycles by the observation time

Use Leen's corollaries *Minimum law* and *Time to the minimum* (the
fate–clock theorem at its endpoint $s=1$), both stated for all integers
$n\ge2$ and the shortcut clock: the cells $\{m(n)=s\}$ of the attained
minimum have natural densities $p_s$ with $\sum_sp_s=1$, and
$(\tau(n)-c_L\ln n)/\sqrt{\ln n}$ is tight, where $\tau(n)$ is the first
shortcut hitting time of the minimum and $c_L=2/\ln(4/3)$. All these
statements transfer to $I_X$ by differencing counts, or for a vanishing
exceptional proportion by bounding the count up to $21X/20$.
[Leen's minimum and clock input](../../../../sources/leen-2026-brownian-collatz-orbits.md)

Whether a start is bounded depends only on the forward orbit of its
attained minimum. Truncation to $s\le H$ costs asymptotically at most
$\sum_{s>H}p_s$. Consequently the escape set and each fixed cycle basin
have natural densities. The bounded minima in the truncation lead to a
finite list of cycles, with bounded delay from those minima to their
cycles. Since $(4/3)^5>4$, $5/\ln2>c_L$. The clock $k$ exceeds
$c_L\ln n$ on $I_X$ by a positive multiple of $\ln X$ for large $X$.
For fixed $H$ the probability of missing the cycle by $k$ on these
bounded cells tends to zero.

On each listed basin, a start that enters by time $k$ lies at its
extended phase plus $k$ modulo the period. Across these basins the late entrants have
upper limiting mass at most $\sum_{s>H}p_s$, since this estimate also
accounts for starts in larger minimum cells. The ideal distribution on
the sites of the listed cycles, obtained from all their basin phases,
differs by $o(1)$ in total variation from its one-step rotation, by the
character argument on the full basins. All remaining bounded basins have
upper limiting mass at most the same minimum tail. Letting $H\to\infty$
shows that the bounded-start submeasures at $k$ and $k+1$ differ by
$o(1)$ in total variation.

The escaping submeasures have disjoint supports at the two clocks and
both have mass $e_X\to e$. Their signed difference on $B_{X,k}$ is exactly
$e_X$. The bounded submeasures contribute $o(1)$ to both comparisons.
Finally a single escaping orbit visits an odd unit modulo three, all of
whose predecessors escape. Lau's positive lower density theorem makes
$e>0$ in this case. Conversely all bounded orbits give $e=0$.
[Lau's predecessor theorem](../../../../sources/lau-2026-positive-density.md)

## Certificates

The [exact checker](check_endpoint_histograms.py) reruns the reciprocal
budget and its rational comparisons, checks the diagonal clock and affine
bounds on finite positive paths, and constructs the two empirical
histograms and the signed band test directly from integer iterates. The
[receipt](check_endpoint_histograms.json) records these finite checks.

## Remarks

Weaver bounds the natural-log correction of finite simple segments above the
verified floor and studies clock phase conditional on the attained minimum.
The observable here samples the whole positive orbit at two consecutive
fixed clocks. Its decay is the remaining mathematical requirement in this
criterion. Novelty is undetermined.
[Weaver, §11](https://rstation.ai/problems/collatz/papers/175/v1)

## History

- 2026-12-14: independently reviewed (see `reviewed_by` and the review file); verdict holds, conditional
  on its four `assumes` inputs, with corrections of wording and citation only. Applied: the Statement
  now names the input behind each of its three assertions (Barina's verified range for the bound at
  every clock; Leen's minimum law, fate-clock theorem and counted synchronization theorem for the limit;
  Lau's theorem for the equivalence), as the claim already did; the third section of the proof cites
  Leen's two corollaries in the form in which they are stated, for all integers and the shortcut clock;
  Leen's constant is written `c_L` and one exponent `q`, because `mu` and `m` already denote the endpoint
  law and the attained minimum. No inequality, constant or proof step changed. Status set to `reviewed`;
  the node stays conditional on all four inputs.
