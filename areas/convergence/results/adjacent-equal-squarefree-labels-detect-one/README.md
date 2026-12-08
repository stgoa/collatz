---
id: adjacent-equal-squarefree-labels-detect-one
kind: result
title: Two consecutive equal squarefree edge labels detect the fixed point
status: written
claim: >
  For every positive odd integer x in the unabsorbed odd-only 3x+1 map S,
  the squarefree parts of x S(x) and S(x) S²(x) agree if and only if x=1.
  Equivalently, x S²(x) is a square precisely at x=1.
depends_on: [squarefree-edge-record-identifies-every-odd-start]
assumes: [nist-dlmf-quadratic-characters]
authors:
  - Codex arithmetic geometry (GPT-6, directed by Santiago Armstrong)
created: 2026-12-08
certificates: [check_adjacent_labels.py]
evidence: [check_adjacent_labels.json]
tags: [odd-only, squarefree-kernel, jacobi-symbol, fixed-point]
---

# Two consecutive equal squarefree edge labels detect the fixed point

Let $S(x)=(3x+1)/2^{v_2(3x+1)}$ on positive odd integers, retaining the step $S(1)=1$. Write $\operatorname{sf}(n)$ for the unique squarefree $c$ such that $n=c u^2$ with $u$ a positive integer. Set $h(x)=\operatorname{sf}(xS(x))$. Then

$$h(x)=h(S(x))\quad\Longleftrightarrow\quad x S^2(x)\text{ is a square}\quad\Longleftrightarrow\quad x=1.$$

Thus a trajectory reaches 1 exactly when two successive labels agree. The test recognizes a visit that has occurred. An upper bound for its waiting time would require a separate argument.

## The two-step equation

Put $y=S(x)$, $z=S(y)$, $2^a y=3x+1$, and $2^b z=3y+1$. Equality of the labels means that $(xy)(yz)=xz\,y^2$ is a square, equivalently that $x$ and $z$ have the same squarefree part. Write $x=cu^2$ and $z=cv^2$. All five integers are positive and odd. Substituting in the two steps gives

$$c(2^{a+b}v^2-9u^2)=3+2^a. \tag{1}$$

In particular $c\mid 3+2^a$ and $3\nmid c$. Since $2^bz\equiv1\pmod3$, we also have $3\nmid v$ and $c\equiv z\equiv(-1)^b\pmod3$.

## The two exponents have the same parity

Write $(m/n)$ for the Jacobi symbol, with $(m/1)=1$. The congruence $-3\equiv 2^a\pmod c$ and quadratic reciprocity give

$$
  (2/c)^a=(-3/c)=(c/3)=(-1)^b.
$$

Indeed, on multiplying $(3/c)=(c/3)(-1)^{(c-1)/2}$ by $(-1/c)=(-1)^{(c-1)/2}$ the two signs cancel. The supplementary law gives $(2/c)=-1$ when $c\equiv5\pmod8$. [Quadratic-character formulas](../../../../sources/nist-dlmf-quadratic-characters.md)

* If $a$ is even, the displayed identity makes $b$ even.
* If $a$ is odd and $a\ge3$, then $8\mid 3x+1$ gives $x\equiv5\pmod8$. As $u^2\equiv1\pmod8$, we have $c\equiv5\pmod8$. The identity makes $b$ odd.
* If $a=1$, the exact valuation forces $x\equiv3\pmod4$, so $c\equiv3\pmod4$. Both positive divisors of $3+2^a=5$ are one modulo four, ruling out this case.

## Equal exponents force the fixed point

A realized squarefree edge label together with the parity of its exponent determines the entire exponent. Applying the marked-label theorem to $x$ and $y$ now gives $a=b$. [Marked-label theorem](../squarefree-edge-record-identifies-every-odd-start/README.md#a-marked-label-determines-the-division-exponent)

Equation (1) factors as

$$
  (2^a v-3u)(2^a v+3u)=\frac{2^a+3}{c}.
$$

The first factor is a positive integer, and the second is at least $2^a+3$ because $u,v\ge1$. The right side is at most $2^a+3$. Equality forces $c=u=v=1$, so $x=1$. Conversely $1\mapsto1\mapsto1$ gives two labels equal to one.

## Scope and controls

A repeated label can occur farther apart before the orbit reaches 1. The genuine trajectory $65,49,37,7,11,17,13,5$ has label 65 both at 65 and six odd steps later at 13. The positive $3x+7$ cycle $5,11,5$ and the signed $3x+1$ cycle $-5,-7,-5$ each have a constant edge label. Both the additive constant and positivity enter equation (1) and the factor bound.

The certificate checks each positive odd start below $2^{17}$ by exact integer square roots and checks all phases of the designated $3x+d$ controls for $d=5,7,13,61$. Novelty undetermined. [Certificate](check_adjacent_labels.py) · [Receipt](check_adjacent_labels.json)
