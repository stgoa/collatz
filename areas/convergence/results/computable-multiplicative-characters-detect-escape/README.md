---
id: computable-multiplicative-characters-detect-escape
kind: result
title: Computable multiplicative characters distinguish escape from eventual periodicity
status: written
claim: >
  For every prime q there is a computable completely multiplicative character
  into the q-th roots of unity whose values on the positive odd states are
  normal on every nonperiodic 3x+1 trajectory. One algorithm computes the
  characters jointly, and Haar-almost every such family works on all seeds,
  also for the additive controls 5, 7, 13 and 61. Periodic tails have periodic
  readings. In contrast the primitive cubic character modulo nine is never
  normal on a positive odd 3x+1 orbit.
authors:
  - Codex research team (GPT-6, directed by Santiago Armstrong)
created: 2026-12-08
depends_on: [squareclass-rank-of-shortcut-odd-step-outputs]
certificates: [check_sign_probabilities.py]
evidence: [check_sign_probabilities.json]
tags: [odd-only, normality, squareclasses, computability, multiplicative-functions]
---

# Computable multiplicative characters distinguish escape from eventual periodicity

## Statement

For each prime q let μ_q be the group of q-th roots of unity. Give each odd prime an independent uniform value in μ_q, fix the value of 2 to one, and extend completely multiplicatively. Choose the rows for different q independently. This product probability is the Haar law on the space of character families.

For Haar-almost every family $(\chi_q)_q$, the following holds simultaneously for every q, every positive odd seed s and every d in {1,5,7,13,61}. Write $x_0=s$ and let $x_{i+1}$ be the odd part of $3x_i+d$. If the orbit has no repetition, then for every k ≥ 1 and every word w of k symbols in μ_q, the overlapping frequency of w among $\chi_q(x_0),\ldots,\chi_q(x_{N-1})$ tends to $q^{-k}$. This is normality in an alphabet of size q. An even initial integer can first be divided by its power of two.

There is one **computable family** with these properties. Given q and an integer n, a single algorithm returns the exponent of $\chi_q(n)$ relative to $\exp(2\pi i/q)$. For this family and any one q, the trajectory escapes to infinity if and only if the readings are normal. Indeed a positive integer trajectory with no repetition eventually leaves every finite set. A repetition makes the trajectory and its readings eventually periodic. A periodic tail of period p has at most p different length-k words, fewer than $q^k$ once k is large enough. The criterion concerns infinite frequencies. Observing a finite string does not certify escape.

For the explicit primitive cubic character modulo nine, the readings after the first step of every positive odd 3x+1 trajectory fail ternary normality. This assertion makes no assumption about the eventual fate of the orbit.

## Proof

**Power classes in a short block.** Fix a prime q, put $C_q=32(q+1)^2$, and consider u shortcut steps starting at $n>2^{C_q u^2}$. The shortcut halves an even input and sends an odd input x to $(3x+d)/2$. The m odd **inputs** in this block have rank at least m−3 in the vector space of positive rationals modulo q-th powers. We prove this extension of the short-block squareclass argument. [Squareclass precursor](../squareclass-rank-of-shortcut-odd-step-outputs/README.md)

For $x_t=T_d^t(n)$ and the number $a_t$ of odd departures strictly before clock t, set $D=3^u$ and $z=Dn$. Unrolling the shortcut maps gives
$$
 x_t=\frac{3^{a_t}}{2^tD}(z+h_t),\qquad
 h_t=d\sum_{b<t:\,x_b\text{ odd}}2^b3^{u-a_{b+1}} .
$$
All shifts lie in $[0,H]$ with $H=61\cdot6^u$. At the selected odd input times the shifts are distinct, since each intervening departure from an earlier selected site adds a positive term. The first shift may be zero.

For a relation take representatives $0\le e_t<q$ of its coefficients. On the vector space of relations consider the three linear forms $\sum e_t$, $\sum e_t a_t$, $\sum e_t t$ modulo q. If a nonzero relation lies in their common kernel, the polynomial
$$
              P(Z)=\prod_t (Z+h_t)^{e_t}
$$
has degree $s=qk$ for some $1\le k\le u$, and $P(z)$ is a rational q-th power by the affine identity, hence an integer q-th power. The polynomial itself cannot be a q-th power because at least one root −hₜ has multiplicity strictly between zero and q, and these roots are distinct.

Here is an explicit height bound ruling this out. Expand $\prod_t(1+h_t W)^{e_t/q}=\sum_{j\ge0} b_j W^j$. With $A=\max(2,mH)$, we have $|b_j|\le A^j$. Each single binomial coefficient has absolute value at most one, and the number of ways of distributing total j among at most m factors is at most $m^j$. The integer $q^j j!$ clears the denominator of $b_j$, since each binomial product has denominator dividing $q^j\prod r_t!$, with $\sum r_t=j$ and $\prod r_t!\mid j!$. Put $Q=q^k k!$ and $B(Z)=\sum_{j=0}^k b_j Z^{k-j}$. Then $QB$ has integer coefficients. For $z\ge2A$ the geometric tail gives $|P(z)^{1/q}-B(z)|\le 2A^{k+1}/z$. If $z>2QA^{k+1}$ an integer root must equal $B(z)$.

The nonzero integer polynomial $Q^q(P-B^q)$ has all coefficients of magnitude at most $M=2Q^q(k+1)^q(2A)^s$. This follows by coefficient convolution for $B^q$ and expansion of the monic factors of P. Its roots have absolute value at most $1+M$, by dominance of the leading term beyond that radius. Both $2QA^{k+1}$ and $1+M$ are below $2^{C_q u^2}$ by the inequalities $\log_2 A\le10u$, $\log_2 Q\le u(q+u)$, $s\le qu$ and $\log_2(k+1)\le u$. This contradicts the assumed height. The three forms are therefore injective together on the space of relations, proving the rank bound.

**From rank to a probability.** For m odd integers, record their prime exponents modulo q as vectors. If these vectors have rank r, the linear map from the independent prime exponents of the random character to the m output exponents has a uniformly distributed image of size $q^r$. Each event on the list has probability at most $q^{m-r}$ times its probability for independent uniform letters. No coordinate of 2 occurs in an odd input. On the high blocks just proved this factor is at most $q^3$.

**A finite probability bound.** Let $C_m(w)$ count occurrences wholly inside m letters and put $p=q^{-k}$. Under independent uniform letters the mean is p(m−k+1) for m≥k. For 0<α≤1 and m≥2k/α,

$$
 \Pr\bigl(|C_m(w)-pm|>\alpha m\bigr)
 \le 2k\exp\bigl(-\alpha^2m/(4k)\bigr).                       \tag{1}
$$

Group starting positions by residue modulo k. Within a group the indicators are independent Bernoulli variables, and its size is at most 2m/k. A deviation in (1) requires some group to deviate from its mean by more than αm/(2k). For a sum of t independent Bernoulli variables the two-sided probability of deviation at least z is at most 2 exp(−2z²/t). To see this, the log moment generating function of one centered Bernoulli variable vanishes to first order at zero and has second derivative at most 1/4 everywhere (the variance under exponential tilting). Multiply the resulting bounds and optimize the exponential Markov inequality. The union over the k groups gives (1).

Fix q, the seed, map, word, tolerance 0<ε≤1 and an octave $2^L\le N<2^{L+1}$. Set

$$
 u=\lfloor\sqrt{L/(4C_q)}\rfloor,\qquad
 \alpha=\epsilon/4,\qquad \eta=\epsilon/56.
$$

Define the bad event to be empty if $x_0,\ldots,x_N$ contain a repetition. Otherwise it means that the frequency $C_N(w)/N$ differs from p by more than ε. This event is decidable from a finite prefix of the orbit and finitely many prime-character values. No decision about the infinite orbit enters the test.

Let P be the number of shortcut steps through arrival at $x_N$. Multiplying the odd-step equations gives

$$
 P\le \log_2 s+N\log_2(3+d)\le 7N
$$

as soon as N≥log₂s. Before that arrival the shortcut states are also distinct. A repeated even state would force the next odd state to repeat, since every intervening even step halves and cannot return to the same even state on that run.

Partition the P clocks into full blocks of u and a last remainder. Ignore that remainder, full blocks starting at or below $2^{C_q u^2}$, and full blocks with fewer than ηu odd inputs. The number of ignored letters is at most

$$
       u(2^{L/4}+1)+7\eta N.
$$

Indeed each low block has a different starting value, and the total shortcut length of the sparse blocks is at most P. At most k(P/u+1) word starts cross block boundaries. Choose L large enough that u≥448k/ε², $u(2^{L/4}+1)\le\epsilon 2^L/8$ and $k(7/u+2^{-L})\le\epsilon/4$. All these conditions, as well as N≥log₂s, hold beyond a computable octave. Then the ignored letters cost at most εN/4, the boundaries at most εN/4, and every retained block has m≥2k/α letters.

Call a retained block atypical when its own count differs from pm by more than αm. The expected fraction of all N letters in atypical blocks is at most $2kq^3\exp(-\alpha^2\eta u/(4k))$, by (1), the factor $q^3$ and the sum of the block sizes. This estimate uses linearity of expectation with deterministic block sizes. Typical blocks contribute total error at most αN. Each remaining internal count has error at most its block size. The bad event therefore requires more than εN/4 letters in atypical blocks. Markov's inequality proves

$$
 \Pr(\mathrm{bad\ at\ }N)
 \le \frac{8kq^3}{\epsilon}\exp\!\left(-\frac{\epsilon^3 u}{3584 k}\right).     \tag{2}
$$

**All prefix lengths and all seeds.** In octave L use the L integers $N=2^L+\lfloor j2^L/L\rfloor$ for $0\le j<L$. The sum over octaves of L times (2) converges with a computable tail. For example, group the octaves by the integer u. Each group has total weight O((u+1)³) before the exponential factor, since $4C_qu^2\le L<4C_q(u+1)^2$. A geometric tail bounds the resulting polynomial times exponential series beyond a computable index. Thus almost surely only finitely many bad events occur on this grid, by bounding the probability of the union beyond each successive cutoff. The ratio of adjacent grid points tends to one, including across octave boundaries. Adding a letter creates at most one new full occurrence of w, so normalized counts between grid points have the same limit. Intersect the probability-one statements over primes q, positive odd seeds, the five maps, all finite words and ε = $2^{-j}$ for positive integers j. On a nonperiodic orbit every prefix passes the distinctness test. This proves Haar-almost sure simultaneous normality.

**Constructing one computable family.** Enumerate the tuples (prime q, seed, d, word, tolerance) by j=1,2,… . Effectively choose for tuple j a starting octave so that (2) applies and the sum of its grid-event bounds from there on is smaller than $2^{-j-2}$. Keep those tests. Their total bad probability is at most 1/4, and the omitted tail of their enumeration has a computable upper bound tending to zero. More explicitly, truncate first to finitely many tuples by the geometric budget, then truncate each retained tuple to finitely many octaves by (2).

Let G be the complement of their union. Each event and its complement are determined by finitely many coordinates. Iterate the finite orbit and factor its recorded integers to find those coordinates. For every cylinder I prescribing finitely many character values on odd primes, the probability of G∩I is computable. Indeed, for finitely many tests count the satisfactory assignments on the union of their finite prime supports and those of I. This gives the exact cylinder measure after excluding those tests. Subtracting the computable bound for all remaining tests gives a lower bound, and keeping the finite-test value gives an upper bound. The two can be made arbitrarily close.

Begin at the whole space, with remaining measure at least 3/4. Enumerate the coordinates (q, odd prime). At each coordinate compute successively tighter lower bounds for the remaining measure in all q possible child cylinders. At least one child's remaining measure is positive, so eventually one has a certified positive lower bound. Choose it, breaking ties in a fixed order. The nested choices determine a computable assignment. Every prefix cylinder meets G, and G is closed, so the resulting assignment lies in G. Factoring any input and multiplying its chosen prime-character values computes the requested character on all positive integers. Its retained frequency tests imply the stated normality on every nonperiodic orbit. The procedure terminates for each requested character value. Its finite searches can be very large.

**The fixed cubic character.** Put $\omega=\exp(2\pi i/3)$. Since 2 generates the six units modulo nine, $\psi(2^j\bmod9)=\omega^j$ defines a character on them. Its conductor is nine since the units modulo three admit no character of order three. All odd outputs of positive 3x+1 are units modulo three, so any initial exception costs a single site. The choice of a character's value at 2 has no effect on readings at odd integers.

For $a_i=v_2(3x_i+1)$ the equation $x_{i+1}\equiv(3x_i+1)2^{-a_i}\pmod9$ determines the next residue from the current one and $a_i$. Given the initial unit and h positive exponents of total at most $\alpha h$, at most $6\binom{\lfloor\alpha h\rfloor}{h}$ length-h reading words can occur, by counting the possible positive exponent vectors. Set $\alpha=8/5$. The fraction of all $3^h$ words covered by this list tends to zero exponentially, since
$$
 \binom{\lfloor\alpha h\rfloor}{h}
 \le \left(\frac{\alpha^\alpha}{(\alpha-1)^{\alpha-1}}\right)^h,
 \qquad 8^8<3^8 5^5.
$$
The binomial bound follows from $(1+t)^n\ge\binom nh t^h$ at $t=1/(\alpha-1)$.

If the readings were ternary normal, then for fixed h the limiting frequency of starting positions in this list would be at most its cardinality divided by $3^h$. Every window outside the list costs more than $\alpha h$ divisions. Summing over the full h-windows inside a prefix counts each division at most h times. Letting the prefix length tend to infinity and then taking $h\to\infty$ therefore forces $\liminf_N N^{-1}\sum_{i<N}a_i\ge8/5$.

On a nonperiodic positive orbit, $x_i\to\infty$. The telescoping identity
$$
 \sum_{i<N} a_i=\log_2(x_0/x_N)+\sum_{i<N}\log_2(3+1/x_i)
$$
gives an upper limiting mean at most $\log_2 3<8/5$, as $3^5<2^8$. On an eventually periodic orbit the character readings are themselves eventually periodic. This proves the assertion for the fixed character in both cases.

## Certificates

The [finite certificate](check_sign_probabilities.py) enumerates the possible twelve-sign binary strings after the odd seeds 27 and 63. Their projected ranks are eleven and twelve. At 27 the comparison factor is two, and the count of the overlapping word 010 differs from the independent-sign law. At 63 the entire finite sign law agrees with the independent one. It also enumerates a ternary reading distribution, replays the modulo-nine recurrence and verifies the entropy inequality. These checks exercise the linear comparison and fixed-character contrast directly. They also replay actual periodic orbits at d = 1, 5, 7, 13 and 61 and verify an omitted word for each. The finite ranges and exact probabilities are in the [receipt](check_sign_probabilities.json).

## Remarks

Fish proved that independent fair signs on the primes, extended completely multiplicatively, almost surely give a normal binary sequence in the ordinary order 1,2,3,… . Sampling instead at successive states of an actual Collatz trajectory requires control of the squareclasses on those states. Here the short-block rank controls that sampling. No normality assertion about the Liouville function follows. The explicit cubic character and the constructed ternary character have opposite readings in the sense of normality on every hypothetical escaping trajectory. An implication from normality of the constructed character to normality of the fixed character along such a trajectory would exclude escape. Establishing that implication remains open. The character argument also permits nontrivial periodic orbits. The statement assumes neither abc nor a probabilistic model of the Collatz steps. Novelty beyond the comparisons above is undetermined. [Fish, *Liouville random functions and normal sets*](https://arxiv.org/abs/math/0509315)

## History

2026-12-08. Written from a short-block rank estimate for classes modulo q-th powers and a construction of computable multiplicative characters.
