---
id: nonperiodic-reflected-roots-have-finite-small-ancestor-lists
kind: result
title: Small Collatz ancestors and the ternary limits of record highs
status: reviewed
claim: >
  Use the positive unabsorbed odd-only 3x+1 map. Fix a negative rational
  comparison root −p/q with p,q coprime positive odd integers, 3 not
  dividing q, and the root itself nonperiodic. For any fixed B>0, at
  every sufficiently large precision K, the complete list of ancestors
  at most By of any positive odd y with 3^K dividing qy+p, through K
  odd steps, consists of the same finite list of affine functions of y
  at fixed depths, namely the legal reverse words at the root with
  multiplier at most B. In particular, with B=1 the minimum over depths 0
  through K is, for all sufficiently large K, one fixed affine function
  of y. The list persists through K+J for each fixed J, and
  through K+floor(c log base 3/2 of K) at density-one precisions for
  every positive c below 1/H_2(log base 3 of 2). On every fixed positive
  orbit, running highs have bounded ternary precision at this root.
  Among lowest-term rationals with odd numerator and odd denominator
  prime to three, the ternary limits of long positive record segments
  with varying starts are exactly the negative cycle phases with all
  reverse prefix multipliers below one through one lap. The entire set
  of ternary record limits is the closure of those phases.
  At −11, for every K≥1 and
  every such target, the least proper ancestor (depths 1 through K)
  is exactly (4y−1)/3. At y>1 all those proper ancestors exceed y.
authors:
  - OpenAI Codex research sessions (GPT-6, directed by Santiago Armstrong)
created: 2026-12-13
certificates: [check_minus_eleven_ancestors.py]
evidence: [check_minus_eleven_ancestors.json]
reviewed_by:
  - by: Claude review lane (Fable 5.2; independent subagent; directed by Santiago Armstrong)
    date: 2026-12-14
    link: REVIEW-2026-12-14-claude-review-lane.md
    scope: "The whole node at commit 28dcdcc, both parts: the site-count lemma and the constant 11 giving C_1 = e^11, count (1), the entropy count and density one, the one-orbit corollary, the statements at -11, the rising minimum, and the record-limit theorem (rational criterion and closure), every step and constant re-derived; the certificate with and without optimisation under four Python versions; nine independent scripts reproducing the receipt (748,260 starts, 99,948 hits, only leaf 15) and testing the list by brute force on 48 roots, the -11 claims on 3,720 targets and the record criterion on 15,348 rationals and all odd integers up to 30001 in absolute value; controls (the finite list fails exactly at the periodic roots -1, -5, -7, -17, -91, and the same argument gives true statements for 3x+5, 7, 13, 61). Verdict: holds with corrections of wording, applied (see History). Not checked: the asymptotic statements beyond K = 13 (by proof only); the regime N > k^2 of the site-count lemma on real segments (it never occurs; its steps and combinatorial core were tested for k <= 300); the papers cited in the Remarks, which are not inputs; novelty; no Lean. The reviewer is not an author of this node (author: Codex, GPT-6); it was launched by the Claude lane"
tags: [convergence, inverse-orbits, ternary-residues, boundedness, minimum-ancestor]
---

# Small Collatz ancestors and the ternary limits of record highs

## Statement

An ancestor of a positive odd integer $y$ at depth $h$ is a positive odd
integer $x$ with $U^h(x)=y$, where $U(x)=(3x+1)/2^{v_2(3x+1)}$.
Continue through 1 and allow every positive division exponent. Depth zero
is included unless the ancestor is called proper.

Fix coprime positive odd $p,q$ with $3\nmid q$. Suppose $-p/q$ does not
lie on a cycle of the odd-only map on rationals of odd denominator. This
includes points that later enter a cycle. For every fixed $B>0$ there is
a finite list of words, independent of $K$ and $y$, that gives **all**
ancestors $x\le By$ through odd depth $K$ whenever $K$ is sufficiently
large and $3^K\mid qy+p$. Each word gives one affine function of $y$
and one fixed depth.

* Apply reversed exponents $e_1,\ldots,e_h\ge1$ to the signed root,
  keeping positive integral reflected numerators
  $u_0=p$, $u_i=(2^{e_i}u_{i-1}+q)/3$. Put
  $F=2^{e_1+\cdots+e_h}/3^h$. The list consists of **exactly** the
  legal words with $F\le B$. Their positive sources are
  $F(y+p/q)-u_h/q$.
* There is a constant $C_q$ depending only on $q$ such that each of
  those words ends at a different positive odd $u_h\le C_q Bp$.
  Thus the list has at most $\lfloor(C_q Bp+1)/2\rfloor$ entries.
  The estimate below gives $C_1=e^{11}$.
* With $B=1$ the empty word is available. For all sufficiently large
  $K$, the minimum over depths $0$ through $K$ is one fixed affine
  function. The complete list also shows that the minimum at *exact*
  depth $h$, divided by $y$, tends uniformly to infinity as
  $h\to\infty$, $K\ge h$, with an empty depth assigned infinity.

The same list is eventually complete beyond the matched digits by any
fixed number of extra odd steps. On a set of precisions of natural
density one it stays complete for $\lfloor c\log_{3/2}K\rfloor$ extra
steps for every fixed $0<c<1/H_2(\log_3 2)$, where $H_2$ is the binary
entropy. Along any one positive odd orbit, a site that matches an
increasing number $K$ of ternary digits of the comparison root must
have a site $K$ steps earlier that is increasingly large relative to it.
Thus running highs along one orbit have bounded precision at that root.
Among odd-over-odd rationals with denominator prime to three, a ternary
limit of arbitrarily long finite record segments occurs exactly at a
negative cycle phase whose every reverse prefix through one lap has
multiplier below one. The full set of ternary record limits, including
irrational points, is the closure of these phases. The starts of those
segments may vary.

At $p=11,q=1$ the finite calculation gives a sharp result at **every**
precision $K\ge1$. The unique least proper source through depth $K$
is $(4y-1)/3$. For $K\ge2$ it is a multiple of three and has no odd
parents.

## Proof

### A uniform bound on the reflected product

Along a legal reverse path the positive numerator $u_i$ returns to
$u_{i-1}$ under the reflected odd map with numerator $3u_i-q$. A
nonperiodic target cannot be hit twice. All these odd sites are
distinct. Expanding the divisions into reflected shortcut steps, odd
$n\mapsto(3n-q)/2$ and even $n\mapsto n/2$, gives a segment of
distinct positive integers. A repeated shortcut state would make the
terminal odd site periodic. The construction uses only branches
whose states stay positive.

Here is an elementary uniform estimate to keep the numerical cutoff
reproducible. Let $O$ be any finite simple positive segment of these
reflected shortcut steps. For $k\ge1$ put $A=O\cap[1,2^k)$. Discard
from $A$ the sites in the final $k$ positions of $O$, leaving a set of
size $N$. The $k$-step images of those $N$ sites are distinct members
of $O$. Since $A$ consists of the least sites of $O$, the product of the
images is at least the product of the retained starts divided by
$2^{k^2}$, since at most $k$ retained factors below $2^k$ can be replaced by
smaller ones. The actual reflected logarithmic gain is at most
$s\ln3-k\ln2$ on a length-$k$ word with $s$ odd inputs. If $N>k^2$ the
mean $s$ is therefore greater than $5k/8-1$, since $3^5<2^8$.

The $N$ words are distinct. Two lifts of a residue modulo $2^j$ follow
its first $j$ branches and their $j$-step images differ by the odd
integer $3^{s_j}$. Induction gives one starting residue per word.
Give the words product weights $(5/8)^s(3/8)^{k-s}$ and bound their
geometric mean from below by the mean count just obtained. Their
total weight is at most one, so with $r=97/100$ we obtain
$$
   |A|\le k^2+k+(5/3)(2r)^k.
$$
The tilt estimate uses $4^8\le r^8 5^5 3^3$.

For the odd inputs $u$ of the segment this implies
$\sum_u(3u-1)^{-1}<11$. Below $2^{100}$ at most the initial odd site
can be a multiple of three, costing at most $1/8$. Summing the two
other odd classes $6j+1$ and $6j+5$ costs at most
$1/2+1/14+(1+100\ln2)/9$ by the harmonic sum bound. For
$2^k\le u<2^{k+1}$, $k\ge100$, each term is at most $(3/8)2^{-k}$.
The polynomial terms of the site count contribute less than $1/100$
using $(k+1)(k+2)\le2^{k/2}$, and the exponential terms contribute
at most $(5/4)r^{101}/(1-r)<2$. These bounds sum to less than 11.

Telescoping the reflected steps gives
$$
    \frac{u_h}{F}=p\prod_{i=1}^h\frac{3u_i}{3u_i-q}\le C_q p.
$$
For $q=1$ use $\ln(3u/(3u-1))\le1/(3u-1)$. For any allowed $q$,
the factors with $u\le q$ cost at most $(3q)^q$ altogether, by
distinctness and positivity. For $u>q$, their logarithms sum to at
most $(q/2)\sum 1/u<33q/2$. Thus $(3q)^q e^{33q/2}$ suffices in
general.

### Which words give small positive ancestors?

At depth $h\le K$, applying the same inverse exponents to $y$ and to
$-p/q$ gives corresponding positive site $x$ and signed site $-u_h/q$
with
$$
                 qx+u_h=F(qy+p).
$$
This holds at each prefix. Since $3^K\mid qy+p$ and $q$ is odd and
prime to three, legality on either side forces legality on the other,
one inverse step at a time. On the positive side an integral odd
predecessor $(2^e v-1)/3$ of a positive odd integer is positive.
Given its terminal numerator $u_h$, a legal word is unique because the
reflected forward trajectory is deterministic and can hit $p$ at
most once.

As $K\to\infty$ we have $qy+p\ge2\cdot3^K$. The product estimate
gives $x\ge F(y+p/q)/2$ uniformly once $qy+p\ge2C_qp$. Hence all
competitors $x\le By$ lie among words with $F\le2B$. Their endpoints
are at most $2C_qBp$, so this is a fixed finite set across *all* depths.
Every word with $F\le B$ yields $x\le By$, since $u_h\ge pF$.
Each of the finitely many remaining slopes exceeds $B$ and eventually
gives $x>By$. Taking $K$ past the depths and the finitely many crossing
thresholds proves the list assertion. In particular the least eventual
function minimizes slope and breaks a tie by largest $u_h$. The proof
bounds the candidate numerators. At a general root it does not give an
effective first-hit-time bound for each candidate.

### Inverse steps beyond the available ternary digits

A small ancestor just beyond depth $K$ must pass through a controlled
signed leaf at depth $K$. For fixed $p,q,B$ and integer $J\ge0$, count a
precision $K$ if **some** admissible $y$ has an ancestor $x\le By$ at
one of the depths $K,\ldots,K+J$. Only consider $K$ with
$2\cdot3^K\ge2C_qp$. There are at most
$$
               C_q p (B+1)(3/2)^J+1                                  \tag{1}
$$
such precisions in total.

Indeed let $x'$ be the depth-$K$ ancestor on the indicated path.
There are at most $J$ forward odd steps from $x$ to $x'$. The elementary
inequality $U(n)+1\le (3/2)(n+1)$ gives
$x'\le (3/2)^J(B+1)y$. The depth-$K$ slope is at most
$2(B+1)(3/2)^J$ by the lift estimate. Its signed leaf is consequently
at most $2C_qp(B+1)(3/2)^J$. Different precisions require different
odd leaves because a given leaf hits the nonperiodic $p$ only once.
Counting leaves proves (1). None of the additional $J$ reverse steps
was required to match the signed root.

In particular, for every fixed $J$, the same finite list is complete
through $K+J$ for all sufficiently large $K$.

With $J=0$ this is the exact-depth statement: for all but finitely many
$K$ no admissible $y$ has an ancestor $x\le By$ at exact depth $K$. A
target admissible at a precision $K\ge h$ is admissible at precision $h$,
so for every large $h$, every $K\ge h$ and every admissible $y$, each
ancestor at exact depth $h$ exceeds $By$. Here $B$ is arbitrary.

### Counting distinct signed arrival depths

Put $\alpha=\log_3 2$, $h=H_2(\alpha)<1$, where $H_2(u)=-u\log_2u-(1-u)\log_2(1-u)$, and $L(V)=1+\log_2(2V)$. For fixed odd $q$ and any positive odd off-cycle anchor $p$, the positive signed leaves $z\le Z$ that reach $p$ realize at most
$$
                   O_q\bigl(Z^h L(Z)^2\bigr)
$$
distinct odd arrival depths. The bound is uniform in $p$.

Use the shortcut on signed magnitudes, $S_q(v)=v/2$ for even $v$ and $S_q(v)=(3v-q)/2$ for odd $v$. Count an odd departure as one odd step. On the shell $2^k\le v<2^{k+1}$, call $v$ exceptional if its first $k$ shortcuts never reach a value at most $v/2$. With $s$ odd departures, the affine formula gives $S_q^k(v)\le 3^s v/2^k$, so an exceptional $v$ has $s>\alpha(k-1)$. The length-$k$ parity words occur once each in the shell. Indeed, translating a source by $2^i$ preserves its first $i$ parities and changes its time-$i$ state by the odd integer $3^{s_i}$. The shell therefore has $O(2^{hk})$ exceptional sites. To see the exponent directly, put $u=\alpha/(1-\alpha)>1$ and bound the binomial tail by $u^{-\alpha(k-1)}(1+u)^k=u^\alpha 2^{hk}$. Summing the shells gives $O_q(V^h)$ exceptional sites below $V$, including all $v\le 2q+2$ as additional stopping sites.

Starting at a site at most $V$, check for an exceptional or small site $b$ at each halving endpoint, including the initial site. At every other endpoint take the first certified halving. There are at most $L(V)$ halvings, each taking at most $L(V)$ shortcuts. From above $2q+2$ a positive trajectory must visit a positive small site before leaving the positive integers. Every trajectory thus reaches one of the $O_q(V^h)$ stopping sites within $O(L(V)^2)$ shortcuts. If it reaches $p$ first, its odd arrival depth is already $O(L(V)^2)$. Otherwise its remaining odd depth from $b$ is unique if it exists, since $p$ is off-cycle. Adding the possible initial clock offsets proves the bound with $V=Z$.

For (1), take $Z=2C_qp(B+1)(3/2)^J$. Each exceptional precision $K$ is an odd depth from some $z\le Z$ to $p$, giving $O_q(Z^h L(Z)^2)$ such precisions above the stated onset. For fixed $p,q,B$ and any $0<\varepsilon<1/h$, the allowance $J(K)=\lfloor(1/h-\varepsilon)\log_{3/2}K\rfloor$ therefore works on a set of natural density one. On $N\le K<2N$, insert the largest allowance on the interval. The exceptional count is $O_{p,q,B,\varepsilon}(N^{1-h\varepsilon}L(N)^2)=o(N)$, and summing dyadic intervals gives the density assertion.

For simultaneous integer anchors $q=1$, $1\le p\le P$, sum the fixed-anchor
bound over $p$ with $Z=2C_1P(B+1)(3/2)^J$ and $3^K\ge C_1P$. This gives
$O(PZ^h L(Z)^2)$ exceptional precisions. For fixed $B$, $\gamma,\delta>0$,
take $P=N^\gamma$ and $J=\lfloor\delta\log_{3/2}N\rfloor$.
The exceptional fraction on $[N,2N)$ tends to zero if
$(1+h)\gamma+h\delta<1$. This last statement concerns depths $K$ through
$K+J$ for all these nonperiodic integer anchors and all their positive lifts.

### A consequence along one positive orbit

Fix an odd positive start, write $x_t=U^t(x_0)$, and set
$K_t=v_3(qx_t+p)$. On any sequence of times with $K_t\to\infty$,
$$
                  x_{t-K_t}/x_t\longrightarrow\infty .
$$
In particular, the matching index exists eventually. Indeed
$x_t+1\le(3/2)^t(x_0+1)$ and $qx_t+p\ge 2\cdot3^{K_t}$ give $t\ge K_t$
for all sufficiently large $t$. Apply the exact-depth statement with
$h=K=K_t$ to the actual ancestor $x_{t-K_t}$. Applying the forward growth
bound once more, now to this ancestor, gives for every fixed start
$$
         t\ln(3/2)-K_t\ln(9/2)\longrightarrow+\infty .
$$
For unbounded $K_t$ along a subsequence this follows from
$x_{t-K_t}/3^{K_t}\to\infty$ whenever $K_t\to\infty$. For bounded $K_t$
the displayed difference goes to infinity directly.

Consequently the ternary precisions $K_t$ at strict running highs
$x_t>\max_{s<t}x_s$ are bounded along each orbit. Otherwise the actual
ancestor just exhibited would be larger than a running high. This holds for each fixed nonperiodic
negative rational comparison point. The bound may depend on the
point and the start. For instance $-13$ satisfies the nonperiodicity hypothesis. The
reflected numerator follows $13\to19\to7\to5\to7$, so 13 itself never returns.

### Which odd rational numbers can be limits of record highs?

Call $r\in\mathbb Z_3$ a record limit if there are positive odd orbit
segments of lengths tending to infinity whose endpoints strictly exceed
all preceding sites of their respective segments and converge to $r$ in
the ternary metric. A congruence modulo each fixed power of three must
hold eventually. The starting integer may vary between segments.

For a rational $r=a/q$ in lowest terms with $a,q$ odd, $q>0$ and
$3\nmid q$, the following is an exact criterion. The number $r$ must lie
on a negative odd-rational cycle, and, going backwards around that cycle
from $r$, the multiplier $F_j=2^{S_j}/3^j$ must be below one at every
nonempty prefix through one lap. Here $S_j$ is the sum of the first $j$
reverse exponents. Conversely every such phase is a record limit.

To prove necessity, denote a sequence of record endpoints by $y$.
Their real heights go to infinity because a segment ending in a strict
high has distinct positive sites. For the last $j$ odd steps, read the
exponents in reverse order. The $i$-th ancestor on the segment equals
$$
           F_i(y-A_i),\qquad A_i=\sum_{l=1}^i\frac{1}{3F_l}.
$$
Since every exponent is at least one, $A_i\le(3/2)^i-1$. For fixed $i$,
the strict record gives $F_i<y/(y-A_i)$ at large $y$. The possible
values $2^S/3^i$ are discrete above one and never equal one for $i\ge1$.
Thus $F_i<1$ eventually. At each fixed depth this leaves finitely many
words. Successive subsequences yield an infinite reverse word with
$F_i<1$ at every prefix. For each prefix, ternary convergence and the
inverse formulas show that the corresponding sites $z_i=F_i(r-A_i)$
have denominators dividing $q$. They have odd numerators and denominators,
so each step forward is exact and returns to the preceding site.

Now $A_i\ge i/3$ and hence $z_i<0$ for all sufficiently large $i$.
Fix any such site. Every further prefix has relative multiplier
$F_{i+j}/F_i<1/F_i$. If $z_i$ were nonperiodic, the finite signed
word list would allow only finitely many such prefixes. Thus every
sufficiently late $z_i$ is periodic. Following their deterministic
forward orbits shows that every site in the ray, including $r$, lies
on the same negative cycle. A positive site cannot return to a negative
site. The reverse word must follow that cycle at every step.

For sufficiency, repeat the indicated cycle backwards. The full-lap
multiplier is below one, so every nonempty prefix has multiplier below
one. At depth $d$, choose arbitrarily large positive odd $y$ congruent
to $r$ modulo $3^d$. All $d$ inverse steps lift to integers, and their
positive sources are $F_i(y-A_i)<y$. They form a segment with a strict
final high. Letting $d$ increase proves the claimed ternary convergence.

The same argument describes the full record-limit set, including its
irrational members. For an arbitrary ternary limit the diagonal selection
still gives a coherent legal word with every $F_i<1$. Conversely any
such word gives finite records by taking positive odd lifts at each depth.
Each length-$d$ prefix determines one target residue modulo $3^d$,
as the inverse has the form $(2^{S_d}y-D_d)/3^d$. Its integral endpoint
forces each prefix to be integral by reduction modulo successive powers
of three. Here $D_1=1$ for the first inverse step and
$D_{i+1}=2^{e_{i+1}}D_i+3^i$ for subsequent steps, so all $D_i$ are odd.

Periodically repeat this length-$d$ word. Each prefix multiplier of the
repetition is below one. Its fixed rational target is
$-D_d/(3^d-2^{S_d})$, a negative odd-over-odd rational with denominator
prime to three. It satisfies the same target congruence through depth $d$.
All its reverse steps are therefore exact, and it is one of the allowed
cycle phases. Every finite ternary neighborhood of any record limit thus
contains an allowed phase. The record-limit set is closed. If points of
the set approach $v$, then for each $d$ choose such a point congruent to
$v$ modulo $3^d$, and one of its strict record segments of length at least
$d$ in the same residue class. Their endpoints tend to $v$. This proves
the closure assertion.

For example, $-5$ and $-7$ are phases of the same negative odd cycle.
At $-7$ the reverse multipliers are $2/3$ and $8/9$, so it is a record
limit. At $-5$ the first multiplier is $4/3$, so it is excluded. No positive
integer, even or odd, can be a record limit. From such an integer,
every legal inverse step stays a positive integer, whereas
$F_i(r-A_i)<0$ eventually. The rational equivalence above uses the
specified parity. An infinite
sequence of records from one start could have an irrational ternary
limit, and the construction for an allowed phase uses varying starts.

### The root at minus eleven

For $q=1$, the reflected odd trajectory of 11 immediately reaches 1.
A proper word at $-11$ with $F\le2$ has positive signed magnitude at
most $22e^{11}<22(11/4)^{11}$. The [certificate](check_minus_eleven_ancestors.py)
routes every positive odd source through the resulting integer cutoff
of 1,496,519. It stops only at an already certified answer or a
repeated site, and aborts if its finite routing budget is exceeded.
Of 748,260 starts, 99,948 reach 11, including 11. Exactly one proper
source has $F\le2$. It is $15$, which reaches $11$ in one reflected
odd step of valuation two. Its positive lift is $(4y-1)/3$.

For an all-precision comparison, every signed magnitude on a path to 11
is at least 11. Among smaller odd values, $1,3$ reach 1, $5,7$ form a
cycle, and $9\to13\to19\to7$. The inverse identity now gives
$$
    u_h/F=11\prod_{j=1}^h(1+1/(2^{e_j}u_{j-1}))
            \le 11(23/22)^K .
$$
If $K\ge2$, $y+11\ge2\cdot3^K$ and
$4\cdot3^K+45>66(23/22)^K$ (true at 2 and preserved by increasing
$K$). Therefore
$$
      2(y+11-11(23/22)^K)>(4y-1)/3.
$$
Every other proper word has $F>2$ and its lift exceeds the stated
minimum. At $K=1$, $y\equiv1\pmod3$ forces an even inverse exponent,
with the least value attained at two. At $K\ge2$, $y\equiv7\pmod9$
makes the minimizing source divisible by three.

### What the inverse search sees at a rising minimum

Fix any $K,L\ge1$. The Chinese remainder theorem gives arbitrarily
large positive odd $y$ satisfying
$$
        y\equiv-11\pmod{3^K},\qquad y\equiv-5\pmod{2^{3L+1}}.
$$
Put $m_i=(9/8)^i(y+5)-5$. For $0\le i<L$ the next two odd steps
are $m_i\longmapsto (3m_i+1)/2\longmapsto m_{i+1}$, with exact
valuations one and two. Indeed $m_i+5$ is divisible by $16$ for
$i<L$, and substitution gives the second endpoint. For $y>1$ we have
$m_i<m_{i+1}<(3m_i+1)/2$. Thus $m_0,\ldots,m_L$ are the
successive strict suffix minima of this finite segment. Nevertheless
every positive odd ancestor of the initial $m_0=y$ within $K$ steps
exceeds $y$. A representative may be chosen between one and two common
moduli, so $K=L$ gives both depths of order $\log y$. This statement
concerns the observed segment. An escaping trajectory would require
the rise of its tail minima to persist forever.

For example, take $K=L=2$ and $y=763$. Its four forward steps are
$763\to1145\to859\to1289\to967$. The low sites rise from 763 to 859
to 967. The least proper ancestor of 763 through two steps is 1017.

## Certificates

The [receipt](check_minus_eleven_ancestors.json) records the routing
counts, maximum checked hit depth, and the unique qualifying proper
source. It also records an independent positive forward search over 23
targets through precision six and the four-step example. It also checks every
reverse word through depth eight whose prefix multipliers stay below one.
For each of the 313 words it reconstructs both a negative rational cycle
and a positive segment ending at a strict high. The comparisons
deciding the count use integer arithmetic.
The checker also verifies the rational constants used in the large-site
estimate.

## Remarks

Weaver establishes a logarithmic growth rate at nonperiodic rational
anchors and eventual terminal formulas at periodic anchors. Freelan
uses the signed transfer and a uniform reciprocal correction at
nonperiodic negative integers to bound sums of weights. The argument
here uses distinct leaf numerators to extract the entire eventual
list under a fixed positive source budget. Lean Assurance Lab gives a sharper uniform correction bound
for simple reflected integer paths avoiding 1. The notebook has earlier
examples of roots whose inverse searches miss smaller sources. Weaver
also treats a larger set defined by asymptotic inverse-word cost. Novelty
undetermined.
[Weaver, Theorem 7](https://rstation.ai/problems/collatz/papers/108)
· [Freelan, Proposition 4.3](../../../../sources/freelan-lab-2026-predecessor-density-growth.md)
· [Lean Assurance Lab, reflected product bound](https://rstation.ai/problems/collatz/papers/339)
· [Weaver, inverse-cost set, Theorem 4](https://rstation.ai/problems/collatz/papers/184)
· [Earlier inverse-only exclusions](../inverse-only-exclusions-short-forward/README.md)

## History

- 2026-12-14: independently reviewed (see `reviewed_by` and the review file); verdict holds with
  corrections of wording only, for both parts of the node (the list of small ancestors and the
  record-limit theorem). Applied: in the claim, the sentence about the minimum over depths 0 through K
  is moved back to the list of ancestors, of which it is the case `B = 1` (since the second commit it
  stood after the record-limit sentence, from which it does not follow), and the list is named as the
  legal reverse words with multiplier at most `B`; the proof now derives the "exact-depth statement"
  that the Statement and the one-orbit section refer to (it is count (1) with `J = 0`). Not applied:
  the suggestion to rename `h`, `u` and `r`, each of which has two meanings, and the remark that the
  record-limit theorem is a second result in the same node. No inequality, constant or proof step
  changed. Status set to `reviewed`.
