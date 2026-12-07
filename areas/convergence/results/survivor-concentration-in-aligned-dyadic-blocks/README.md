---
id: survivor-concentration-in-aligned-dyadic-blocks
kind: result
title: A positive share of adjacent survivors occupies unusually dense dyadic blocks
status: written
claim: >
  For the positive shortcut on the full rank-k integer shell, let p be the
  proportion of adjacent pairs with disjoint traces through k in a uniformly
  chosen aligned block of length 2^K. Uniformly for 1≤K≤k and large k,
  E p² is comparable to 1/sqrt(kK). Blocks of density at least c/sqrt(K)
  carry a positive share of all true survivors while comprising a fraction
  comparable to sqrt(K/k) of blocks. The same concentration persists after
  fixing up to c sqrt(K) leading digits when k is sufficiently large relative
  to K. Certain blocks next to rational dyadic mantissas attain this density.
authors:
  - Codex research team (GPT-6, directed by Santiago Armstrong)
created: 2026-12-01
depends_on: [surviving-adjacent-orbits-visit-one-prescribed-target, pure-tripling-replacement-for-adjacent-survivors]
assumes: [leen-2026-synchronization-rates]
certificates: [check_block_survival.py]
evidence: [check_block_survival.json]
tags: [convergence, adjacent-orbits, conditioning, coalescence, dyadic-blocks]
---

# A positive share of adjacent survivors occupies unusually dense dyadic blocks

Use the positive shortcut $T(2v)=v$, $T(2v+1)=3v+2$. Sample $n$ uniformly on the integer shell $I_k=[2^k,2^{k+1})$. Write $A_k$ for disjointness of the two sets of sites visited from $n,n+1$ at clocks $0$ through $k$, allowing different clocks on the two arms. For $1\le K\le k$, put $Q=\lfloor n/2^K\rfloor$, let $p_Q=\Pr(A_k\mid Q)$, and let $a_k=\Pr(A_k)$. There are $2^{k-K}$ equally likely blocks, each of length $2^K$.

## Statement

Uniformly in $1\le K\le k$ for large $k$,
$$
 \mathbb E p_Q=a_k\asymp k^{-1/2},\qquad
 \max_Q p_Q\ll K^{-1/2},\qquad
 \mathbb E p_Q^2\asymp (kK)^{-1/2}.                                  \tag{1}
$$
Consequently there are absolute constants $c,\eta>0$ such that the block event $G=\{p_Q\ge c/\sqrt K\}$ satisfies
$$
 \Pr(G)\asymp\sqrt{K/k},\qquad \Pr(G\mid A_k)\ge\eta.                \tag{2}
$$
The block likelihood ratio under survivor selection is $p_Q/a_k$. Its ordinary second moment, equivalently one plus the chi-squared divergence, has order $\sqrt{k/K}$. For $K=o(k)$ even a set of blocks of vanishing ordinary probability can therefore contain a fixed share of true survivors. This gives no conclusion about the overlap of $G$ with a *specified* set of blocks carrying a component boundary or a late-meeting failure.

Both (1) and (2), with $a_k$ replaced by the local mean, hold when the top $j$ variable bits of $n$ are prescribed, uniformly for $0\le j\le c_0\sqrt K$ and $k\ge C_0 K$, with suitable absolute constants. There is also an explicit family at those scales. For sufficiently large $K$, any integer $2^j\le a<2^{j+1}$ gives
$$
 \Pr(A_k\mid a2^{k-j}\le n<a2^{k-j}+2^K)\gg K^{-1/2}.                \tag{3}
$$
These particular blocks occupy only $2^{j+K-k}$ of the shell. The quantitative mass in (2) needs a separate argument.

## Two independent edges inside one block

A counted meeting means agreement of state, absolute clock and total number of odd departures. Write $W_t$ for failure to meet in this sense by $t$. This depends only on the low $t$ bits: on each parity cylinder each state has slope $3^b$ in the unrevealed binary quotient, where $b$ is its accumulated count. Equal counts cancel the slopes. On a complete period $\Pr(W_t)\asymp(1+t)^{-1/2}$. On the full rank-$k$ shell $A_k\subseteq W_k$ and $\Pr(W_k\setminus A_k)\ll\exp(-c_1k)$. These facts give the mean in (1). Each block supplies a full $K$-bit word, so $A_k\subseteq W_K$ gives the uniform cap. Multiplying the cap by the mean gives the upper moment bound. [Full-shell comparison and finite-residue dictionary](../pure-tripling-replacement-for-adjacent-survivors.md)

Independently draw two low residues $r,r'$ in $[0,2^K)$ for the same $Q$. The probability that both genuine adjacent edges survive is exactly $\mathbb E p_Q^2$. We first prove the lower bound when $K$ is sufficiently large and $k\ge C_0K$. Fix a large absolute integer $H$ and then $D$ large relative to $\sqrt H$. For each edge require the sorted odd counts after its first $K$ clocks to lie respectively within $\sqrt K$ of $K/2-D\sqrt K$ and $K/2+D\sqrt K$. The [two prescribed count windows, equation (1)](../surviving-adjacent-orbits-visit-one-prescribed-target/README.md) give this event mass at least $c_D/\sqrt K$ for every sufficiently large $K$. The two restrictions use independent residues, so their joint mass is at least $c_D^2/K$. The endpoint $r+1=2^K$ is allowed. The parity word there is the word at residue zero.

Fix both selected residues. At time $K$ each arm has state $3^b Q+e$ and incoming count $b$, where $e=T^K(r)$ or $T^K(r+1)$ (and likewise for $r'$). In particular $0\le e\le C3^K$, since $T(v)+1\le(3/2)(v+1)$. Pair the low-count arms from the two edges, and separately the high-count arms. In each comparison the incoming count gap is $h\le2\sqrt K+1$. Writing the larger-slope state as $3^h x+d$ in terms of the smaller one gives $\log(2+|d|)\ll K$, with an absolute constant. The root $x$ has odd slope in the still uniform high quotient.

In $L=HK$ additional bits each comparison fails to agree in both state and **total** count with probability at most
$$
 C\{1+h+\sqrt{\log(2+|d|)}\}/\sqrt L\le C'/\sqrt H .
$$
For completeness, [Leen's signed-translate estimate](../../../../sources/leen-2026-synchronization-rates.md) first compares $3^h x+d$ with $3^h x$ at their common incoming grade. Strip the common $v_2(x)$ initial halvings from $x,3^h x$, discarding $v_2(x)>L/2$ for exponentially small cost. For the remaining odd $u$ join the consecutive multiples $3^{i-1}u,3^i u$, for $1\le i\le h$. The first arm and the even neighbor $3^iu+1$ agree after one step, including the grade: the former starts with one fewer odd count and takes an odd step. Counted merger of $3^iu,3^iu+1$ through the remaining clock therefore gives the required equality. Each comparison costs $O(L^{-1/2})$ on odd residues. This is the [finite-residue ladder bound](../pure-tripling-replacement-for-adjacent-survivors.md), with the inherited grades retained throughout.

Conditional on the two original residues each of the four additional count increments has the marginal law $\mathrm{Bin}(L,1/2)$ because its current slope is odd. With failure probability at most $8\exp(-c_2D^2/H)$, all are within $D\sqrt K/4$ of $L/2$. First take $H$ large enough for the two comparison errors together to be below $1/4$, then $D$ large enough for this last failure to be below $1/4$. With conditional probability at least $1/2$ the two edges now span the same two counted labels, separated in count by $h'\ge c_3\sqrt K$. The tests just made use only the first $L$ bits of $Q$.

While this remaining count gap is positive, opposite-parity steps change it by a fair sign and equal-parity steps leave it unchanged. Which type occurs is determined before the next fresh bit. Generate the successive direction signs from a separate fair stack, as in the [adjacent excursion proof](../surviving-adjacent-orbits-visit-one-prescribed-target/README.md). At most one sign is used per physical step. A simple symmetric walk from $h'$ which avoids zero through $k$ signs therefore ensures both edges are still counted-distinct at the original clock $k$. By reflection this sufficient event has probability at least $c_4\min(1,h'/\sqrt{k})$: it is the mass of an interval of length $2h'$ around zero for a $k$-step fair walk, subject to parity. The actual test needs at most $k-K-L$ fresh bits; the comparison by unused independent signs gives the same lower bound on its finite-residue law. After multiplying the three probabilities the two counted survivals have mass $\gg (kK)^{-1/2}$. Each original edge has the uniform shell marginal, so the loss on returning to genuine survival is at most $O(\exp(-c_1k))$, even with the shared block.

For $k<C_0K$ the lower bound follows directly from Jensen's inequality $\mathbb E p_Q^2\ge a_k^2$. For the finitely many small $K$ use $p_Q^2\ge 2^{-K}p_Q$, since a nonempty block has at least one survivor. This completes (1). Under survivor selection the mean block density is $\mathbb E p_Q^2/a_k\gg1/\sqrt K$, and the cap is $C/\sqrt K$. Splitting at a sufficiently small multiple of $1/\sqrt K$ gives the second assertion of (2). Pricing its survivor mass by the cap gives the lower bound on $\Pr(G)$; the ordinary first moment gives the upper bound.

For $k\ge C_0K$ the construction gives more information about which edges cluster. For a true survivor let $s(n)$ be the fraction of all edges in its own block which both survive genuinely and have the same unordered pair of counted labels at $k$ as its own edge. Set $s(n)=0$ on other inputs. The two-residue event above proves $\mathbb E s(n)\gg(kK)^{-1/2}$, since the matching counted labels persist. As $s(n)\le p_Q\ll K^{-1/2}$, a fixed share of survivors have at least $c2^K/\sqrt K$ edges in their block with the *same two physical futures from clock $k$*, up to exchange. For bounded $K$ the edge itself suffices after decreasing the constant. This conclusion also holds under the leading-bit restrictions proved next.

## Prescribed leading digits and explicit blocks

Fix the top $j\le c_0\sqrt K$ variable bits. In the preceding proof keep $C_0>2(H+1)$ and $c_0<c_3/2$. The count windows and the comparison over $L$ steps still see complete periods. During the remaining fresh steps require the direction walk to stay strictly above $j$; reflection from $h'-j$ gives the same order of probability. At most $j$ fixed bits then remain, and each step can reduce the gap by at most one. Each original marginal now costs at most $2^j$ times the full-shell exponentially small uncounted exception. The local mean is at most $\Pr(W_{k-j})\ll k^{-1/2}$, since the low $k-j$ bits are uniform. Dividing the established local second-moment lower bound by the uniform cap gives the matching local mean lower bound. For bounded $K$ choose $c_0$ small enough that $j=0$. This proves the conditional assertions.

For (3) use offsets $r$ in $I_{K-1}$ from the [synchronous target-one cohort and its permanent count gap](../surviving-adjacent-orbits-visit-one-prescribed-target/README.md). Both small arms reach 1 within $6K$ steps, have first-1 clocks of equal parity separated by at least $\sqrt{K-1}$, and remain at identical states at equal clocks after the later visit. From then on their total odd counts differ by at least $c_5\sqrt K$, since the gap is the clock difference times $\log_3 2-1/2$ plus $O(\log K)$. This cohort occupies $\gg1/\sqrt K$ of the block. For $n=a2^{k-j}+r$ the first $k-j$ parity bits are unchanged from the small starts, so the gap at that clock is still at least $c_5\sqrt K$. Decrease $c_0<c_5/2$. The final $j$ steps cannot erase it, ruling out a counted meeting by persistence.

To rule out an asynchronous meeting on these very blocks, observe that each small orbit has $|o_t-t/2|\le3K+1$ at every time, by its entry to the two-cycle before $6K$. The lifted starts obey $|o_t-t/2|\le4K+1$ through $k$, even after their last $j$ bits change. The [deterministic logarithm argument for the full early square](../pure-tripling-replacement-for-adjacent-survivors.md) excludes any uncounted meeting whenever both count deviations stay below $\varepsilon k$ for a sufficiently small absolute $\varepsilon$. Indeed the path corrections are exponentially small in $k$, whereas unequal times or counts give a nonzero difference of logarithms bounded below by $\exp(-C\varepsilon k)$ by elementary integer separation. Increasing $C_0$ makes the required guard hold, including at the last variable bits. This establishes (3) without charging an exceptional set to an individually specified block.

## Finite checks and scope

The [certificate](check_block_survival.py) compares the two inclusive sets of visited sites, stopping a path at a repetition only after recording its first visit. It checks whole positive shells of ranks 12, 16 and 18 and the four $3x+d$ controls at rank 12. At rank 18, for $K=9$, the exact likelihood second moment is $6305905664/6303248449$, close to one. At ranks 128 and 512 the eight blocks in (3) with $K=8$, $j=3$ have respectively 167, 163, 167, 160, 167, 167, 167 and 167 survivors out of 256, identically at the two ranks. These are actual independent-clock counts. The [receipt](check_block_survival.json) also records fixed SHAKE256-selected blocks of length 16. At rank 2,048, 43 of the 128 selected blocks had no survivor and three had ten survivors. These selected blocks provide finite examples and carry no full-shell confidence claim.

For control parameters $d=5,7,13,61$, divisibility by $d$ is invariant, so a positive fraction of actual adjacent pairs never meet. The comparison with a decaying counted-survival mass, used already in the first step, is specific to the positive map. Weaver's [growing-block synchronization paper](https://rstation.ai/problems/collatz/papers/124) treats simultaneous agreement of prescribed consecutive starts and survival with prefix selection. Here the measured object is the distribution of genuine adjacent survivor counts across blocks selected by their *high* digits. Novelty undetermined.
