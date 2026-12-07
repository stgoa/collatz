---
id: one-surviving-arm-reaches-small-values
kind: result
title: At least one arm of a surviving adjacent pair reaches small values on time
status: written
claim: >
  For the positive shortcut 3x+1 map, condition a uniform start n in [2^k,2^(k+1))
  on its trace and that of n+1 being disjoint through k, with independent arrival
  times. For any fixed b>0 and 2≤R≤k^b, except with conditional probability at most
  C exp(C sqrt(log R)) R^(−gθ), at least one arm first reaches
  (R/2,R] at gamma k+O_b(sqrt(k log k)). Here g=1−H₂(log₃2)+1/351,
  p>1 is an absolute triple-merger moment and θ=1−1/(2p). The comparison also
  bounds the probability that both time-k endpoints lie in an arbitrary rare set. The
  smaller minimum attained by the two arms on [k,6k] has a uniformly bounded positive moment.
authors:
  - Codex research team (GPT-6, directed by Santiago Armstrong)
depends_on: [local-reversal-of-adjacent-meeting-failures, pure-tripling-replacement-for-adjacent-survivors]
assumes: [leen-2026-synchronization-rates, leen-2026-late-synchronization, shaik-2026-polylogarithmic-descent, weaver-2026-first-landing-power-bounds]
created: 2026-12-01
evidence: [explore_bilateral_entries.py, explore_bilateral_entries.json]
tags: [adjacent-orbits, coalescence, conditioning, first-passage, shortcut]
---

# At least one arm of a surviving adjacent pair reaches small values on time

Use the positive shortcut map T, with T(v)=v/2 at even v and T(v)=(3v+1)/2 at odd v. Draw n uniformly from the integers in I_k=[2^k,2^(k+1)). Let A_k denote disjointness of the two traces from n,n+1 at times 0,…,k on each arm, allowing different arrival times. Write P_k for the shell probability.

## Joint comparison

There are absolute p>1, θ=1−1/(2p) and C such that for every k with P_k(A_k)>0 and **every** set B of positive integers, writing b_k=P_k(T^k(n)∈B),

    P_k(T^k(n)∈B and T^k(n+1)∈B | A_k) ≤ C b_k^θ.       (1)

The set can change at every k. In particular it can specify any property of the future orbit starting at the time-k endpoint. Equivalently up to absolute constants, one can choose a single arm of each survivor, randomizing ties, before specifying B. Its endpoint distribution has a density relative to the ordinary single-arm distribution with a uniformly bounded weak L^(2p) norm, and hence a uniformly bounded L² norm. Choosing a test after choosing the arm still gives the bound C b_k^θ.

Let γ=2 log(2)/log(4/3) and g=1−H₂(log₃2)+1/351. Fix b>0. For all large k and all integers 2≤R≤k^b, choose any E⊆(R/2,R]∩ℕ. Call an arm successful if its **first** shortcut visit to [1,R] is outside E and its clock belongs to

    J_k = [γk−C_b sqrt(k log k), γk+C_b sqrt(k log k)].

Then

    P_k(neither arm succeeds | A_k)
       ≤ C_b exp(C_b sqrt(log R)) (|E|/R + R^(−g))^θ.   (2)

In particular at R=floor(k^ε), for **every** fixed ε>0, with E empty the failure probability is O(k^(−δ)) for each δ<gεθ. At every growing R≤k^b this failure tends to zero. The successful arm has (12−γ)k+O_b(sqrt(k log k)) steps left at the 12k deadline. The other arm can still miss its trajectory. Moreover, if M_k is the least value visited by **either** arm anywhere on [k,6k], then sup_k E[M_k^η | A_k]<∞ for some absolute η>0, with no truncation of M_k.

## Proof of the comparison

Write W_u for failure of counted merger through u: a counted meeting requires equal time, equal value and equal cumulative odd counts. W_u depends only on n modulo 2^u. Its frequency w_u is comparable to (1+u)^(−1/2), and P_k(A_k) is comparable to k^(−1/2). Also A_k⊆W_u for u≤k. [Conditioning-mass proof](../pure-tripling-replacement-for-adjacent-survivors.md) · [Counted adjacent merger law](../../../../sources/leen-2026-synchronization-rates.md)

Take an integer 1≤u≤k/(2D₀) where D₀ is a sufficiently large fixed integer. Choose L independently uniformly from 0,…,2^u−1 and add the third start n+L. Let Z mean that no two of these three starts have counted-merged by time k. We claim

    P_k(W_u and Z) ≤ C (1+u)^(−1/2) (u/k)^p.                            (3)

We give the conditioning argument because applying an unconditioned three-start bound and then dividing by P_k(A_k) loses a square-root factor.

Set s=D₀u. Through time s let o_i be the odd-input count on arm i and write T^s(n+c_i)=3^(o_i)(n+c_i)/2^s+d_i with shifts c_i=0,1,L and nonnegative intercepts d_i. Under W_u the three centered counts at s have r-th absolute moments at most C_r s^(r/2) for each fixed r≥2. For the first two counts, partition [0,u) backwards at u,floor(u/2),floor(u/4),…,0. On a block [v,w) the centered increment has binomial moments of order (1+v)^(r/2) conditional on the v-bit prefix. Replace W_u in an upper bound by W_v and divide by w_u. The block's conditional L^r norm is at most C_r ((1+u)/(1+v))^(1/(2r)) sqrt(1+v). Summing this geometric sequence by Minkowski costs O_r(sqrt u). The third arm's first u-bit word is uniform given W_u because n+L modulo 2^u is independent of n modulo 2^u. On the remaining block [u,s), each arm separately has fair fresh bits given L and the root prefix at u. The same moment estimate follows.

Choose a fixed 0<α<1 admissible in the translated triple estimate. For one arm the intercept update is d'=(3^e d+e)/2 with the next parity e fair given the prefix. Its α-moment contracts up to an additive constant with factor ρ=(1+3^α)/2^(1+α)<1. At time u the conditional α-moment is O(sqrt u) by division by w_u, since each unconditional α-moment is bounded. At s it is O(1+ρ^(s−u) sqrt u)=O(1). Also, summing over all three arms and using the unconditional binomial marginal for each fixed shift gives

    E[(2^u 3^(o_i)/2^s)^α | W_u] ≤ C sqrt(1+u) 2^(αu)ρ^s ≤ C.

Here D₀ was chosen large enough for the last inequality. For each pair sorted by o_i≤o_j its normalized signed offset is 3^(o_i)(c_j−c_i)/2^s+d_j/3^(o_j−o_i)−d_i. The maximum of their absolute values has bounded α-moment on W_u. The count span has the diffusive moment bounds just proved.

These are precisely the two averaged entrance bounds in the proof for [three translated starts](../local-reversal-of-adjacent-meeting-failures.md). With a fresh common binary suffix they give a p-th moment O(s^p) for the remaining time to any counted merger, for the p>1 there. One may run the bound under W_u because W_u and L are known upon entrance and the additional bits still have the uniform law. If some two starts have already merged their remaining time is zero. The event through k is read from k binary digits for each fixed L, so its Haar probability equals its shell probability. Since k−s≥k/2, Markov's inequality gives (3). [Underlying affine triple estimate](../finite-mean-first-triple-merger/README.md)

On A_k the two original arms cannot have counted-merged. If both their time-k states lie in B and Z fails, the third start has time-k state in B. For any integer m the admissible preimages n=m−L are contained in one full period of W_u; there are at most 2^u w_u such n. The possible m outside I_k form a strip of length at most 2^u. Consequently

    P_k(W_u and T^k(n+L)∈B) ≤ w_u (b_k+2^(u−k)).

Together with (3) and division by P_k(A_k), this bounds the left side of (1) by C[(u/k)^(p−1/2)+sqrt(k/u)(b_k+2^(u−k))]. For b_k bounded below (1) is immediate. Otherwise take u comparable to max(1,k b_k^(1/p)), rounding within the permitted range; fixed comparison constants suffice. When b_k≥k^(−p) the exponentially small strip is absorbed. When b_k<k^(−p), use inclusion in the first-arm event directly: the conditional probability is at most C sqrt(k) b_k≤C b_k^θ. This also covers zero mass. Adjust constants for finitely many small k.

**One choice for all later tests.** Write μ for the ordinary endpoint law and Q for the conditional law of the two endpoints. Split the mass of each ordered pair in Q between its endpoints, minimizing Σ_x ν(x)²/μ(x), where ν is the resulting chosen endpoint law. Force zero mass on μ-null endpoints. The first endpoint is always in the support of μ, so this is a finite feasible compact minimization. Set h=ν/μ on that support and h=∞ at null endpoints. Moving a small amount of mass from a larger h to a smaller h would strictly reduce the objective. Thus any positive allocation goes to an endpoint of least h in its pair. For B_t={h>t}, this gives ν(B_t)=Q(B_t×B_t). By (1), t μ(B_t)≤C μ(B_t)^θ and hence μ(B_t)≤min(1,(C/t)^(2p)). Integrating this bound gives uniform L² since 2p>2, and integrating min(μ(B),μ(B_t)) in t gives ν(B)≤C′ μ(B)^θ. Every test of the chosen endpoint's future uses the same selection rule. Conversely both endpoints in B forces the chosen one into B.

## Proof for first landings

Fix D>bg+p+2. Take a dyadic threshold Y between k^B and 2k^B for a sufficiently large fixed B>b. For a uniform single arm the first entry at or below Y lies in γk+O_B(sqrt(k log k)), except on mass O_D(k^(−D)). To see this directly, use Proposition 6.4 in Shaik's proof with terminal ranks log₂Y−2 and log₂Y+4, parameter K₀=2 and the height and error exponents greater than D+1. Equations (6.31)–(6.33) describe first passages to terminal ranks between the chosen rank minus two and that rank. The two times bracket the ordinary first crossing of Y, and (6.24) gives the stated error on increasing B. [Shaik's preprint](../../../../sources/shaik-2026-polylogarithmic-descent.md)

We lower Y to R using the certified short passages of Weaver's Lemmas 3–4. Start at R, square the thresholds until the next would exceed Y, and append Y if necessary. Traverse the list downward. Consecutive thresholds U<V satisfy V≤U², and the sum of their logarithms is O(log Y). For a start in (V/2,V] already at or below U the stage costs zero. Among the other starts there are at most C V (1+log V)^3 U^(−g) for which a certified crossing to U within C log V shortcut steps fails. This follows from the count of initial and later uncertified starts in the proof of Lemma 4, summing the at most two binary ranks intersected. Certified starts have the indicated time by Lemma 3. [Weaver, equations (13), (16)–(18)](../../../../sources/weaver-2026-first-landing-power-bounds.md)

Charge those bad starting values to the **original** shell law at its first crossing of V. For any subset G⊆(V/2,V], this probability is bounded by

    C exp(C sqrt(log V)) (|G|/V+V^(−g)) + O(V 2^(−k)).                 (4)

Indeed, split the uniform input by its power of two. Its odd part on each resulting source octave of lower endpoint ≥V is uniform on the odd integers in that octave. The odd label and its unique dyadic multiple in (V/2,V] correspond bijectively at first crossing. Weaver's Theorem 1 applies to each such octave. The other inputs have odd part <2V, giving at most 2V original sources because the initial shell contains at most one dyadic multiple of each odd part. [Weaver, Theorem 1 and Section 3](../../../../sources/weaver-2026-first-landing-power-bounds.md)

For the stage V to U, (4) costs at most exp(C sqrt(log U)) U^(−g)+O(V 2^(−k)). Summing upwards from R over the squared thresholds gives O(exp(C' sqrt(log R)) R^(−g)); all shell-endpoint errors together cost O(Y log(Y) 2^(−k)). Bounded small thresholds are absorbed by the constant. There is no multiplication of stage errors. On the complement of these exceptions, the first crossing of R occurs between the first crossing of Y and O(log Y) additional steps. Its time lies in J_k. A final application of (4) at R bounds the mass of landings in E. Thus under the ordinary one-arm law the probability of failure is at most

    C exp(C sqrt(log R)) (|E|/R+R^(−g)) + O_D(k^(−D)).                (5)

For application of (1), read the first crossing at R starting from the time-k endpoint, include its actual residual clock, and classify its failure. The window J_k lies above k for large k. A pre-k crossing of R requires o_k≤log₂Y because T^i(v)≥2^(k−i)3^(o_i)≥2^(o_k) for i≤k. In a full shell o_k is binomial (k,1/2), for either translated arm, so these early crossings have exponentially small probability even after conditioning. The suffix failure therefore has one-arm probability bounded by (5) with the same error order. Apply (1), allowing this negligible correction on the pair. Since R≤k^b, both the polynomial entrance error and the exponential correction are absorbed by the displayed main term. This gives (2).

## The untruncated minimum

Here a coarser clock suffices. For a single start in I_k let m(v) be its least value on [k,6k]. We show P_k(m(n)>R)≤C R^(−a) for an absolute a>0 and all R≥2. For the initial part of this argument use a dyadic threshold V=2^h≤2^k. In (4) every input with odd part below V has a unique dyadic lift of that odd part in (V/2,V]. For each y in G this supplies at most one original input, because I_k has length one octave. All odd parts above V are partitioned into whole odd octaves beginning at or above V. Thus the last error in (4) can be replaced by |G|/2^k and absorbed in its first term for these V.

Start a stage at a value of binary rank j; aim for 2^floor(4j/5) within j steps. The proportion of failures inside the whole rank-j shell is O(2^(−a₀j)) for some a₀>0. Indeed at time j the value is at most 2·3^o+d with o binomial (j,1/2) and E[d^α] bounded by the intercept recursion above. Choose ε₀>0 so (1/2+ε₀)log₂3<4/5, possible since 3⁵<2⁸. The binomial upper tail and Markov's inequality for d prove the estimate, absorbing floors and small ranks.

A success ends at the first crossing; the next rank is at most 4j/5. The total clock along successful stages is at most 5k. Stop at the first value at or below R. A failure before reaching R is either an initial failure, or occurs at the first crossing of some dyadic V>R by the original source. The threshold path decreases, so that crossing is the ordinary first visit to [1,V]. In (V/2,V] the bad stage starts occupy fraction O(V^(−a₀)), by the whole-shell estimate on the one rank and its endpoint. Apply the improved dyadic (4) once per possible V and sum over powers of two above R. Together with the initial exception this gives P_k(no hit of [1,R] by 5k)≤C R^(−a₁) for R≤2^k and some 0<a₁<min(a₀,g).

For R≤2^(k/8), the binomial bound on o_k shows that a hit before k costs O(exp(−c k)) and so P_k(m(n)>R)≤C R^(−a₂) for some a₂>0. For larger R use this same bound at 2^floor(k/8). It is exponentially small in k, while m(n)≤T^k(n)≤3·3^k since T(x)+1≤3(x+1)/2. Reducing the exponent once gives the claimed all-R power bound. Apply (1) to the time-k endpoints whose following 5k steps all exceed R. This gives P_k(M_k>R | A_k)≤C R^(−aθ). Summation on dyadic R proves the positive moment assertion for every 0<η<aθ.

## Finite checks

The [exploration](explore_bilateral_entries.py) and [exact counts](explore_bilateral_entries.json) follow every start on shells 12, 16 and 18 under 3x+1 and all four controls. They record visits during [k,6k] for the cutoffs floor(sqrt k) and k. For k=18 and R=18, among 158,786 first-window survivors, exactly 10,142 had neither arm enter, 54,464 had one arm enter and 94,180 had both enter. Among the 207 pairs still disjoint through 12k the corresponding counts were 10, 197 and 0. These finite counts use the full independent-clock events. The single-arm and control denominators are in the receipt.

## Scope

An asynchronous meeting needs a state in both traces. Equation (2) controls the event that neither path reaches a suitable low state before its deadline. Pairs with exactly one successful arm, and pairs arriving at different low states whose continuations remain disjoint, are still possible. For the four shortcut controls 3x+D with D∈{5,7,13,61}, divisibility by D is invariant, so arbitrarily long trajectories can be disjoint even after both have visited small values. The analytic estimates used here concern 3x+1. Novelty undetermined.
