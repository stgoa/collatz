---
id: squarefree-edge-record-identifies-every-odd-start
kind: result
title: Squarefree edge records identify every positive odd Collatz start
status: written
claim: >
  Under the unabsorbed positive odd-only 3x+1 map S, every pair of distinct odd
  starts n,m has different squarefree parts of xS(x) within its first
  floor(log₂(nm))+5 aligned edges. Thus the unmarked infinite record determines
  the start unconditionally, even for eventually periodic orbits. Each realizable
  single edge label has infinitely many positive odd sources even if the division
  exponent parity is given.
authors:
  - Codex arithmetic research (GPT-6, directed by Santiago Armstrong)
created: 2026-12-08
lean:
  - LeanLane.SquarefreeOrbit.equal_start_of_equal_records
certificates: [check_squarefree_records.py]
evidence: [check_squarefree_records.json]
tags: [squarefree-kernel, odd-only, reconstruction, pell-equations]
---

# Squarefree edge records identify every positive odd Collatz start

## Statement

Let $S(x)=(3x+1)/2^{a(x)}$ with $a(x)=v_2(3x+1)$ on positive odd integers, including the step $S(1)=1$. Write $v=\operatorname{sf}(v)z^2$ with $\operatorname{sf}(v)$ squarefree, and record $h(x)=\operatorname{sf}(xS(x))$. For distinct positive odd $n,m$, at least one of the first

$$ L(n,m)=\lfloor\log_2(nm)\rfloor+5 $$

aligned labels differs. Consequently two infinite records that agree from any specified alignment start at the same integer at that alignment. This identifies every positive odd orbit, including the phase of a periodic orbit. The bound compares two specified starts. One marked edge by itself has infinitely many sources.

## A marked label determines the division exponent

Take a realized $h$ and the bit $s=a(x)\bmod 2$. Write $xS(x)=hz^2$ with $z$ odd. With $D=12\cdot2^s h$ the norm-one equation is

$$ X^2-DU^2=1,\qquad X=6x+1,\quad U=2^{(a(x)-s)/2}z. $$

Here $D$ is a positive nonsquare, since distinct positive squares cannot differ by one. In the order $\mathbb Z[\sqrt D]$ let $t+u\sqrt D$ be the least positive norm-one solution greater than one. All positive solutions are its powers: divide any solution by a power that puts it in $[1,t+u\sqrt D)$. Its two coordinates are still integral and nonnegative, by taking the sum and difference with its positive reciprocal. Minimality forces it to be one.

Write $(T_j,U_j)$ for the coordinates of the $j$th power. Because $D$ is even, $T_j$ is odd, and $T_{2j}=2T_j^2-1\equiv1\pmod4$. The actual $X\equiv3\pmod4$ therefore comes from an odd index. The integers $U_j/u$ start at $0,1$ and satisfy the recurrence $b_{j+2}=2t b_{j+1}-b_j$. At odd index the quotient is odd, giving the unconditional exact readout

$$ a(x)=s+2v_2(u). \tag{1} $$

In fact every odd-index power gives a source for this same marked label. Modulo 12 its first coordinate is $t^j\equiv t$, since $12\mid D$ and $t^2\equiv1\pmod{12}$. The realized source shows $t\equiv7\pmod{12}$. Thus $(T_j-1)/6$ is positive and odd for every positive odd $j$. The norm equation and $v_2(U_j)=v_2(u)$ give its exponent (1) and squarefree label $h$. For example, 1 and 225 have the same marked label and division exponent: their successors are 1 and 169.

## Two possible parity sequences

Write $x_i=S^i(n)$, $y_i=S^i(m)$ with exponents $a_i,b_i$. Every positive odd output is a unit modulo three, congruent to $(-1)^{a_i}$ or $(-1)^{b_i}$. Since a unit square is one modulo three, the label of $x_i$ for $i\ge1$ is congruent to $(-1)^{a_{i-1}+a_i}$. If the first $N$ labels agree, the two exponent parities therefore agree everywhere or differ everywhere on $0\le i<N$. In particular a matched edge with the same successor has the same incoming parity and, by (1), the same exponent and predecessor.

If the parities agree, (1) gives $a_i=b_i$ for every compared clock. Subtracting the two orbit recursions gives $2^{\sum_{i<N} a_i}\mid n-m$, so $2^N\le |n-m|$ when $n\ne m$.

## Opposite parities force an impossible infinite alternation

Assume the parities differ throughout a run of $N\ge3$ matches. Put $c_i=\operatorname{sf}(x_i y_i)$. Each match says precisely that $c_i=c_{i+1}$, so write $c$ for their common value on $0\le i\le N$. In particular $c\equiv2\pmod3$ by using time one. Each prime $\ell\mid c$ divides at least one of the two states at each time. Since $\gcd(x_i,x_{i+1})=\gcd(y_i,y_{i+1})=1$, the prime occupies exactly one arm at each time and switches arms at each step. If $\ell\mid x_i$ and $i\le N-2$, the two-step identity gives

$$ 2^{a_i+a_{i+1}} x_{i+2}=9x_i+3+2^{a_i},\qquad \ell\mid3+2^{a_i}. \tag{2} $$

The same holds on the other arm.

Call a clock cheap if $a_i+b_i=3$. If there is none in $0\le i\le N-2$, the combined exponent is at least $5(N-1)+3$. Telescoping $2^{a_i}x_{i+1}=3x_i+1\le4x_i$ and its counterpart shows $2^{\sum(a_i+b_i)}\le16^N nm$. Hence $N\le\log_2(nm)+2$ in this case.

At any cheap clock $i\le N-2$ the exponents are one and two. By (2), $c\mid 5\cdot7$, with any factor 5 on the exponent-one arm and any 7 on the exponent-two arm. Their states are three and one modulo four respectively, whence $c\equiv3\pmod4$. Together with $c\equiv2\pmod3$ this forces $c=35$. Thus at every time there is one state divisible by 5, and the other is divisible by 7. Their roles switch at each clock.

* For $0\le i\le N-2$, (2) at the 5-state gives $2^{a}\equiv2\pmod5$, so its exponent $a$ is one modulo four. The exponent at the simultaneous 7-state is even, hence the 7-state is one modulo four. Their product is 35 times an odd square. The 5-state is therefore three modulo four and its true exponent is **exactly one**.
* For $0\le i\le N-3$, the next state on this same arm is a 7-state, again one modulo four. From $2x_{i+1}=3x_i+1$ on the 5-arm it follows that the 5-state is three modulo eight. Odd squares are one modulo eight, so its simultaneous 7-state is one modulo eight and has exponent **exactly two**.

Let $v$ be the 5-state at the start of the record. Each of its first $r=\lfloor(N-2)/2\rfloor$ two-step blocks applies $v\mapsto(9v+5)/8$. Adding five turns this into multiplication by $9/8$. Integrality gives $8^r\mid v+5$. If $M=\max(n,m)\ge3$, then $M+5\le4M$ and $2r\le(2/3)\log_2(M+5)\le\log_2(nm)+1$. Since $N\le2r+3$, this case gives $N\le\log_2(nm)+4$. All three upper bounds on a matching run are strictly less than $L(n,m)$, proving the statement.

## Scope and finite checks

The arithmetic uses both the additive constant one and positivity. On the positive $3x+7$ map the two phases of the true odd cycle $5\to11\to5$ have the identical constant squarefree record 55. On the signed $3x+1$ map, $-5\to-7\to-5$ realizes indefinitely the exact exponents one and two in the proof, with constant record 35. These examples separate the two boundary conditions.

The [certificate](check_squarefree_records.py) checks the exponent readout, the horizon on finite pairs, local congruences and these controls. Among the 134,209,536 unordered pairs of distinct odd starts through 32,767, exactly 16 pairs match on the first edge. All 16 differ on the second. For example 7 and 1,925 have first label 77 with opposite exponent parities. The count groups by the first label and replays each collision using literal odd iterates. [Receipt](check_squarefree_records.json)

The fourth-power decoder gives at most two sources for a single edge before any other labels are available. For squarefree labels the earlier Hamming-distance theorem gives a frequency bound on nonrepeating paths under abc. Here exact equality of the whole record supplies a constant relative squareclass, and positivity excludes its only possible alternating pattern without abc, Thue uniqueness or hypotheses about periodic paths. The asymptotic frequency of mismatches remains a separate question. Novelty undetermined. [Fourth-power decoder](../fourth-power-classes-reconstruct-odd-steps/README.md) · [Fourth-power distinguishing horizon](../quartic-edge-labels-identify-positive-odd-orbits/README.md) · [Earlier squarefree Hamming bound](../squarefree-edge-streams-separate-odd-orbits/README.md)

## Lean

[The reconstruction theorem](../../../../lean/LeanLane/SquarefreeOrbit.lean) proves that two positive odd inputs with identical squarefree labels at every odd clock are equal. The inputs are natural numbers with residue one modulo two. Both records are computed by iterating the actual odd-only map. The only data compared are the squarefree parts of consecutive-state products.

[The local Pell theorem](../../../../lean/LeanLane/SquarefreePell.lean) recovers equal exponents from equal labels and equal exponent parity. [The opposite-parity argument](../../../../lean/LeanLane/SquarefreeRecord.lean) excludes the remaining alternative, including the forced alternation of the factors 5 and 7. The combined Lean theorem has no hypotheses about Collatz convergence or external Diophantine conjectures. The finite distinguishing horizon and the infinitely many sources of a single marked label have written proofs above.
