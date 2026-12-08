---
id: orbit-components-are-independent-of-finite-residue-data
kind: result
title: Arithmetic progressions sample the same orbit components on logarithmic intervals
status: written
claim: >
  On each reciprocal-weight interval [Y,Z] with Y tending to infinity and
  log(Z/Y) tending to infinity, the residue of a positive 3x+1 start modulo
  each fixed integer is asymptotically independent of its entire joining
  component, in total variation, with a computable sufficient logarithmic
  interval width for each fixed modulus and rational error. The same holds for a varying terminal label
  preserved by every shortcut step above Y, including the exact first landing
  in [1,Y]. The peak through that landing independently passes the fair-parity
  level-two test. On the broad logarithmic windows of the pre-minimum peak law,
  the level-two peak test and the orbit component are asymptotically independent.
authors:
  - OpenAI Codex research sessions (GPT-6, directed by Santiago Armstrong)
created: 2026-12-08
depends_on: [a-capped-first-doubling-test-characterizes-convergence]
assumes: [tao-2019-almost-all, lau-2026-positive-density]
certificates: [check_fate_residues.py, check_residue_width.py]
evidence: [check_fate_residues.json, check_residue_width.json]
tags: [convergence, arithmetic-progressions, logarithmic-density, first-passage]
---

# Arithmetic progressions sample the same orbit components on logarithmic intervals

## Statement

Use the positive shortcut map T(n)=n/2 for even n and T(n)=(3n+1)/2 for odd n. A joining component consists of starts whose forward paths intersect. Write $N_I$ for a positive integer sampled on $I=[Y,Z]$ with probability proportional to $1/n$. Suppose $Y\to\infty$ and $\ell=\log(Z/Y)\to\infty$. For each fixed $q\ge1$, let $V_q$ be uniform modulo $q$. If $C(n)$ is the joining component of $n$, then
$$
 d_{\rm TV}\bigl(\mathcal L(N_I\bmod q,C(N_I)),
             \mathcal L(V_q)\otimes\mathcal L(C(N_I))\bigr)\longrightarrow0.       \tag{1}
$$
The component distribution on the right is the actual distribution at the same scale. The bound is uniform in all groupings of the components. Given $q$ and a rational $\varepsilon>0$, a terminating finite calculation gives an integer $W(q,\varepsilon)$ for which the error is at most $\varepsilon$ whenever $Y\ge1$ and $\log(Z/Y)\ge W(q,\varepsilon)$. This includes cumulative reciprocal sampling on $[1,Z]$.

More generally, for each interval let $L_I$ be any countable-valued label such that $L_I(n)=L_I(Tn)$ whenever $n>Y$. Equation (1) holds with $L_I$ in place of $C$, uniformly in these labels and their ranges. One example is the exact first state of the shortcut orbit in $[1,Y]$, with one extra symbol if the orbit never enters. A fixed cutoff below $Y$ works as well. No conditional distribution on a rare individual label is asserted.

Let $P_*(n)$ be the largest shortcut state up to the first attainment of the global orbit minimum. For independent fair bits $B_i$, put
$$
 w=\Pr\!\left(\sup_{j\ge0}3^{B_1+\cdots+B_j}2^{-j}>2\right).
$$
Let $Q_Y$ be the first shortcut state at most $Y$, with a cemetery symbol if there is no such state. Write $D_Y(n)$ for the event that this landing occurs and every state up to and including it is at most $2n$. For every moving interval $[Y,Z]$ with $Y\to\infty$ and $\log(Z/Y)\to\infty$,
$$
 d_{\rm TV}\bigl(\mathcal L(1_{D_Y(N_I)},Q_Y(N_I)),
   \mathrm{Bernoulli}(1-w)\otimes\mathcal L(Q_Y(N_I))\bigr)\longrightarrow0.       \tag{2a}
$$
Consequently, if $A_Y$ consists of the positive integers $a\le Y$ reaching 1 before exceeding $2Y$, then
$$
 \Pr(N_I\in G)\ \ge\ (1-w)\Pr(Q_Y(N_I)\in A_Y)-o(1),                \tag{2b}
$$
where $G$ consists of starts reaching 1 without exceeding twice their initial value. Membership in the finite $A_Y$ is decidable by stopping at 1, a strict crossing of $2Y$, or a repeated state.

On $I=[X,X^{1.001}]$ as $X\to\infty$, and under cumulative logarithmic sampling up to $X$, the indicator of $P_*(N_I)\le2N_I$ and $C(N_I)$ have joint law within $o(1)$ in total variation of $\mathrm{Bernoulli}(1-w)\otimes\mathcal L(C(N_I))$. In particular, if $B_1^*$ is the basin of 1, then
$$
 \Pr(N_I\in G)=(1-w)\Pr(N_I\in B_1^*)+o(1).                         \tag{2}
$$
The first-landing deadline in (2a) varies with the interval. The global-minimum statement in (2) uses the separate truncation estimate for the indicated broad or cumulative windows.

## Proof

**The odd profinite map.** Write $U(n)=(3n+1)/2^{v_2(3n+1)}$ on odd positive integers. Give $K=\mathbb Z_2^\times\times\mathbb Z_3\times\prod_{p>3}\mathbb Z_p$ its product probability $\mu$ of normalized additive Haar measures. On each clopen branch $A_e=\{x:v_2(3x+1)=e\}$, $e\ge1$, $F_e(x)=(3x+1)/2^e$ maps $A_e$ homeomorphically onto $\{y:2^ey\equiv1\pmod3\}$. For every clopen $A\subseteq A_e$, $\mu(A)=(3/2^e)\mu(F_eA)$, by the binary and ternary scaling factors. Thus the piecewise extension of $U$ is nonsingular. The exceptional binary coordinate $-1/3$ and its iterated inverse images are null. We will show that every bounded measurable $h=h\circ U$ almost everywhere is constant.

**The distribution after $L$ odd steps.** Starting with $\mu$, the successive valuations $e_i$ are independent with $\Pr(e_i=k)=2^{-k}$ for $k\ge1$. The terminal binary coordinate is fresh odd Haar independent of all these valuations. Indeed, on the binary coordinate each inverse $x=(2^e y-1)/3$ multiplies normalized Haar mass by $2^{-e}$ and maps all odd $y$ bijectively to its branch. The other input coordinates are independent of that sequence.

At 3, the terminal coordinate is a function of the valuations plus $3^L2^{-\sum e_i}$ times an independent ternary Haar variable. Hence it is uniform inside its selected residue modulo $3^L$. Reversing the ordered independent valuations identifies the residue law $\pi_L$ with Tao's finite Syracuse offset. All other terminal coordinates retain product Haar conditional on the entire sequence because each $F_e$ is a permutation there. Thus
$$
 (U^L)_*\mu=g_L\mu,\qquad
 g_L(z)=3^L\pi_L(z_3\bmod 3^L).
$$
The $\pi_L$ project to $\pi_j$ at every smaller depth $j$. Tao's Proposition 1.14, equations (1.26)–(1.27), says exactly that $\|g_L-g_j\|_{L^1(\mu)}\ll_A j^{-A}$ for $L\ge j\ge1$. In particular the pushed measures are uniformly absolutely continuous with respect to $\mu$. This is what allows a test of an arbitrary measurable limit color to be approximated by finite congruence tests, uniformly over future times. [Tao, corrected Proposition 1.14](https://arxiv.org/html/1909.03562v7#S1.SS4)

**Loss of the initial congruence.** Fix any input cylinder $A$ and an output cylinder $D$. We prove
$$
 \mu(A\cap U^{-L}D)-\mu(A)\mu(U^{-L}D)\longrightarrow0.              \tag{3}
$$
By finite disjoint unions take products of single residues. Choose $k$ so that the first $k$ valuations determine the input binary residue in $A$. For a fixed word their inverse composition has slope $2^{\sum e_i}/3^k$, giving the same input modulo $2^{k+1}$ for every odd terminal input to that inverse. Let $3^j$ cover the ternary precision of $D$ and let $M$, coprime to 6, cover the remaining congruences of $A,D$.

On $\mathbb Z/M\mathbb Z$ the random maps $F_e$ form an irreducible aperiodic finite Markov chain with uniform stationary distribution. The semigroup of these permutations is a group. It contains doubling $A_0=F_1F_2^{-1}$ and $B=A_0F_1$, where $B(z)=3z+1$. The commutator $A_0BA_0^{-1}B^{-1}$ sends $z$ to $z+1$. Translations act transitively and $F_2(1)=1$ gives a positive self-loop. For $M=1$ the assertion is immediate.

Split the valuations into the first $k$, a middle block of $L-k-j$, and the last $j$. Conditional on $A$ and the initial block, the middle block is independent of the initial data. It makes the coprime residue approach uniform in total variation, uniformly in its starting residue. The last $j$ maps act by permutations on that residue, while they alone determine the terminal ternary residue modulo $3^j$. The terminal binary coordinate is independent throughout, including after conditioning on $A$. These facts prove (3), with error bounded by the worst initial-state mixing distance of the middle chain.

After rescaling a real $h$ into $[0,1]$, for each $\epsilon>0$ choose a locally constant $0\le\phi\le1$ with
$\sup_L\int|h-\phi|g_L\,d\mu<\epsilon$. Indeed the $g_L$ are uniformly integrable, and cylinder simple functions approximate $h$ in ordinary $L^1(\mu)$. Apply (3) to $\phi$, then use $h=h\circ U^L$ and let $\epsilon\downarrow0$. This gives $\int_Ah\,d\mu=\mu(A)\int h\,d\mu$ for every cylinder, forcing $h$ to be constant almost everywhere.

**A computable width for the physical residue test.** Let $\lambda$ be Haar probability on the full profinite integers $\widehat{\mathbb Z}$. The shortcut transfer operator
$$
 (P b)(y)=\tfrac12 b(2y)+\tfrac32\,1_{y\equiv2\ (3)}\,b((2y-1)/3)
$$
satisfies $\int b\,(h\circ T)d\lambda=\int(Pb)h\,d\lambda$, by the change of variables on the two branches. It is a positive contraction on $L^1(\lambda)$ and maps a rational-valued function of period $Q$ to one of period $3Q$. Every bounded $h=h\circ T$ almost everywhere is constant. Its restriction to odds is $U$-invariant by nonsingularity on each finite path, so it is constant there by (3) and the approximation above. The sets of each finite binary valuation reduce to the odd set after that many halvings. Their union has full Haar mass.

For a residue $r$ modulo $q$ set $b=1_{r\bmod q}-1/q$. Define rational periodic functions
$$
 b_N=\frac1N\sum_{j=0}^{N-1}P^j b,\qquad
 g_N=\frac1N\sum_{j=0}^{N-1}(N-1-j)P^j b .
$$
Then $b=b_N+(I-P)g_N$, and $Q=q3^{N-1}$ is a common period. We claim $\|b_N\|_1\to0$. Otherwise take a subsequence on which these norms exceed a fixed positive number, choose $k_N=\mathrm{sgn}(b_N)$ and put $h_N=N^{-1}\sum_{j<N}k_N\circ T^j$, with $j$ starting at zero. Then
$$
  \int b h_N\,d\lambda=\|b_N\|_1,\qquad
  \|h_N-h_N\circ T\|_\infty\le2/N.
$$
Take a further subsequence along which all integrals of $h_N$ on cylinder sets converge. This is possible by diagonal extraction. The resulting linear functional on cylinder simple functions has absolute value bounded by their $L^1(\lambda)$ norm, so it extends to integration against a measurable $|h|\le1$. Equivalently, the limiting signed measure is dominated in total variation by $\lambda$. For each cylinder test $u$ the function $Pu$ is a cylinder test, hence the second inequality and the branch identity give $\int u h=\int(Pu) h$. Thus $h=h\circ T$ a.e. Rigidity gives a constant, contradicting the first equality since $\int b\,d\lambda=0$.

There is an explicit finite test for the physical interval. Write $H_I=\sum_{n\in I}1/n$. For any $|f|\le1$ with $f(n)=f(Tn)$ when $n>Y$, and any bounded periodic $g$,
$$
 \left|\sum_{n\in I}\frac{f(n)((I-P)g)(n)}n\right|
       \le16\|g\|_\infty .                                           \tag{4}
$$
To verify this, replace $f(n)$ by $f(Tn)$ in the source sum, at cost at most $2\|g\|_\infty$ from the possible integer $n=Y$. On the even branch the new interval is $I/2$ with weight $1/(2y)$. On the odd branch it is $(3I+1)/2$ restricted to $y\equiv2\pmod3$, with weight $3/(2y-1)$. Replacing the latter by $3/(2y)$ costs at most $3\sum_{y\ge1}(1/(2y-1)-1/(2y))\|g\|_\infty=3\log2\,\|g\|_\infty$. Returning both intervals to $I$ changes at most two endpoint bands for each branch. Each band spans a multiplicative factor at most two for $Y\ge1$, with harmonic mass at most $1+\log2$. The coefficients $1/2,3/2$ give a total cost at most $4(1+\log2)\|g\|_\infty$. These costs sum to less than the bound in (4).

Let $m_r=\|b_N\|_1$ be the mean of $|b_N|$ on its period $Q$. Define the rational number
$$
 E_r=2m_r+
   \sum_{2^k\le Q,\ k\ge0}2^{-k}
          \sum_{j=2^k}^{\min(2^{k+1}-1,Q)}|b_N(j)|.
$$
The contribution to $\sum_{n\in I}(|b_N(n)|-m_r)/n$ from $n\le Q$ is at most the displayed dyadic sum, since negative terms may be discarded and $1/n\le2^{-k}$ on the $k$th block. Above $Q$, centered partial sums starting at any integer have absolute value at most $2Qm_r$: delete complete periods and bound the contribution of each of the nonnegative terms $|b_N|$ and $m_r$ on the remainder by $Qm_r$. Summation by parts from the first included $n>Q$ then bounds the tail by $2m_r$. The cruder bound on the whole interval is $2Q\|b_N\|_\infty/Y$, by the same partial-sum estimate. Since $H_I\ge\ell-\log2$, for $\ell>\log2$ we have
$$
 \left|\mathbb E\big[f(N_I)b(N_I)\big]\right|
 \le m_r+
   \frac{16\|g_N\|_\infty+\min(E_r,2Q\|b_N\|_\infty/Y)}{\ell-\log2}. \tag{5}
$$
For a test of the joint law in (1), select the event on the label space separately at each residue $r$, and use its indicator as $f$. Sum the $q$ discrepancies in (5). Search $N=1,2,\ldots$ until $\sum_r m_r<\varepsilon$; the proved convergence guarantees termination. At any such $N$, with $D_r=16\|g_N\|_\infty+E_r$ for the corresponding residue, a sufficient integer width for every $Y\ge1$ is
$$
 W(q,\varepsilon)=2+\left\lceil
       \frac{\sum_r D_r}{\varepsilon-\sum_r m_r}\right\rceil .
$$
For a single scalar residue test, $2+\lceil D_r/(\varepsilon-m_r)\rceil$ suffices when $m_r<\varepsilon$. All quantities in these searches are computed by rational arithmetic, without numerical constants from Tao's theorem. The [width receipt](check_residue_width.json) at $N=10$ certifies joint error $1/3$ modulo 2 at logarithmic width 994, and scalar discrepancy $1/8$ for residue 0 modulo 5 at width 18,746. For the latter the residual is $m_0=5457923/46656000$. For parity alone there is a simpler identity: $P1_{\mathrm{even}}=1/2$, so $(I-P)1_{\mathrm{even}}=1_{\mathrm{even}}-1/2$ and (4) applies directly. These widths pertain to residue tests. The peak comparison below uses a separate asymptotic estimate.

**From the first few steps to the actual landing.** At each fixed horizon $H$, the shortcut parity word is a bijective encoding of $n\bmod2^H$. For large $n$ the early no-doubling test therefore depends only on that residue: each affine correction is bounded at fixed $H$, and no slope $3^u/2^j$ equals 2. Its uncolored limiting probability is the fair $H$-step probability. By (1) its joint law with $Q_Y$ is asymptotically the product of its fair law and the actual landing law.

We compare that test to $D_Y$. Landing by time $H$ requires $n\le2^H Y$, since $T^j(n)\ge n/2^j$. This costs $O_H(1/\ell)$ uniformly. Put $\alpha=1.001$ and $\rho=(1+\sqrt3)/(2\sqrt2)<0.967$. For $Z\le Y^\alpha$, take $J=\lfloor(\log_2 Y)/4\rfloor$. The law of the first $J$ bits differs from fair parity by $O(2^J/(Y\ell))$ in total variation, by summation on each of the $2^J$ progressions. On every word $T^j(n)=S_j n+c_j$ with $S_j=3^u/2^j$ and $0\le c_j\le(3/2)^j$, so $\max_{j\le J} c_j=o(Y)$. Under fair parity $\mathbb E\sqrt{S_j}=\rho^j$. Markov's inequality gives
$$
 \Pr(T^J(N_I)>Y)\ \le\ 2Y^{(\alpha-1)/2}\rho^J+o(1)=o(1).
$$
Indeed $0.967^{(\log_2Y)/4}Y^{0.0005}\to0$. A crossing of $2n$ between $H$ and $J$ requires $S_j>1$ for all sufficiently large $Y$ at its crossing clock. Its probability is $O(\sum_{j>H}\rho^j)+o(1)$.

For $Z\ge Y^\alpha$, any event on $[Y,Z]$ costs at most $(\alpha/(\alpha-1)+o(1))$ times its cumulative reciprocal probability up to $Z$, since $\log(Z/Y)\ge(1-1/\alpha)\log Z$. The proof of the [pre-minimum peak law](../a-capped-first-doubling-test-characterizes-convergence/README.md), particularly its estimate (6) and odd-to-all reduction, gives both tightness of the global minimum and an upper limiting probability tending to zero with $H$ for a visit above $2n$ after $H$ and before that minimum. Tightness shows that with probability $1-o(1)$ the minimum is at most $Y$, so the first landing in $[1,Y]$ exists and precedes or equals the minimum clock. This proves the finite test approximates $D_Y$ in both regimes after taking $Y\to\infty$ and then $H\to\infty$. Passing to the limit in its joint law proves (2a). If $D_Y$ holds and $Q_Y\in A_Y$, the suffix to 1 stays below $2Y\le2n$, proving (2b).

On the broad and cumulative windows stipulated in (2), the cited pre-minimum estimate directly compares the fixed test through $H$ with the test through the global minimum. Multiplying by any component test costs at most the same approximation error. Tiling the cumulative reciprocal range by broad windows preserves uniformity. On $B_1^*$ the global minimum is 1 and the subsequent $1,2$ cycle stays below or at $2n$. This proves (2).

With $B=(B_1^*)^c$ it follows that the upper logarithmic ceiling deficit is exactly
$$
 1-w-\overline d_{\log}(G)=(1-w)\,\underline d_{\log}(B).
$$
In particular $\overline d(G)\ge(1-w)\underline d(B_1^*)$, by partial summation. Lau's separate positive predecessor bound makes the latter lower bound positive. The calculation leaves the basin density undetermined.

## Certificates

The [width calculation](check_residue_width.py) replays finite periodic transfer and error estimates from (4)–(5). [Width receipt](check_residue_width.json)

The [branch certificate](check_fate_residues.py) checks the branch measure identity on finite residue rings, exact projections of the ternary offset laws, the unused binary digits and several prime-to-six walks. For the genuine $3x+5$ control, divisibility by 5 is unchanged by each step. The label $1_{5\mid n}$ is constant on entire joining components and has limiting mass $1/5$. Together with the start modulo 5 its law has limiting total variation distance $2(1/5)(4/5)=8/25$ from the independent product. The checker also samples the actual basin of 5. In its coprime-residue argument the analogue of the commutator translates by 5. [Receipt](check_fate_residues.json)

## Remarks

Leen's *Brownian motion in Collatz orbits*, theorems titled *Arithmetic progressions* and *Terminal data*, already gives natural-sampling independence of a fixed residue from countable terminal labels using recent coalescence inputs. Sultanow's *Same Shadows, Different Forests*, Theorem 1 and Corollary 3, gives existence of the logarithmic density of every fixed invariant set, including $B_1^*$, using two incommensurable first-passage scales. The proof above compares actual component laws on the same interval, needs no independent scalar-existence result, and permits a terminal cutoff and labels varying with the interval. The width in (5) can be enormous. The proof concerns reciprocal sampling on intervals of diverging logarithmic width and leaves the basin density open. [Leen, main manuscript](https://zenodo.org/api/records/23252395/files/collatz-brownian-motion.tex/content) · [Sultanow, Section 6.1](https://www.preprints.org/manuscript/202610.2552/v4) · [Tao, published paper](https://doi.org/10.1017/fmp.2022.8)
