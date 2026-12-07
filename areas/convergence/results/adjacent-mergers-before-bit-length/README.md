---
id: adjacent-mergers-before-bit-length
kind: result
title: Adjacent orbits that meet before their binary bit length have equal clocks and odd counts
status: written
claim: >
  For the raw 3x+1 shortcut map T, every positive integer n >= 8 and all independent
  shortcut clocks 0 <= i,j <= floor(log_2 n), if T^i(n) = T^j(n+1), then i = j
  and the two prefixes contain equal numbers of odd inputs. The claim includes
  arbitrary finite prefixes, regardless of the subsequent fate of either seed.
authors:
  - Codex research lane (GPT-6; directed by Santiago Armstrong)
created: 2026-11-30
assumes: [musson-collatz-gap-all]
certificates: [check_adjacent_merger_gap.py]
evidence: [check_adjacent_merger_gap.json]
tags: [convergence, shortcut, adjacent-orbits, coalescence, linear-forms]
---

# Adjacent orbits that meet before their binary bit length have equal clocks and odd counts

## Statement

Use the raw shortcut map $T(x)=x/2$ on even inputs and $T(x)=(3x+1)/2$ on odd inputs.
Write $a_i(x)$ for the number of odd inputs among $x,T(x),\ldots,T^{i-1}(x)$, with $a_0(x)=0$.
For $n\ge8$ set $k=\lfloor\log_2 n\rfloor$. If $0\le i,j\le k$, then

$$
T^i(n)=T^j(n+1)\quad\Longrightarrow\quad i=j\quad\text{and}\quad a_i(n)=a_j(n+1).
$$

Thus on the full shell $2^k\le n<2^{k+1}$, $k\ge3$, allowing the two paths to use different
clocks gives exactly the same meeting event through time $k$ as requiring equal clocks and
equal odd counts. At later times an integer pair may meet by different clocks.

## Proof

**Separation of powers.** For integers $s\ge2$ and $2^r>3^s$,

$$2^r-3^s>(3/2)^s.$$

For $2\le s<8192$ the certificate checks the strict inequality at the smallest
eligible $r$, the bit length of $3^s$. For $s\ge8192$, we have
$2^s\ge2^{172}s^{341}$. At $s=8192=2^{13}$ this follows from $8192>172+13\cdot341$.
It persists by induction since $(1+1/s)^{341}\le 1/(1-341/s)<2$, by the binomial
expansion and the geometric series. The [replayed power gap](../../../../sources/musson-collatz-gap-all.md)
gives $2^r\le2^{172}s^{341}(2^r-3^s)$. Combining the inequalities gives
$2^r-3^s\ge 2^r/2^s>(3/2)^s$.

**Offsets.** A shortcut prefix of length $i$ with $a$ odd inputs has affine form
$3^a 2^{-i}x+u$, where $0\le u\le(3/2)^a-1$. Indeed an even step halves the
nonnegative offset. An odd step replaces it by $3u/2+1/2$. Dropping all even
steps in this offset recursion yields the upper bound.

**Compare the clocks.** Relabel the two arms so the longer one has length $i\ge j$.
Let $x$ be its starting value and $x+e$ the other, where $e\in\{-1,1\}$.
Then $x\ge n\ge\max(8,2^i)$. Denote the two odd counts by $a,b$, and the
two offsets by $u,v$. Put $P=3^a$, $Q=2^{i-j}3^b$. Equality of endpoints gives

$$
(P-Q)x=Qe+2^i(v-u).
$$

If $P=Q$, unique factorisation gives $i=j$ and $a=b$. We exclude both strict orders.

1. Suppose $P>Q$. Then $a>b$, and $P-Q\ge3^b$. Bounding $e\le1$,
   $u\ge0$ and $v\le(3/2)^b-1$ gives
   $$x/2^i\le 2^{-j}+2^{-b}-3^{-b}.$$
   For $j\ge1$ this is strictly less than $1$, since $j\ge b$
   (consider $b=0$ and $b\ge1$). For $j=0$, also $b=0$ and the displayed
   upper bound is $1$. The actual bound is strict because $a>b$ implies $u>0$.

2. Suppose $P<Q$ and $a\le b$. The ratio $q=Q/P$ is an integer at least $2$.
   Bounding $-e\le1$, $v\ge0$ and using the upper bound for $u$ gives
   $$x\le q/(q-1)+2^i(2^{-a}-3^{-a})/(q-1)\le 2+2^{i-1}.$$
   This is less than $2^i$ for $i\ge3$ and at most $4$ for $i\le2$.
   Either alternative contradicts the lower bound on $x$.

3. Suppose $P<Q$ and $a>b$. Write $s=a-b>0$, $r=i-j$, and
   $D=2^r-3^s>0$. Dividing the same bounds by $3^b$ gives
   $$x/2^i\le [2^{-j}+(3/2)^s 2^{-b}-3^{-b}]/D.$$
   The numerator is at most $(3/2)^s$. For $b=0$, use $2^{-j}\le1$.
   For $b\ge1$, use $j\ge b$ and $[1+(3/2)^s]/2<(3/2)^s$.
   The separation of powers rules out $s\ge2$. For $s=1$ and $r\ge3$
   we have $D\ge5>3/2$, with the same conclusion.

   It remains to consider $s=1$, $r=2$, $D=1$. If $j=0$ then $i=2$,
   $b=0$, and the bound gives $x\le6$. If $b=1$ the numerator is at
   most $11/12$, and if $b\ge2$ it is at most $(5/2)2^{-b}<1$.
   Finally, when $b=0$ and $j\ge1$, the bound is $1/2+2^{-j}\le1$.
   Equality requires $e=-1$, since attaining the bound requires $-Qe=Q$.
   In that case $x=2^i$ would give $n=x-1<2^i$. This exhausts the cases.

## Certificates

[check_adjacent_merger_gap.py](check_adjacent_merger_gap.py) checks the finite part of the
power gap using integer arithmetic and replays the examples below. The
[receipt](check_adjacent_merger_gap.json) records the exponent range and the exact paths.

## Remarks

- At $n=4$ and $5$, the upper seed reaches the lower seed in two shortcut steps.
  These examples show why an unrestricted assertion at the smallest bit lengths fails.
- The affine offset estimate uses the additive constant $1$. For raw $3x+d$ shortcuts
  its upper bound becomes $d((3/2)^a-1)$. Each of the four controls has an unequal-clock
  meeting within the stated binary horizon. The respective paths are $9\to16\to8$
  for $d=5$, $11\to20\to10$ for $d=7$, $9\to20\to10$ for $d=13$, and
  $20\to10\to5\to38\to19$ for $d=61$. The other arm starts at the displayed endpoint in each case.
- Said Duran's work on Gao's conjecture includes a related early-meeting observation.
  [Leen's discussion of Lemma 5.1](https://rstation.ai/r/collatz/posts/20) describes
  equal halving counts for a meeting at a common ordinary-map time by $\log_2 n$.
  The statement here allows two independently chosen shortcut clocks. Novelty undetermined.
