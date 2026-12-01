---
id: low-odd-changes-hide-orbit-boundaries
kind: result
title: Changing odd successors in one finite range hides a component boundary
status: written
claim: >
  Fix a power width exponent strictly between zero and one. For each large
  R=2^K, change the positive shortcut only at odd inputs between
  2^floor(K/8) and R. Two distinct attracting components each capture at
  least one quarter of every binary shell in a range from O(K) through
  R^delta. Yet a window-dependent site captures ordinary inputs by 7j
  with error O(R^-eta) throughout these ranks j, and the genuine adjacent
  12j miss conditioned on survival through j has the same bound. This is
  a finite-range obstruction for modified maps.
authors:
  - Codex research team (GPT-6, directed by Santiago Armstrong)
created: 2026-12-01
depends_on: [pure-tripling-replacement-for-adjacent-survivors]
assumes: [weaver-2026-first-passage-translated-intervals]
certificates: [check_low_odd_changes.py]
evidence: [check_low_odd_changes.json]
tags: [convergence, adjacent-orbits, first-passage, invariants, shortcut]
---

# Changing odd successors in one finite range hides a component boundary

Let $T$ be the positive $3x+1$ shortcut. Take $R=2^K$ and $S=2^{\lfloor K/8\rfloor}$. There is a map $T_R$ agreeing with $T$ on **every even input, every input at most $S$, and every input greater than $R$** with the following properties. All visit and meeting clocks below count single steps of the stated map. Set $I_j=[2^j,2^{j+1})\cap\mathbb N$ and draw $n$ uniformly in $I_j$.

There are absolute $\delta,\eta>0$. For every fixed $0<\beta<1$, all sufficiently large $K$ and every integer $C_\beta K\le j\le R^\delta$:

1. The basin of the original cycle $1,2$ and the basin of a new fixed point $m$ each have shell mass at least $1/4$. Thus every fixed site misses at least one quarter of the shell even with unlimited time.
2. Put $W=2^{\lfloor\beta j\rfloor}$. There is an explicit choice $s(n)\in\{1,m\}$ such that $n+L$ visits $s(n)$ by $7j$ except on $O(R^{-\eta})$ mass, uniformly for each integer $0\le L<W$. In particular two independent uniform offsets at an ordinary anchor genuinely meet by $7j$ with this accuracy.
3. Let $M_R(x,y)$ be the first independent-clock meeting deadline. Then
$$
\Pr\big(M_R(n,n+1)>12j\mid M_R(n,n+1)>j\big)=O(R^{-\eta}).
$$

The same map works at every rank in the stated range. Given any fixed $D>0$, restricting the upper rank to $R^{\min(\delta,\eta/D)}$ makes the error $O(j^{-D})$. The length in **binary ranks** is exponential in $K$, the number of bits in the cutoff. Thus all arrows outside one finite interval of odd integers, exact doubling invariance, and polynomially small adjacent or window errors over a polynomial number of ranks in $K$ can coexist with two balanced components. The construction supplies no rate for the original positive shortcut.

## Construction and proof

Write $\alpha=\log_2 3$ and $Q=\lfloor\sqrt R\rfloor$. Two of the $Q+1$ points $\{h\alpha\}$, $0\le h\le Q$, lie in the same one of $Q$ equal subintervals. Their index difference supplies an integer $1\le q\le Q$ with $\|q\alpha\|\le 1/Q$, where the norm is distance to an integer. Set
$$
 w(x)=\mathbf1_{\{q\log_2 x\}\ge1/2}.
$$
In particular $w(2x)=w(x)$. For a shell $I_j$, put $t=\log_2(x)-j$. The continuous uniform distribution on that octave has density $(\log 2)2^t$ on $[0,1)$. Each color occupies half of this $t$ interval, giving each shell mass at least $(\log 2)/2-O(q2^{-j})$ after rounding to integers. More generally, the shell mass within circular phase distance $e$ of any fixed point is $O(e+q2^{-j})$: its preimage is a union of at most $q+1$ intervals of total $t$-length at most $2e$. The same estimates cover open or closed endpoints.

There is an odd integer $S<m\le R$ with $w(m)=1$. Indeed, among the positive fraction of color-one integers in $I_{K-1}$, at most $S(1+K)$ have odd part at most $S$, and doubling preserves $w$. Choose the smallest such odd $m$. For every odd $S<x\le R$ send $x$ to $m$ if $w(x)=1$ and to 1 otherwise. Keep every other arrow of $T$. Then $m$ is fixed and $1,2$ still form their original cycle. The indicator $f$ of the actual basin of $m$ is globally $T_R$-invariant. It obeys $f(2x)=f(x)$ at every integer and both original shortcut identities throughout the upper range.

For the signed boundary $d(x)=f(x+1)-f(x)$ this gives $d(2x)+d(2x+1)=d(x)$ for all $x$. In absolute value the left child and right child contribute $|d(x)|$ plus two precisely when $f(x)=f(x+1)\ne f(2x+1)$. There is also exact ternary edge copying at high inputs: $d(3x+1)=d(4x+1)$ for $x>R$, since $f(3x+1)=f(4x+1)$ and $f(3x+2)=f(4x+2)$. Both identities therefore persist throughout the rank range on which the boundary is small.

**First entrance.** There is an absolute $a>0$ such that, for $j\ge 4K$, a uniform original start $x\in I_j$ visits $[1,R]$ by $6j$ outside mass $O(j^3 R^{-a})$. In [Weaver's Theorem 1](../../../../sources/weaver-2026-first-passage-translated-intervals.md), take interval length $2^j$, parameter $B=eK$ with a sufficiently small fixed $e>0$, and relative depth $d=j-K+1$. This is admissible since $B\le K-2$. The strict threshold $x2^{-d}$ is at most $R$, and the good clock is at most $\gamma d+C_2\sqrt{j eK}\le6j$, with $\gamma=(1-\alpha/2)^{-1}<6$. The exceptional fraction is at most $C_1j^3 2^{-ceK}$. All these upper-range steps are still the original arrows.

Let $y$ be the first such entry. At an even step the circular phase is unchanged. At an odd site $v>R$ the change in $q\log_2 v$ modulo one has absolute circular distance at most
$$
 \|q\alpha\|+q\log_2(1+1/(3v))\le C/\sqrt R.
$$
Hence $y$'s phase is within $Cj/\sqrt R$ of the starting phase. If their colors differ, the starting phase lies this close to 0 or $1/2$. If the odd part of $y$ is at most $S$, the starting phase is this close to one of the at most $S$ phases $\{q\log_2 u\}$ for $1\le u\le S$. The strip count proves that, outside shell mass
$$
 E_j=C\big[j^3 R^{-a}+(S+2)(j/\sqrt R+q2^{-j})\big],                  \tag{1}
$$
the start visits its phase-selected site (1 for zero, $m$ for one) by $6j+K+1\le7j$. Indeed $y$ then halves to an odd site in $(S,R]$ and the next arrow reaches the assigned site. This also proves the lower mass in each basin whenever $E_j=o(1)$.

**Moving the start and retaining the early denominator.** Translating the shell by any $0\le L<W$ adds at most $W2^{-j}$ to the exception in (1). The phase of $n+L$ differs from the anchor's by at most $CqW2^{-j}$, so their wave colors agree outside $O(q(W+1)2^{-j})$ anchor mass. Choose $s(n)$ by the anchor phase. The same argument for $L=0,1$ gives an ordinary genuine adjacent miss bound $O(E_j+q2^{-j})$ at $7j$.

The original and modified adjacent paths have identical prefixes up to time $j$ unless at least one originally visits $[1,R]$ by then. If $o_i$ counts odd inputs in $i$ steps of a start $v\ge2^j$, then for $0\le i\le j$,
$$
 T^i v\ge2^{j-i}3^{o_i}\ge2^{o_j}.
$$
Thus a visit forces $o_j\le K$. The first $j$ parity bits are fair on either complete shell residue system, including the translate by one. For $j\ge4K$ the lower binomial tail is exponentially small. The [true original early-survivor mass](../pure-tripling-replacement-for-adjacent-survivors.md) is asymptotic to a positive constant times $j^{-1/2}$. Division by the modified early-survivor mass therefore costs $O(\sqrt j)$.

Finally take $C_\beta\ge\max(4,2/(1-\beta))$ and choose $0<\delta<\min(a/8,1/16)$. Substituting $S\le R^{1/8}$, $q\le\sqrt R$ and $j\le R^\delta$ in (1) gives a negative power of $R$ even after multiplication by $\sqrt j$. The translation error does too. Decreasing $\eta>0$ makes it valid in all three conclusions.

## Many terminal components

The construction can also make the largest full-shell component mass tend to zero with $R$. Replace the two half-circles by $H=2^{\lfloor\zeta K\rfloor}$ equal bins, for sufficiently small absolute $\zeta>0$. The low octave contains at least $(\log 2)R/(2H)-O(q)$ points in each bin. Removing at most $S(K+1)$ low odd-part lifts leaves an eligible odd representative of every bin. Route bin zero to 1 and the other bins to separate fixed odd representatives as before.

The starting phase can now be near any of $H$ boundaries. Thus (1) has $S+H$ instead of $S+2$, and the error from moving the start is $O(Hq(W+1)2^{-j})$. Choose $\zeta<\min(1/8,\eta/2)$, decreasing $\delta,\eta$ first if necessary. The errors remain $o(1/H)$ uniformly on the stated ranks. Every bin has full-shell mass between $(\log 2)/H-O(q2^{-j})$ and $2(\log 2)/H+O(q2^{-j})$. Each of its designated basins consequently has mass comparable to $1/H$; all other components together have mass $o(1/H)$. Two independent draws from the **whole shell** then stay permanently separated with probability at least $1-O(1/H)$, while two offsets of the **same ordinary anchor** meet on time outside a negative power of $R$. A fixed list of $o(H)$ sites captures only $o(1)$ of the shell even with unlimited clocks.

## Finite check and scope

The [certificate](check_low_odd_changes.py) computes the low color exactly as the parity of $\lfloor\log_2(x^{2q})\rfloor$. It checks the integer rotation bound and directly follows both adjacent and independent-offset pairs in the modified map, with 256 stratified anchors per tested rank. At $K=24$, $q=665$ and $m=11$, the rank-512 sample had 91 genuine adjacent survivors through 512 steps. One still missed at $7\cdot512$. Three of 256 width-$2^{256}$ offset pairs missed there. All 1,024 recorded arms visited one of the two specified sites by that deadline, with counts 480 and 544. This is a finite illustration; the proof's allowable constants are not estimated by this sample. [Receipt](check_low_odd_changes.json)

The construction changes the positive shortcut only on the displayed finite set of allowed odd inputs. Each of the four original additive controls retains its separate actual cycle $d\to2d\to d$, as the certificate checks for $d=5,7,13,61$. The translated-passage hypothesis is used only for the unmodified positive upper-range map. Novelty undetermined.
