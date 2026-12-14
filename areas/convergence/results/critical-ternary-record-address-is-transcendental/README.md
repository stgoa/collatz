---
id: critical-ternary-record-address-is-transcendental
kind: result
title: The critical ternary address of Collatz record highs is transcendental
status: reviewed
claim: >
  For the unabsorbed positive odd-only 3x+1 map put λ = log₂3 and
  a_j = floor(jλ). Assuming Ridout's p-adic Roth theorem (used for this
  sentence only), the 3-adic integer v = sum over j ≥ 1 of
  3^(j−1) / 2^a_j is transcendental over the rationals. At every depth b
  its residue admits exactly one inverse word of length b having multiplier below
  one at every nonempty reverse prefix, and that word attains the largest
  possible total a_b. Positive odd targets y congruent to v modulo 3^b
  satisfy y > 3^floor((b−1)/2) for every b ≥ 1. There are infinitely
  many rational approximants R satisfying 0 < |v−R|₃ < H(R)^(−9/4)
  for the ordinary rational height H. Its unrestricted 3-adic rational
  approximation exponent equals 1 + limsup q_(n+1)/q_n for the convergent
  denominators of log₂3. For a convergent denominator q of log₂3 with
  next denominator Q, let R_q be the rational 3-adic number whose inverse
  word keeps the first letter of v and then repeats its next q letters
  periodically. Then v_3(v − R_q) = q + Q − 1, and for every ε > 0 each
  rational x of sufficiently large height with
  v_3(v − x) ≥ (2 + ε) log_3 H(x) is one of the R_q.
authors:
  - OpenAI Codex research sessions (GPT-6, directed by Santiago Armstrong)
created: 2026-12-13
assumes: [ridout-1958-p-adic-roth]
certificates: [check_critical_ternary_approximants.py]
evidence: [check_critical_ternary_approximants.json]
reviewed_by:
  - by: Claude review lane (Fable 5.2; independent subagent; directed by Santiago Armstrong)
    date: 2026-12-14
    link: REVIEW-2026-12-14-claude-review-lane.md
    scope: "The whole node at commit 55fd06b: every sentence of the claim against the proof, the floor identity and its failure at the next denominator, the exact valuation of v - R_q in exact integers for ten convergent pairs (up to 111,201 digits), reduced denominators and heights, the characterisation of approximants of exponent above two, the lift bound, the certificate and its receipt. Ridout's theorem is applied in Bilu's form at the places infinity and 3; Bilu's wording was compared with arXiv:0907.2098. Verdict: holds with minor corrections, applied (see History). Not checked: Ridout's original papers; the theorem numbers of the external references in the Remarks; novelty; the asymptotic statements numerically beyond ten convergent pairs (re-derived instead); no Lean. The reviewer is not an author of this node (author: Codex, GPT-6); it was launched by the Claude lane"
tags: [convergence, ternary-residues, record-highs, diophantine-approximation, mechanical-words]
---

# The critical ternary address of Collatz record highs is transcendental

## Statement

Use $U(x)=(3x+1)/2^{v_2(3x+1)}$ on positive odd integers, including
its fixed point 1. Reverse letters $e\ge1$ act by
$I_e(y)=(2^e y-1)/3$. Put $\lambda=\log_2 3$, $a_j=\lfloor j\lambda\rfloor$,
$a_0=0$ and $e_j=a_j-a_{j-1}$. The slope $\lambda$ is irrational by
unique prime factorization. The series
$$
          v=\sum_{j\ge1}\frac{3^{j-1}}{2^{a_j}}
$$
converges in $\mathbb Z_3$. Assuming [Ridout's theorem](../../../../sources/ridout-1958-p-adic-roth.md),
which is used for this sentence only, it is **transcendental over $\mathbb Q$**.
There are infinitely many rationals $R$ in lowest terms with nonzero
$|v-R|_3<H(R)^{-9/4}$, where $|3|_3=1/3$ and
$H(P/Q)=\max(|P|,|Q|)$. In the real metric the terms of the displayed
series lie in $[1/3,2/3)$, so its partial sums grow without bound.

More precisely, let $q_n$ be the continued-fraction denominators of
$\lambda$. For the valuation normalized by $v_3(3)=1$,
$$
  \limsup_{H(x)\to\infty,\ x\in\mathbb Q}
      \frac{v_3(v-x)}{\log_3 H(x)}
       =1+\limsup_{n\to\infty}\frac{q_{n+1}}{q_n}.
$$
This is an equality in the extended reals. No assertion about boundedness
of these partial quotients is required. The proof identifies a sequence
of rationals $R_q$, one for each continued-fraction denominator $q$ of
$\lambda$: $R_q$ is the ternary address of the word that keeps $e_1$ and
then repeats $e_2,\ldots,e_{q+1}$ periodically. This sequence contains every
sufficiently high approximation of exponent $2+\varepsilon$, for each fixed
$\varepsilon>0$. The real
absolute values of those distinguished rationals tend to infinity.

This ternary point describes positive finite record segments. At each
depth $b\ge1$ the displayed $b$ letters form the unique inverse word
at $v\bmod 3^b$ whose every prefix has multiplier below one. Its total
$a_b$ exhausts the division budget for such words. Every positive odd
$y$ in that class is the strict maximum at the end of the resulting
$b$-step positive segment and satisfies $y>3^{\lfloor(b-1)/2\rfloor}$.

## Proof

### The record residue and positive integer lifts

The forward affine map for the inverse letter $e$ is
$\phi_e(z)=(1+3z)/2^e$. It maps $\mathbb Z_3$ onto one class modulo
three and multiplies ternary distances by $1/3$. The first $b$ summands
of $v$ are exactly $\phi_{e_1}\circ\cdots\circ\phi_{e_b}(0)$.
Thus the word's legal target class is $v\bmod 3^b$. At a positive
odd target the integral inverse steps are positive odd, and their
exponents are exact when read forwards. Their multipliers are
$F_j=2^{a_j}/3^j<1$, so the $j$th inverse site is strictly below $y$
by the positive intercept of the forward composition.

For a competing word with all prefix multipliers below one, its total
through prefix $j$ cannot exceed $a_j$. After matching the first $j-1$
letters, the remaining allowance at step $j$ is $e_j$, either one or
two. To give an integral parent the letter must have the unique parity
solving $2^e z\equiv1\pmod3$ at the shared site $z$.
This forces exactly the displayed next letter, proving uniqueness.

The $b+1$ positive sites of this segment are distinct. A repetition
would force its strict terminal maximum to occur earlier.
In any string of $k$ consecutive letters among the $e_j$, the total
is at least $\lfloor k\lambda\rfloor$. There are at most $k+1$
different length-$k$ strings. Indeed the floors determining the letters
in a block depend on a fractional part $t$ via
$\lfloor t+j\lambda\rfloor$ for $1\le j\le k$, which have only $k$
breakpoints in $[0,1)$. Reversal preserves the number of strings.
For $k\ge1$, $b>2k$ gives $b-k+1>k+1$ blocks, so one forward
valuation word occurs at two different positive sources. If its
total is $s$, the formula $2^s z=3^k x+C$ at both starts shows
$2^{s+1}\mid x-x'$ because their endpoints are odd and $3^k$ is odd.
Both starts are below $y$, hence $y>2^{s+1}>3^k$. Choose
$k=\lfloor(b-1)/2\rfloor$. In the remaining case $k=0$ the first
letter requires $y\equiv2\pmod3$, so $y>1$. This also gives the
explicit bound $|y-v|_3>1/(9y^2)$ for each positive odd $y$, including
those in the other residue classes where $|y-v|_3=1$.

### A periodic approximation with one initial letter

Take consecutive continued-fraction convergents $p/q$ and $P/Q$ of
$\lambda$, omitting the initial equal denominators. Write
$\delta=q\lambda-p$. The determinant $pQ-Pq$ has absolute value one,
the consecutive errors have opposite signs, and $|\delta|<1/Q$.
These properties follow from the convergent recursion
$(P,Q)=a(p,q)+(p',q')$ with positive next partial quotient $a$.
It alternates determinant signs, and replacing $a$ by the complete
quotient (strictly between $a$ and $a+1$) puts $\lambda$ between
$p/q$ and $P/Q$. The distance between those fractions is $1/(qQ)$.

For $1\le j<Q$ and any integer $s$ express
$(s,j)=u(p,q)+w(P,Q)$, with integral coefficients by that determinant.
If $w=0$ then $|j\lambda-s|\ge|\delta|$. Otherwise $u,w$ are nonzero
and have opposite signs because $0<j<Q$. The two summands of
$j\lambda-s=u\delta+w(Q\lambda-P)$ have the same sign, again giving
$|j\lambda-s|\ge|\delta|$. It follows that for $1\le j<Q$,
$$
       \lfloor(q+j)\lambda\rfloor=p+\lfloor j\lambda\rfloor .
$$
Indeed adding $\delta$ to $j\lambda$ cannot cross an integer. An exact
arrival at an upper integer would make $(q+j)\lambda$ integral.
Taking successive differences gives $e_{q+j}=e_j$ for $2\le j<Q$.

Keep $e_1$ and then repeat $e_2,\ldots,e_{q+1}$ periodically. Its
ternary address $R_q$ is rational and agrees with the original word for
at least $L=q+Q-1$ letters. Thus $|R_q-v|_3\le3^{-L}$ by the distance
formula for $\phi_e$. No sign condition on the periodic continuation
is needed for this estimate.

At $j=Q$ the next convergent error $Q\lambda-P$ has opposite sign
and smaller magnitude than $\delta$. Consequently the floor identity
above fails by exactly one at $j=Q$, while it still holds at $j=Q-1$.
The next letters of the two addresses differ at position $q+Q$.
The choices 1 and 2 select different target classes modulo three,
so contraction at the shared letters gives the exact valuation
$v_3(v-R_q)=q+Q-1$.

### Reduced denominators and heights

Put $B_i=a_{i+1}-a_1$. For large $q$,
$B_q=p$ since $\{\lambda\}+\delta\in(0,1)$. The repeated block is a
cyclic rotation of the rational mechanical word of slope $p/q$. To see
this, at indices $1\le j\le q+1$ that are not multiples of $q$,
$|j(\lambda-p/q)|<1/q$ for large $q$, and $jp/q$ is at least $1/q$
from an integer. Its floor therefore agrees with that of $j\lambda$.
At $j=q$ use the lower rational floor at $\delta>0$, or the rational
floor displaced by a sufficiently small negative intercept at
$\delta<0$. Taking the differences between indices $1,\ldots,q+1$
gives the stated rational mechanical block. It is primitive because if its
period divided $q$ properly and it were $r>1$ repetitions of a block,
both its total $p$ and its length $q$ would be divisible by $r$.

Write
$$
 D=2^p-3^q,\qquad
 C=\sum_{i=1}^{q}3^{i-1}2^{p-B_i}.
$$
The repeated block has address $C/D$ by the geometric series in
$\mathbb Q_3$, and $R_q=\phi_1(C/D)=(D+3C)/(2D)$.
Here is an elementary exact denominator check. For intercepts $k/q$,
$0\le k<q$, the phase numerators are
$$
 N_k=\sum_{j=1}^{q}3^{j-1}2^{p-\lfloor(jp+k)/q\rfloor}.
$$
These are all phases because shifting one letter sends $k$ to $k+p$
modulo $q$, which is one cycle. Their common proposed denominator $D$
is prime to six. Rotation preserves their reduced denominators, since
each phase obeys $z=\phi_e(z')$ with $2$ and $3$ invertible modulo
$D$. For $0\le k<q-1$ exactly one internal floor, at an index
$1\le j<q$, changes between $N_k$ and $N_{k+1}$. The difference is
a nonzero product of powers of two and three up to sign. Thus the
common divisor cancelled from $D$ in every phase must be one. In
particular $\gcd(C,D)=1$. Both $C,D$ are odd, so $D+3C$ is even,
and $\gcd(D+3C,D)=1$. The reduced fraction for $R_q$ therefore has
denominator $|D|$ and numerator of absolute value $|D+3C|/2$.

Uniformly $B_i=i\lambda+O(1)$. Hence
$C=2^p\sum_{i=1}^q3^{i-1}/2^{B_i}\asymp q3^q$.
The determinant gives $1=Q|\delta|+q|Q\lambda-P|$, and the second
error is smaller than $|\delta|$ by the convergent recursion. Thus
$1/(Q+q)<|\delta|<1/Q$, giving
$|D|=3^q|2^{-\delta}-1|\asymp3^q/Q$. Thus the numerator has
magnitude comparable to $q3^q$, the height has the same order, and
$|R_q|_\infty\asymp qQ$, with negative sign for $\delta>0$ and positive sign for $\delta<0$ at all sufficiently late convergents. The error valuations are
strictly increasing, so these rational approximants are distinct.

### Which rationals can give exponents above two?

Suppose $x=a/b$ is reduced and $h=H(x)$ is large.
Only ternary-integral $x$ require consideration, so $3\nmid b$.
Choose the first sufficiently late $q$ for which
$3^{Q-1}>2C_0 hq$, where $H(R_q)\le C_0q3^q$. Its preceding
convergent has next denominator $q$, so its failed inequality gives
$q\le\log_3h+O(\log\log h)$ (use $q_{\rm prev}\le q$).
If $x\ne R_q$, their nonzero integer determinant has magnitude
at most $2hH(R_q)<3^{q+Q-1}$. Both reduced denominators are ternary
units, so $v_3(x-R_q)<q+Q-1$. The exact valuation of $v-R_q$ and the strong triangle
inequality imply
$$
 v_3(v-x)=v_3(x-R_q)\le \log_3(2hH(R_q))
          \le 2\log_3h+O(\log\log h).
$$
For any family of rationals with bounded real absolute value this
estimate holds at all sufficiently large heights, since
$|R_q|_\infty\to\infty$. Along the distinguished approximants the
upper limit of the exponents is $1+\limsup Q/q$, because
$\log_3 H(R_q)=q+O(\log q)$. Infinitely often $Q/q\ge3/2$.
Indeed a smaller ratio is followed by one at least $1+q/Q>5/3$.
Thus the upper limit exceeds two and the bound outside the sequence
proves the exact formula.

For distinct ternary-integral rationals $v$ and $R$ the nonzero
integer determinant gives $|v-R|_3\ge1/(2H(v)H(R))$. This rules
out rational $v$. On the subsequence with $Q/q\ge3/2$, the exact
valuations and heights yield infinitely many distinct approximants of
exponent greater than $9/4$. Suppose $v$ were algebraic. Ridout's theorem
in Bilu's form, with $S=\{\infty,3\}$, $\alpha_3=v$, $\alpha_\infty=0$ and
$\varepsilon=1/4$, allows only finitely many rationals $\xi$ with
$\min(1,|\xi|_\infty)\cdot\min(1,|v-\xi|_3)<H(\xi)^{-9/4}$. The first factor
is at most one, so each of the infinitely many approximants above is a
solution, a contradiction. Waldschmidt's form in the source node is not the
one used. [Ridout's theorem](../../../../sources/ridout-1958-p-adic-roth.md)

## Certificates

The [certificate](check_critical_ternary_approximants.py) computes the
continued fraction using integer comparisons of powers of two and
three. It checks the following initial overlaps by comparing rational
addresses against an independently evaluated truncated ternary series.
It verifies that the next ternary digit differs and that the balanced repeated block has its full predicted denominator. It also checks all least
positive odd lifts through depth 80 and replays their positive record
segments. [Generated receipt](check_critical_ternary_approximants.json)

| Convergent $p/q$ | Next denominator $Q$ | Matched ternary digits $q+Q-1$ | Real sign |
|---|---:|---:|---:|
| $3/2$ | 5 | 6 | negative |
| $8/5$ | 12 | 16 | positive |
| $19/12$ | 41 | 52 | negative |
| $65/41$ | 53 | 93 | positive |
| $84/53$ | 306 | 358 | negative |

## Remarks

López and Stoll study outputs in the ternary metric for critical
Sturmian parity words. In the author's TeX for Appendix A,
equation (15), De Jesús uses the series with exponent
$-\lceil j/x\rceil$ for slopes $x=[0;a_1,a_2,\ldots]$
with every $a_i\ge4$. His Proposition A.1 controls the ternary
approximation by rational endpoints in that range and Corollary A.3
gives a Liouville example. The critical choice here is
$x=1/\lambda=\log_3 2$, whose first partial quotient is one.
For irrational $1/x$, the ceiling adds one to each floor, so his
normalization would give $v/2$ at the critical choice. At this value
the real series diverges. The proof above uses the
one-letter initial segment to control both signs of the convergent
error. Novelty undetermined.
[López–Stoll, Part II](https://arxiv.org/abs/2101.12747)
· [De Jesús, Appendix A](https://hexagonmath.org/pdf/2612.01479v1#page=14)
· [Author's TeX, equation (15)](https://github.com/innerlightr-wq/collatz-two-block-occupation/blob/f6900a13ecfc898e1879ffa3bd634e08219c99b3/notes/lopez-stoll-staircases/staircase.tex#L1004-L1011)

The balanced-cycle denominator used here is proved above and also appears in earlier work. Stronger source bounds for individual positive integers following a mechanical word are known, with ineffective constants. [Lean Assurance Lab, Theorem 2 and §3](https://rstation.ai/problems/collatz/papers/326)

The positive lifts realize arbitrarily long finite records with
varying starts. Whether the record highs from a single positive integer orbit approach this
point at unbounded precision remains open.

## History

- 2026-12-14: independently reviewed (see `reviewed_by` and the review file); verdict holds with
  corrections, all minor. Applied: the claim and the Statement now say that the transcendence, and only
  it, assumes Ridout's theorem; the claim says "of length b"; its last sentence, which pointed to a
  "displayed sequence" defined nowhere, now defines the rationals `R_q` and states their exact valuation
  (both taken from the proof); the last paragraph of the proof names the form of Ridout's theorem that
  is applied (Bilu's, at the places infinity and 3); one check of the certificate that could not fail
  is replaced by a real forward replay (the receipt is unchanged). Not applied: a cross-reference to
  `mechanical-word-exact-denominator`, whose coprimality statement the reviewer says is re-proved here.
  No constant and no proof step changed. Status set to `reviewed`; the node stays conditional on
  Ridout's theorem for the transcendence.
