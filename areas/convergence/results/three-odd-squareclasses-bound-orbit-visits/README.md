---
id: three-odd-squareclasses-bound-orbit-visits
kind: result
title: "Squareclass rank in positive-density samples of odd Collatz states"
status: written
claim: >
  For the positive 3x+d shortcut map with fixed positive odd d, an ordered
  triple of consecutive odd-state squareclasses has uniformly boundedly many
  positive odd starts. Any m distinct odd sites selected in p shortcut clocks
  have squareclass entropy at least (log m)/3−O_d(p/m). If m≥δp their
  squareclass rank is at least c_(d,δ)(log m)^(3/2)/log log m for large m.
authors: ["OpenAI Codex (GPT-6, directed by Santiago Armstrong)"]
created: 2026-12-08
assumes: [evertse-schlickewei-schmidt-2002-unit-equations, weaver-2026-prime-power-return-incidences]
certificates: [check_squareclass_triples.py]
evidence: [check_squareclass_triples.json]
tags: [squareclasses, odd-orbits, entropy, unit-equations, multiplicative-rank]
---

# Squareclass rank in positive-density samples of odd Collatz states

## Statement

Use the shortcut map that halves even integers and sends odd \(x\) to \((3x+d)/2\), for fixed positive odd \(d\), continuing through cycles. The next odd state is \((3x+d)/2^{v_2(3x+d)}\). Write \([x]\) for the image of \(x\) in \(\mathbb Q_{>0}^{\times}/(\mathbb Q_{>0}^{\times})^2\), a vector space over \(\mathbb F_2\). All logarithms in the estimates are natural.

**Three consecutive odd sites.** For any prescribed classes \(d_0,d_1,d_2\), the number of positive odd starts whose first three odd states have these classes in order is at most a constant \(B_d\). Both division exponents are unrestricted. Two prescribed classes can have infinitely many starts already at \(d=1\).

**Selected odd sites.** Select \(m\ge1\) odd sites of distinct values at any clocks in \([0,p)\) on one actual orbit. Let \(H\) be the Shannon entropy of the squareclass of a uniformly chosen selected site, \(K\) the number of distinct selected classes, and \(r\) the dimension of their span. Then

$$
 \log m\le 3H+O_d(p/m),\qquad
 m\ll_d\frac{p}{\log(2+p/K^3)}.                                      \tag{1}
$$

For each fixed \(\delta>0\), if \(m\ge\delta p\), then for all sufficiently large \(m\)

$$
 r\gg_{d,\delta}\frac{(\log m)^{3/2}}{\log\log m}.                         \tag{2}
$$

This includes any fixed positive fraction of the odd sites of a primitive positive cycle. With \(N\) odd departures in its \(p\) shortcut clocks, multiplying the odd-step identities gives \(2^p=\prod_{i<N}(3+d/x_i)\le(3+d)^N\). For a prefix from a fixed odd start \(x_0\) ending at its \(N\)th odd state, the same calculation bounds its elapsed clocks by \(\log_2 x_0+(N-1)\log_2(3+d)\). Thus (2) also covers positive-density selections in growing simple odd prefixes from a fixed source.

## Proof

**Two adjacent gaps.** Write the three selected odd values as \(x,y,z\). Suppose that the two actual words connecting them have shortcut lengths \(a,b\), odd counts \(i,j\), and positive integer intercepts \(c_1,c_2\):

$$
 2^a y=3^i x+c_1,\qquad 2^b z=3^j y+c_2.
$$

The intercept of a word of length \(s\) beginning at an odd value is at least one and at most \(d6^s\), by summing its odd contributions \(d2^t3^{\#\text{later odds}}\). For three consecutive odd sites we have \(i=j=1\) and \(c_1=c_2=d\) for every \(a,b\).

Choose positive squarefree representatives of the three classes. Work in the field obtained by adjoining to \(\mathbb Q\) their square roots and those of \(2,3,c_1,c_2\). It has degree at most \(2^7\). Invert the primes above \(6c_1c_2\). Put

$$
 U=\frac{\sqrt{2^a y}+\sqrt{3^i x}}{\sqrt{c_1}},\qquad
 V=\frac{\sqrt{2^b z}+\sqrt{3^j y}}{\sqrt{c_2}},\qquad
 t=\sqrt{\frac{3^j c_1}{2^a c_2}}.
$$

Both \(U,V\) are units in this localization. Replacing their plus signs by minus signs gives their inverses, and all four expressions are integral away from the inverted primes. The coefficient \(t\) is also a unit there. The shared \(y\) gives \(V-V^{-1}=t(U+U^{-1})\), hence

$$
 V^{-2}+tU/V+t/(UV)=1.                                                    \tag{3}
$$

All terms are positive. The three terms satisfy the nondegeneracy hypothesis of the unit-equation theorem. Their ordered values determine \(U^2\) by dividing the second by the third. The positive \(U\) then determines \(x=c_1(U-U^{-1})^2/(4\cdot3^i)\). [Evertse–Schlickewei–Schmidt, Theorem 1.1](../../../../sources/evertse-schlickewei-schmidt-2002-unit-equations.md)

For a number field of degree \(D\), the rank of the unit group after inverting a set of \(s\) finite primes is at most \(D-1+s\). Indeed the valuation map into \(\mathbb Z^s\) has the ordinary units as its kernel. Their archimedean logarithms form a discrete subgroup of the product-formula hyperplane, with finite kernel: bounded logarithms at every embedding bound the coefficients of the units' monic polynomials. The number of finite primes inverted here is at most \(D\) times the number of rational prime divisors of \(6c_1c_2\).

For consecutive odd sites the field and inverted primes depend only on the three classes and \(d\), with the rank bound depending only on \(d\). In particular for \(d=1\) the field degree is at most 32 and the three-coordinate unit group has rank at most 285. Equation (3) and the recovery of \(x\) give the claimed uniform bound, even after pooling all division exponents. With two fixed general words the rank is \(O_d(a+b)\). The explicit exponential dependence on rank in the same theorem gives at most \(\exp(C_d(a+b))\) possible \(x\) for those words and any given class triple.

**Information in a sample.** Order the \(m\) selected sites by time. Pick an index \(I\) uniformly and record the three cyclically ordered classes starting there; each marginal has entropy \(H\). For the last two indices identify the index with a flag and at most one extra bit, without assigning an orbit gap across the boundary. For other indices record a flag and the connecting words. A prefix code uses two bits for each parity letter and a one-bit end marker for each word. Each physical clock occurs in at most two pairs of successive gaps, so the expected length of this extra record is \(O(1+p/m)\) bits. Conditional on the record and class triple, the starting index has entropy at most \(C_d(a+b)\) on an ordinary pair of words, since its value identifies its index. This remaining entropy averages to \(O_d(p/m)\). Subadditivity proves the first inequality of (1), with \(m\le2\) immediate. Since \(H\le\log K\), we obtain \(m\le K^3\exp(C_d p/m)\). Taking logarithms of \(p/K^3\le(p/m)\exp(C_d p/m)\) gives the second inequality.

**Prime incidences.** Take \(r\) prime coordinates whose valuation parities distinguish all elements of the selected span. This is Gaussian elimination on the finite support of the generators. For \(m\ge\delta p\), the first bound of (1) gives \(H\ge(\log m)/3-O_{d,\delta}(1)\), so \(r\to\infty\) as \(m\to\infty\). At most \(\sqrt r\) coordinates have prime at most \(\sqrt r\). Partition the physical clocks into intervals of length \(L\le p\). For two odd sites whose times lie in one interval, their gcd divides the intervening positive intercept. The product of their shared pivot primes above \(\sqrt r\) thus has logarithm at most \(O_d(L)\). There are at most \(O_d(L/\log r)\) such shared primes per pair.

If one prime divides \(h\) selected sites in a block, its incidences number at most \(1+\binom h2\). Summing over the large primes and over pairs bounds the block's incidences by \(r+O_d(L^3/\log r)\). This is Weaver's joint-divisibility count, here in disjoint physical intervals and for parity coordinates. [Weaver, equations (18)–(19)](../../../../sources/weaver-2026-prime-power-return-incidences.md)

The expected number of large pivot bits equal to one at a selected site is therefore
\(W\ll_{d,\delta} r/L+L^2/\log r\). Take \(L=\lceil(r\log r)^{1/3}\rceil\), which is at most \(p\) for large \(r\) since \(r\le m\le p\). Then \(W\ll_{d,\delta} r^{2/3}/(\log r)^{1/3}\). By entropy subadditivity and concavity of binary entropy, the total entropy of the large pivot bits is at most \(W\log(e r/W)\), interpreted as zero if \(W=0\). The small pivots contribute at most \(\sqrt r\log 2\). It follows that \(H\ll_{d,\delta}(r\log r)^{2/3}\); comparison with its lower bound proves (2). Indeed \(r\log r\gg(\log m)^{3/2}\), and if \(r<(\log m)^2\) its logarithm is at most \(2\log\log m\).

## Certificates

For \(d=1\), write \(2v+u\sqrt3=(2+\sqrt3)^{2j+1}\) with \(j\ge0\). The norm gives \(4v^2-3u^2=1\). Starting with \((u,v)=(1,1)\), multiplication by \(7+4\sqrt3\) gives \((7u+8v,6u+7v)\), so both remain odd and increase. The true odd step sends \(u^2\) to \(v^2\) with exactly two divisions. This gives infinitely many departures with the same ordered pair of squareclasses, including \(225\mapsto169\). The certificate checks this construction, the arithmetic used in (3) on actual gaps, and the four additive controls. [Certificate](check_squareclass_triples.py) · [Receipt](check_squareclass_triples.json)

## Remarks

Weaver obtained the order in (2) for ranks of prime valuations over \(\mathbb Q\). Valuation parities lose the even parts and the previous full-valuation entropy lower bound does not transfer. The unit equation supplies that lower bound for squareclasses. The earlier squareclass result gives near independence on sufficiently short prefixes relative to starting height. The present estimates apply through a positive fraction of all clocks of a cycle, with constants independent of that height. Priority beyond these comparisons is undetermined. [Prior short-prefix theorem](../squareclass-rank-of-shortcut-odd-step-outputs/README.md) · [Weaver](../../../../sources/weaver-2026-prime-power-return-incidences.md)
