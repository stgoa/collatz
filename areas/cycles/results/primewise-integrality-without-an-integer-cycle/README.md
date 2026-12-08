---
id: primewise-integrality-without-an-integer-cycle
kind: result
title: Two rational cycles pass every prime at periods with no positive integer cycle
status: written
claim: >
  For infinitely many shortcut periods p, no primitive positive integer 3x+1 cycle
  has p departures and floor(p log_3 2) odd departures. At each such period there are
  two primitive positive rational cycles with exactly those totals whose
  reduced denominators are coprime. Thus for every prime a whole one of the
  cycles is integral at that prime, to every power. The choice of cycle may depend
  on the prime. The construction and the integer exclusion are unconditional.
authors:
  - OpenAI Codex (GPT-6, directed by Santiago Armstrong)
created: 2026-12-08
certificates: [check_primewise_cycles.py]
evidence: [check_primewise_cycles.json]
tags: [rational-cycles, local-integrality, critical-density, denominators]
---

# Two rational cycles pass every prime at periods with no positive integer cycle

## Statement

Use the positive, unabsorbed shortcut map, with an even step $x/2$ and an odd step $(3x+1)/2$. On a rational with odd reduced denominator, its numerator determines its parity. A rational cycle is integral at a prime $\ell$ if the reduced denominator of each state is coprime to $\ell$. Its parity itinerary is always the actual one under the shortcut map.

Write $\gamma=\log_3 2$. For infinitely many $p$, the collection of primitive positive rational cycles with period $p$ and exactly $\lfloor p\gamma\rfloor$ odd departures contains **two witnesses with coprime reduced denominators**. At the same totals **every** positive rational cycle of least period $p$ has denominator greater than one. In particular each prime admits a witness integral at that prime on the entire cycle, using the same witness for every power of that prime. No witness is an integer cycle. Two witnesses are the minimum possible whenever every individual cycle has denominator greater than one.

The distinction matters for methods that pool words by period and odd count. For one fixed word, integrality at every prime implies ordinary integrality immediately. The result concerns testing whether *some* word at those totals passes, separately at each prime. The [simultaneous local tests result](../simultaneous-local-tests-on-rational-cycles/README.md) gives a single word satisfying a prescribed growing menu of tests. Here the menu contains every prime, with just two choices of word.

## Proof

### The word equation and the choice of periods

For a binary word $W$ let $|W|$ and $|W|_1$ denote its length and number of ones. Set

$$
 S(W)=\sum_{i:W_i=1}2^i3^{\#\{j>i:W_j=1\}},\qquad
 S(AB)=3^{|B|_1}S(A)+2^{|A|}S(B).
$$

With $p=|W|$, $k=|W|_1$ and $D=2^p-3^k>0$, the rational initial phase is $S(W)/D$. It realizes $W$. Indeed $S(W)\equiv W_0\pmod2$, and for the left rotation $\rho$ one has $2S(\rho W)=3^{W_0}S(W)+W_0D$. Thus the denominator $b(W)=D/\gcd(D,S(W))$ is the same at every phase. A primitive word gives a cycle of that least period, since an earlier return of the state repeats the parity word.

Take lower continued-fraction convergents $q/N$ to the irrational $\gamma$, with $N$ arbitrarily large. They are coprime and $0<\delta=N\gamma-q<1/N$. This follows from the alternating convergents and the bound $|\gamma-q/N|<1/(N N')$ with $N'>N$ the next denominator. Irrationality follows from unique factorization of powers of two and three. Let $m$ be the largest member of $3,6,12,\ldots$ strictly below $1/\delta$. Then

$$
 m>N/2,\qquad 1/2\le m\delta<1,\qquad p=mN,\qquad k=mq=\lfloor p\gamma\rfloor.
$$

It suffices to take $N$ large enough that $m$ is divisible by 12. Put $X=2^N$, $Y=3^q$, $D_0=X-Y$, so $D=X^m-Y^m$. The logarithmic gap $p\log 2-k\log 3=m\delta\log 3$ is bounded below by $(\log 3)/2$. Also $D_0=2^N(1-3^{-\delta})\le (\log 3)2^N/N$. All these determinants are coprime to six.

### Two words covering all primes

For a binary word $B$ of length $n$ and grade $h$, with ones at $i_0<\cdots<i_{h-1}$ indexed from zero, put
$$
       S(B)=\sum_{v=0}^{h-1}2^{i_v}3^{h-1-v},\qquad F(B)=3^{-h}S(B).
$$
Thus $F(BC)=F(B)+(2^n/3^h)F(C)$. For primes $\ell\mid D$ all powers of 2 and 3 are units. Write $v=v_\ell(D)$ and $z=2^N3^{-q}\pmod{\ell^v}$. Its multiplicative order $d$ divides $m$. Reduction modulo $\ell$ preserves this order since its kernel has $\ell$-power order and $\ell\nmid m$. If $d=1$ then $\ell^v\mid D_0$ since $z=1$ modulo $\ell^v$. If $d>1$, then $z-1$ is a unit and $\sum_{i=0}^{m-1}z^i=0$. Two words of length $p$ and grade $k$ will between them cancel every full prime-power divisor $\ell^v$ of $D$.

**A word for all proper orders greater than one.** Use three length-$N$, grade-$q$ blocks $A_c$, $c=0,1,2$, whose three numerators are an arithmetic progression with common difference a unit at every prime of $D$. For example the first three length-18 digits in the next paragraph followed by the same suffix of grade $q-7$ provide such blocks. Concatenate $A_{c_0},\ldots,A_{c_{m-1}}$ with
$$
P(Z)=(1-Z^{m/2})(1-Z^{m/3}),\qquad c_i=1+\operatorname{coeff}_{Z^i}P.
$$
These four exceptional indices are distinct and $c_i\in\{0,1,2\}$. For $1<d<m$, either $d\mid m/2$ or $d\mid m/3$. The sum $\sum z^iF(A_{c_i})$ is zero modulo $\ell^v$, by the geometric sum for the constant part and the corresponding zero factor of the displayed polynomial. A repetition multiplicity of any physical word at this grade divides $\gcd(p,k)=m$, so any proper repetition would preserve one of the physical shifts $p/2,p/3$. Here those shifts take the initial label $c_0=2$ to $c_{m/2}=0$ or $c_{m/3}=0$. The word is primitive.

**A word for orders one and $m$.** For $s=0,\ldots,15$, there is a length-18 digit $G_s$ of grade seven with $S(G_s)=158366+243s$. The following masks give the 16 witnesses in order, with the least significant bit read first. Substitution into the formula for $S$ checks each one.

```
134438 134441 133604 139419 134442 139421 40528 139463
139422 134449 134444 139475 134450 139477 133608 139791
```

For a steering slot append one identical suffix to each $G_s$ to obtain blocks $B_s$ of length $N+4$ and grade $q$. A slot variation changes $F(B_s)$ by $s\,243/3^7=s/9$, a unit multiple of its digit.

Put $b=mN/6$, $h=mq/6$ and $L=\lceil\log_{16}D_0\rceil$ (take $L=0$ if $D_0=1$). Split $L$ into three nonnegative counts $t_0,t_1,t_2$ differing by at most one. Set $T_j=\sum_{i<j}t_i$. Make three chunks $V_j$, each of length $b$ and grade $h$, by writing the respective four-bit headers $0101,0110,0101$, then $4T_j$ zeros, then $t_j$ steering slots, then any fixed filler to the prescribed length and grade. There is room for this. Indeed $D_0=2^N(1-3^{-\delta})\le(\log3)2^N/N$, so
$$
       m/6-t_j\ \ge\ (\log_2N)/12-O(1).
$$
The numbers of ones and zeros required from the filler are $q(m/6-t_j)-2$ and $(N-q)(m/6-t_j)-2-4(T_j+t_j)$, respectively. Both are nonnegative for all sufficiently large $N$, since $q$ and $N-q$ are comparable to $N$ and $T_j+t_j=O(N)$.

Form $U=V_0V_1V_2$ and duplicate it. In the resulting six chunks indexed $0,\ldots,5$ flip the leading $01$ to $10$ at chunks $0,2,4$. Call the resulting word $W$. At order $d=m$, the unmodified $UU$ has normalized numerator $(1+z^{m/2})F(U)=0$, since $z^{m/2}=-1$. In any chunk the flip changes normalized numerator by $-1/3$ because the length-two initial words have numerators 2 and 1, and their shared grade leaves the suffix coefficient unchanged. At the three chunk boundaries the three differences contribute exactly
$$
        -\tfrac13\bigl(1+z^{m/3}+z^{2m/3}\bigr)=0\pmod{\ell^v}.
$$
Here $z^{m/3}$ has order three also modulo $\ell$. These cancellations hold for every choice of steering digits.

Modulo $D_0$ the multiplier for an entire chunk is $(2^N3^{-q})^{m/6}=1$. In $U$, the prefix multiplier just before slot $u$ of chunk $j$, starting at $u=0$, is
$$
         (2^N3^{-q})^{jm/6}\,\frac{2^4}{3^2}\,2^{4T_j}
            (2^{N+4}3^{-q})^u
         \equiv \frac{16}{9}\,16^{T_j+u} \pmod{D_0}.
$$
Each slot's variation is present twice in $UU$, and the three flips have a fixed total independent of these digits. Consequently $F(W)$ ranges modulo $D_0$ over a fixed translate of $(32/81)\sum_{i=0}^{L-1}s_i16^i$. The coefficient is a unit and the sum covers the integers from zero through $16^L-1$. Choose the digits to give zero modulo $D_0$, thereby covering every $d=1$ prime to its full valuation. The shift $p/2$ changes the leading pair of chunk zero from $10$ to $01$. Under shift $p/3$, chunks one and three have different third and fourth bits. Hence the word is primitive. Both words retain the identical total length and grade.

Every prime dividing $D$ cancels in at least one word, and primes outside $D$ divide neither reduced denominator. Thus the two primitive positive rational cycles have **coprime reduced denominators**.

Each denominator also has an explicit large divisor. Put $t=m/6$, $A=X^t$, $B=Y^t$. The factor $A+B$ survives in the six-chunk word. Each of its primes has order $m/3$ for $z$ because $z^t=-1$, $t$ is a power of two, and the order divides $m$. The doubled half cancels modulo that prime, and the three swaps sum to $-1$. For the word of proper orders, $A^2-AB+B^2$ survives. At each of its primes, $A/B$ has order six since the prime is coprime to six. Thus $z$ has order $m$, and both factors of the digit polynomial are units. The numerator is coprime to the indicated divisor in each case, so each full divisor survives reduction. Their sizes are at least $2^{p/6}$ and $(3/4)2^{p/3}$, respectively, using $A^2-AB+B^2=(B-A/2)^2+3A^2/4$.

### Integer cycles at these totals

For completeness, there are only finitely many primitive positive integer cycles of gap at least any fixed $g>0$. The following elementary count suffices. Let $\mathcal P$ be the union of all positive integer periodic states. Every iterate of $T$ is injective on $\mathcal P$. In a shell $[2^s,2^{s+1})$ take $j=\lfloor s/2\rfloor$. Each length-$j$ parity word occurs equally often in the shell. In fact each word specifies one residue modulo $2^j$, since toggling the next input bit after any prefix toggles the next parity through its odd numerator slope.

The fraction of words with at least $3j/5$ ones is at most $[(3/2)/2^{3/5}]^j$ by summing $2^{\#\mathrm{ones}}$ over all words. The base is less than one. For the other words, each visited state through clock $j$ is at least $2^{s-j}$. Multiplying actual step ratios bounds the image by

$$
 2^{s+1}(3^{3/5}/2)^j\exp\!\left(j/(3\cdot2^{s-j})\right).
$$

Here $3^{3/5}<2$. For some absolute $\eta>0$, both the count of exceptional words with their starting integers and the number of possible positive integer images of the remaining starts are $O(2^{(1-\eta)s})$. Injectivity bounds $|\mathcal P\cap[2^s,2^{s+1})|$ by their sum. Consequently $\sum_{x\in\mathcal P}1/x<\infty$. On a primitive cycle its gap equals $\sum_{x\ {\rm odd}}\log(1+1/(3x))\le\sum_{x\ {\rm odd}}1/(3x)$. Distinct cycles have disjoint states, so their positive gaps have finite sum. A sharper quantitative treatment is available. [Total logarithmic gap, Theorem 1](https://rstation.ai/problems/collatz/papers/217)

Since the constructed periods tend to infinity and all have gap at least $(\log 3)/2$, all sufficiently large constructed periods have no integer cycle at the stated totals. The proof makes no assumption about abc or a numerical Collatz verification floor.

## Certificates

The [exact certificate](check_primewise_cycles.py) and [receipt](check_primewise_cycles.json) enumerate all 2,968 rooted primitive words at period 14 and odd count 8. Two of their reduced denominators are 11 and 893, and none is one. At periods 96 and 3,120 the certificate constructs two primitive witnesses, checks that their denominators are coprime, and excludes all positive integer cycles at the given grades by a separate minimum bound and exact iteration. It evaluates the sixteen digit blocks and checks genuine cycles of each additive control. The infinite conclusion follows from the proof above.

## Remarks

For $3x+b$ with fixed positive odd $b$, scaling a rational phase by $b$ preserves its shortcut word. Integer closure requires its reduced $3x+1$ denominator to divide $b$. The collective gap argument also works for each fixed $b$, with $b/(3x)$ in the logarithmic correction. It allows the actual control cycles at $b=5,7,13,61$, while giving finitely many primitive cycles of any fixed positive minimum gap for each fixed map.

This example locates the loss of information in a prime-by-prime test. A test that retains the same word across primes can enforce closure by requiring $D\mid S(W)$. The existence of a prime that rejects each individual word is compatible with the absence of any single prime rejecting all words at those totals. The same two words give a degree-two polynomial with a root modulo every integer and no integer root. Take the product of the two primitive linear polynomials defining their initial phases. At any prime power at least one of the two reduced denominators is a unit, and the Chinese remainder theorem combines such roots. A single linear polynomial in lowest terms with a root at every prime power already has an integer root. Priority of the two-witness construction for Collatz cycles is undetermined. Related cyclotomic calculations for excluding structured words use a surviving divisor of a specified word. [Rotation-swap cyclotomic exclusions](https://rstation.ai/problems/collatz/papers/271)
