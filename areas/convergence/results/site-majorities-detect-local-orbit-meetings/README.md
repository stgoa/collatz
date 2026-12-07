---
id: site-majorities-detect-local-orbit-meetings
kind: result
title: A majority of marked sites tests true local Collatz meetings on one path
status: written
claim: >
  On the positive shortcut map, draw one integer uniformly in a window of
  length 2^floor(beta k) at a uniform binary rank-k anchor, with fixed
  0<beta<1. The minimum probability of failing to visit a strict majority
  of a window-dependent site measure by 12k tends to zero exactly when
  the genuine adjacent survivor miss fraction tends to zero. One marked
  site per window already suffices for this qualitative equivalence. A power
  bound on either this one-path failure or the ordinary two-offset miss
  gives a power bound on the other, and hence on the original adjacent
  survivors. The site measure can be a single point or live on a single
  witnessed cycle. In a forest the one-point deficit has a sharp direct
  bound by the square root of the local two-path miss probability.
authors:
  - Codex research team (GPT-6, directed by Santiago Armstrong)
created: 2026-12-01
depends_on: [ordinary-power-width-pairs-test-adjacent-survival, logarithmic-saving-on-adjacent-survivors-forces-convergence]
evidence: [explore_window_sites.py, explore_window_sites.cpp, explore_window_sites.json]
tags: [convergence, shortcut, adjacent-orbits, first-passage, short-intervals]
---

# A majority of marked sites tests true local Collatz meetings on one path

Use the positive shortcut T(x)=x/2 for even x and (3x+1)/2 for odd x. Take n uniformly in the integers of [2^k,2^(k+1)), fix 0<β<1 and write W=2^floor(βk), L=12k. Within [n,n+W) let µ be uniform. For each start x write P(x)={x,T(x),…,T^L(x)}, counting a site once. At fixed n let b(n) be the probability that P(x),P(y) are disjoint for two independent µ draws. Put b_k=E_n b(n).

For each window choose a probability measure ν on sites. A path passes the test if ν(P(x))>1/2. Allow either one marked point or a measure on the vertices of a single directed cycle. Write f(n) for the minimum proportion failing among such choices, and f_k=E_n f(n). Each test uses the same ν for the whole window and a separate inclusive deadline L for each observed start.

## Statement

For each fixed D≥1, some absolute λ>0 and constants allowed to depend on D,β satisfy

    b_k/2 ≤ f_k ≤ C_(D,β) (b_k + k^(−D))^λ.                              (1)

In particular the two ordinary tests vanish together and transfer the existence of any positive power both ways. Let r_k be the probability that adjacent starts n,n+1 still share no site by 12k on their separate clocks given that they shared none by k. Then r_k→0 iff f_k→0. A positive power on f_k implies one on r_k. The converse at power precision for the conditioned finite test remains open. For some λ₀>0, Σ f_k^λ₀<∞ suffices for summability of the ordinary adjacent misses. These implications use the [ordinary-window comparison](../ordinary-power-width-pairs-test-adjacent-survival/README.md), including its named external hypotheses.

There is a finite version. For fixed A>0 and 2≤R≤k^A, put M=ceil(C R log(2R)) with a sufficiently large absolute C. There is a one-path test whose mean failure is at most

    C_A R^(−c) + C M sqrt(b_k) + O(W/2^k)                                 (2)

and whose passing mass in the construction visits at least 1/2+1/(4M) of the assigned weight by L. At most 2M sites need positive weight. Either one point suffices, or all the marks lie on one directed cycle of length at most 3L+1 exhibited by the finite paths. The weights can be multiples of 1/(8M²+1). Candidates for all windows lie among the first L+1 states of starts up to R^B, for an absolute B (increasing constants for bounded R). This finite list can be computed without an oracle for the eventual fate of an integer. No asymptotic upper bound for f_k is obtained.

For qualitative decay a single point suffices without any assumption on cycles. Write a_k for the mean proportion missing the most visited site of each window. Then

    r_k→0  ⇔  b_k→0  ⇔  a_k→0.

Thus one can test the original qualitative question by counting individual visits to one site chosen separately in each ordinary window. Under the [logarithmic-saving convergence criterion](../logarithmic-saving-on-adjacent-survivors-forces-convergence/README.md), the existence of a positive power bound for **any** one of the ordinary quantities a_k, b_k and f_k implies such bounds for all three and sufficient decay for convergence. Indeed a_k or f_k power decay gives b_k power decay. A power on b_k gives a power on the conditioned r_k by the ordinary-window comparison. The cited criterion then implies every orbit reaches 1, so every interval consists of paths in a tree. Inequality (3) below now gives a_k≤sqrt(b_k) at every rank. This implication assumes a power bound. The original raw series criterion using the counted-meeting estimate needs an exponent above 1/2 on r_k; this alternative convergence implication supplies no such exponent.

## Proof

Two paths each visiting more than half of the same site measure share a site. Independence gives b(n)≤1−(1−f(n))²≤2f(n).

**A finite family.** Let m≥1 directed finite path segments be pairwise intersecting in any map with one successor per vertex. Either they all share one point, or there is a probability supported on at most 2m sites of one cycle giving each segment mass at least (1+1/m)/2.

To see this, take the connected finite union of the traversed edges. Its undirected graph has at most one simple cycle. Indeed every traversed edge has an orientation toward the unique successor. A connected component on V vertices has at most V directed edges. An undirected simple cycle of length at least three must itself be directed, since each of its edges is oriented and each vertex has at most one outgoing edge. Loops can be discarded and the two orientations of a two-cycle give one undirected edge. If the resulting graph is a tree, root it anywhere. Each connected set has a unique vertex closest to the root, its top. Of the segment sets take one with deepest top. Any other intersecting set whose top is no deeper contains that vertex, by following the unique rootward path from their intersection. This gives a common site.

If there is a simple cycle, contract it to a point and apply the same argument on the resulting tree. Unless there was a common original site, every segment reaches the cycle. Their visited parts on it are circular arcs, possibly the whole cycle. Two such segments meeting before the cycle have the same first cycle site by determinism. Thus their arcs are pairwise intersecting. Every arc has at most L+1 vertices if all segments have at most L steps. Fix one arc. Each intersecting arc lies within L positions before or after this arc in cyclic order. The union traverses the entire cycle, so its period is at most 3L+1.

For a distribution on these m arcs, move each weight onto an inclusion-minimal member it contains. This can only decrease every site's coverage. If the minimal members consist of the whole cycle or of one singleton, take a common site. Otherwise the heaviest minimal arc A has weight at least 1/m. Every other minimal arc contains an endpoint of A. An arc intersecting A while avoiding both endpoints would lie strictly inside A. Both endpoints belong to A, so at least one endpoint has coverage at least (1+1/m)/2. This works for *every* distribution on arcs using the same finite candidate set of all minimal-arc endpoints.

For completeness, take the convex hull of the candidates' incidence vectors in m dimensions. If it misses the orthant of vectors whose coordinates are all at least t=(1+1/m)/2, let u and v be a closest pair in the hull and the orthant, respectively. The difference v−u is nonnegative and nonzero; its positive entries occur where v_i=t. Minimality along each segment from u to a point of the hull gives (v−u)·w≤(v−u)·u<(v−u)·v for every w in that hull. Normalizing v−u into a distribution on arcs contradicts the preceding coverage bound. A convex combination in the orthant is therefore the desired site measure. For odd m, all arcs of (m+1)/2 successive vertices on an m-cycle show the sharpness of this margin: uniform site mass attains it and averaging over arcs gives that same value for any site measure.

**Retaining the clocks.** The [forward-closed cutoff and arrival-time quantile](../ordinary-power-width-pairs-test-adjacent-survival/README.md) give a fixed list of at most M first-entrance sites z in the forward orbits of [1,R]. Except on mean ordinary mass O_A(R^(−c)+W/2^k), x enters at its site z by 6k, and subsequently reaches [1,R] within J≤C₁log(2R) steps. Hence z≤2^J R≤R^B, since T(y)≥y/2. On each good path retain its residual budget L−τ, with τ the actual first-entrance time. For two good paths their full segments intersect exactly when the retained suffixes intersect. A contact before these forward-closed entrances yields identical first-entrance sites.

For a good x of site z let q(x) be the µ-mass of good starts with site z and residual budget no greater than its own. The mass of good starts with q≤s is at most Ms, by ordering within each site including ties. If two good suffixes miss, every pair of such smaller-budget replacements misses, so q(x)q(y)≤b(n). Retain q(x)>sqrt(b(n)). Their suffixes pairwise intersect. Choose the shortest retained suffix at each occupied site; each choice is a genuine path segment, and all the others at that site contain it. At most M representatives remain. An empty retained family contributes only to the preceding discarded fraction.

Apply the finite family argument to the representatives. Round each candidate weight down to a multiple of 1/(8M²+1) and assign the leftover to one candidate. On any segment the lost mass is at most 2M/(8M²+1)<1/(4M). This proves the asserted margin for every retained path, with all sites among the indicated finite candidate paths. Average the bad and trimmed fractions and use E sqrt(b(n))≤sqrt(b_k) to get (2). For x=b_k+k^(−D) small choose R=floor(x^(−1/8)), which is at most k^(D/8). This proves (1) for any fixed λ sufficiently smaller than min(c/8,1/4). Bounded x is absorbed into the constants.

## When a single site suffices

At fixed n let p_* be the largest µ-mass of any one eventual forward component, grouping starts whose infinite trajectories eventually intersect. No physical site can capture more than p_*. For fixed R there are only finitely many components containing a start ≤R. In each of them choose a vertex v reached by every start ≤R in that component. Such a vertex exists for a finite set of coalescing forward paths: fixing one path, take a point on it past all of the finitely many pairwise contacts with it. Let D_R be the largest of the resulting finite travel times. Whenever k≥D_R/6, each start reaching [1,R] by 6k visits its component's chosen vertex by 12k. Even when no low start belongs to a largest component, the µ-mass of these late or missing low entrances covers that component. Therefore the best-site failure exceeds 1−p_* by at most this entrance exception. Also the probability e(n) of two independent draws in different components is at least 1−p_*, since Σ_C µ(C)²≤p_*.

The mean entrance exception is O(R^(−c)+W/2^k) for fixed R. Let k tend to infinity and then R increase. This gives a_k≤E_n e(n)+o(1)≤b_k+o(1), and b_k≤2a_k holds at every rank. These estimates prove the qualitative single-site criterion. The argument leaves D_R without a uniform growth estimate.

In any window whose union of finite traces is a forest as a simple undirected graph, write p(n)=max_v µ{x:v∈P(x)}. This includes windows entirely in the positive basin of 1. With g=W(1−p(n)) an integer, one has

    g(g+1)/W² ≤ b(n) ≤ 1−p(n)².                                           (3)

The upper bound counts pairs passing through a common maximizing point. For the lower bound order the W traces in decreasing depth of their tops, rooting each tree. Write s=W−g. Among traces after trace i (indexed from 1), at most min(s−1,W−i) can meet it, because all its later neighbors contain its top. Subtract the sum of these bounds from the number of unordered distinct pairs and double: there are at least g(g+1) ordered disjoint pairs. The lower bound is sharp for arbitrary forests. Take consecutive integer starts 1 through W under the successor map x↦x+1 with horizon s−1. A pair misses exactly when its starting gap is at least s. Thus in a forest an upper bound on the mean best-site deficit and an upper bound on the two-arm miss rate transfer powers without any landing hypothesis. One can measure the best-site deficit from individual site visits alone.

The cycle alternative matters on an actual control. For shortcut 3x+5 choose a uniform point of the cycle 1→4→2→1, give each path one step, and draw twice independently. Every pair meets, but each site is visited by only two of the three starts. The uniform measure on all three sites gives each path mass 2/3. This control has its own clock and population. In the original shell experiments a real component split prevents the paths on its two sides from both carrying a strict majority of the same measure.

## Exact window counts

For W=2^floor(k/2), the [finite receipt](explore_window_sites.json) gives the sum of g over every anchor. For positive 3x+1 it was 393 at rank 12, 18,979 at rank 16, 755,541 at rank 20 and 35,208,563 at rank 24. At rank 24 the deficit of the fixed site 1 was 40,579,673 and that of the fixed site 8 was 36,074,073, on the common denominator 2^24·4096. Exactly 7,322,410 of the 2^24 windows had a site reached by every offset within 288 steps. The optimizing site may change with the anchor. These are counts of individual starts with anchor multiplicity; the [ordered-pair census](../ordinary-power-width-pairs-test-adjacent-survival/explore_ordinary_pair_misses.json) has denominator 2^k W².

The [Python driver](explore_window_sites.py) runs a [C++17 sliding-window count](explore_window_sites.cpp) with Clang or GCC. It keeps the number of distinct traces visiting each site and the number of sites at each count. Python independently reads every trace of every rank-8 window on all five maps. The larger sweeps cover 3x+1 through rank 24 and all four additive controls through rank 16. The measurements give no asymptotic rate. The finite graph argument is included in full; novelty undetermined.
