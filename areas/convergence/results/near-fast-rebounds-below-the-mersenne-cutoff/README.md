---
id: near-fast-rebounds-below-the-mersenne-cutoff
kind: result
title: Near-fast rebounds below the Mersenne cutoff
status: written
claim: >
  For the stopped reciprocal ordinary 3x+1 sample put α=log₃2 and
  h=2/ln(3/2). At R=floor(Y^α/(ln Y)^(1/100)), outside a power-small
  fraction of binary cutoff exponents in each large dyadic block, every
  gate admits many original landings that reach Y within h ln(Y/R)
  plus O(ln ln Y) steps. At R=floor(Y^α/(ln ln Y)^B), for each fixed
  B≥0, density one of these exponents admits a climb within bounded
  additional time. For both cutoffs the original probability of any
  high by κ ln Y is power-small for 2/ln3<κ<3α/ln(4/3)+h, and is
  positive throughout the good exponents. For R≤Y^β at fixed β<α,
  including the square-root cutoff, the delay above h ln(Y/R) of every
  first high tends to infinity. All clocks count ordinary steps.
authors:
  - OpenAI Codex research sessions (GPT-6, directed by Santiago Armstrong)
created: 2026-12-09
depends_on: [bounded-parity-runs-require-nearly-full-seed-height, fast-descent-between-low-thresholds-has-a-gaussian-bound]
assumes: [schlickewei-1976-p-adic-subspace-theorem, tao-2019-almost-all]
certificates: [check_near_fast_rebounds.py]
evidence: [check_near_fast_rebounds.json]
tags: [convergence, rebound, ordinary-clock, parity-words, first-passage]
---

# Near-fast rebounds below the Mersenne cutoff

## Statement

Use ordinary positive $3x+1$. An odd departure and the following
halving count separately. Give each integer $n$ in $[X,X^{1.001}]$
probability proportional to $1/n$. Set $Y=\lfloor(\log_2 X)/2\rfloor$.
Stop at first 1, first repeat, or $8\lceil\log_2 n\rceil$ steps, with
terminal site included. After first entry at or below $R<Y$, write
$P_R(K)$ for the fraction of this original sample that visits
**any** site at least $Y$ within $K$ further steps and by the stop.
Nonentry has weight zero. Let
$$
 \alpha=\log_3 2,\qquad A=3/2,\qquad h=2/\ln A,\qquad
 \mu=3/\ln(4/3),\qquad k=\lfloor\log_2 R\rfloor .
$$
The ordinary peaks reached from $2^j-1$ by uninterrupted ascent are
$2\cdot3^j-2$. These give the cutoff scale $Y^\alpha$.

* At the prescribed cutoff $R=\lfloor Y^\alpha/(\ln Y)^{1/100}\rfloor$,
  all but $O(N^{1-\delta})$ exponents $N\le k<2N$, $N=2^r$, are good
  for some $\delta>0$. For **every** gate with a good exponent, at least
  $N^\delta$ distinct odd landings in $(R/2,R]$, all prime to three,
  reach a first high in at most $h\ln(Y/R)+O(\ln\ln Y)$ steps.
  Each is the first physical landing of a genuine original start.
* At $R=\lfloor Y^\alpha/(\ln\ln Y)^B\rfloor$ with any fixed $B\ge0$,
  the time bound improves to $h\ln(Y/R)+O_{B,D}(1)$. For any fixed
  $D>0$ the exception count in the same block is
  $O_{B,D}(N/(\ln N)^D)$, and each good exponent supplies a genuine
  unit landing at every gate in its range.
* For either cutoff and every fixed $2/\ln3<\kappa<\mu\alpha+h$,
  there is a $c_\kappa>0$ such that
  $P_R(\lfloor\kappa\ln Y\rfloor)\le Y^{-c_\kappa}$ at **all**
  sufficiently large gates. On the good exponents the probability is
  strictly positive. This bounds the largest single-site probability
  with the original denominator on a window longer by order $\ln Y$
  than the constructed climb.

At a fixed $0<\beta<\alpha$, for $1\le R\le Y^\beta$, any original
first high requires $h\ln(Y/R)+\omega_\beta(1)$ steps from entry,
uniformly as $Y\to\infty$. A miss is allowed infinite time here.
This includes $R=\lfloor\sqrt Y\rfloor$. The subspace theorem enters
only this last assertion. The good-exponent counts concern the
binary size of the cutoff. They give unbounded scales and do not
assert natural density one in the integer heights $Y$.

## Proof

### The minimum clock cost

Let $T$ denote the shortcut map, inserting one extra ordinary site
$2T(x)$ after an odd departure. In the coordinate $z=x+1$, an odd
shortcut multiplies $z$ by $A$, and an even shortcut sends $z$ to
$(z+1)/2\le(2/3)z$ since the even input is at least two.
A path reaches its first high above $R$ by departing from an odd site. Complete that departure by one
halving for the calculation. If the resulting shortcut word has $a$
odd and $e$ even departures, its elapsed ordinary time to the actual
high is $t=2a+e-1$. From an initial $m\le R$ one has
$$
                  Y+2\le 2A^{a-e}(m+1),\qquad
                  t\ge h\ln(Y/R)+3e-O(1).                   \tag{1}
$$
For $R\le Y^\beta$, bounded excess in (1) would force bounded $e$
and hence boundedly many even runs. The word length $j=a+e$ satisfies
$j\ge(1-\beta)\ln Y/\ln A-O(1)$. The
[bounded-run height theorem](../bounded-parity-runs-require-nearly-full-seed-height/README.md)
then implies $\ln(m+1)>(1-\epsilon)j\ln2$ for every fixed
$\epsilon>0$ and sufficiently large $j$. This contradicts
$m\le Y^\beta$ when $\beta<\alpha$, since
$(1-\beta)\ln2/\ln A>\beta$. This proves the uniform divergent
delay by contradiction along sequences.
[Classical subspace theorem](../../../../sources/schlickewei-1976-p-adic-subspace-theorem.md)

For comparison, if $R=\lfloor Y^\beta\rfloor$ with $\alpha<\beta<1$,
an uninterrupted ascent attains the lower clock in (1) within $O(1)$
at every large gate. Take $s=\lceil\log_A((Y+2)/(R+1))\rceil$ and
let $m+1$ be the largest multiple of $2^s$ at most $R+1$. Here
$2^s=o(R)$ precisely because $\beta>\alpha$, so $R/2<m\le R$.
Its $s$th odd departure reaches $2A^s(m+1)-2\ge Y$ by time $2s-1$.
The constructions below move the cutoff below $Y^\alpha$.

### Integer paths with prescribed departures

In a block $2^r\le k<2^{r+1}$ choose $i=\lfloor4r/5\rfloor$.
Let $d,t$ be nonnegative integers specified below and let
$n_*=i+d+1$ be the number of shortcut departures in a final word.
Its first bit is even. Exactly $t$ more bits are even, chosen from
positions $\lceil3i/5\rceil$ through $\lfloor23i/25\rfloor-1$,
with positions numbered from zero. All remaining bits are odd,
including the last one.

Every such word $w$ determines a unique residue of an input $x$
modulo $2^{n_*}$. Set $b_w=x+1\bmod 2^{n_*}$, an odd unit. Indeed,
lifting an input by $2^j$ preserves its first $j$ bits and changes
its shortcut image then by the odd factor $3^{a_j}$, where $a_j$
counts the odd departures. The two lifts thus give opposite next
bits. For two words first differing at position $e$, this also gives
$v_2(b_{w'}-b_w)=e$.

For each word let $u$ be the least nonnegative residue
$b_w3^{i-k}\bmod2^{n_*}$. Accept it when $3\mid u$ and $u$ lies
in a designated one of the intervals
$$
 I_-=[7\cdot2^{i-3},\,8\cdot2^{i-3}),\qquad
 I_+=[9\cdot2^{i-3},\,11\cdot2^{i-3}).
$$
For this $u$ take $m=u2^{k-i}-1$. The first $k-i$ shortcuts are
odd and lead to $x_0=u3^{k-i}-1$. The next $n_*$ departures have
exactly the prescribed word, by the choice of $u$. At its last
inserted ordinary site the elapsed time and a lower height bound are
$$
 T_{\rm peak}=2k+2d-t,\qquad
 2 T^{n_*}(x_0)\ \ge\
    \frac{u}{2^i}3^k A^d3^{-t}
       \left(1-\frac1{u3^{k-i}}\right).                       \tag{2}
$$
Indeed the multiplicative part of the last $n_*$ shortcuts is
$3^{i+d-t}/2^{n_*}$ and every affine correction is nonnegative.
If $R/2^k<3/2$ use $I_-$, and otherwise use $I_+$. On either
choice $R/2<m\le R$ at large $k$, and $m=-1\bmod3$. Distinct
accepted words give distinct residues $u$ and thus distinct odd
landings. We require a good $k$ to pass the count for both intervals.

### Counting the words at a fixed exponent

Write $n=n_*$ just in this calculation. For a uniformly chosen
$k$ in the indicated block, condition on either parity of $k$.
When $n-2\le r$ the value $u$ for one fixed word is uniform on
one residue class $c_0\bmod8$ within $[0,2^n)$. In fact powers
of nine exhaust the class $1\bmod8$, since
$v_2(9^{2^j}-1)=j+3$ by successive squaring. The modulus of $k$
needed is $2^{n-2}$, and the block is a union of full periods.
All our words agree in their first three bits. In either interval
$I$ the single-word success probability is
$$
             p=\frac{|I|}{3\cdot2^n}\bigl(1+O(2^{-i})\bigr),          \tag{3}
$$
by counting one class modulo 24. The same $p$ applies to all words
conditional on the chosen parity of $k$.

For two words first differing at $e$, write
$b_{w'}b_w^{-1}=1+2^e v\bmod 2^n$ with $v$ odd. Suppose
$n/2<e\le i-5$, with $n-e\ge3$. Conditional on the first
success, $u$ is uniform in its accepted set. Write
$$
 u=2^e a+l,\qquad l=s+2^{n-e}j,\qquad
 0\le s<2^{n-e},\quad 0\le j<2^{2e-n}.
$$
The endpoints of $I$ are divisible by $2^e$. The possible $a$ form
the integer interval $I/2^e$, with a complete low block for each $a$.
Fix any such $a$. For each $s=c_0\bmod8$, the condition $3\mid u$
allows $2^{2e-n}/3+O(1)$ choices of $j$. The relative error of the
uniform law on these $s$ is therefore $O(2^{n-2e})$.

For the second candidate $u'=(1+2^ev)u\bmod2^n$ the low part
is the very same $l$. Because $2e\ge n$, its high part is
$a'=(a+vs)\bmod2^{n-e}$. As $s$ runs through its residue class
this is a bijection onto one class modulo eight. Double acceptance
requires $a'\in I/2^e$ and $a'=a\bmod3$, the latter since
$u'-u=2^e(a'-a)$. These select $|I|/(24\cdot2^e)+O(1)$ values of
$a'$, uniformly in $a$. Dividing by $2^{n-e}/8$ gives
$$
 \Pr(w'\text{ succeeds}\mid w\text{ succeeds},a)
 =\frac{|I|}{3\cdot2^n}
       \left(1+O(2^{n-2e}+2^e/|I|)\right).                           \tag{4}
$$
In the parameters below both error terms decay exponentially in $i$.
For $D_0$ candidate words and their number $Z$ of successes, (3)
and (4) give, with an absolute $c>0$ applicable to the two cases,
$$
 \mathbb EZ=D_0p,\qquad
 \frac{\operatorname{Var}Z}{(\mathbb EZ)^2}
     \ll (D_0p)^{-1}+2^{-ci}.                                       \tag{5}
$$
This uses pair counts only. Chebyshev's inequality bounds the
probability of $Z<\mathbb EZ/2$ by four times the right side.
Apply it separately to $I_-$ and $I_+$, then remove the conditioning
on parity.

### The two growing cutoffs

For $R=\lfloor Y^\alpha/(\ln Y)^{1/100}\rfloor$ take
$d=\lfloor3i/20\rfloor$ and $t=\lfloor i/25\rfloor$.
Now $n=(1.15+o(1))i<r$, $2e-n\ge .05i-O(1)$ and
$i-e\ge .08i-O(1)$. With $H_2$ the binary entropy in bits,
the number of words satisfies
$$
  \log_2 D_0=(.32 H_2(1/8)+o(1))i.
$$
Indeed the $t$ positions are arbitrary in a set of $(.32+o(1))i$
positions. The elementary binomial bounds have entropy exponent
$H_2$, up to a factor between $1/(n+1)$ and one, by evaluating the
modal term of the binomial distribution at its own parameter.
$H_2(1/8)>1/2$ follows from $8^8>16\cdot7^7$. Thus
$D_0p\ge2^{(.01-o(1))i}$. Since $i\asymp \ln N$, (5) gives
a power saving in $N$ and at least $N^\delta$ successes at every
good $k$, after decreasing $\delta$.

For the height, let $g=.15\ln A-.04\ln3$. The gain $A^d3^{-t}$
in (2) is comparable to $k^{(4/5)g/\ln2}$. For the displayed
cutoff, $Y/3^k\asymp k^{1/(100\alpha)}$ uniformly throughout each
binary shell. The exponent inequality needed in (2) is strict:
$$
 \frac{(4/5)\alpha g}{\ln2}=\frac{11-15\alpha}{125}>\frac1{100},
$$
since $\alpha<13/20$ by $2^{20}<3^{13}$. Thus the peak exceeds
$Y$ for every gate of the shell. The given relation between $R$
and $Y$ also gives $h\ln(Y/R)=2k+O(\ln k)$, so (2) proves the
first time estimate.

For $R=\lfloor Y^\alpha/(\ln\ln Y)^B\rfloor$ put $s=B/(1-\alpha)$
and take $d=\lfloor s\log_2 i\rfloor+C$ for a fixed sufficiently
large integer $C$. Choose a fixed integer $t>s+D+1$. Now
$n=i+O_B(\ln i)+O(C)$, $D_0\asymp_t i^t$ and $p\asymp i^{-s}$
with constants depending on $C$. The same margins on $e$ in (4)
hold for large $i$. Formula (5) gives the stated exception count.
Uniformly in a binary shell,
$$
 Y/3^k\asymp i^{B/\alpha},\qquad
 A^d\asymp A^C i^{s\log_2 A},\qquad
 s\log_2 A=B/\alpha .
$$
Increasing $C$ absorbs $3^t$ and the fixed shell constants in (2).
Moreover $h\ln(Y/R)=2k+2s\log_2 i+O_B(1)$, so the first high is
reached within the stated bounded excess.

### Original starts and the upper bound

For each odd landing just constructed choose its dyadic multiple
$n_0\in[X,2X)\subseteq[X,X^{1.001}]$ at large scales. Its first
physical $R$-landing is $m$. Before the first high the suffix
cannot repeat a local state, since such a repeat would preclude
the first high. It also cannot meet an incoming multiple of $m$
before that high: from such a multiple it would halve back to $m$
without reaching $Y$. A repeat at the first high is observed.
An earlier 1 could only lead to sites at most four. The initial
halvings take at most $\log_2 n_0$ clocks, leaving room for the
remaining $O(\ln Y)$ under the original deadline. Distinct odd
landings supply distinct original starts. This proves strict
positivity with no assumption on inverse-tree densities.

In both constructions $\ln R/\ln Y\to\alpha$ and
$h\ln(Y/R)/\ln Y\to2/\ln3$. For fixed
$2/\ln3<\kappa<\mu\alpha+h$, the constructed clocks fit below
$\kappa\ln Y$ at all large good gates. The gap from
$\mu\ln R+h\ln Y$ is at least a fixed positive multiple of $\ln Y$.
The [Gaussian upper for every high, equation (2)](../fast-descent-between-low-thresholds-has-a-gaussian-bound.md)
at a fixed power-gap cutoff therefore gives $P_R\le Y^{-c_\kappa}$
on every sufficiently large gate. Its external input is
[corrected Tao transport](../../../../sources/tao-2019-almost-all.md).

## Certificates

The [checker](check_near_fast_rebounds.py) verifies finite parity
words, the peak and ordinary clock, exact shell counts, and the
modulo-three condition in the pair calculation. It also checks
the effect of losing dyadic endpoint alignment. The
[receipt](check_near_fast_rebounds.json) records the finite cases.

## Remarks

An explicit sparser family improves the size of the logarithmic
factor further with a bounded clock excess. For each $d\ge3$ choose
$2^d\le k<3\cdot2^{d-1}$ with $13\cdot3^k=-1\bmod2^{d+1}$.
Such $k$ is odd: the required residue is $3\bmod8$ and the powers
of three attain that entire class, with period $2^{d-1}$.
The unit $m=13\cdot2^k-1$ takes $k$ odd shortcuts, one even
shortcut and then $d$ odd shortcuts. Its last ordinary peak is
$V=A^d(13\cdot3^k+1)-2$ at time $2(k+d)$. For
all gates $V/2\le Y\le V$ one has
$$
  R=\left\lfloor C\,Y^\alpha/(\ln Y)^{1-\alpha}\right\rfloor,
  \qquad R/2<m<R
$$
for a single absolute $C$. Indeed with $c_0=(13\ln3)^{1-\alpha}$
the ratio $m(\ln Y)^{1-\alpha}/Y^\alpha$ is between
$c_0(1-o(1))$ and $c_0(3/2)^{1-\alpha}2^\alpha(1+o(1))$.
The latter constant is strictly below $2c_0$, so choose $C$
strictly between it and $2c_0$. The same embedding and probability
upper apply, with $2(k+d)=h\ln(Y/R)+O(1)$ throughout each octave.
The one-even congruence also occurs in
[Rozier, Section 2](https://arxiv.org/html/2306.15284v2#S2).

The upper bound runs for a logarithmic number of steps. The
unrestricted square-log observation at the prescribed square-root
cutoff remains open. The phase count used a full period of the
powers of three modulo $2^n$ within the sampled exponent block.
This is the reason its word length is of order $\ln k$. Novelty
beyond the cited comparisons is undetermined.
