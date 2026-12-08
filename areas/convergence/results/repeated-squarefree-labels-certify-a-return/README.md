---
id: repeated-squarefree-labels-certify-a-return
kind: result
title: Six copies of a squarefree edge word certify an actual return
status: written
claim: >
  On the unabsorbed positive odd-only 3x+1 map, six consecutive copies of any
  p-letter word of squarefree edge labels sf(xS(x)) force S^p(x)=x. A single
  recurrence of one label with the same division-exponent parity after t odd
  steps of total division P implies x≤3·9^P. If x>1 and t≤(log₂ x)/20,
  the endpoint is at most x^(9/10).
authors:
  - Codex arithmetic, structural and Diophantine research (GPT-6, directed by Santiago Armstrong)
created: 2026-12-08
depends_on: [squarefree-edge-record-identifies-every-odd-start]
certificates: [check_label_returns.py]
evidence: [check_label_returns.json]
tags: [odd-only, squarefree-kernel, recurrence, periodicity, descent]
---

# Six copies of a squarefree edge word certify an actual return

Let $S(x)=(3x+1)/2^{a(x)}$ on positive odd integers, with $a(x)=v_2(3x+1)$ and $S(1)=1$. At each departing site record $h(x)=\operatorname{sf}(xS(x))$, the unique squarefree factor left after removing a square. A **marked** label also records $a(x)\bmod 2$.

**Return criterion.** If the labels on the first $6p$ edges are six copies of the same word of length $p\ge1$, then $S^p(x)=x$. The start and the word length are unrestricted. The criterion gives a sufficient number of copies. It makes no assertion that such a word occurs on a given orbit.

**Height and descent.** Suppose two marked labels agree at $x$ and $S^t(x)$, with $t\ge1$ and $P=\sum_{i=0}^{t-1}a(S^i(x))$. Then $x\le3\cdot9^P$. For $x>1$ and $t\le(\log_2 x)/20$ this forces $S^t(x)\le x^{9/10}<x$.

## An integer from two equal marked labels

Write $x'=S^t(x)$, $A=3^t$, $D=2^P$ and $R=(3/2)^t$. Composition gives $Dx'=Ax+C$, where $C=\sum_{i=0}^{t-1}3^{t-1-i}2^{P_i}$ and $P_i$ is the total division before clock $i$. Since $P_i\le P-(t-i)$, summing the geometric progression gives $0<C\le D(R-1)$. Also $C$ is odd. In the coordinates $u=6x+1$ and $v=6x'+1$ this becomes $Dv=Au+B$ with $B=6C+D-A$. Each single step in this coordinate has numerator $3u+3+2^{a(x)}$, so $0<B<6DR$.

For a realized marked label $(h,s)$, the identity $u^2-1=12\cdot 2^{a(x)}xS(x)$ gives $u^2-1=12\cdot2^sh U^2$ for some integer $U$. Set $L(u)=u+\sqrt{u^2-1}$. By the [Pell readout for marked labels](../squarefree-edge-record-identifies-every-odd-start/README.md), both $L(u)$ and $L(v)$ are odd powers of the same least positive norm-one unit $\epsilon>1$ in $\mathbb Z[\sqrt{12\cdot2^sh}]$. Its integer first coordinate is at least two, so $\epsilon\ge2+\sqrt3$.

Let $e=L(v)/L(u)$ and $w=A/L(u)-D/L(v)$. Then $e+e^{-1}$ is twice an integer. Since $L(u)+1/L(u)=2u$ and $Dv=Au+B$, direct multiplication yields
$$
(2B+w)w=(DL(v)-AL(u))w=AD(e+e^{-1})-A^2-D^2. \tag{1}
$$
The right side is an odd integer because $D$ is even and $A$ is odd. In particular its absolute value is at least one.

Set $H=\max(A,D^2/A)$. From $v>Au/D$ and $L(U)>U$ we get $|w|<H/(6x)$. Also $H\le D^2=4^P$ and
$$
BH<6DRH=6\max\{D(9/2)^t,D^3/2^t\}\le6\cdot 9^P.
$$
If $x>3\cdot9^P$, then $|2Bw|<2/3$ and $|w|<1/18$, contradicting (1). This proves the height bound. Since $3\cdot9^P<2^{5P}$, we have $D>x^{1/5}$. Telescoping $3x_i+1\le4x_i$ gives $S^t(x)\le4^t x/D$, which proves the stated descent when $4^t\le x^{1/10}$.

Suppose a prefix stays at least as high as its initial site $m\ge3$. If marks agree at clocks $i<j$ on this prefix, then $m\le x_j\le4^{j-i}x_i/D$ and $x_i\le2^i m$. Hence $D\le4^j$, which gives $m\le x_i\le3\cdot9^{2j}<3\cdot2^{7j}$. The first $1+\lfloor\log_2(m/3)/7\rfloor$ departing sites therefore have pairwise distinct marked labels. Each unmarked label appears there at most twice.

## From repeated labels to the same integer

Set $h_i=h(S^i(x))$, $a_i=a(S^i(x))$. By the [squarefree record theorem](../squarefree-edge-record-identifies-every-odd-start/README.md), $(h_i,a_i\bmod2)$ determines $a_i$. For $i\ge1$ one has $h_i\equiv(-1)^{a_{i-1}+a_i}\pmod3$, since each odd output is a unit modulo three. Put $t=2p$. For each $0\le i<6p-t$, the product of $h_{i+1},\ldots,h_{i+t}$ is the square of a full-period product modulo three. Hence $a_i\equiv a_{i+t}\pmod2$ and $a_i=a_{i+t}$. The comparison uses only outputs modulo three, even when the initial state is a multiple of three. It gives three identical $t$-step exponent blocks. At their three starting sites the marked label is the same.

Let $x_0,x_1,x_2,x_3$ be the starts and terminal site of these three blocks, so $x_0=x$ and $Dx_{i+1}=Ax_i+C$. Write $K(y)=(D-A)y-C$. The relation $DK(x_{i+1})=AK(x_i)$ gives $D^3\mid K(x)$ because $A$ is odd. We next show that a nonconstant triple would have $0<|K(x)|<D^3$.

Put $u=6x_0+1$, $v=6x_1+1$, $w=6x_2+1$, so $v=(Au+B)/D$ and $w=(Av+B)/D$. We have $B>D$, since $P_i\ge i$ implies $C\ge 3^t-2^t$ and $6(3^t-2^t)>3^t$. Their positive Pell units $L(u),L(v),L(w)$ are odd powers of one $\epsilon$, by the common mark.

Suppose $x_1\ne x_0$. The positive slope forces $u,v,w$ to be strictly monotone. For real $U>1$ define $f(U)=\operatorname{arcosh}((AU+B)/D)-\operatorname{arcosh}(U)$. It decreases strictly, as
$$ A^2(U^2-1)<(AU+B)^2-D^2. $$
Both differences have the sign of $v-u$. In either direction of motion this yields $|f(u)|>|f(v)|$. Each is an even integer multiple of $\log\epsilon$ in absolute value, so the difference in magnitudes is at least $2\log\epsilon$.

If $u,v\ge B/A$, the successive ratios $v/u$ and $w/v$ both lie in $[A/D,2A/D]$. The positive function $L$ satisfies $1<L(U)/U<2$. Hence the ratio $(L(v)/L(u))/(L(w)/L(v))$ and its reciprocal are each less than eight. This contradicts $\exp( |f(u)|-|f(v)|)\ge\epsilon^2>8$. Consequently
$$ \min(u,v)<B/A<6D/2^t. $$
If $x_1>x$, this gives $x<D/2^t$ and $|K(x)|=(A-D)x+C<2D^2$, using $A/2^t=R<D$ and $C<DR$. If $x_1<x$, it gives $x_1<D/2^t$ and $x<Dx_1/A<D^2/(A2^t)$. Here $0<K(x)=D(x-x_1)<D^3$. As $D\ge4$, both possibilities contradict $D^3\mid K(x)$. Thus $S^t(x)=x$. Its labels now repeat forever with period $p$, since the first $2p$ labels are two copies of the same word. The infinite records from $x$ and $S^p(x)$ coincide. Injectivity of the squarefree record gives $S^p(x)=x$, as claimed.

## Examples and scope

The marked label at 225 occurs again at 1 after 17 odd steps and 35 total divisions. Its two first coordinates are different, so this tests the nonconstant square-root calculation in (1). The [certificate](check_label_returns.py) tests every odd start through 8,191 for each proposed word length from one through eight and replays actual cycles for $3x+d$, $d=1,5,7,13,61$. For $d=7$ the true odd cycle $5\to11\to5$ has constant unmarked label 55. There $p=1$ is a label period at both phases and neither state returns in one odd step. [Receipt](check_label_returns.json)

For fixed valuation words the exact repetition budget is controlled by the 2-adic valuation of the affine defect. Such words allow arbitrarily many consecutive copies at a moving start. Here agreement of two marked squarefree labels supplies the independent real bound on that same defect. The earlier squarefree argument for a fixed self-shift uses finiteness of integral points for fixed affine forms. Formula (1) gives explicit uniform control as the word and its length vary. Novelty undetermined. [Fixed-word repetition budget](../same-seed-factor-complexity-bound/README.md) · [Positive growing valuation runs](../bounded-runs-exclude-finite-label-potentials/README.md) · [Fixed self-shifts](../squarefree-edge-streams-separate-odd-orbits/README.md)
