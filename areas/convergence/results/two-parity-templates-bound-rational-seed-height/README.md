---
id: two-parity-templates-bound-rational-seed-height
kind: result
title: Two parity templates bound the height of a rational seed
status: reviewed
claim: >
  In 512 consecutive equal-length p-bit blocks from two distinct templates
  with the same odd count in arbitrary order, even after fewer than p steps
  of alignment, some state repeats or (2^16/3^10)^p ≤ 2^48(d+1)^2 H(x).
  The map is unabsorbed shortcut 3x+d with positive odd d. The seed x is
  rational with odd denominator and H(x) is its reduced rational height.
  In particular any nonrepeating N-block segment of generalized Thue–Morse
  order, with arbitrary phase and repeat-or-swap directive, satisfies
  p(N−513) log(2^16/3^10) ≤ 1026 log(2^48(d+1)^2 H(x)). Sharper explicit
  estimates for classical Thue–Morse factors also cover repeating orbits.
authors:
  - OpenAI Codex research sessions (GPT-6, directed by Santiago Armstrong)
created: 2026-12-13
certificates: [check_automatic_prefix.py]
evidence: [check_automatic_prefix.json]
reviewed_by:
  - by: Claude review lane (Fable 5.2; independent subagent; directed by Santiago Armstrong)
    date: 2026-12-14
    link: REVIEW-2026-12-14-claude-review-lane.md
    scope: "The whole node at commit 52dd60b: (7), (8), (1), (5), lemma (6) and both corollaries, constants included; the claim against the proof (unabsorbed shortcut 3x+d, shortcut clock, rational seeds with odd denominator, the repeat alternative on (7) and (8), nothing asymptotic, no external input); the certificate, with seven mutated copies all failing; eight independent scripts confirming each proof step (exact valuations, numerator bounds, all 2^15 initial sign patterns) and (1), (5) on 4,686 and 144 sample cylinders; controls on 251 actual cycle points of 3x+5, 7, 13, 61 and of negative 3x+1 cycles (the bound of (7) alone fails on 58 of them and the repeat alternative holds on all) and on 544 rational cycles with Thue-Morse words. Verdict: holds with corrections of wording, applied (see History). Not checked: the links under 'Relation to earlier work' and novelty (no proof step uses them); the conclusions of (7) and (8) themselves, which are non-trivial only for p >= 333 and out of numerical reach; no Lean. The reviewer is not an author of this node (author: Codex, GPT-6); it was launched by the Claude lane"
tags: [shortcut, parity-words, orbit-growth, fixed-seed, thue-morse, two-adic]
---

# Two parity templates bound the height of a rational seed

## Statement

Fix a positive odd integer $d$. On rational numbers with odd denominator,
use $T_d(x)=x/2$ when $x$ is even and $T_d(x)=(3x+d)/2$ when it is odd.
Parity is reduction modulo two, and both branches again give a rational
with odd denominator. The iterates continue through cycles. For a reduced
fraction $z=u/v$, $v>0$, write $H(z)=\max(|u|,v)$.
The Thue–Morse sign $t_i=(-1)^{s_2(i)}$ uses the binary digit sum.
A positive sign selects $U$, a negative sign $V$. Either naming order is allowed.

The general bound concerns **any order** of two distinct $p$-bit words
with equal odd count. Even if fewer than $p$ initial shortcut steps are
discarded for alignment, seeing 512 such consecutive blocks forces a
repeated state or
$$
        (2^{16}/3^{10})^p\le 2^{48}(d+1)^2 H(x).
$$
This charges the width of the blocks. A separate estimate below charges
the total length when the ordering has structure across scales.
In particular (8) covers every phase of generalized Thue–Morse order
with arbitrary repeat-or-swap choices at every binary level. The
template words, order and alignment may all be selected after inspection.

Let $U,V$ be distinct words of $p\ge1$ shortcut input parities, each
containing $s$ odd bits. If $x$ follows their prescribed order for $N$
complete words, then, in natural logarithms,
$$
  \frac{p(N-35)}4\log(4/3)\ \le\ \log\big(5(d+1)H(x)\big).          \tag{1}
$$
The bound holds simultaneously for all words, lengths and $N\ge1$.
For ordinary positive $x$, $H(x)=x$.

If $u,v$ are arbitrary nonempty binary words with $uv\ne vu$, put
$U=uv$, $V=vu$ and $p=|u|+|v|$. The identities $t_{2i}=t_i$ and
$t_{2i+1}=-t_i$ pair the first $2N$ prescribed $u,v$ words into the
first $N$ prescribed $U,V$ words. Thus (1) applies, including when $u,v$
have unequal lengths or contain unequal numbers of odd inputs.

For any starting sign $t_j$, $j\ge0$, and $N$ consecutive matched blocks,
let $\eta=\log(256/243)/22$. Uniformly even when $j,U,V$ are chosen after
observing the orbit, one has
$$
                p\eta(N-1400)\le\log(32(d+1)^2 H(x)).           \tag{5}
$$
Here $U,V$ have common length $p$ and common odd count. In particular
a fixed positive integer can follow at most $O(p+\log(x+1))$ shortcut
bits of any such factor for $d=1$, with absolute implied constant.
For unequal noncommuting motifs starting at an arbitrary phase, drop
at most one initial motif before pairing; (5) then applies at the
resulting seed with the adjusted height there.

## Proof

**The affine prefix.** Set $B=2^p$, $A=3^s$, $M=3^p$ and
$J=\max(A,B)$. A word $W$ acts on its parity cylinder by
$x\mapsto(Ax+d c_W)/B$. Its constant $c_W$ is computed for $d=1$,
starting from zero. Appending an even bit leaves the constant unchanged.
Appending an odd bit at position $j$ changes it to $3c_W+2^j$.
By induction $0\le c_W\le3^p-2^p<M$. Distinct equal-weight words
have distinct constants. Indeed for $d=1$ the necessary congruence
$Ax+c_W=0\pmod B$ selects one residue class modulo $2^p$.
To see it is the word's full cylinder, start with the unique class at
length zero. For a length-$j$ word, replacing $x$ by $x+2^j$ changes
the endpoint by the odd integer $3^{s_j}$, so precisely one of its two
lifts produces each next bit. This proves the assertion by induction.
The same lifting proof works for every odd $d$.

Write $c_i=a+b t_i$ for the two actual additive constants $d c_U,d c_V$,
so that $2a=d(c_U+c_V)=S$ and $2b=d(c_U-c_V)=D\ne0$. Put $q=B/A$.
Let $|\cdot|_2$ be the 2-adic norm, $|2|_2=1/2$. Since $A$ is odd,
$|q|_2=B^{-1}$. The series $F(z)=\sum_{i\ge0}t_i z^i$ converges at $q$.
For the normalized rational starting value
$$
 r=-\frac A b\left(x+\frac a{A-B}\right)
   =-\frac{A(2(A-B)x+S)}{(A-B)D},
$$
directly clearing the denominator of $x$ gives
$$
                        H(r)\le 2(d+1)M^2 H(x).                 \tag{2}
$$
Here $A,B\le M$, $|A-B|\le M$, $|S|\le2dM$ and $|D|\le dM$.
The powers $A,B$ are distinct.

If $x_N=T_d^{pN}(x)$, iterating $Bx_{i+1}=Ax_i+c_i$ gives
$$
 x+\frac1A\sum_{i<N} c_i q^i=q^N x_N.
$$
All $c_i$ are 2-adic integers, as is $x_N$. Appending the tail of the
series changes the left side by a number of norm at most $B^{-N}$.
Summing the constant part of the infinite series and using the definition
of $r$ gives
$$
 |r-F(q)|_2\le |2A/D|_2 B^{-N} \le M B^{-N}< B^{2-N}.           \tag{3}
$$
The middle bound is uniform in $d$ because $d$ is odd and the nonzero
integer $c_U-c_V$ has ordinary absolute value less than $M$.

### Arbitrary order of two blocks

We prove a more general estimate with a different size parameter. Suppose
the orbit starts at $x$, takes $0\le h<p$ initial shortcut steps, and then
realizes 512 consecutive length-$p$ blocks in any order from $U,V$,
where the two distinct words have the same odd count. Put
$\gamma=\log(2^{16}/3^{10})>0$. Either two states repeat in the observed
trajectory or
$$
                 \gamma p\le\log(2^{48}(d+1)^2H(x)).           \tag{7}
$$
The remaining order may be chosen freely. For $p<48$ the right side is
already sufficient since $1<2^{16}/3^{10}<2$.

For $p\ge48$, write $y=T_d^h(x)$ and represent the two choices by signs.
Extend the observed 512 signs arbitrarily to an infinite sign sequence
$g_0,g_1,\ldots$, and write $G(z)=\sum g_i z^i$. Equations (2)–(3)
used just the affine prefix, so $H(R)\le2(d+1)M^2H(y)$ and
$|R-G(q)|_2<B^{-510}$ for the rational normalized value $R$ at $y$.
We need an integer polynomial $P(z,Y)=C(z)+E(z)Y$ with $\deg C,\deg E\le7$
which annuls the first fifteen coefficients of $C+EG$. This is a
homogeneous system of 15 equations in 16 unknowns, with entries $0,\pm1$.
Take independent rows and an invertible minor of full row rank $a$,
adjoin one further column, and use the signed maximal minors of the
resulting $a$-by-$(a+1)$ matrix. Extending by zeros gives a nonzero
solution with coefficients at most $a!\le15!$ in absolute value.
Here $E\ne0$ since $C$ alone could not vanish through degree 14.

If the first nonzero coefficient has index $15\le m\le508$, its
absolute value is at most $8\cdot15!<2^{44}$. Since $p\ge48$, evaluating
at $q$ makes this term strictly larger in 2-adic norm than all later
terms. Substituting $R$ for $G(q)$ preserves the norm: the perturbation
has norm $<B^{-510}<2^{-44}B^{-m}$. Thus $P(q,R)$ has a nonzero
numerator divisible by $B^m$ in lowest terms. Its absolute size is at
most $16(15!)H(R)J^7<2^{45}H(R)J^7$. The aligned state
$y=T_d^h(x)$ satisfies $H(y)\le(d+1)(3/2)^hH(x)\le(d+1)(3/2)^pH(x)$,
because every step obeys $|T_d(z)|+d\le(3/2)(|z|+d)$ and every iterate has
a denominator dividing the original odd denominator. Using $m\ge15$, $M=3^p$ and
$J\le3^p$, the quotient of $B^{15}$ by $J^7 M^2(3/2)^p$ is at least
$(2^{16}/3^{10})^p$, proving (7).

In the remaining case $C+EG$ vanishes through degree 508. If $b\le7$
is the least index of a nonzero coefficient of $E$, the coefficient at
$n+b$ determines $g_n$ from the previous seven signs for $8\le n\le501$.
Among the 129 seven-sign histories just before positions 8 through 136,
two agree, at $i<j$. Put $e=j-i\le128$. The deterministic recurrence
forces agreement at distance $e$ from $i$ through index 501, as long
as both indices are in this range. The sign word therefore contains
$e\lfloor(502-i)/e\rfloor\ge503-j\ge367$ consecutive positions in
complete copies of one word of $e$ signs. These lift to complete copies
of a parity word $W$ of length $ep$, starting at the state $z$ after
$h+ip<136p$ shortcut steps.

If $k$ copies occur, then $2^{epk}$ divides the reduced numerator of
$u=(3^{q_W}-2^{ep})z+d c_W$ whenever it is nonzero. Here $q_W$ is the
odd count of $W$ and $c_W$ its unit-offset affine intercept. Indeed the
centered quantity is multiplied by $3^{q_W}/2^{ep}$ on each full copy,
and the ending rational has odd denominator. If $u=0$, the first copy
returns to $z$. Otherwise the numerator has absolute value at most
$(d+1)3^{ep}H(z)$, and $H(z)\le(d+1)(3/2)^{136p}H(x)$.
This gives
$$
 (d+1)^2 H(x)\ge\big(2^{367}/(3^{128}(3/2)^{136})\big)^p
                     >(2^{16}/3^{10})^p.
$$
The strict inequality follows from $3^5<2^8$. This proves (7).

For the notebook's positive-integer landing experiment, let $d=1$ and
$x\le\sqrt Y$. Every repeat-free run of 512 such blocks obeys the explicit
bound
$$
              p\le(50\log 2+\tfrac12\log Y)/\gamma
$$
when it starts at the landing or after fewer than $p$ alignment steps.
This tests a candidate description of a full surviving square-log window:
a partition of that window into 512 blocks on the scale $(\ln Y)^2$
cannot have only two distinct blocks with a common odd count at
arbitrarily large $Y$. A first visit to a high can occur much earlier.
Before the *first* crossing of $Y$, there is also an elementary check:
two equal $p$-bit words require congruent starting sites modulo $2^p$.
If $2^p\ge Y$, two distinct positive starts below $Y$ cannot have that
property. The additional information in (7) is that it depends only
on the entrance height, even if intermediate states cross $Y$.

**A family with arbitrary choices at every scale.** Choose independently
a sign $\epsilon_j\in\{-1,1\}$ for each binary digit position. Use the
sign $g_n=\prod_{j:\,\mathrm{bit}_j(n)=1}\epsilon_j$ to select $U$ or
$V$; the choice sequence may be noncomputable. For dyadic $L$, every
aligned group of $L$ signs is the base sign group or its negative,
because the low and high binary digits are disjoint. The resulting
two possible length-$pL$ parity words are distinct and have equal odd
count, including when the base sign group is constant.

Suppose a nonrepeating segment from $x$ follows $N$ such $p$-blocks,
starting at any phase. For $N\ge513$, take the largest dyadic
$L\le N/513$, advance fewer than $L$ fine blocks to alignment, and
apply (7) to 512 coarse blocks of width $pL$. Since $L>N/1026$,
$$
              p(N-513)\le (1026/\gamma)\log(2^{48}(d+1)^2 H(x)).   \tag{8}
$$
For smaller $N$ the left side is nonpositive. No choice of directive,
phase or words enters the constants. In particular, when $d=1$ and
the landing seed is $x\le\sqrt Y$, the maximum number of matching
shortcut steps is $O(p+\log Y)$ on a simple segment. For
$p=o((\ln Y)^2)$ this is shorter than the full square-log observation
as $Y$ grows. A short fast climb can still fit inside this bound.


### The sharper estimate for the rooted Thue–Morse word

**A finite approximation estimate.** The sign recursion gives
$F(z)=(1-z)F(z^2)$. For $L=2^k$ let
$D_L=\prod_{j<k}(1-q^{2^j})$. Then $D_L$ is a 2-adic unit and
$F(q^L)=F(q)/D_L$. Writing the product with denominator $A^{L-1}$
shows $H(D_L)\le J^{L-1}$, since
$|A^{2^j}-B^{2^j}|\le J^{2^j}$. In particular
$H(r/D_L)\le H(r)J^{L-1}$, even when the numerator and denominator
have common factors before reduction.

Consider $P(z,y)=(1+z)y-1+2z^2$. The first seven signs
$1,-1,-1,1,-1,1,1$ give
$$
                      P(z,F(z))=2z^6+z^7\mathbb Z[[z]]
$$
in the sense of a series with the indicated leading term and integral
tail. If $pL>1$, the leading term has strictly largest 2-adic norm at
$z=q^L$. Hence $|P(q^L,F(q^L))|_2=B^{-6L}/2$.

For $N\ge16$ choose the largest dyadic $L\le(N-4)/6$.
Then $L\ge2$ and $L>(N-4)/12$. By (3), replacing $F(q^L)$ by
$r/D_L$ perturbs $P$ by less than $B^{-6L}/2$, since
$1+q^L$ and $D_L$ are 2-adic units. Thus
$$
                       |P(q^L,r/D_L)|_2=B^{-6L}/2.             \tag{4}
$$
This rational number is nonzero. Clearing denominators in the four
monomials of $P$ bounds its reduced numerator in ordinary absolute
value by $5H(r)J^{3L}$: use $H(q^L)=J^L$, the preceding bound on
$H(r/D_L)$, degrees two and one, and the sum five of coefficient
absolute values. A nonzero rational with numerator of absolute value
$h$ has 2-adic norm at least $1/h$. Equation (4) therefore gives
$$
 \log H(r)\ge (6\log B-3\log J)L-\log(5/2).
$$
The coefficient of $L$ is positive since $J\le 3^p<4^p=B^2$.
Substitute $L>(N-4)/12$ and use (2). This yields
$$
 \log H(x)\ge \frac{p\log(4/3)}4(N-4)
                  -2p\log3-\log(5(d+1)).
$$
The integer inequality $(4/3)^{31}>3^8$ (equivalently
$2^{62}>3^{39}$) yields (1). For $N<16$ the left side of (1) is
negative and its right side is positive.

Finally, the parity cylinders used above are nested modulo increasing
powers of two. They define a unique seed in the 2-adic integers.
Any rational 2-adic integer has odd reduced denominator, so (1), as
$N$ grows, proves that this particular 2-adic seed is irrational.

### Starting at an arbitrary phase

Write $F_h(z)=\sum_{i\ge0}t_{h+i}z^i$. For every $h$ there is a polynomial
$E=z^u\pm z^v$ with $0\le u<v\le3$ such that, for
$C=-[EF_h]_{\le3}$ (truncation in degree),
$$
      C+EF_h=a_m z^m+z^{m+1}\mathbb Z[[z]],\qquad
                     7\le m\le10,\quad |a_m|=2.                 \tag{6}
$$
This finite assertion has the following exhaustive proof. Write
$h=32b+j$ with $0\le j<32$. Each aligned 32-sign word is the base word
$S=(t_0,\ldots,t_{31})$ times its initial sign. Thus every relevant factor
is the length-32 slice starting at $j$ of $eS$ followed by $e'S$, with
$e,e'\in\{-1,1\}$. For each such slice $g$, try the twelve triples
$(u,v,\sigma)$ above. Starting at $i=4$, take the first nonzero entry
$g_{i-u}+\sigma g_{i-v}$ through $i=10$; accept if $i\ge7$. All 94
distinct slices pass as verified by the [integer certificate](check_automatic_prefix.py).
The bound on the coefficient follows since each summand is a sign.

Suppose $N$ blocks match starting at sign $j$ and $N\ge26$. Let $L$ be the
largest power of two at most $(N-4)/11$, so $L\ge2$ and $L>(N-4)/22$.
Advance $r<L$ blocks to the next aligned position $j+r=hL$, allowing
$r=0$, and write $y=T_d^{pr}(x)$. Binary digit concatenation gives
$t_{hL+i}=t_h t_i$ for $0\le i<L$. Splitting the infinite tail into
such groups gives $F_{hL}(q)=D_L F_h(q^L)$ with the same 2-adic unit
$D_L$ as above. Apply (2)–(3) at $y$ with the $N-r$ known signs,
calling its normalized rational $R$. Then
$$
 |R/D_L-F_h(q^L)|_2 < B^{2+r-N},\qquad H(R)\le2(d+1)M^2H(y).
$$
At $q^L$, (6) has norm $B^{-mL}/2$ since $pL>1$. Substituting $R/D_L$
preserves this norm: $E(q^L)$ is 2-adically integral and
$N\ge11L+4$, $r<L$, $m\le10$. The resulting nonzero rational has
reduced numerator of absolute size at most $10 H(R)J^{4L}$ by
$\deg C,\deg E\le3$, $H(R/D_L)\le H(R)J^{L-1}$, and the sum of the
absolute coefficients of $C,E$ being at most ten. Thus
$$
                        H(R)\ge B^{7L}/(5J^{4L}).
$$
Every actual step satisfies $|T_d(z)|+d\le(3/2)(|z|+d)$ and every
iterate has denominator dividing the original odd denominator. Therefore
$H(y)\le(d+1)(3/2)^{pr}H(x)$. Combining the inequalities gives
$$
 \log(32(d+1)^2H(x))\ge
 \big(7\log B-4\log J-p\log(3/2)\big)L-2p\log3
 \ge p\log(256/243)L-2p\log3.
$$
The last coefficient is positive even at $J=3^p$. With
$\eta=\log(256/243)/22$ one has $\eta>1/440$ by
$\log(1+13/243)\ge13/256>1/20$. In particular $1396\eta>2\log3$.
Using $L>(N-4)/22$ proves (5); for $N<26$ its left side is negative.

### Interruptions and a change of model

At clock $pi$ the height is at most $(d+1)(3/2)^{pi}H(x)$. Equation (5)
implies that any subsequent run of exact blocks has length at most
$C+220i$, where
$$
          C=1400+\log(32(d+1)^3 H(x))/(p\eta).
$$
This holds for a fresh choice of phase and two distinct words of length
$p$ and common odd count. The odd count may also change between runs.
If removing $f$ arbitrary blocks splits the first $N$ into runs of this
kind, appending one separator after each run, including an extra one at
the end, takes the current index $i$ to at most $221i+C+1$. Starting
at zero and iterating $f+1$ times gives $N+1\le (C+1)222^{f+1}$.
Thus an infinite orbit needs at least logarithmically many interruptions
even when the model restarts with hindsight at every interruption.
This counts model failures; it gives no sign for the multiplicative
drift at each failure.

For a fixed rooted template one can also locate a late error without
aligning any dyadic block. If the actual and prescribed bits agree in
$[h,pN)$, pull the observed state at clock $h$ back through the
prescribed first $h$ branches. For $x=u/v$ in lowest terms the resulting
rational is $(2^h v T_d^h(x)-dv c)/[3^k v]$, with $k$ the prescribed odd
count and $c\le3^h-2^h$ its offset for $d=1$. Its denominator is odd
and it realizes the whole prescribed word: inverse even steps are
doublings, inverse odd steps are $(2z-d)/3$. Its height is at most
$(2d+1)3^h H(x)$ by the same one-step height estimate. Applying (1)
yields
$$
   h\log 3\ \ge\ \tfrac14 p(N-35)\log(4/3)
                      -\log\big(5(d+1)(2d+1)H(x)\big).
$$


## Certificates

The general two-template theorem is proved by the signed-minor and repeated-word arguments in the text. The [finite checker](check_automatic_prefix.py) proves the short polynomial
lemma (6) for every phase. It also exercises exact rational valuations,
reconstructed signed and noninteger seeds, and positive-offset controls.
The [receipt](check_automatic_prefix.json) gives the finite ranges.

## Remarks

### An expanding aperiodic example and controls

For $u=1110$, $v=1111$, the superblocks $U=uv$ and $V=vu$ both
have length eight and seven odd bits. Each has multiplicative factor
$3^7/2^8>1$. This schedule has a positive limiting logarithmic gain
per shortcut and still requires seed height growing exponentially in
the number of matched steps. At any individual starting state of an
orbit the bound applies again with that state's own height. The growth speed of trajectories that choose other parity schedules remains open.
Every finite prefix is realized by ordinary positive integers because its
residue class modulo two to the prefix length is nonempty.

The proof treats every positive odd $d$, in particular $5,7,13,61$.
Actual periodic orbits for those maps can follow periodic parity
sequences indefinitely. The noncommutation condition excludes the case
where the concatenation prescribes just such a repeated word.

### The unrestricted record question

For the native positive shortcut map, let $S_j$ count odd inputs before
clock $j$. Up to the first repeat, the exact identity is
$$
 \log(T^j(x)/x)=S_j\log3-j\log2+
       \sum_{i<j,\ T^i(x)\text{ odd}}\log(1+1/(3T^i(x))).
$$
The last sum is between zero and $(1+\log(2j+1))/3$ because the inputs
are distinct positive integers and $\log(1+t)\le t$. Including the
intermediate ordinary odd output changes the log height at its following
shortcut endpoint by $\log 2$. Thus the original fixed-seed question
asks for control of the maximum excess of odd inputs above the critical
fraction $\log2/\log3$. Equations (7) and (8) control specified forms
of the itinerary. The sign and magnitude of the excess on walks whose
long blocks are all different remain open.

### Relation to earlier work

The 2-adic product and the idea of testing a Thue–Morse coding for positive
Collatz realizability already occur in Sodelin's August 2026 *Conditional
Thue–Morse 2-adic anchor*. Its September *Every positively realized fixed
Thue–Morse valuation morphism starts on a cycle* gives an exponential
seed-height inequality using repeated prefixes and rules out divergent
orbits for arbitrary fixed morphisms on the odd-valuation clock.
The present argument gives explicit constants on the shortcut clock
uniform in both words, bounds every rational seed of odd denominator,
and includes the indicated affine control maps.
[August calculation](https://github.com/Sodelin/Collatz-Conjecture-Work/blob/main/proof-search/disproof/CODEX_TM_MAHLER_ANCHOR_2026-08-24.md) ·
[September prefix-return bound](https://github.com/Sodelin/Collatz-Conjecture-Work/blob/main/proof-search/disproof/TM_Prefix_Return_Exclusion_2026-09-05.md)

Lyapunov Weaver's November 2026 *An explicit finite source bound for
adaptive paired Collatz words* already gives an explicit finite lower
bound on the original rational source height, with no endpoint-height
term, for equal-budget accelerated exponent words. Its recursive
construction permits arbitrary choices of repetition or opposite-order
concatenation at each level, including the all-swap Thue–Morse choice.
That result therefore supplies both a broader directive family and a
direct finite-height precedent. Here a linear auxiliary polynomial
suffices for the all-swap case, with a uniform elementary constant,
arbitrary binary shortcut words, and every positive odd affine offset.
[Weaver, Theorem 1](https://rstation.ai/problems/collatz/papers/103)

Bugeaud and Yao's *Hankel determinants, Padé approximations, and
irrationality exponents for p-adic numbers*, the remark following Theorem
3.1, already treats rational substitution points having an odd denominator
and a numerator divisible by a prime power. Its size condition holds here
because $J<B^2$. Equation (4) uses the displayed elementary approximation,
so it requires no transcendence or irrationality theorem as an input.
Global novelty of the explicit estimates is undetermined.
[Bugeaud and Yao, remark following Theorem 3.1](https://irma.math.unistra.fr/~bugeaud/travaux/p-adic18.pdf#page=13)


Earlier work on parity subshifts treats all phases of the uncoded
Thue–Morse word, which has contracting two-step multiplier $3/4$.
Work on finite factor complexity also gives more general qualitative
restrictions on automatic itineraries. Our phase-uniform bound charges
the original rational height explicitly and includes expanding block
codings. [Prior subshift result, Proposition 5.4](https://rstation.ai/problems/collatz/papers/236)
· [Finite factor complexity and source height](https://rstation.ai/problems/collatz/papers/173)


Weaver's *Positive-source bounds for growing aligned dictionaries in
Collatz dynamics* also handles arbitrary order at a single scale.
It allows larger dictionaries and differing division totals under slope
and spread hypotheses and uses a positive original integer. Equation
(7) gives a numerical threshold uniform across equal-count binary pairs,
both signs of rational source, and contracting as well as expanding
slopes, with a genuine repeat as the other alternative.
[Weaver, Theorems 1–4](https://rstation.ai/problems/collatz/papers/104)

## History

- 2026-12-14: independently reviewed (see `reviewed_by` and the review file); verdict holds with
  corrections of wording only. Applied: in the first case of "Arbitrary order of two blocks" the height
  bound is now stated for the aligned state, with its one-line reason (it said "before alignment" and
  gave the reason only later); the certificate now chooses the scale by the rule of the proof,
  `L <= (N-4)/6` (it used `(N-8)/6`, which gives the same scale on the three tested lengths, so the
  receipt is unchanged). Not applied: the suggestion to rename `b`, `a`, `u`, `h` and `C`, each of which
  carries several meanings in the proof. No inequality, constant or proof step changed. Status set to
  `reviewed`.
