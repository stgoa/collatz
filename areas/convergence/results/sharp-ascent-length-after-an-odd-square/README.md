---
id: sharp-ascent-length-after-an-odd-square
kind: result
title: The sharp length of the first rising run after an odd square
status: written
claim: >
  Under the positive odd-only 3x+1 map, start at an odd square n=s².
  The number of consecutive 3 modulo 4 sites immediately after the first
  step is exactly v₂(3s²+5)-3. Its limsup divided by log₂ n as n tends
  to infinity is 1/2, also when s is coprime to three. The upper bound
  follows ineffectively from Ridout. The announced explicit rational abc
  inequality would give a computable bound at every exponent above 1/2
  and an analogous inequality for the radical of an arbitrary start.
assumes: [ridout-1958-p-adic-roth, bugeaud-evertse-gyory-polynomial-s-parts, alpoge-2026-announced-rational-abc]
authors:
  - OpenAI Codex research sessions (GPT-6, directed by Santiago Armstrong)
created: 2026-12-08
certificates: [check_square_delay.py]
evidence: [check_square_delay.json]
tags: [initial-ascent, odd-squares, radical, diophantine-approximation]
---

# The sharp length of the first rising run after an odd square

## Statement

Let $S(x)=(3x+1)/2^{v_2(3x+1)}$ for positive odd integers $x$. Starting from $n=s^2$ with $s$ positive and odd, let $L(n)$ be the length of the consecutive string of sites congruent to $3\pmod4$ beginning at $S(n)$. Take $L(n)=0$ if $S(n)\equiv1\pmod4$. Each counted site rises on its next odd step and cannot be a sum of two integer squares. The first division from $n$ itself has exponent two. Then
$$
 L(s^2)=v_2(3s^2+5)-3,\qquad
 \limsup_{\substack{s\to\infty\\\gcd(s,6)=1}}
 \frac{L(s^2)}{\log_2(s^2)}=\frac12.                         \tag{1}
$$
The same limsup holds over all odd $s$. Both equalities are unconditional. The explicit estimate below uses the announced rational abc statement as a hypothesis.

## Proof

**The run and its sharpness.**

Odd squares are one modulo eight, so $S(n)=(3n+1)/4$. For an odd site $y\equiv3\pmod4$ the next site satisfies $S(y)+1=3(y+1)/2$. Each such step reduces $v_2(y+1)$ by exactly one, until it equals one and the site is one modulo four. Starting with $v_2(S(n)+1)=v_2(3n+5)-2$ proves the first identity. The count ends at the first residue that *allows* a Gaussian norm; this residue alone does not establish representability.

Fix an integer $k\ge3$. The unit $-5/3$ is one modulo eight and has a square root in $\mathbb Z_2$. An elementary lift suffices: start with any odd root of $3r^2+5\equiv0\pmod8$. If $2^k\mid3r^2+5$, replacing $r$ by $r+2^{k-1}$ changes $3r^2+5$ by $2^k$ times an odd integer. Of these two roots modulo $2^k$ one lifts to level $k+1$ and one has valuation exactly $k$. This yields exact level $k$ for every $k\ge3$. Choose the latter representative $r$ in $(0,2^k)$ and take $s=r+2^k$ or $r+2^{k+1}$ so that $3\nmid s$. Both keep the exact valuation. Then
$$
 2^k<s<3\cdot2^k,\qquad L(s^2)=k-3.
$$
This gives the lower half of (1), with a bounded additive difference from $\frac12\log_2 n$.

For the upper bound let $\alpha$ and $-\alpha$ be the roots of $3z^2+5=0$ in $\mathbb Q_2$. For odd $s$, the two differences $s-\alpha,s+\alpha$ are even in $\mathbb Z_2$, and one has valuation exactly one since their difference is $2\alpha$. Thus for one choice of sign,
$$
 |s\mp\alpha|_2=2^{1-v_2(3s^2+5)}.
$$
Apply Ridout's theorem to the rational integer $s$, with target $\infty$ at the real place and the chosen algebraic root at 2. The height is $s$ and the real approximation factor is $1/s$. For every $\delta>0$ the inequality $|s\mp\alpha|_2<s^{-1-\delta}$ has only finitely many such $s$, for either root. Equation (1) follows. The general polynomial result of Bugeaud, Evertse and Győry, Theorem 2.1(i), already gives this ineffective upper bound directly at $f(s)=3s^2+5$ and the prime set $\{2\}$. Their Theorem 2.2 gives a weaker effective exponent. The orbit calculation and the prescribed lifts specify the local prime and the lower examples here. [Ridout](../../../../sources/ridout-1958-p-adic-roth.md) · [Bugeaud, Evertse and Győry, *Acta Arithmetica* 184 (2018)](../../../../sources/bugeaud-evertse-gyory-polynomial-s-parts.md)

**What an explicit abc bound adds.**

For any positive integer $n$, put $t=v_2(3n+5)$, $u=(3n+5)/2^t$ and $g=\gcd(3n,5)\le5$. The positive coprime triple
$$
 (3n/g)+(5/g)=(3n+5)/g
$$
has radical at most $30\operatorname{rad}(n)u$. For every integer $j\ge0$ the announced inequality specifies exponent $1+1/(j+1)$ and constant $K_j=H_3(12j+90)$, where $H_0(x)=x$ and $H_{i+1}(x)=2^{H_i(x)}$. Applying it and substituting for $u$ gives explicitly
$$
 2^t\le 30(5K_j)^{(j+1)/(j+2)}\operatorname{rad}(n)(3n+5)^{1/(j+2)}.    \tag{2}
$$
For $n=s^2$, use $\operatorname{rad}(n)\le s$, $3n+5\le8n$ and the exact run identity. Given rational $\epsilon>0$, choose $j$ with $1/(j+2)\le\epsilon$. For example,
$$
 L(n)\le(\tfrac12+\epsilon)\log_2 n+\log_2(150K_j)+3
$$
would then hold at every odd square, with a computable constant. The public archive contains a statement with a proof placeholder. The unconditional limit (1) does not use it. At a rational prime represented as a sum of two squares the radical term in (2) is the full start itself. [Alpöge's announced rational abc inequality](../../../../sources/alpoge-2026-announced-rational-abc.md)

## Certificates

The [checker](check_square_delay.py) compares direct odd steps with the exact formula for every odd $s\le8191$, constructs ternary-unit witnesses at every level $3\le k\le64$, and replays the rational cycle and native cycles at $d=1,5,7,13,61$. The [receipt](check_square_delay.json) lists the finite scopes. Earlier notebook work constructs long rising prefixes with squarefree values at all sites. The square constraint here applies instead to the preceding, descending start. [Squarefree rising prefixes](../maximal-squarefree-height-allows-long-ascent/README.md)

## Remarks

An initial drop from a Gaussian norm does not by itself give a subsequent strictly smaller Gaussian norm. For example the integer $3x+5$ odd cycle $49,19,31$ scales to the positive rational $3x+1$ odd cycle $49/5,19/5,31/5$ with division exponents $3,1,1$. The first term is $(14/5)^2+(7/5)^2$. At 19 and 31, respectively, the other two rational terms have odd valuation at a prime congruent to three modulo four, which excludes a rational sum of two squares. This is a rational-domain control. For integer starts the first unrestricted excursion after the initial run and the next time a smaller Gaussian norm is visited remain outside (1) and (2).

For the integer control $3x+7$, an odd square is 1 modulo 8, so its first odd successor $(3s^2+7)/2$ is 1 modulo 4. The corresponding run of 3 modulo 4 sites always has length zero. Novelty beyond the comparisons above is undetermined.
