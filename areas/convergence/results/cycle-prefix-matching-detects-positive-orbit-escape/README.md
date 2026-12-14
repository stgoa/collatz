---
id: cycle-prefix-matching-detects-positive-orbit-escape
kind: result
title: How closely negative rational cycles can match one positive Collatz start
status: reviewed
claim: >
  For unabsorbed odd-only 3x+1 and each fixed positive odd integer x, compare
  its forward division exponents to length-d negative rational cycle words
  whose every suffix expands in forward order. Let J_d be the largest
  number of matching initial letters, capped at d. If x eventually enters
  a positive cycle of mean division exponent a, then
  J_d = d (log_2(3)-1)/(a-1) + O_x(1). If x escapes then limsup J_d/d = 1.
  The rate distinguishes arrival at 1, any other positive cycle, and escape.
  The same classification holds when a further b(n) trailing letters are
  reserved for the hardest compatible ternary residue and n initial letters
  remain available, for every schedule b(n) >= 1 with no upper bound.
  A single coherent ternary point attains the exact maximum of the minimum
  division excess at every depth b, namely floor(b log_2(3))-b. Along any
  sequence of distinct actual strict highs of one orbit tending ternarily to that
  point, the jump ratio tends to one and the preceding record gap diverges.
authors:
  - OpenAI Codex research sessions (GPT-6, directed by Santiago Armstrong)
created: 2026-12-13
certificates: [check_cycle_prefix_matching.py]
evidence: [check_cycle_prefix_matching.json]
reviewed_by:
  - by: Claude review lane (Fable 5.2; independent subagent; directed by Santiago Armstrong)
    date: 2026-12-14
    link: REVIEW-2026-12-14-claude-review-lane.md
    scope: "The whole node at commit 35aad6b: claim against proof, statement (1) and the ternary address, (2) to (4), the forced history of a record, record gaps, bounded and unbounded starts, the certificate and its receipt, and the 3x+d and negative controls. Statement (1) confirmed by 1,029,600 direct tests in the reviewer's own scripts; the trichotomy is proved in both directions; no external input is used. Verdict: holds with three minor corrections, all applied (see History). Not checked by computation: the two table rows about orbits that do not exist for 3x+1 (re-derived by hand and tested on controls) and the asymptotic record-gap statement (by hand); cited works and novelty; no Lean. The reviewer is not an author of this node (author: Codex, GPT-6); it was launched by the Claude lane"
tags: [convergence, boundedness, rational-cycles, two-adic, ternary-residues]
---

# How closely negative rational cycles can match one positive Collatz start

## Statement

Use the positive odd-only map $U(x)=(3x+1)/2^{v_2(3x+1)}$, continuing
through 1 with exponent two. Write $\lambda=\log_2 3$ and $c=\lambda-1$.
For a word of $d$ exponents $a_i\ge1$, set $S_j=\sum_{i=1}^j a_i$,
$H_j=\lambda j-S_j$ and $S_0=H_0=0$. Keep the word if
$H_d>\max_{0\le j<d}H_j$. In other words, each nonempty suffix has
forward multiplier $3^l/2^{S_d-S_{d-l}}>1$. This is a finite,
explicit catalogue at each length. Repetitions of shorter words are allowed.
Every word in the catalogue closes on a negative rational cycle.

For a fixed positive odd $x$, let $J_d(x)$ be the maximum number of
initial exponents it shares with one of the length-$d$ catalogue words.
Cap this number at $d$. It can be measured using only the binary digits
of $x$ and the rational cycle points, by (1) below. Put
$R(x)=\limsup_{d\to\infty}J_d(x)/d$.

| Fate of the positive orbit | Value of $R(x)$ |
|---|---|
| Reaches 1 | $c$ |
| Enters any other positive cycle, of mean exponent $a$ | $c/(a-1)$, strictly between $c$ and 1 |
| Is unbounded | $1$ |

In both bounded cases $J_d(x)=dR(x)+O_x(1)$ at every large $d$.
In particular, boundedness of every positive orbit is equivalent to
$R(x)<1$ for every positive odd integer $x$. Each even start reaches
its odd part after finitely many halvings.

The table still holds if *every* compatible choice of $b$ final ternary
digits must be available. With $d=n+b$, let $L_{n,b}(x)$ be the largest
$k\le n$ such that, for each compatible residue $v\bmod 3^b$, there is
a length-$d$ catalogue phase congruent to $v$ whose first $k$ exponents
match $x$. The phase can depend on $v$. A residue is compatible if
a length-$b$ catalogue word has that phase modulo $3^b$. For every
choice of integers $b=b(n)\ge1$, even growing arbitrarily fast,
$$
   \limsup_{n\to\infty} L_{n,b(n)}(x)/n=R(x).
$$
In the bounded cases $L_{n,b}(x)=nR(x)+O_x(1)$ uniformly in $b$.

## Proof

### The binary and ternary conditions on one cycle point

The forward affine composition is $(3^d z+C)/2^{S_d}$, with $C$ a
positive odd integer. Its fixed point $r=-C/(3^d-2^{S_d})$ is negative,
with odd denominator prime to three. Rotating the word gives the intermediate
cycle points with the same unreduced denominator and odd numerators.
Thus every prescribed division is exact. If the first $k$ exponents of
the word have sum $s$, then
$$
     x\text{ follows those }k\text{ exponents}
       \quad\Longleftrightarrow\quad v_2(x-r)\ge s+1.                 \tag{1}
$$
Indeed, after any shared prefix of total $t$ the difference is its
initial difference times $3^j/2^t$. The extra binary digit makes both
outputs odd. Conversely the displayed initial congruence forces the
exact exponents successively by the same difference identity.

Read the last $b$ letters backwards as $e_1,\dots,e_b$. The inverse step
is $I_e(y)=(2^e y-1)/3$. The composite is
$(2^{\sum e_i}y-D)/3^b$ for an odd integer $D$. Requiring the numerator
to vanish modulo $3^b$ selects one target residue $v$. The last
$b$ steps of a rational catalogue phase end at the phase itself, so
they determine the same residue. Conversely this single congruence makes
every intermediate inverse step ternary-integral, as one sees by reducing
the composite congruence modulo each smaller power of three. Thus the
initial binary match and final ternary address are tested on the same
rational number. Arbitrarily large positive odd binary lifts of that
number follow the whole word and end at a genuine strict high, since
each suffix has positive affine correction and multiplier above one.

### Exact completion for a prescribed start and terminal residue

Use $S_k,H_k$ from the actual first $k$ exponents of $x$ and put
$M_k=\max_{0\le j\le k}H_j$. For $b\ge1$ and a compatible $v$, write
$E_b(v)$ for the least $\sum e_i-b$ among all legal reverse words at
$v$ for which every prefix satisfies $2^{\sum_{i\le l}e_i}<3^l$.
For $k+b\le d$, a length-$d$ catalogue word with both matches exists
exactly when
$$
          S_k-k+M_k+E_b(v)<cd.                                      \tag{2}
$$
Every middle letter costs at least one division, and the endpoint
must beat all prefix heights through $k$. This proves necessity. For
sufficiency, fill the $d-k-b$ middle places with ones and append a
minimizing terminal word in forward order. Height increases through the
middle. The suffix-prefix tests in reverse order guarantee that the endpoint
beats the entire suffix, including its starting height. Inequality (2)
puts it above everything in the prescribed beginning. With $b=0$ use
$E_0=0$ and the same test for $k<d$. For $k=d$ test $H_d>M_{d-1}$ directly.

### One ternary address is hardest at every depth

Let $T_l=\lfloor\lambda l\rfloor$, $T_0=0$, and $e_l=T_l-T_{l-1}$.
Every $e_l$ is one or two. Its first $b$ reverse letters satisfy all the
prefix inequalities. Their target classes are nested as $b$ increases
and define one ternary integer $v_*$.

There is exactly one admissible reverse word of each length $b$ at this
address. If another word agrees through $l-1$, it has already used
$T_{l-1}$ divisions. The strict height condition permits at most $e_l$
more divisions in its next letter. At the common intermediate site,
legality of the next step fixes the parity of this letter because
$2\equiv-1\pmod3$. Of the allowed positive letters up to $e_l\le2$,
exactly the exhibited letter has that parity. This proves uniqueness by
induction. All competitors at all addresses have total at most $T_b$.
Consequently
$$
      \max_v E_b(v)=E_b(v_*)=T_b-b=\lfloor cb\rfloor.                 \tag{3}
$$
The word with increments $\lfloor\lambda l\rfloor-\lfloor\lambda(l-1)\rfloor$
is a critical mechanical word. The uniqueness here uses the strict
record condition at *every* reverse prefix.

In the worst residue the $b$ reserved places leave less than one unit of
unused division budget. By (2) and (3), $L_{n,b}$ is the largest $0\le k\le n$
satisfying
$$
          S_k-k+M_k < cn+\{cb\}.                                     \tag{4}
$$
Here $\{u\}=u-\lfloor u\rfloor$. The same single address $v_*$ always
realizes the smallest attainable maximum matching length, with possible ties.

The address also determines the actual recent history of a positive
record. Suppose $y$ ends a segment of $t$ positive odd steps and
strictly exceeds every earlier site. If $y\equiv v_*\pmod{3^b}$, its last
$l=\min(b,t)$ exponents must be the mechanical letters in reverse order.
Indeed the mechanical ancestors are
$$
 z_i=F_i(y-A_i),\quad F_i=2^{T_i}/3^i\in(1/2,1),\quad
 A_i=\sum_{j=1}^i 1/(3F_j)<2i/3 .
$$
The segment contains $t+1$ distinct positive odd sites at most $y$ (two equal
earlier sites would make the segment periodic, and $y$ would repeat an earlier
site), so
$y\ge2t+1$. At a first deviation, the actual exponent must exceed the
mechanical one by at least two, since the latter is the smallest positive
exponent of its required parity. The actual ancestor would be at least
$4z_i+1>2(y-2i/3)+1>y$, contradicting the strict record. In particular
all $l$ actual preceding sites exceed $y/3$. This assertion uses the
ordinary order of the actual odd heights and requires no assumption
about their homogeneous multipliers.

There is a consequence for consecutive record highs on a single orbit.
Suppose some sequence of its strict highs $y=x_t$ tends to $v_*$
ternarily and $t\to\infty$. Let $y^-$ be the preceding record high.
Then $y/y^-\to1$, and the number of odd steps since $y^-$ tends to infinity.
For each fixed $j\ge1$ the actual site $x_{t-j}/y$ tends to
$F_j=2^{-\{j\lambda\}}$ by the forced history and $y\to\infty$.
Since $y^-\ge x_{t-j}$ and the fractional parts of multiples of the
irrational $\lambda$ come arbitrarily close to zero from above, the
record ratio tends to one. A previous record within $G$ odd steps would
give $y^-/y\le\max_{1\le j\le G}F_j<1$ for each fixed $G$, an
incompatible bound. If all sufficiently late record highs converge
ternarily to $v_*$, their successive logarithmic gains tend to zero.
Summing at most $t$ gains proves $\log(\max_{j\le t}x_j)=o(t)$.

### Bounded positive starts

If $x$ has a bounded orbit, it enters a finite positive cycle. Let
$a$ be its mean division exponent. Multiplying the odd-step formulas
over the cycle gives
$$
     a=\lambda+\frac1m\sum_{z\text{ on the cycle}}\log_2(1+1/(3z)).
$$
Thus $\lambda<a\le2$. Equality at two holds only for the fixed point
1. Over the full trajectory $S_k=ak+O_x(1)$ and $M_k$ eventually equals
one finite maximum. For the binary-only score the full match $k=d$ is
eventually impossible since $H_d\to-\infty$. Applying (2) with $b=0$,
or applying (4) for any $b\ge1$, now gives the two asserted linear laws.
Indeed the left side is $(a-1)k+O_x(1)$ and $0<c/(a-1)<1$, so rounding
and the cap change the optimizer by at most a constant. In particular
$J_d(1)=\lfloor cd\rfloor$ at every $d\ge1$. Eventually after reaching
1, $S_k=2k+B_x$ for an integer $B_x$. With $M=\max_{j\ge0}H_j$,
the exact eventual binary-only law is $J_d(x)=\lceil cd-B_x-M\rceil-1$.

### Unbounded positive starts

There are infinitely many strict record times $t$ of the actual odd values
$x_j=U^j(x)$. No two sites on this orbit coincide. The exact product
$$
     x_j=x\,2^{H_j}P_j,\qquad
     P_j=\prod_{i<j}(1+1/(3x_i))
$$
gives $0\le M_t-H_t\le\log_2 P_t$ at every such record. Distinctness
alone gives $\ln P_t\le\tfrac13\sum_{i=1}^t1/i=O(\log(2+t))$.
At a record choose
$n=t+1+\lceil\log_2 P_t/c\rceil$. Then
$c(n-t)>M_t-H_t$, so (4) allows $k=t$ for *any* $b\ge1$. The binary-only
test at $d=n$ also allows $k=t$. Since $t/n\to1$ and both fractions are
capped at one, both upper limits equal one. This proof uses only actual
positive orbits and an elementary finite harmonic sum.

## Certificates

The [certificate](check_cycle_prefix_matching.py) constructs the negative
rational cycle points by affine composition, replays their exponents and
tests binary divisibility. It independently computes terminal costs by
taking inverse steps from positive integer lifts. It compares 15,975
individual matching tests through ten odd steps for nine starts: on all
residue classes modulo $3^b$, including the inaccessible ones, for $b\le3$,
and on the classes of $-1$ and $-7$ for $4\le b\le10$. For every start,
depth and catalogue word it also tests statement (1) directly. Separately
it compares the two computations of the terminal cost on all residue
classes, including the inaccessible ones, through depth six. It also checks the
unique worst-case word and the exact fixed-point formula. The bounded
law for the corresponding map with positive additive constant is replayed
on nontrivial cycles of $3x+5$, $3x+7$, $3x+13$ and $3x+61$.
The numerical bounds and counts are in the [receipt](check_cycle_prefix_matching.json).

## Remarks

The remaining boundedness question is whether any positive integer has
matching rate one. Each finite comparison uses explicit negative rational
cycles and congruences. The estimates for bounded orbits depend on their
eventual cycle, and the argument supplies no rate gap for an arbitrary
positive integer before boundedness is established.

The notebook has earlier fixed-seed divisibility tests on repeated factors.
Weaver bounds the pieces needed to describe an actual trajectory using a
fixed dictionary. Baton Relay studies inverse minima for balanced words
while allowing competitors failing intermediate record inequalities.
The present catalogue ranges over every length-$d$ word satisfying the
suffix condition and optimizes agreement at one fixed start. Novelty
undetermined. [Repeated-factor tests](../divergent-orbit-itinerary-complexity/README.md)
· [Weaver, periodic-dictionary complexity](../../../../sources/lyapunov-weaver-2026-periodic-dictionary-complexity.md)
· [Baton Relay, inverse minima for balanced words](https://rstation.ai/problems/collatz/papers/139)

## History

- 2026-12-14: independently reviewed (see `reviewed_by` and the review file); verdict holds with
  corrections, all minor. Applied: the last sentence of the claim now says "distinct" strict highs (the
  proof already assumed that the record index tends to infinity); the description of the certificate
  now separates its two finite checks and names the residue classes each one covers; the certificate now
  tests statement (1) phase by phase, because the earlier version compared only unions over phases and
  could not detect the loss of the extra binary digit in (1) (the receipt is unchanged); one sentence of
  the proof now says why the sites of a record segment are distinct. No constant and no proof step
  changed. Status set to `reviewed`.
