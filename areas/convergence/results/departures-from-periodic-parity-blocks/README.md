---
id: departures-from-periodic-parity-blocks
kind: result
title: Positive orbits depart from periodic parity blocks at every period length unless a block returns to its start
status: reviewed
claim: >
  For the unabsorbed positive shortcut 3x+1 map from each fixed positive integer x,
  for all sufficiently large m depending only on x, split the first dm inputs
  into m blocks of arbitrary length d. Assign each block a reference binary
  word with a common number of ones. Count indices at which the actual block
  differs or the next reference word changes. Either an assigned word is
  realized by a block returning to its own start, or the count is at least
  floor(log2 m)^2/4096. The length, common odd count and reference words can
  be chosen after seeing the orbit. There is an explicit binary sequence,
  not claimed to be the parity sequence of any integer, with at least three
  ones in every aligned block of four, for which the same count is at least
  floor(m/12) for every block length, common odd count and choice of
  reference words.
authors:
  - OpenAI Codex research sessions (GPT-6, directed by Santiago Armstrong)
created: 2026-12-13
certificates: [check_periodic_blocks.py]
evidence: [check_periodic_blocks.json]
reviewed_by:
  - by: Claude review lane (Fable 5.2; independent subagent; directed by Santiago Armstrong)
    date: 2026-12-14
    link: REVIEW-2026-12-14-claude-review-lane.md
    scope: "The whole node at commit 33e09a1: every inequality and constant re-derived (contracting case, (2), (3), the local estimate, the window count, the uniform version, the Thue-Morse remark); all hold with slack. The new source node compared with the pinned paper. The certificate run under four Python versions with and without optimisation; eight independent scripts; all 22 positive cycles of 3x+b for b = 1, 5, 7, 13, 61 fall under the first alternative. Verdict: holds with corrections of wording and metadata, applied (see History). Not checked: (1) numerically, since its regime is unreachable (derivation only); the proofs and Lean build of the source; novelty. The reviewer is not an author of this node (author: Codex, GPT-6); it was launched by the Claude lane"
tags: [shortcut, parity-words, orbit-growth, periodicity, fixed-seed]
---

# Positive orbits depart from periodic parity blocks at every period length unless a block returns to its start

## Statement

Let $T(x)=x/2$ on even positive integers and $(3x+1)/2$ on odd ones.
Continue through 1. A bit records the parity of the input. Fix $x$, take
$m,d\ge1$, and write $v_i$ for the actual length-$d$ block starting at
$x_i=T^{di}(x)$, $0\le i<m$. Choose any words $w_0,\ldots,w_{m-1}$
of length $d$ with the same number $p$ of ones. Put $w_m=w_{m-1}$.
Charge index $i$ once if $v_i\ne w_i$ or $w_{i+1}\ne w_i$, and denote
the total by $f$. Write $J=\lfloor\log_2 m\rfloor$.

There is an $m_0(x)$ such that, simultaneously for all $m\ge m_0(x)$,
all $d,p$ and all these words, either some $v_i=w_i$ with $x_{i+1}=x_i$,
or
$$
                         f\ \ge\ J^2/4096.                    \tag{1}
$$
In the first alternative the positive orbit has reached a cycle whose
period divides $d$. When $3^p<2^d$, in the absence of this alternative
one has the stronger $f\ge\sqrt m-O_x(1)$.

There is also a version uniform in the starting height. For all sufficiently
large $m$ with $\log_2(x+1)/d\le m^{2/3}$ the same alternatives hold with
$J^2/8192$ on the right, with an absolute threshold for $m$. This includes a
full surviving observation of $\lceil(\ln Y)^2\rceil$ ordinary steps from
a landing $x\le\sqrt Y$: discard a possible incomplete final shortcut,
then form $m$ complete blocks of $d$ shortcut steps. For fixed $d$,
$m$ is of order $(\ln Y)^2/d$ while $\log_2(x+1)/d=O(\ln Y/d)$.

In particular (1) holds on every nonrepeating trajectory for the *best*
periodic approximation, with the period and its phase chosen after inspection.
It counts entire spoiled blocks. It also allows a change to another reference
of the same odd count, charging one index for that change. Replacing a word by
a power groups neighboring blocks, so the bound still applies if repeated
errors are concentrated in bursts. For example, it applies to the word 1110
and to switching among its four rotations. A clean 1110 block acts by
$x\mapsto(27x+19)/16$.

## Proof

All logarithms in this proof are base two. For a word $v$ let $q(v)$ count
its ones and write its affine action as $(3^{q(v)}u+c_v)/B$, $B=2^d$.
Composing the two branches shows $0\le c_v\le3^d-2^d$ by comparison at
$u=0$ with the all-odd word. Every actual shortcut satisfies
$T(u)+1\le(3/2)(u+1)$. Set $a=3^p$. Equality $a=B$ is impossible.

### Clean runs and small drift

Throughout a run of $\ell$ uncharged blocks the reference is constant, say
$w$. The integer $u_i=(a-B)x_i+c_w$ satisfies $B^\ell u_{i+\ell}=a^\ell u_i$
with the same $c_w$ at both ends. Since $a$ is odd, $B^\ell$ divides $u_i$.
If $u_i=0$, the first block returns to its starting point.

If $a<B$, one clean block takes its input toward $c_w/(B-a)\le3^d$,
so $\max(x_i+1,3^d+1)$ never increases at a clean block. At a charged
block it grows at most by $(3/2)^d$. Therefore each clean run without
a return has length at most $\log|u_i|/d\le C_x+f$ (because
$|u_i|<2^d\max(x_i+1,3^d+1)$ and $\log(3^d+1)\le2d$), with for example
$C_x=5+\log(x+1)/d$ (we retain the shorter notation). There are at most $f+1$ runs. The inequality
$m\le f+(f+1)(C_x+f)$ gives the square-root claim.

Suppose $a>B$ and put $\delta=\log(a/B)/d$, so $0<\delta<0.6$.
Now set $u_i=(a-B)x_i+c_{w_i}$ even at switches. The coefficient and
intercept are positive integers, so $x_i+1\le u_i\le3^d(x_i+1)$.
An uncharged block multiplies $u_i$ by $a/B$, while at every other
block $u_{i+1}\le 5^d u_i$, by the upper height bound above. Consequently
$$
   \log(x_i+1)/d\le \log u_i/d\le C_x+\delta i+3f .          \tag{2}
$$
The divisibility at the start of a clean run now gives
$m\le f+(f+1)(C_x+\delta m+3f)$. In seeking (1) we may assume $f<J^2$.
For $m$ sufficiently large in $x$ it follows that
$$
                        \delta>1/[4(J^2+1)].                  \tag{3}
$$
Indeed the reverse inequality would bound $m$ by $m/4+O_x(J^4)$.

### A local estimate for expanding words

Use any consecutive window of $N=2^L$ blocks and let $y$ be its initial
state. Count charges as in the full sequence, retaining the reference at
the right endpoint. Let $H$ be the least power of two at least
$\max(64,8/\delta)$. We prove that the window has more than $L/32$
charges if
$$
        L\ge\max(512,64(1+\log H)),\qquad
        \log(y+1)\le dN/(64H).                                \tag{4}
$$
We adapt the simultaneous grid and collision argument of
[Banthia, Sections 2–5](../../../../sources/banthia-2026-growth-of-individual-orbits.md).
No statement of that source is used: its method is adapted and every step
is proved here.
In the mixed-word case the errors can have either sign and the
multiplicative gain per step can be arbitrarily close to one.

Suppose there are $F\le L/32$ charges; number blocks from zero in the window.
There is a $1\le q\le128^F$ such that $64Hqj/N$ is within $1/128$ of an
integer at every charged index $j$. This follows by placing the first
$128^F+1$ multiples of the vector $(64Hj/N)_j$ in boxes of side $1/128$
modulo one. For $F=0$ take $q=1$. Put
$$
    G=64Hq=Hn,\qquad r=\lfloor N/(64G)\rfloor,\qquad M=64r,\quad s=63r .
$$
By (4), $G^2\le2^{L-18}$, $r\ge1024G$, $r\ge L$, $64\le n\le2^r$.
Since $M\le N/G<M+64$, every charged index lies within
$(M+64)/128+64G<r$ of a multiple of $M$ (the multiplier is between 0 and
$G$). Every full interval of $M$ blocks starting at $s+iM$ used below
has its charges confined to its first $2r$ blocks.

Let $q_i=q(v_i)$ and $k_i=dF+pi-\sum_{j<i}q_j$, so $0\le k_i\le2dF$
since $q_j=p$ off the charged indices. With $z_i=3^{k_i}u_i$,
$$
 Bz_{i+1}=az_i+3^{k_{i+1}}
 \big[(a-B)c_{v_i}+B c_{w_{i+1}}-3^{q_i}c_{w_i}\big].        \tag{5}
$$
The bracket vanishes at each uncharged index. Its absolute value is at
most $3\cdot3^{2d}$, hence the absolute one-block error in (5) is at most
$2^{5dr}$ using $F\le L/32\le r/32$. Positivity of the native affine
intercepts gives the other essential estimate:
$$
        z_i\ge 3^{dF}(a-B)y(a/B)^i\ge(a/B)^i .                \tag{6}
$$

Write $Z_j=z_{s+jM}$, $A=a^M$, $Q=B^M$, and $D=a^{62r}$.
Over a full interval (5) reads $Q Z_{j+1}=A Z_j+D h_j$, with
$|h_j|\le U=2^{9dr}$: the first $2r$ steps accumulate at most
$2^{5dr}(a^{2r}-B^{2r})/(a-B)\le2^{5dr}a^{2r}$, and the final
$62r$ steps are clean. In particular $D$ is odd. Put $K=2^{11dr}$;
then $DU/(A-Q)\le K$, since $A/Q=2^{\delta dM}\ge2$ and $D\le A$
(here $\delta dM=64\delta dr\ge512r/H$, with $\delta\ge8/H$ and $r\ge1024G\ge65536H$).

Take $n$ digits $0\le e_i<R=2^{48dr}$ and form
$$
    X_t(e)=\sum_{i=0}^{n-1}e_i Z_{t+i},\qquad
    P(e)=\sum_{i=0}^{n-1}e_i A^i Q^{n-1-i}.
$$
If two $X_t$ coincide, then $Q$ divides the difference of their weighted
error sums $\sum_i e_i h_{t+i}$, by the recurrence and oddness of $D$.
The difference has absolute value $<2nRU<Q=2^{64dr}$. It is therefore zero
and the collision persists at $t+1$. All required $Z_j$ lie inside the
window, since $t+n-1<G$ for $t=Hn/2$ and $s+(G-1)M<GM\le N$.

Iterating the signed recurrence gives
$|Q^{n-1}X_t(e)-P(e)Z_t|\le K P(e)$:
each term at distance $i$ differs from $(A/Q)^i Z_t$ by at most
$K((A/Q)^i-1)$. Distinct digits give distinct integers $P$ by successively
reducing modulo $Q$, removing the last digit and dividing by $Q$.
At $t=Hn/2$, (6) gives $Z_t\ge2^{256drn}$, since $\delta H\ge8$.
This exceeds $2KnRA^n$, an upper bound for $2K\max P$, as
$A\le2^{102dr}$ and $n\ge64$. The intervals around the different
$P Z_t$ are disjoint. The $R^n$ values $X_0$ must all have been distinct.

This is impossible. At the first $n$ grid dates the index is less than
$nM$ and $N<Hn(64r+64)$. By (4), the true shortcut height bound and
$k_i\le2dF$, each of the corresponding $z_i$ is at most
$3^{2dF}3^d(y+1)(3/2)^{dnM}$. Hence
$0\le X_0<nR\,3^{2dF+d}(y+1)(3/2)^{dnM}\le2^{(53+41n)dr}<R^n-1$.
Here $\log(3/2)<0.6$ and $n\ge64$. This proves the local estimate.

### Returning to the full prefix

By (3) we have $H=O(J^2)$ with an absolute constant, and always
$H\delta<40$. Take windows beginning at block $2^k$ of length $2^{k+13}$
for $k=\lceil J/2\rceil,\lceil J/2\rceil+14,\ldots,J-14$ (stop before
exceeding $J-14$). They are disjoint and contained in the first $m$ blocks.
For all sufficiently large $J$ depending only on $x$, $L=k+13$
satisfies (4)'s first condition uniformly. Equation (2) and $f<J^2$
give the second: $H(C_x+3J^2)\le 2^k$ for large $J$, whence
$H\log(x_{2^k}+1)/d\le41\cdot2^k<2^{k+13}/64$.
There are at least $J/40$ such windows, each with more than $J/64$
charges. This proves (1).

For the height-uniform assertion, $C_x\le5+m^{2/3}$.
In the contracting case $f<J^2$ would force
$m\le J^2+(J^2+1)(5+m^{2/3}+J^2)=o(m)$. In the expanding case
the same argument for (3) works since $J^2m^{2/3}=o(m)$.
Start the windows at $k=\lceil 3J/4\rceil$ instead. Then
$H(C_x+3J^2)=O(J^2m^{2/3}+J^4)=o(2^{3J/4})$. There are at least $J/80$
windows and each contributes more than $J/64$ charges. This proves the
claimed uniform bound.

## Certificates

The [integer check](check_periodic_blocks.py) verifies the affine errors,
clean-run divisibility, cycle exceptions and a finite part of the symbolic
construction below. Its [receipt](check_periodic_blocks.json) records the
ranges. The uniform and asymptotic statements follow from the proof.

## Remarks

**Why the template test leaves the growth rate open.** Let $t_n$ be the
parity of the number of ones in the binary expansion of $n$. Set positions
$4n,4n+1,4n+2$ of an infinite binary word to 1, and position $4n+3$ to
$t_n$. Every four aligned positions have at least three ones, so the
product of their shortcut slopes is at least $27/16$. Yet no nonempty
word occurs twelve times consecutively anywhere. To see this, $t$ has
no cube (three copies): a shortest cube of even period yields a cube of
half that period on the even indices since $t_{2n}=t_n$. For odd period
$p$, the first $p$ adjacent pairs cannot all alternate since the letters
$p$ apart agree. An equal pair would recur $p$ places later, impossible
since $t_{2n+1}=1-t_{2n}$. In the interleaved word, twelve all-one copies
give twelve consecutive ones, forcing three successive ones in $t$. If
a repeated word contains zero, its period is divisible by four since
every zero has index $3$ modulo four. Reading those positions in just
three copies gives a cube in $t$. Thus even adaptive references have
$f\ge\lfloor m/12\rfloor$ because twelve consecutive uncharged blocks
would be identical. This example asserts no positive integer with that
infinite itinerary. Both the squared-log bound and this linear mismatch bound can coexist with
exponential symbolic growth.

[Earlier work on periodic dictionaries](../../../../sources/lyapunov-weaver-2026-periodic-dictionary-complexity.md)
allows changes of phase and dictionary words of different budgets and
measures the number of pieces. Our references have a common length and
odd count, and we count contaminated blocks. Global novelty is
undetermined. The [fixed-seed clock problem](../sparse-edits-realize-the-post-descent-clock-bound/README.md)
still requires control of parity excess on a genuine trajectory.

## History

- 2026-12-14: independently reviewed (see `reviewed_by` and the review file); verdict holds with
  corrections of wording and metadata only. Applied: the title and heading now carry the alternative
  "unless a block returns to its start" (the old title, read as a sentence, was false for an orbit that
  enters a cycle); the claim says "positive integer" and its last sentence now states the existence of
  one explicit binary sequence with the linear bound instead of a universal statement, which was false
  (the periodic sequence `1110` repeated has count 0); `assumes` no longer lists Banthia's paper, because
  no statement of it is used (the method is adapted and proved here; the source is still linked from the
  proof); two terse steps of the proof carry their one-line justification. Not applied: the remark that
  `q`, `k` and `p` each denote two things and that three words are used without definition. No
  inequality or constant changed. Status set to `reviewed`.
