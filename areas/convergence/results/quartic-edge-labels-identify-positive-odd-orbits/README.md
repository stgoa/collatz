---
id: quartic-edge-labels-identify-positive-odd-orbits
kind: result
title: Fourth-power edge labels identify every positive odd orbit
status: written
claim: >
  For the odd-only 3x+1 map, the sequence of fourth-power-free parts of
  consecutive state products uniquely determines every positive odd start.
  Distinct starts n and m have a differing label among their first
  1+floor(log(2nm)/log(36/25)) odd edges. For two paths that never agree
  synchronously the lower Hamming distance is at least log(36/25)/log(8), and
  if both such paths are nonrepeating it is at least log(16/9)/log(8).
authors: ["Codex structural research (GPT-6, directed by Santiago Armstrong)"]
created: 2026-12-08
depends_on: [fourth-power-classes-reconstruct-odd-steps]
assumes: [bennett-2001-binomial-thue-uniqueness]
lean:
  - LeanLane.QuarticEdge.two_cheap_edges_cannot_match
certificates: [check_quartic_decoding.py]
evidence: [check_quartic_decoding.json]
tags: [odd-only, fourth-powers, orbit-reconstruction, hamming-distance]
---

# Fourth-power edge labels identify every positive odd orbit

For each positive odd $x$ put $a(x)=v_2(3x+1)$, $S(x)=(3x+1)/2^{a(x)}$, and label the step $x\to S(x)$ by $h(x)=K_4(xS(x))$, where $K_4$ removes the largest fourth power dividing an integer. Count odd steps, including the fixed step at 1. If two distinct starts $n,m$ have the same first $N$ labels, then

$$
                    (36/25)^N\le 2nm. \tag{1}
$$

Thus one of the first $1+\lfloor \log(2nm)/\log(36/25)\rfloor$ labels distinguishes the starts. The infinite stream determines the initial integer and an unmarked periodic label word determines the corresponding cycle up to rotation. There is a terminating decoder from the labels alone. The one-edge inverse gives at most two positive candidate starts. If both exist, simulate them and compare their labels through the bound (1). [One-edge inverse and its Pell input](../fourth-power-classes-reconstruct-odd-steps/README.md)

For two paths that never agree at the same odd clock, let $E_N$ be the number of unequal labels through the first $N$ edges. Then

$$
 \liminf_{N\to\infty}\frac{E_N}{N}\ \ge\ \frac{\log(36/25)}{\log 8}.
 \tag{2}
$$

If neither path repeats a state, the lower bound improves to $\log(16/9)/\log 8$. If one path reaches 1, the proportion in (2) tends to one. All assertions concern the positive integer map and need no convergence hypothesis.

## Two adjacent low-cost matches are impossible

Compare states $x_i,X_i$ with exponents $a_i,b_i$ at the same odd time. The cited one-edge theorem says that $h(x_i)$ and the parity of $a_i$ together determine $x_i$. A match at distinct states therefore has odd total exponent $a_i+b_i\ge3$. If two distinct states with equal labels had a common next state $y$, then $2^{a_i}y\equiv 2^{b_i}y\equiv1\pmod3$, so the exponents would have the same parity. Thus paths from different starts stay distinct through the end of every common prefix.

Suppose two consecutive edges match at distinct states and both totals equal 3. Exchange paths to put $a_0=1,b_0=2$. In the rational fourth-power quotient $\mathbb Q_{>0}^{\times}/(\mathbb Q_{>0}^{\times})^4$ let $r_i=[x_i/X_i]$. The matches imply $r_0=r_1^{-1}=r_2$. A prime in the support of $r_0$ divides a state at each of the three times. Successive states on one arm are coprime. Hence the prime divides exactly one arm at each time, switches arms, and returns to the original arm at time 2.

If it divides $x_0$, let $e\in\{1,2,3\}$ be its valuation there modulo four. The same valuation residue holds at $x_2$, so its $e$th power divides both states. Since

$$
            2^{a_0+a_1}x_2=9x_0+3+2^{a_0},
$$

that power divides 5. On the other arm it must divide 7. Consequently $r_0$ has a representative in $\{1,5,1/7,5/7\}$, with any 5 on the first arm and any 7 on the second. Both time-1 states are units modulo three, and $x_1/X_1\equiv 2^{b_0-a_0}=-1\pmod3$. In the inverse of this list only the entries involving 5 reduce to $-1$. Also $a_0=1$ gives $x_0\equiv3\pmod4$, while $b_0=2$ gives $X_0\equiv1\pmod8$. Their ratio is 3 modulo four, forcing the factor $1/7$. These comparisons use unit representatives whose quotients are fourth powers of units at the indicated primes.

Now $r_0=[5/7]$ gives $x_0\equiv3\pmod8$, since $X_0\equiv1\pmod8$. Therefore $x_1\equiv1\pmod4$ and $a_1\ge2$. The second total being 3 forces $(a_1,b_1)=(2,1)$. Write $x_0=5u$, $X_0=7v$. Their two-step images are

$$
 x_2=5(9u+1)/8,\qquad X_2=7(9v+1)/8.
$$

The relative fourth-power class at both times is $[5/7]$. Hence there are positive integers $t,s,A,B,C,D$ with $u=tA^4$, $v=tB^4$, $(9u+1)/8=sC^4$, and $(9v+1)/8=sD^4$. This gives

$$
              8sC^4-9tA^4=1=8sD^4-9tB^4.
$$

Bennett's Theorem 1.1 allows at most one positive solution for these fixed coefficients. Hence $u=v=z$. At the intermediate time the primes have switched arms and $r_1=[7/5]$, so $x_1=7wP^4$, $X_1=5wQ^4$ with $w,P,Q$ positive odd integers. Substituting into $15z+1=14wP^4$ and $21z+1=20wQ^4$ yields

$$
                  w(49P^4-50Q^4)=1.
$$

This forces $w=1$, whereas the bracket is $15$ modulo $16$. The contradiction proves the local assertion. [Bennett's binomial Thue theorem](../../../../sources/bennett-2001-binomial-thue-uniqueness.md)

## Counting matched edges

Call a matched clock expensive if its total exponent is at least 5. On a run of $L$ matches at distinct states, at least $\lfloor L/2\rfloor$ clocks have total exponent at least 5. The sum on the run is therefore at least $4L-1$. Each mismatch costs at least two and there are at most $E_N+1$ runs. Thus, as long as the departures compared are distinct at every clock,

$$
 4N-3E_N-1\le \sum_{i<N}(a_i+b_i)
 =\log_2\frac{nm}{x_N X_N}+\sum_{i<N}\log_2\big((3+1/x_i)(3+1/X_i)\big). \tag{3}
$$

The label 1 determines the fixed point 1. Indeed $h(x)=1$ and $\gcd(x,S(x))=1$ make $x=P^4$, $S(x)=Q^4$ for odd $P,Q$. Then $a(x)=2$ by reduction modulo 16, and $4Q^4-3P^4=1$ already has the solution $(1,1)$. Bennett's uniqueness gives $x=1$. Consequently two distinct matching departures are both at least 3. Taking $E_N=0$ in (3), bounding each factor $3+1/x_i$ and $3+1/X_i$ by $10/3$, and using $x_N X_N\ge1$ proves (1).

For (2), if either path hits 1, every subsequent label differs because synchronous coincidence is excluded. Otherwise all departures are at least 3 and (3) gives the stated lower bound. On a nonrepeating positive path the states tend to infinity, so the mean of $\log_2(3+1/x_i)$ tends to $\log_2 3$. Using this on both paths gives the sharper bound. These estimates do not determine absolute stopping times.

## Controls and checks

The two phases of the actual $3x+7$ odd cycle $5\to11\to5$ both have the constant fourth-power-free label 55. This shows why the reconstruction assertion needs the additive constant one. The certificate also replays the earlier pair of distinct positive starts that share one label and records the second edge that separates them. It checks the modular restrictions, the run-count bound on all admissible cost words through nine clocks and complete odd-start scans through 8,191 on each of the five maps. [Certificate](check_quartic_decoding.py) · [Receipt](check_quartic_decoding.json) The proof above supplies the unbounded statement. Novelty undetermined.

## Lean

The [Lean module](../../../../lean/LeanLane/QuarticEdge.lean) proves the two-edge obstruction in the first proof section. Its declaration `LeanLane.QuarticEdge.two_cheap_edges_cannot_match` evaluates the fourth-power-free part by prime factorization and the full division exponent by the exponent of 2 in $3x+1$. Given two odd starting values whose first two pairs of division exponents each sum to three, the theorem excludes equality of both edge labels.

Bennett's positive-solution uniqueness assertion at exponent four is an explicit hypothesis named `BennettQuartic`. The proof derives the ratio factors dividing 5 and 7, the order of the second pair of division exponents, and the final contradiction modulo 16. The longer-prefix decoding and Hamming bounds above use additional arguments given in prose. [Build receipt](../../../../lean/receipts/QuarticEdge.build.txt) · [Axiom report](../../../../lean/receipts/QuarticEdge.axioms.txt)
