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
  readings. On each escaping orbit, dividing the character by any periodic
  function of the state still gives normal readings, so the limiting prediction
  error is exactly 1−1/q. On each periodic tail some prediction agrees exactly.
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

A **periodic prediction** is a table $f:\mathbb Z/M\mathbb Z\to\mu_q$ for a fixed integer $M\ge1$. Write $f(x)$ for the value at its residue. For Haar-almost every family $(\chi_q)_q$, the following holds simultaneously for every q, every periodic prediction, every positive odd seed s and every d in {1,5,7,13,61}. Write $x_0=s$ and let $x_{i+1}$ be the odd part of $3x_i+d$. If the orbit has no repetition, then for every k ≥ 1 and every word w of k symbols in μ_q, the overlapping frequency of w among the error letters $\chi_q(x_i)/f(x_i)$ for $0\le i<N$ tends to $q^{-k}$. This is normality in an alphabet of size q. The constant predictor one gives normality of the character readings themselves. An even initial integer can first be divided by its power of two.

There is one **computable family** with these properties. Given q and an integer n, a single algorithm returns the exponent of $\chi_q(n)$ relative to $\exp(2\pi i/q)$. For this family and any one q, the trajectory escapes to infinity if and only if the readings are normal. Indeed a positive integer trajectory with no repetition eventually leaves every finite set. A repetition makes the trajectory and its readings eventually periodic. A periodic tail of period p has at most p different length-k words, fewer than $q^k$ once k is large enough. The criterion concerns infinite frequencies. Observing a finite string does not certify escape.

For every escaping orbit and each periodic prediction, normality of the error letters gives the **exact limiting disagreement rate**
$$
 \lim_{N\to\infty}\frac1N\#\{0\le i<N:\chi_q(x_i)\ne f(x_i)\}=1-1/q.
$$
Indeed, equality of the two readings means that the error letter is one. This gives rate 1/2 for binary predictions and 2/3 for ternary predictions. On every eventually periodic orbit some M and f agree at every site of the periodic tail. Take M larger than every state on that tail and assign its distinct residues the corresponding character values.

For **any** ternary sequence normal along an escaping orbit of these maps, the lower disagreement density against every periodic prediction exceeds 1/256. This weaker numerical bound holds without constructing the ternary sequence. Consequently no periodic prediction can itself have normal ternary readings on any positive trajectory of these maps. This includes the primitive cubic character modulo nine on the 3x+1 orbit after its first odd step.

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

**From rank to a probability.** For m odd integers, record their prime exponents modulo q as vectors. If these vectors have rank r, the linear map from the independent prime exponents of the random character to the m output exponents has a uniformly distributed image of size $q^r$. Each event on the list has probability at most $q^{m-r}$ times its probability for independent uniform letters. No coordinate of 2 occurs in an odd input. Dividing each reading by its fixed predicted value translates this image to a coset of the same size. The fair independent law on all m letters is invariant under that translation. Thus the same upper bound applies to every event on the error letters. On the high blocks just proved this factor is at most $q^3$.

**A finite probability bound.** Let $C_m(w)$ count occurrences wholly inside m letters and put $p=q^{-k}$. Under independent uniform letters the mean is p(m−k+1) for m≥k. For 0<α≤1 and m≥2k/α,

$$
 \Pr\bigl(|C_m(w)-pm|>\alpha m\bigr)
 \le 2k\exp\bigl(-\alpha^2m/(4k)\bigr).                       \tag{1}
$$

Group starting positions by residue modulo k. Within a group the indicators are independent Bernoulli variables, and its size is at most 2m/k. A deviation in (1) requires some group to deviate from its mean by more than αm/(2k). For a sum of t independent Bernoulli variables the two-sided probability of deviation at least z is at most 2 exp(−2z²/t). To see this, the log moment generating function of one centered Bernoulli variable vanishes to first order at zero and has second derivative at most 1/4 everywhere (the variance under exponential tilting). Multiply the resulting bounds and optimize the exponential Markov inequality. The union over the k groups gives (1).

Fix q, the seed, map, modulus, prediction table, word, tolerance 0<ε≤1 and an octave $2^L\le N<2^{L+1}$. Set

$$
 u=\lfloor\sqrt{L/(4C_q)}\rfloor,\qquad
 \alpha=\epsilon/4,\qquad \eta=\epsilon/56.
$$

Define the bad event to be empty if $x_0,\ldots,x_N$ contain a repetition. Otherwise it means that the frequency $C_N(w)/N$ on the error letters differs from p by more than ε. This event is decidable from a finite prefix of the orbit and finitely many prime-character values. No decision about the infinite orbit enters the test.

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

**All prefix lengths and all seeds.** In octave L use the L integers $N=2^L+\lfloor j2^L/L\rfloor$ for $0\le j<L$. The sum over octaves of L times (2) converges with a computable tail. For example, group the octaves by the integer u. Each group has total weight O((u+1)³) before the exponential factor, since $4C_qu^2\le L<4C_q(u+1)^2$. A geometric tail bounds the resulting polynomial times exponential series beyond a computable index. Thus almost surely only finitely many bad events occur on this grid, by bounding the probability of the union beyond each successive cutoff. The ratio of adjacent grid points tends to one, including across octave boundaries. Adding a letter creates at most one new full occurrence of w, so normalized counts between grid points have the same limit. Intersect the probability-one statements over primes q, positive odd seeds, the five maps, all moduli and their finite prediction tables, all finite words and ε = $2^{-j}$ for positive integers j. On a nonperiodic orbit every prefix passes the distinctness test. This proves Haar-almost sure simultaneous normality.

**Constructing one computable family.** Enumerate the tuples (prime q, seed, d, modulus M, prediction table f, word, tolerance) by j=1,2,… . Effectively choose for tuple j a starting octave so that (2) applies and the sum of its grid-event bounds from there on is smaller than $2^{-j-2}$. Keep those tests. Their total bad probability is at most 1/4, and the omitted tail of their enumeration has a computable upper bound tending to zero. More explicitly, truncate first to finitely many tuples by the geometric budget, then truncate each retained tuple to finitely many octaves by (2).

Let G be the complement of their union. Each event and its complement are determined by finitely many coordinates. Iterate the finite orbit, read the prediction table at the recorded residues, and factor the recorded integers to find those coordinates. For every cylinder I prescribing finitely many character values on odd primes, the probability of G∩I is computable. Indeed, for finitely many tests count the satisfactory assignments on the union of their finite prime supports and those of I. This gives the exact cylinder measure after excluding those tests. Subtracting the computable bound for all remaining tests gives a lower bound, and keeping the finite-test value gives an upper bound. The two can be made arbitrarily close.

Begin at the whole space, with remaining measure at least 3/4. Enumerate the coordinates (q, odd prime). At each coordinate compute successively tighter lower bounds for the remaining measure in all q possible child cylinders. At least one child's remaining measure is positive, so eventually one has a certified positive lower bound. Choose it, breaking ties in a fixed order. The nested choices determine a computable assignment. Every prefix cylinder meets G, and G is closed, so the resulting assignment lies in G. Factoring any input and multiplying its chosen prime-character values computes the requested character on all positive integers. Its retained frequency tests imply the stated normality on every nonperiodic orbit. The procedure terminates for each requested character value. Its finite searches can be very large.

**Distance from every periodic prediction.** Write $a_i=v_2(3x_i+d)$ on a nonperiodic orbit and $A=\log_2 3$. Telescoping gives
$$
 \sum_{i<N} a_i=\log_2(x_0/x_N)+\sum_{i<N}\log_2(3+d/x_i).
$$
Since $x_i\to\infty$, the upper limiting mean of the positive exponents is at most A. Let
$$
 F(a)=a\log_2 a-(a-1)\log_2(a-1)\quad(a>1),\qquad F(1)=0.
$$
A positive-integer random variable of mean a has entropy at most F(a) bits. For $a>1$, compare its law to the geometric law $a^{-1}(1-1/a)^{k-1}$ for $k\ge1$. If p is the actual law and g the geometric law, concavity of the logarithm gives $\sum_{p_k>0}p_k\log_2(g_k/p_k)\le\log_2\sum_{p_k>0}g_k\le0$. The expected negative logarithm of g is F(a), proving the bound. The function F is continuous, increasing and concave on $[1,\infty)$. All entropies below refer to a uniform choice of a starting index in a finite deterministic orbit prefix.

Fix a modulus $M=2^b m$ with m odd and a word length h. Choose I uniformly from $0,\ldots,N-1$. The vector $(a_I,\ldots,a_{I+h-1})$ and the two residues $x_I\bmod m$ and $x_{I+h}\bmod 2^b$ determine all states $x_I,\ldots,x_{I+h-1}$ modulo M. Modulo m, propagate forward using $x_{j+1}=(3x_j+d)2^{-a_j}$. Modulo $2^b$, propagate backward using $x_j=3^{-1}(2^{a_j}x_{j+1}-d)$. Omit a component of modulus one. The Chinese remainder theorem joins the two residues at each site. There are at most M endpoint pairs.

Let Y denote the h predicted letters at these sites. By subadditivity and concavity, its entropy satisfies
$$
 H(Y)\le\log_2 M + hF\!\left(\frac1h\sum_{j<h}\mathbb E[a_{I+j}]\right).
$$
For fixed h and each j the expected exponent is bounded above by $N^{-1}\sum_{i<N+h}a_i$, whose upper limit is at most A. Thus $\limsup_N H(Y)\le\log_2 M+hF(A)$.

Let Z be any ternary sequence normal on this orbit and let W be its h-letter block from I. Normality gives $H(W)\to h\log_2 3$. Write $p_j=\Pr(W_j\ne Y_j)$ and $\bar p=h^{-1}\sum_{j<h}p_j$. Given one predicted letter, encode whether it is wrong and, if so, which of the two other letters occurs. The chain rule, conditioning and concavity of binary entropy $H_2$ give
$$
 H(W)\le H(Y)+\sum_{j<h}(H_2(p_j)+p_j)
       \le H(Y)+h(H_2(\bar p)+\bar p).
$$
Take a sequence of N along which the mismatch fraction for the first N sites tends to its lower limit $\rho_f$. For fixed h, shifting the sampled window by j changes a mismatch fraction by at most $2j/N$, so $\bar p\to\rho_f$ on this sequence. Divide by h, take the limit along those prefixes, then let $h\to\infty$. This gives the same bound for every modulus and prediction,
$$
 H_2(\rho_f)+\rho_f\ \ge\ \log_2 3-F(\log_2 3)>1/20.                 \tag{3}
$$
For the strict bound, $3^5<2^8$ implies $A<8/5$, and $(3^8 5^5)^4>2(8^8)^4$ implies $\log_2 3-F(8/5)>1/20$. For $0\le t\le1/256$, $H_2(t)+t$ is increasing and at $t=1/256$ is at most $(8+\log_2 e+1)/256<11/256<1/20$, by $-(1-t)\ln(1-t)\le t$. Therefore (3) forces $\rho_f>1/256$. The constructed ternary character satisfies the stronger exact disagreement rate above by normality of the error letters.

In particular, a periodic ternary function with a normal reading would violate (3) by predicting itself on a nonperiodic orbit. On a periodic orbit its reading is eventually periodic. For an explicit example, 2 generates the six units modulo nine and $\psi(2^j\bmod9)=\exp(2\pi i j/3)$ gives their primitive cubic character. It has conductor nine since the units modulo three admit no character of order three. All odd outputs of positive 3x+1 are units modulo three. Assign arbitrary ternary values to the remaining residues to obtain a periodic prediction that agrees with the character after the first odd step.

## Certificates

The [finite certificate](check_sign_probabilities.py) enumerates the possible twelve-sign binary strings after the odd seeds 27 and 63. Their projected ranks are eleven and twelve. At 27 the comparison factor is two, and the count of the overlapping word 010 differs from the independent-sign law. At 63 the entire finite sign law agrees with the independent one. For both alphabets it also checks the translated distributions for an explicit modulus-five prediction. It enumerates a ternary reading distribution, replays the modulo-nine recurrence, checks the forward and backward residue reconstruction for mixed moduli, and verifies the integer inequality in (3). These checks exercise the linear comparison and fixed-character contrast directly. They also replay actual periodic orbits at d = 1, 5, 7, 13 and 61 and verify an omitted word for each. The finite ranges and exact probabilities are in the [receipt](check_sign_probabilities.json).

## Remarks

Fish proved that independent fair signs on the primes, extended completely multiplicatively, almost surely give a normal binary sequence in the ordinary order 1,2,3,… . Sampling instead at successive states of an actual Collatz trajectory requires control of the squareclasses on those states. Here the short-block rank controls that sampling. No normality assertion about the Liouville function follows. The explicit cubic character and the constructed ternary character have opposite readings in the sense of normality on every hypothetical escaping trajectory. Every positive 3x+1 orbit is eventually periodic if and only if, for the one constructed binary character, each orbit admits some periodic prediction with lower disagreement density strictly below 1/2. Whether every orbit has such a prediction remains open. The character argument also permits nontrivial periodic orbits. The statement assumes neither abc nor a probabilistic model of the Collatz steps. Novelty beyond the comparisons above is undetermined. [Fish, *Liouville random functions and normal sets*](https://arxiv.org/abs/math/0509315)

## History

2026-12-08. Written from a short-block rank estimate for classes modulo q-th powers and a construction of computable multiplicative characters.
