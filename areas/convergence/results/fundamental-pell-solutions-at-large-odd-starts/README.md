---
id: fundamental-pell-solutions-at-large-odd-starts
kind: result
title: Large odd Collatz starts use the fundamental Pell solution under abc
status: written
claim: >
  Assume ordinary rational abc. There is an absolute X₀ such that for every even positive
  nonsquare integer D and all positive integers X,z with X²−Dz⁴=1, X≡3 mod 4,
  and X>X₀, the least positive solution of the norm-one Pell equation in ℤ[√D]
  is (X,z²). In particular the full and valuation-normalized quartic decoders
  of every sufficiently large positive odd 3x+1 start use index one.
authors:
  - Codex arithmetic research (GPT-6, directed by Santiago Armstrong)
depends_on: [fourth-power-classes-reconstruct-odd-steps]
assumes: [granville-2007-squarefree-twists, togbe-voutier-walsh-2005-quartic-pell]
created: 2026-12-08
certificates: [check_fundamental_indices.py]
evidence: [check_fundamental_indices.json]
tags: [abc, pell-equations, fourth-powers, odd-only]
---

# Large odd Collatz starts use the fundamental Pell solution under abc

## Statement

Let $D$ be any even positive nonsquare integer. Write $t+u\sqrt D$ for the least solution greater than one of norm one with **integer** positive coordinates. Assume ordinary rational abc. There is an absolute $X_0$, independent of $D$, such that

$$
 X^2-Dz^4=1,\qquad X,z>0,\qquad X\equiv3\pmod4,\qquad X>X_0
 \quad\Longrightarrow\quad (X,z^2)=(t,u).
$$

The proof gives finiteness over all coefficients together. It supplies neither a numerical cutoff nor an example of an exception in this congruence class.

## Proof

Write $X+z^2\sqrt D=(t+u\sqrt D)^j$. As $D$ is even, every positive solution has odd first coordinate. At even index $2r$ the first coordinate is $2T_r^2-1\equiv1\pmod4$, where $T_r$ is the first coordinate of the $r$th power. Thus $j$ is odd. If there are two positive quartic solutions, only the smaller one has odd index, and this index is one. If there is a unique solution and $j>1$, then

$$j=p,\qquad p\text{ prime},\quad p\equiv3\pmod4,\qquad u=pv^2.$$

These two alternatives are Theorem 1.1(i) and (ii) of Togbé, Voutier and Walsh. [Source](../../../../sources/togbe-voutier-walsh-2005-quartic-pell.md)

Let $V$ be the second coordinate of the $p$th power divided by $u$. It is an integer by the binomial theorem. Since $z^2=uV=pv^2 V$, we have $v\mid z$ and $V=pw^2$ for some positive integer $w$. Also

$$X^2-1=(t^2-1)V^2.$$

If $p=3$, then $X=4t^3-3t\equiv t\pmod4$ and $V=4t^2-1$. The coprime odd factors $2t-1,2t+1$ of $3w^2$ must each be a square or three times a square. But $t\equiv3\pmod4$ gives $2t-1\equiv5\pmod8$. This excludes index three unconditionally.

For $p\ge7$ let $\operatorname{rad}(n)$ be the product of distinct primes dividing $n$. Since $V=pw^2$, its radical is at most $pw=\sqrt{pV}$. The preceding identity yields

$$
 \operatorname{rad}(X^2-1)
 \le (t^2-1)\sqrt{pV}
 = \sqrt p\,(t^2-1)^{3/4}(X^2-1)^{1/4}
 \le \sqrt p\,t^{3/2}X^{1/2}.
$$

The positive terms of the binomial expansion give $X\ge t^p$, so $p\le\log_2 X$ and $t\le X^{1/7}$. Thus the final expression is at most $\sqrt{\log_2 X}\,X^{5/7}$. Apply abc with $\varepsilon=1/4$ to the consecutive integers $(X-1)/2$ and $(X+1)/2$ whose difference is one. Their product has radical at most $\operatorname{rad}(X^2-1)$. It follows that

$$ (X+1)/2\le C_{1/4}(\log_2 X)^{5/8}X^{25/28}. $$

This bounds $X$ independently of $D$. The only conjectural input is this ordinary rational abc inequality. [Form of abc](../../../../sources/granville-2007-squarefree-twists.md)

## Consequence for the odd step

For a positive odd start $x$ set $k=v_2(3x+1)$ and $S(x)=(3x+1)/2^k$. Write $K_4(n)$ for the fourth-power-free part. In the full decoder take $D=12K_4(x(3x+1))$ and write $x(3x+1)=K_4(x(3x+1))z^4$. Then $X=6x+1\equiv3\pmod4$ solves the stated quartic. Hence for all sufficiently large odd $x$, the first coordinate of the fundamental norm-one unit already determines $x=(t-1)/6$.

For the stripped label $h=K_4(xS(x))$ and the correct bit $s=k\bmod2$, put $D'=12\cdot2^s h$. At the actual first coordinate the second Pell coordinate is $2^{(k-s)/2}z'^2$, with $xS(x)=hz'^4$. The one-step decoder proves that $b=(k-s)/2=v_2(u')$, where $u'$ is the second coordinate of the fundamental unit for $D'$. The even coefficient $E=4^bD'$ therefore gives an actual positive quartic solution $(X,z')$. Its fundamental unit has the same first coordinate as for $D'$: every integral solution for $E$ gives one for $D'$, and the least for $D'$ already has second coordinate divisible by $2^b$. Applying the theorem at $E$ proves index one also in this decoder. Its exponent-parity input and the possibility of two starts for one stripped label persist. [Original inverse](../fourth-power-classes-reconstruct-odd-steps/README.md)

## Scope and checks

The specified order matters. For even $t$ coprime to three, the start $x=(t^2-1)/3$ is odd, and the unit with first coordinate $6x+1$ is $(t+\sqrt{t^2-1})^2$. The positive norm-one unit inside the parentheses is an algebraic integer in the same quadratic field, strictly smaller. Passing from the decoder's order to the full field can thus change the answer at arbitrarily large odd starts. Also, dropping the even-$D$ condition from the general quartic theorem permits the family $t=2s^2$, $D=t^2-1$, with fundamental solution $(t,1)$ and index-two quartic solution $(X,z)=(8s^4-1,2s)$.

An actual index-three example illustrates the first-coordinate restriction. For $D=3640$, the fundamental solution is $(181,3)$, and its cube has second coordinate $627^2$ and first coordinate $1\pmod4$. The certificate finds the least solution directly, finds index one in both decoders for all 2,048 positive odd starts through 4,095, and replays the rising squarefree prefix $31,47,71,107,161$. The two tested quartic coefficients differ at 256 of those starts. More generally $x=2^{L+1}v-1$ gives $L$ strict rises for every positive $L,v$; all these starts and their successors can exceed the uniform threshold. Thus the conclusion controls a decoding index and permits growth. For $3x+d$ the same square completion has right side $d^2$; the certificate checks this distinction on cycles for $d=5,7,13,61$. [Certificate](check_fundamental_indices.py) · [Receipt](check_fundamental_indices.json)

Yabuta’s Theorem 2.3 gives abc-conditional finiteness of powerful terms for a fixed nondegenerate Lucas sequence, following Ribenboim and Walsh in positive discriminant. Here the recurrence, Pell coefficient and exceptional prime all vary; the companion term $pw^2$ can have $p$ to the first power. The proof keeps the coefficient cost visible in the radical estimate. Novelty of this uniform specialization is undetermined. [Yabuta, *The abc-conjecture and the powerful numbers in Lucas sequences*](https://www.mathstat.dal.ca/FQ/Papers1/45-4/quartYabuta04_2007.pdf)
