---
id: one-integer-encodes-a-late-adjacent-meeting-test
kind: result
title: A single integer encodes a meeting test for surviving adjacent orbits
status: written
claim: >
  For the positive shortcut on adjacent rank-k integers conditioned on disjointness
  through k, an explicit map P on the positive integers gives the following bound.
  For every fixed D the true 12k miss probability is at most O_D(k^(-D)) plus
  O_D(k log k) times the mean ordinary rank-j miss fraction for (u,P(u))
  through max(12j,floor(j²/bitlength(j)^4)), with j comparable to a constant
  times sqrt(k)(log k)^(3/2)log log k. P uses low binary digits to select how many
  ternary digits to discard from u−1. On all but the stated exceptional mass,
  genuine misses have actual simultaneous states u,P(u). Decay O(j^(-3)) in the
  unconditioned one-integer test would imply the requested weighted summability.
authors:
  - Codex research team (GPT-6, directed by Santiago Armstrong)
depends_on: [common-clock-restart-before-adjacent-descent, time-at-small-count-gaps-before-adjacent-descent]
created: 2026-12-01
evidence: [explore_unary_test.py, explore_unary_test.json, explore_ordinary_decoder.py, explore_ordinary_decoder.cpp, explore_ordinary_decoder.json]
tags: [convergence, shortcut, coalescence, adjacent-orbits, ternary]
---

# A single integer encodes a meeting test for surviving adjacent orbits

Use the positive shortcut T, halving even inputs and sending odd x to (3x+1)/2.
Write M(x,y) for the least max(i,l) with T^i(x)=T^l(y), including clock zero
and allowing infinity. Draw n uniformly in I_k=[2^k,2^(k+1))∩ℤ. Write P_A
for conditioning on M(n,n+1)>k, and r_k(12)=P_A(M(n,n+1)>12k).

## Statement

Here is a fixed function P on the positive integers. For u≥1 put
j=max(1,⌊log₂ u⌋), let s=bitlength(j) and let q_j be the largest power of
two at most max(1,⌊4j/(s·bitlength(s))⌋). Set

    g(u)=u mod q_j,      P(u)=1+floor((u−1)/3^g(u)).

Thus the low binary digits of u specify the number of ternary digits to
remove from u−1. The constant four is a choice in the definition which also
gives nontrivial examples at small ranks. Define the ordinary shell statistic

    F(j) = max(12j,floor(j²/bitlength(j)^4)),
    b_j = 2^(−j) #{u∈I_j : M(u,P(u))>F(j)}.

This test has one uniform input and no survival conditioning. For each D>0
take B_D sufficiently large and put w=⌈B_D√k (log k)^(3/2)log log k⌉. There
are fixed 0<c<C and constants depending on D such that for all large k,

    r_k(12) ≤ C_D k^(−D) + (C_D k log k/w) Σ_{cw≤j≤Cw} b_j.         (1)

More precisely, write γ=1/(1−(log₂3)/2) and take the w clocks starting at
⌊γk⌋−2w. Outside conditional probability O_D(k^(−D)), **each true 12k miss**
has at least c_D log k log log k distinct clocks t there with actual states
{u,P(u)}, g(u) equal to their positive odd-count gap and u the larger state.
Both arms still have at least 7k clocks. The selection of u is biased. The
fixed-clock counting estimate below pays for using its ordinary shell count.

For a>2, a bound b_j=O(j^(−a)) would imply r_k(12)=O(k^(−(a−2)/2)). At a=3,
(1) in fact gives O(k^(−1/2)(log k)^(−7/2)(log log k)^(−3)), which makes
Σ r_k(12)/√k finite. More generally, the single series condition

    Σ_{j≥16} j² b_j / ((log j)^(7/2)(log log j)^3) < ∞                (2)

suffices for that summability, allowing isolated larger ordinary failure
fractions. Decay of the ordinary test remains open.

## Proof

### Data available on the original integer pair

Use J for the stated interval of w clocks and E for M(n,n+1)>12k. The
common-clock theorem at margin B′_D√(k log k) gives both trajectories, uniformly
through J, the log₂ envelopes k−t/γ+O_D(√(k log k)). Indeed J ends earlier
than that theorem's restart and hence before its exponential low cutoff.
The affine log identity before the cutoff also gives

    |o_t(n)−o_t(n+1)| ≤ C_D√(k log k),

where o counts odd departures. Both numerical sites therefore have ranks in
[cw,Cw]. In particular the possible ranks of the larger site at any *one*
time are confined to O_D(√(k log k)) consecutive integers. These statements
have conditional error O_D(k^(−D)). Further, both global additive intercepts
in T^t(v)=3^a 2^(−t)v+I are nonnegative and ≤k^B for a fixed B=B(D). This
is the simultaneous intercept bound in the common-clock proof.
[Height and affine-intercept bounds](../common-clock-restart-before-adjacent-descent/README.md)

We use three properties of the small-count-gap proof. First, in a fixed block
of ℓ=⌊c₀w⌋ times in J with c₀ sufficiently small, the number of live clocks
with count gap below 2H is <ℓ/4 outside conditional probability O_D(k^(−D)),
where H=⌊ι_D√(w/log k)⌋ and ι_D>0 is sufficiently small. Live means the two
states and total odd counts have not become equal at the same clock. Every
clock on E is live. Second, the ordered pair in the block has the form
(x,3^h x+d) with h the count gap, and |d/3^h|≤k^B after enlarging B. For
h>0 the second state is the larger. Third, a finite test in the first ℓ bits
of the scalar pair, with probability ≤p in fair binary input uniformly over
its candidate parameters, costs at most k^K p on the good actual block for
some K=K(D). The proof counts the possible shifts and gaps, splits the upper
octave by its remainder modulo 3^h, and counts complete binary periods in
the resulting intervals of contiguous lower states. The test may use bounded
stopping times. This is an upper bound on counts of integer roots after the
original k bits have been consumed. [Occupation and exact finite-period transfer](../time-at-small-count-gaps-before-adjacent-descent/README.md)

### Encoding the gap at one of many actual clocks

Let Q be the maximum q_j over the allowed range [cw,Cw]. All q_j here are
powers of two and comparable to w/(log k log log k). With B_D large,
min q_j exceeds twice the upper bound on h throughout J. Thus it suffices
at the chosen clock to have upper state U≡h mod Q. This single stronger
condition works even though the exact real rank of U may depend on unread
bits. Set m=log₂ Q and p=1/Q.

In the scalar comparison search for a live entrance with 2H≤h≤(min q_j)/2
and |d/3^h|≤k^B. At each such entrance reserve b=⌊H/2⌋ clocks and then resume
the search. Use only complete reservations. On every good member of E at
least c w/b reservations are reached: waiting clocks fail the lower gap
condition, and less than a quarter of the block can be spent there. Throughout
a reservation the two count-ordered arms retain their order and h<min q_j,
since h changes by at most one in a step and b=o(min q_j).

Work within one reservation of the fair input comparison conditional on its
starting history. Write z=d/3^h. With lower parity e and upper parity f the
step gives z′=(3^e/2)z−e/2+f/(2·3^(h+f−e)). The lower parity is fair at
every fresh step. For any fixed 0<α<1 the conditional α-moment contracts
its leading term by ρ=(1+3^α)/2^(1+α)<1 and adds a bounded constant. Also
start an upper affine-intercept bound I* at k^B and run it forward using
upper parities: I*′=3^fI*/2+f/2. The upper parity too is marginally fair
given the past, because its slope in the unread integer is odd. After a large
fixed multiple of log k steps, both |z|^α and (I*)^α have bounded mean,
uniformly throughout the rest of this reservation. The true upper intercept
is bounded by I* throughout on the actual good path.

For every interior test clock v after this initial segment and before the
last m clocks, the past event

    −0.4<z_v<−0.1,       I*_v≤M₀

has probability bounded below by a fixed positive constant for some fixed M₀.
Indeed with positive probability both quantities are bounded a fixed number
of clocks earlier. Force a fixed number of even lower departures to take z
near zero, then one odd and one even lower departure. The resulting z is near
−1/4, uniformly since h≥H. The upper intercept bound grows by at most a
constant factor plus a constant in this fixed word. At any such clock the
actual ordered sites obey x=ceil(U/3^h) exactly.

Also ask that U≡h mod Q at that clock. After conditioning on the past, this
asks for exactly one lift of the next m binary bits, even after accounting
for the odd slope of the upper state. Each combined test succeeds with
probability between cp and p. If two test clocks differ by d<m, then their
joint probability is at most p·2^(−d). The first lift fixes the unread root
modulo 2^m, hence determines the next d steps and the second h. In the second
upper state the coefficient of the remaining free integer has exact two-adic
valuation m−d. The second congruence therefore requires one choice of the
next d bits or is impossible. For d≥m the joint probability is at most p²
by conditioning at the second clock. Both bounds remain valid after dropping
its past sign and intercept requirements.

The count of successes in this reservation has mean at least cbp, and second
moment O(bp+(bp)²). Here b≫log k and bp=o(1). Cauchy–Schwarz gives probability
at least c′bp of a success. The test is decided by the end of the reservation.
At each subsequent guarded entrance this lower bound holds conditionally.
For N=⌊c w/b⌋ reached reservations the probability of fewer than c″Nbp
successful reservations is at most exp(−c‴Nbp): multiply the conditional
bounds on exp(−1_success), or extend an unreached trial by an automatic
success and use the same bound. This estimate is for paths reaching N
reservations. As Nbp is comparable to w/Q, hence to log k log log k, the
failure is smaller than every fixed inverse power of k. The polynomial
finite-period cost is absorbed. Each success gives a distinct actual clock
with x=P(U), actual upper intercept ≤M₀, and residual budget >7k, proving
the pathwise assertion.

### Pricing a selected integer by its ordinary frequency

Fix t and an upper site U in the good range. Choose which original arm attains
it. On a successful test its global intercept lies in [0,M₀]. The integer
odd count a has at most two choices in U−I=3^a 2^(−t)v: the possible starting
shell has ratio at most two and M₀/U tends to zero. For each a the eligible
roots lie in an interval of length O(2^k/U). On A the original pair also
avoided counted merger through s=⌊k/2⌋. This condition depends only on n
mod 2^s and has O(2^s/√k) eligible residues per period, while P(A)≍1/√k.
Enclose the root interval in complete periods. Since U=2^o(k), 2^s≪2^k/U,
so conditioning costs at most C/U per fixed clock and site. The one-point
shell shift for the other arm only translates the interval in n. [Counted survival and conditioning](../both-surviving-arms-reach-small-values/README.md)

When E occurs, the two actual states at t must themselves miss through 12k−t.
For j∈[cw,Cw], F(j)=o(k), so this implies M(U,P(U))>F(j). At fixed t and j,
the total conditional mass charged to those U is at most C b_j by the site
bound. For *fixed j*, the envelope |j−(k−t/γ)|≤C_D√(k log k) allows only
O_D(√(k log k)) candidate clocks. Divide their sum over the eligible j by
the lower bound c_D w/Q on distinct successful clocks per retained miss.
Since Q=O_D(√(k log k)), this gives (1).

Substitute j≍w in (1) to obtain the pointwise rate implications, taking D
sufficiently large. For (2) take D=2, multiply by 1/√k and sum the
nonnegative counts in reverse order. For a fixed contributing j there are
O(j²/((log j)^3(log log j)^2)) possible k, by the definition of w. Each
has coefficient O(1/((log j)^(1/2)log log j)). Their product gives exactly
the weight in (2).

## Finite comparisons and controls

The [standard-library exploration](explore_unary_test.py) compares ordinary
integer pairs with the two independent clocks and separately looks for the
literal decoding on positive adjacent misses. The finite diagnostic window
on those rare pairs is 2k through 4k, requiring both current sites above k.
In complete ordinary shells of ranks 12, 16 and 18 the numbers missing at
12j were 2, 46 and 105 out of 4,096, 65,536 and 262,144 respectively. The
finite window decoded none of the 72 actual late adjacent pairs in the
complete rank-16 shell. It decoded one of two deliberately selected late
pairs at rank 96, at clock 192 with five ternary digits removed. These
comparisons demonstrate the exact arithmetic and the limits of this
finite window. They do not calibrate the asymptotic exceptions. [Generated receipt](explore_unary_test.json)

A second enumeration covers all 8,589,742,080 ordinary inputs in ranks 12,
16 and 18–32. At rank 32, exactly 603,648 of 4,294,967,296 pairs missed by
clock 384. Among these misses, 171,599 had both first arrivals at values
≤32 by clock 384, 332,068 had only the larger input arrive late, 99,963 had
only its companion arrive late, and 18 had both arrive late. The median
additional time to a meeting was 18 clocks and the maximum was 316.
At rank 80 a separately selected pair first reached 70 and 61 at clocks
960 and 312, respectively. Its first common value was 35 at clocks 961 and
316. Both low entrances were on time and the larger arm needed one more
step. The receipt distinguishes complete shells, one deterministic input
per stratum at eight ranks up to 96, and three selected examples.
[Exact counts and joint entrance clocks](explore_ordinary_decoder.json)

Run `python3 -O` on the [driver](explore_ordinary_decoder.py) to reproduce the
receipt. The driver builds the [enumeration kernel](explore_ordinary_decoder.cpp)
in temporary storage with a C++17 compiler supporting unsigned 128-bit integers.
It checks literal Python trajectories for 5,376 inputs and replays every
displayed witness. Once each arm reaches 2, its depth to 2 aligns the two
paths and gives their earliest shared state. All nonidentical tested pairs
reached 2 within the computation's guard.

For each control addend d=5,7,13,61, divisibility by d is invariant under
the positive shortcut 3x+d map. In the unconditioned test, the fraction with
opposite divisibility labels tends to 2(d−1)/d² and misses forever. Indeed,
fix g=a<q_j. Uniform roots run in one class modulo q_j, coprime to the period
d·3^a of the two divisibility labels. The period and q_j together have size
2^o(j) uniformly. Over one period there are d consecutive blocks of 3^a
roots with a constant parent, exactly one parent being divisible by d.
The divisible inputs in that block number 3^a/d+O(1), while both marginal
fractions are exactly 1/d. Average the resulting O(3^(−a)) error in the
joint fraction over the q_j residue classes. It vanishes since q_j→∞.
The proof for the positive 3x+1 survivor law uses its own counted-survival
and occupation results. Novelty undetermined.
