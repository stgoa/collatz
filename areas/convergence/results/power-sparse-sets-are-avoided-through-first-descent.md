---
id: power-sparse-sets-are-avoided-through-first-descent
kind: result
title: Power-sparse sets are avoided throughout the descent to a lower cutoff
status: written
claim: >
  For the positive shortcut map, count either failure of first passage to [1,R]
  or a visit before that passage to any set with counting function at most
  K u^(1-alpha), alpha>0. Weaver's landing-set estimate bounds the probability
  by a negative power of R on every uniform integer octave [X,2X), X≥2R.
  A separate argument using Tao's corrected first-passage and fine-scale mixing
  theorems gives a negative power of log R on reciprocal power windows, with
  no input from the 2026 first-passage literature. Both estimates include
  visits at intermediate even states.
authors:
  - OpenAI Codex research sessions (GPT-6, directed by Santiago Armstrong)
created: 2026-12-08
assumes: [tao-2019-almost-all, weaver-2026-first-landing-power-bounds]
tags: [convergence, first-passage, sparse-sets, shortcut]
---

# Power-sparse sets are avoided throughout the descent to a lower cutoff

## Statement

Let $T(n)=n/2$ at even $n$ and $T(n)=(3n+1)/2$ at odd $n$. For a set
$A$ of positive integers suppose $|A\cap[1,u]|\le K u^{1-\alpha}$
for every $u\ge1$, where $0<\alpha\le1$. Let $\tau_R$ be the first
shortcut clock with $T^j n\le R$, including time zero. Count as an exception
either $\tau_R=\infty$ or $T^j n\in A$ for some $0\le j<\tau_R$.
This tests every actual state and includes the source. No independence of
successive landings is assumed. The estimates are uniform over $A$ at
fixed $K,\alpha$, so the set can also be chosen separately at each scale.

* **Ordinary counts.** For integers $X\ge2R\ge4$, the exceptional fraction
  of $[X,2X)$ is $O_{K,\alpha}(R^{-\delta})$. One admissible choice is
  $\delta=\min(\alpha/1000,g/4)$, where
  $g=1-H_2(\log_3 2)+1/351$. This uses Theorem 1 of Weaver's 2026
  research preprint, whose constants are ineffective.
* **Reciprocal counts.** Put $\gamma=1.001$. For $X\ge2R\ge4$, sample
  the integers in $[X,X^\gamma]$ with weights $1/n$. For all sufficiently
  large $R$ the exceptional probability is
  $O_{K,\alpha}((\log R)^{-c})$ for an absolute $c>0$ from Tao's corrected
  Proposition 1.11. This conclusion uses only Tao's results and the
  elementary estimates below. It also holds for odd sources with their
  relative reciprocal weights.

The same bounds apply if a visit at an ordinary Collatz step also counts.
To see this, apply the shortcut assertion to the set
$A'=A\cup\{x\text{ odd}:3x+1\in A\}$. Its counting function
has the same power bound with a changed constant because $x\mapsto3x+1$
is injective. An ordinary step omitted by the shortcut clock rises from
an odd $x$ to $3x+1$, so it cannot be the first crossing from above $R$.

## Proof

### Ordinary octaves

At scale $H$, start uniformly in $(H/2,H]$. Put
$j=\lfloor(\alpha/8)\log_2 H\rfloor$. Call a start bad if its endpoint
at $j$ exceeds $H/4$, or if any of its first $j+1$ states belongs to $A$.
This deliberate overcount makes the local test independent of subsequent
thresholds. The same bound holds for an initial octave $[H/2,H)$.

On a fixed binary parity word of length $i$, $T^i$ is injective and
$T^i(n)\le(H+1)(3/2)^i$. The number supplying a sparse hit is at most
\[
  K\sum_{i=0}^j 2^i[(H+1)(3/2)^i]^{1-\alpha}\ll_{K,\alpha}H^{1-\alpha/2}.
\]
Every binary $j$-word is one residue modulo $2^j$, so its law is within
$O(2^j/H)$ in total variation of fair bits. With $o\le0.6j$ odd
departures the endpoint is at most $3^{0.6j}H/2^j+(3/2)^j<H/4$ for
sufficiently large $H$. The fair binomial upper tail is at most
$\exp(-0.02j)$. In particular the set $D_H$ of bad starts in the
shell has cardinality $O_{K,\alpha}(H^{1-\alpha/400})$.

Weaver's Theorem 1, equation (2) and the following octave statement,
give for a uniform odd source octave with lower endpoint at least $H$
the bound
\[
 C\exp(C\sqrt{\log H})(|D|/H+H^{-g})
 \tag{1}
\]
for a first physical landing in $D\subset(H/2,H]$, or for nonentry
with $D$ empty. Indeed odd part sends this shell bijectively to the odd
integers at most $H$. Beginning above $H$, every first physical landing
comes from an even halving, and its odd part is the first odd landing.
Starting exactly at $H$ satisfies the same correspondence for an odd source.
[Weaver, Theorem 1 and Section 3](https://rstation.ai/problems/collatz/papers/102)

Here (1), with a larger absolute constant, also holds for **all** sources
in $[X,2X)$, $X\ge H$. A crossing on the initial chain of halvings has
at most one source in the octave per specified landing, at cost $|D|/X$.
For the remaining sources write $n=2^v m$ with odd $m>H$.
The odd octaves with $X/2^v\ge H$ contribute (1) with weights
$O(2^{-v})$. The only straddling octave contributes at most a constant
times $(H/X)$ times the corresponding bound on the odd octave $[H,2H)$.
Endpoint roundings can also be absorbed by $O((1+\log X)/X)$ if needed,
which is $O((1+\log H)/H)$ for $X\ge H\ge3$.

Take thresholds $R,2R,4R,\ldots,H_*$ where $X/2<H_*\le X$.
Use the raw local test at $H=2X$ for the initial source. A good start
has reached at most $X/2$ and so crosses $H_*$ within the tested segment.
At each later threshold $H>R$, the first physical landing lies in
$(H/2,H]$. A landing outside $D_H$ crosses $H/2$ before any visit to
$A$. Apply (1) from the original source octave to each $D_H$. The
initial raw error and the resulting geometric sum over $H\ge R$
are $O_{K,\alpha}(R^{-\delta})$. The same union also accounts for
failure to reach the final threshold.

### A local estimate from Tao's fine-scale mixing

For the reciprocal conclusion a single fresh *odd* octave $[M,2M)$
first reaches an odd integer at most $M^{.99}$ while avoiding $A$ at
all preceding shortcut clocks, except on a fraction
$O_{K,\alpha,B}((\log M)^{-B})$ for every fixed $B>0$.
The small power loss allowed by $\alpha$ is essential in the proof.

Write $h=\log_2 M$, $k=\lfloor .05h\rfloor$ and
$\eta=\min(.001,\alpha/100)$. On the odd map let $u_0=n$ and write
$2^{a_s}u_s=3u_{s-1}+1$, $D_s=a_1+\cdots+a_s$. The first $k$
exponents may be coupled to iid digits with law $\Pr(a_i=d)=2^{-d}$,
$d\ge1$, with $O(M^{-c_0})$ failure. Indeed each word of sum $D$ fixes
one odd residue modulo $2^{D+1}$. The odd residues at precision
$\lfloor h/2\rfloor$ are within $O(M^{-1/2})$ of uniform; overflow
$D_k+1>\lfloor h/2\rfloor$ has exponentially small model probability.
Geometric exponential moments and a union bound also give, outside
$O_\eta(M^{-c_\eta})$ mass, $|D_s-2s|\le\eta h$ for every $s\le k$.
For example $\log\mathbb E e^{t(a_i-2)}=O(t^2)$ near zero, so a
fixed sufficiently small multiple of $\eta$ works in both Chernoff
bounds uniformly in $s\le .05h$. On these words $a_s\le2+2\eta h$.

Let $p_s$ be the model residue law of $u_s\bmod 3^s$. The first $s$
digits alone fix that residue by iterating the affine equation.
For $m=\lfloor\log_3(M^\eta)\rfloor$ and $s\ge m$, Tao's Proposition
1.14 bounds the $L^1$ distance from $p_s$ to its level-$m$ average
by $O_B(m^{-B})$. The averaged density per residue is at most $3^{m-s}$.
Consequently residues with $p_s(r)>2M^\eta3^{-s}$ have total model mass
$O_B(m^{-B})$. For $s<m$ that inequality is impossible. The coupling
transfers this estimate to the actual source. A union over $s\le k$ costs
one logarithm, which can be absorbed by taking the input $B$ larger.
[Tao, Propositions 1.9 and 1.14, equations (1.21)–(1.27)](https://arxiv.org/html/1909.03562v7)

Put $V_s=M(3/4)^s\ge M^{.97}$. For a specified retained odd endpoint
$u_s$, each exponent word gives at most one source. Its model weight
is $2^{-D_s}\ge 4^{-s}M^{-\eta}$. Summing over words with the required
residue gives the following bound on the fraction of actual sources at
that endpoint with retained words:
\[
 \frac{C}{M}4^s M^\eta p_s(u_s\bmod3^s)
 \le \frac{C M^{2\eta}}{V_s}.
 \tag{2}
\]
This step does not require the residue and $D_s$ to be independent.
The true affine formula gives $u_s\le2M^\eta V_s+3^s\ll M^\eta V_s$.
Every physical state after the departure from $u_{s-1}$ through arrival
at $u_s$ equals $2^b u_s$, $0\le b<a_s$. All such numbers are
$O(M^{3\eta}V_s)$. Thus a sparse hit in that segment allows at most
$O_K((1+h)(M^{3\eta}V_s)^{1-\alpha})$ endpoints. Multiplying by
(2) and summing $s\le k$ costs
$O_K((1+h)^2M^{5\eta-.97\alpha})$. The initial site contributes
$O_K(M^{-\alpha})$. At $s=k$ the retained endpoint is below $M^{.99}$,
since $1+.001+.05\log_2(3/4)<.99$. This proves the local estimate.

### Transfer through the full descent on logarithmic windows

Write $N_z$ for the odd reciprocal source on $[z,z^\gamma]$. Write
$P_z$ for the first odd passage at or below $z$, using an absorbing
failure symbol. Descending passage maps then compose exactly. Tao's
corrected Proposition 1.11 gives, for $\nu_z=\mathcal L(P_z N_{z^\gamma})$,
\[
 d_{\rm TV}((P_z)_*\nu_{z^\gamma},\nu_z)\ll(\log z)^{-c}.
 \tag{3}
\]
Tao uses the value 1 for failure, but his separate nonentry estimates
in (1.19) allow the failure symbol to be restored at cost $O(z^{-c'})$.
[Tao, Proposition 1.11, equations (1.18)–(1.20)](https://arxiv.org/html/1909.03562v7)

Use the descending grid $z_i=X^{\gamma^{-i}}$, $i\ge1$, stopping at
the first $z_i\le R$. The first entrance from $N_X$ has law $\nu_{z_1}$.
By (3), contraction of total variation and geometric summation, the
law at each $z_i$ differs from $\nu_{z_i}$ by
$O((\log z_i)^{-c})$. For a given entrance label, failure to reach the
next lower grid point or a sparse visit before it is an ordinary
zero-one test of its deterministic continuation. Under $\nu_z$ its
probability is bounded by the fresh-source probability of a failure
or sparse visit on the entire path from $N_{z^\gamma}$ through the
first odd entry at $z^{1/\gamma}$. This domination also holds at the
failure symbol. That fresh source lies in $[z^\gamma,z^{\gamma^2}]$,
and $.99\gamma^2<1/\gamma$. The local octave bound therefore applies.
To average it, cover the reciprocal interval by adjacent complete
octaves including at most two end octaves. Their combined reciprocal
weight is $O(1)$ times that of the source interval, and each complete
octave has comparable uniform and reciprocal weights. The initial
segment from $N_X$ to $z_1$ has the same local bound. Sum once more
on the grid, whose last point exceeds or equals $R^{1/\gamma}$.
This gives $O_{K,\alpha}((\log R)^{-c})$ for the entire route to an
odd value at most $R$, which includes the route to the first physical
crossing.

For all integer reciprocal sources, initial halvings from a raw octave
$[M,2M)$ visit $A$ on $O_K((1+\log M)M^{1-\alpha})$ starts, by summing
$|A\cap[1,2M/2^v]|$ over $v$. Values with
$v_2(n)>.01\log_2 X$ have negligible reciprocal mass on the broad window
(sum the dyadic weights on complete octaves). For each smaller $v$,
the odd source after removing $2^v$ is reciprocal on
$[Y,X^\gamma/2^v]$, $Y=X/2^v\ge X^{.99}$. Two successive full windows
$[Y,Y^\gamma]$, $[Y^\gamma,Y^{\gamma^2}]$ cover it with comparable
total reciprocal weight, uniformly in $v$. If the lower endpoint of a
covering window is below $R$, either the window is below $R$ or the
local estimate alone suffices since $.99\gamma<1$. Otherwise use the
odd grid proof, which works for any lower endpoint $>R$. Weight these
bounds by the probabilities of the initial valuations.

## Remarks

For $0<\varepsilon<1$ let $\operatorname{sf}(z)$ denote the unique
squarefree integer with $z/\operatorname{sf}(z)$ a square. The set
$A_\varepsilon=\{z:\operatorname{sf}(z)<z^{1-\varepsilon}\}$ has
counting function $O_\varepsilon(u^{1-\varepsilon/2})$. Indeed a member
in $(V,2V]$ has a square divisor $m^2$ with $m>V^{\varepsilon/2}$,
and summing $2V/m^2$ and then summing dyadic blocks gives the bound.
The two theorems consequently enforce
$\operatorname{sf}(T^j n)\ge(T^j n)^{1-\varepsilon}$ simultaneously at
every site before entry at $R$, outside the respective error probabilities.
This conclusion about the square factors along the descent uses no
conjectural height estimate. In particular, for fixed $\delta>0$ choose
$0<\varepsilon<\delta/(1+\delta)$. At every sufficiently large odd
site $x$ retaining this property,
$\operatorname{rad}(3x(3x+1))^{1+\delta}\ge x^{(1-\varepsilon)(1+\delta)}>3x+1$.
Thus the one-step abc inequality for the triple $(3x,1,3x+1)$ already holds
with constant 1 throughout this portion of the descent. This observation
applies inside any basin occupying a fixed positive fraction of the octave,
with the exceptional probability divided by that fraction. It leaves open
applications linking different steps of the same trajectory.

The largest visited member of $A$ up to and including the first attained
global minimum is tight in each sampling regime as the source scale tends
to infinity. Fix a large auxiliary cutoff $R$. The two main bounds control
the segment before its first entrance. Over the finitely many possible
entrances $a\le R$, the finite paths to their own first global minima
have a finite largest value, even if a later trajectory diverges.
Taking a mark-height threshold above this largest value, then increasing
$R$, proves tightness. This argument supplies no rate in the mark height.

Weaver's Theorem 1 prices the first landing in a prescribed subset.
The local test above also counts visits during a later rise before the
next lower threshold. Shaik's Section 4 estimates first-passage
preimages and is a precursor of this use of a shell. Weaver's
*Microscopic occupation from smooth Syracuse passage laws* concerns odd
unit counts in a fixed number of logarithmic bands and takes the
source-size limit first. The notebook's fixed-thin-set descent theorem
bounds how long a path can stay wholly inside a thin set. A search for
an earlier statement of the present arbitrary sparse-set hitting bound
on all source scales found no exact match. Both results here concern
$3x+1$; neither external transport estimate is assumed for additive
control maps. [Shaik, Section 4](https://shaikidris.github.io/polylog/paper/)
· [Weaver, paper 18, Sections 1–3](https://rstation.ai/problems/collatz/papers/18)
