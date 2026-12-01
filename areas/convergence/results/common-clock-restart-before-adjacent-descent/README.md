---
id: common-clock-restart-before-adjacent-descent
kind: result
title: Restart both adjacent orbits at a common clock just before descent
status: written
claim: >
  For the positive 3x+1 shortcut and uniform rank-k adjacent starts conditional on
  disjointness through k, let gamma=2 ln(2)/ln(4/3). For B sqrt(k log k) <= w <= k,
  except on probability C exp(-c w^2/k), every contact with either clock at most
  floor(gamma k-w) has equal arrival clocks and equal odd counts, even when the
  other clock is unbounded. Both paths may be restarted there simultaneously for
  every later rectangle of deadlines. Both new inputs have log2 size w/gamma
  within any prescribed fixed positive fraction of w, with constants depending
  on the fraction. At any fixed square-root margin some uncounted contacts have
  uniformly positive conditional probability. Every diverging square-root margin suffices
  for vanishing error using the cited one-orbit height law. The actual two restarted
  heights predict their polynomial-cutoff entrance clocks to subdiffusive accuracy.
  Their pre-entrance odd counts and their two actual entrance sites recover the
  12k miss test up to a power-law exception. Outside a power-law exception the
  larger restart value determines a polynomial-length list containing the smaller one.
authors:
  - Codex research team (GPT-6, directed by Santiago Armstrong)
depends_on: [subdiffusive-windows-for-adjacent-meeting-deadlines, surviving-adjacent-orbits-visit-one-prescribed-target, both-surviving-arms-reach-small-values]
assumes: [leen-2026-brownian-collatz-orbits]
created: 2026-12-01
evidence: [explore_restart.py, explore_restart.json, explore_predicted_budgets.py, explore_predicted_budgets.json]
tags: [convergence, shortcut, adjacent-orbits, first-passage, coalescence]
---

# Restart both adjacent orbits at a common clock just before descent

Let T be the positive shortcut map, with T(x)=x/2 for even x and
T(x)=(3x+1)/2 for odd x. Choose n uniformly on the integer shell
[2^k,2^(k+1)), put v₀=n, v₁=n+1, and write o_t(x) for the number of odd
inputs among the first t steps. Let M(x,y) be the least max(i,j) over
equalities T^i(x)=T^j(y), with infinity allowed. Condition on
A={M(v₀,v₁)>k}, using P_A for this law. A contact is counted when i=j and
o_i(v₀)=o_j(v₁).

## Statement

Put γ=1/(1−(log₂3)/2). Fix ζ>0. There are B,c,C>0 such that, for all
large k and B√(k log k)≤w≤k, the following statements hold jointly outside
P_A-probability C exp(−c w²/k). Write t=floor(γk−w), X_i=T^t(v_i).

1. Every contact with min(i,j)≤t is counted. The other clock may take
   any nonnegative integer value.
2. Each X_i satisfies |log₂ X_i−w/γ|≤ζw. For *every* pair of upper
   budgets u₀,u₁≥t the full paths meet in [0,u₀]×[0,u₁] exactly when
   the restarted paths meet in [0,u₀−t]×[0,u₁−t]. In particular

       max(t,M(v₀,v₁)) = t + M(X₀,X₁).

Consequently r_k(12) equals P_A(M(X₀,X₁)>12k−t) up to the displayed
error. For any fixed D, choosing w=B_D√(k log k) makes the error O(k^(-D))
and reduces the two inputs to O_D(√(k log k)) bits at the *same clock*.
Their joint distribution is the actual image of the adjacent shell
survivors. Moreover, on this event up to another O_D(k^(−D)) cost, the
larger restart value determines a list of polynomial size containing the
smaller one. For a sufficiently large fixed power cutoff P, the two odd
counts through t predict both first P-entrance clocks with error
O_D(k^(1/4)(log k)^(3/4)). Testing the two actual P-landing sites with
those predicted budgets gives the genuine 12k decision outside an
O(k^(−δ)) conditional exception for some δ>0, as proved in (7).
Bounding the miss probability of that test remains open.

At every margin w/√k→∞ with w≤k, the same conclusions hold with error o(1).
At w=b√k, for every fixed sufficiently large b the limit superior of the
failure probability is at most C exp(−c b²). This last limiting estimate
uses the cited one-orbit height law.

For each fixed H>0, the conditional probability of an uncounted contact
with **both** clocks at most γk−H√k is bounded below, uniformly at large
k. Indeed the prescribed-target theorem gives two first visits to 1
with separated clocks in that window. Thus the conclusion about all
uncounted contacts cannot extend to every fixed diffusive margin with
vanishing error. This identifies the fluctuation scale for excluding
uncounted contacts with one early clock. [Joint target theorem and survival normalization](../surviving-adjacent-orbits-visit-one-prescribed-target/README.md)

## Proof

Write α=log₂3. For any m steps departing from values greater than V,
the exact logarithmic identity is

    log₂ T^m(x) = log₂ x − m/γ + α(o_m(x)−m/2) + E,
    0≤E≤C m/V.                                                       (1)

The correction sums log₂(1+1/(3z)) at odd inputs z.

### Counting a marked first landing with a deadline

For V=2^j, j≤k+1, mark any set G in (V/2,V]. Suppose the shell start
is above V and its first V-landing occurs by C₀k, for a fixed C₀.
For V≫k its probability of landing in G by this clock is at most

    C k² |G|/V.                                                      (2)

For fixed target y and time m≤C₀k, one has
x=2^m y 3^(−o_m) 2^(−E). Since E=O(k/V), at most one integer odd
count fits the starting octave: two consecutive counts give a factor
of three and the octave has ratio two. For that count the eligible
integer starts occupy an interval of length O(2^k k/V). Counting
endpoints, summing over m and dividing by 2^k proves (2).
The additive O(k |G|/2^k) is absorbed as V≤2^(k+1).
The translated shell for v₁ has the same bound. This estimates each
stage from the original starting law and requires no independence
between successive landings.

### Trajectory control down to an exponential cutoff

One forward orbit contains O(H^(1−s₀)) distinct states through height H,
for some s₀>0, uniformly in the orbit, including periodic orbits. We
use the elementary parity-word proof in the linked result. Fix h>0
with γh<1/4, and fix 0<r<s₀h/4. Put J=floor(hw), L=floor(rw),
H=2^J and R=2^L. For any small fixed ξ>0 we prove, up to C exp(−c w²/k),
for both arms and every m through their first entrance to [1,R],

    |log₂ T^m(v_i) − (k−m/γ)| ≤ ξw.                                 (3)

Here and below constants may depend on ξ,h,r. [Uniform orbit sparsity](../subdiffusive-windows-for-adjacent-meeting-deadlines/README.md)

Start at rank j=k+1. Descend through exponents
j'=max(L,floor(7j/8)), ending at L. A stage begins in the octave
(2^(j−1),2^j] and ends at first entry to [1,2^j']. The first stage
allows the two boundary conventions of the original shells. For a
small constant λ>0 let U=log(2+k)+λw²/k and d_j=A₀√(jU), with a large
absolute A₀. Call a starting site bad if some m≤j has
|o_m−m/2|>d_j. The j-bit parity dictionary is a bijection modulo 2^j:
when the low m bits are fixed, changing the next bit changes the
time-m state by an odd multiple of one. In a complete period the
counts thus have the fair-binomial marginals. The exponential
binomial tail and a union bound give at most
2^j·2j exp(−2d_j²/j) bad sites per octave.

Take λ sufficiently small and then k sufficiently large. Uniformly on
this list, d_j/j can be made smaller than any prescribed fixed constant,
since j≥L, w≤k and w≥B√(k log k). From a good site the stage must end
by j steps. Otherwise (1) at j gives log₂ T^j(x)≤j−j/γ+αd_j+O(j/2^j'),
strictly less than j' because 1/8<1/γ. Therefore all stages before
the *first* bad one use at most Σj=O(k) total steps. For the initial
stage use its ordinary bad-site count. For each subsequent candidate
first failure use (2), since the original orbit must already have made
its first landing at this stage by O(k). First entrance from above
indeed lies in the stated octave, since a step reduces a value by at
most a factor of two.

Summing over stages gives failure O(k⁴ exp(−2A₀² U)) in the ordinary
law. Taking the union of the two arms and conditioning costs only
O(√k), by the survival normalization. Outside failure, every partial
stage obeys (1). The sum of its correction terms along the path is
O(k/R). The cumulative centered-count error is at most
αΣ d_j≤C A₀√(kU), since the j decrease geometrically apart from the
final clipped step. The initial log₂ v_i differs from k by at most
one. Increasing B and decreasing λ makes the total at most ξw,
establishing (3) with a positive c in the stated error.

### Excluding a contact with one early clock

Choose ξ small enough for the inequalities below and for the requested
ζ. By (3) and the definition of H, neither path enters [1,H] by t,
while both reach [1,R] by C₀ k for an absolute C₀. Their states at t
satisfy the claimed size bound, with rounding absorbed in ζw.

Let O_R be the union of the entire forward orbits of all y≤R. Its
intersection with (H/2,H] has size O(R H^(1−s₀)). Both first H-landings
occur by C₀k on the preceding good event. By (2), the conditional cost
of either H-landing being in O_R is at most C k^(5/2) R H^(−s₀).
This is O(exp(−cw²/k)) since R H^(−s₀) decays exponentially in w.
Forward closure now excludes O_R from both paths up to and including
their first H-landings.

Consider a contact with one arrival by t. Its common state lies outside
O_R. Hence the other arrival too precedes its own R-landing, even if
no upper budget was imposed on that arm. Both clocks are ≤C₀k and
both pre-contact paths have stayed above R. With b the difference of
their odd counts and d=i−j, equation (1) in uncentered form gives

    |b ln 3−d ln 2| ≤ C(2^(−k)+k/R).                                (4)

Equation (3) at the common state yields |d|≤2γξw; (4) then gives
|b|≤C₁ξw+O(1). If (b,d)≠(0,0), unique factorization gives distinct
positive integers P,Q with P/Q=3^b 2^(−d) and
max(P,Q)≤exp(C₂ξw+O(1)). The mean-value theorem gives
|ln(P/Q)|≥1/max(P,Q). Choose ξ so small that C₂ξ<r ln(2)/2.
This contradicts (4) for all large k. Thus b=d=0.

Any counted contact before t persists at equal clock t and is visible
at the starting pair X₀,X₁. Every other full witness already belongs
to the retained rectangle. This proves the simultaneous rectangle
identity and the formula for the minimum meeting deadline.

### The diffusive boundary

Leen’s height-process proposition for the positive shortcut gives weak
convergence, in the uniform topology, of the log-height deviation from
the line of slope −1/γ through the initial log₂ height, up to the first
orbit minimum, divided by a fixed positive constant times √(log₂ v).
Its limit is standard Brownian motion. The same theorem gives tightness
of the minimum on the positive integers. Both transfer from [1,N] to
a dyadic shell by subtracting cumulative averages, also for the
one-point shell translation. Thus for any growing R, in the ordinary
shell law the first R-entrance exists except on o(1), and the limsup
probability that the maximum absolute deviation through that entrance
exceeds b√k is at most C exp(−c b²), for each fixed b≥1. This uses the
reflection bound for the absolute Brownian maximum and the at most
one-bit shift in the centering. [Height-process and minimum laws](../../../../sources/leen-2026-brownian-collatz-orbits.md)

Here is how to use the one-arm limit after conditioning on A. Fix a
sequence b√k≤w≤k and take R as above. Exclude an ordinary R-visit by
clock k at exponentially small cost. Indeed, a binomial prefix deviation
by a small fixed fraction of k would be required, since the affine
formula bounds T^m(v) below by v·3^(o_m)/2^m for m≤k. The event of no
R-entrance *after* k or a deviation beyond b√k between k and this
entrance is a test of the single time-k endpoint. The deterministic
line used by the test at suffix time j is k−(k+j)/γ. In the ordinary
law this test is bounded by the preceding Brownian estimate and the
early-visit exception. The conditional marginal inequality raises its
probability to a fixed positive power at constant cost, preserving the
Gaussian form of its limit superior. [Conditional marginal and prefix bounds](../both-surviving-arms-reach-small-values/README.md)

For the prefix up to k one must retain the actual early path. Split the
clocks into blocks [⌊k/2^(j+1)⌋,⌊k/2^j⌋]. On a block beginning at s,
A implies counted survival up to s, which depends only on the first s
bits. Each arm’s marginal block increments therefore use fresh bits.
The ratio of the probability of counted survival at s to P(A) is at
most C·2^(j/2) on the nonempty blocks, including s=0. The maximal
binomial inequality with allowance b√k·2^(−j/4) for that block costs
at most C·2^(j/2) exp(−c b²2^(j/2)) conditionally. Summing the bounds
and allowances controls all partial odd-count deviations by C b√k
off probability C exp(−c b²). On the same prefix, the lower affine
bound keeps the states exponentially high for fixed b and large k,
so (1) gives that bound for the height deviations too.

Use this argument with a sufficiently small fixed multiple of b to
obtain (3) with the same fixed ξ and limsup error C exp(−c b²).
It works along every sequence w≥b√k since R grows, and the allowed
error in height ξw is at least ξb√k. Equation (3) gives an R-entrance
by O(k), and the subsequent marked H-landing and integer separation
proof is unchanged. For w/√k→∞ take limits first at fixed b, then let
b tend to infinity. This order yields vanishing error without a uniform
moderate-deviation rate in the intervening window.

### Predicting the two remaining entrance clocks

Fix D>0, choose w=B_D√(k log k) as in the statement, and let
P=2^⌈b_D log₂ k⌉ for a sufficiently large fixed b_D. For each arm
let τ_i be its first entrance into [1,P] and y_i its actual landing.
With conditional error O_D(k^(−D)), simultaneously for both arms,

    |τ_i−t−γ log₂(X_i/y_i)| ≤ C_D √(w log k).                        (5)

In particular the difference between the two entrance clocks is
γ log₂(X₀/X₁) up to O_D(k^(1/4)(log k)^(3/4)), since both y_i lie
in (P/2,P]. Each actual remaining budget 12k−τ_i can be estimated by
12k−t−γ log₂(X_i/P) with the same error. The entrance sites themselves
are still the actual joint pair and can have different futures.

For the proof, repeat the geometric stages down to exponent log₂ P,
with d_j=A_D√(j log k). Taking A_D large makes the conditional first-bad
cost O_D(k^(−D)) by (2), and taking b_D large makes d_j/j small even
at the last stage. All stages finish by O(k). Apply the main theorem
with ζ<1/(2γ). The value X_i has logarithm comparable to w, so t is
before the first P-landing, by (3) up to the earlier R-landing and
τ_R>t. The active stage at t has exponent j=O_D(w). Indeed, before
its end the current height exceeds 2^j′ and j′≥7j/8−1. At a stage
boundary use the new stage instead. Between t and τ_i, centered odd
counts on the remainder of the current stage cost at most 2d_j by
subtraction of two partial sums, and the later stages cost at most
the sum of their allowances. The geometric sum is O_D(√(w log k)).
The correction in (1) costs O(k/P). Applying (1) on exactly this
interval proves (5).

Write o_i=o_t(v_i). Equation (1) before t, in uncentered form, gives
log₂ X_i=log₂ v_i−t+αo_i+O(k/R). Consequently the two *individual*
entrance times can each be replaced in (5), at the same accuracy, by

    ŝ_i = t + γ(k−t+αo_i−log₂ P).                                   (6)

The shell center k costs at most one bit on either arm. In particular
τ₀−τ₁=γα(o₀−o₁)+O_D(√(w log k)). The counts are read before either
polynomial-scale landing.

For the genuine 12k test let F be the event that the two orbits from
the *actual* y₀,y₁ miss in the rectangle with budgets 12k−ŝ₀,12k−ŝ₁.
Then for some δ>0,

    |r_k(12) − P_A(F)| ≤ P_A(F △ {M(v₀,v₁)>12k}) = O(k^(−δ)).       (7)

On an absent landing set F arbitrarily. To verify (7) let M_P be the
least maximum of the two original arrival clocks when both are required
to be at or after their P-landings. On the preceding high probability
event both landings are before 5.5k. For M≤6k any witness can be moved
forward on both arms by at most 5.5k to give M_P≤11.5k. For finite
M>6k a minimizing witness is in O_P on the later arm. Put H′=2^⌈a log₂ k⌉
with a fixed and so large that k^(5/2)P(H′)^(−s₀)=O(k^(−D)). By (2)
the first H′-landings avoid O_P off that exceptional mass, so the other
arm of the witness has already crossed H′. Its remaining time to its
P-landing, if any, is O_D(log k): the active geometric stage at its
first H′-landing has exponent O_D(log k), and all remaining stages
together take at most the sum of their exponents. Thus M≤M_P≤M+O_D(log k)
for finite M>6k. If M=∞ then M_P=∞. Replacing each τ_i by ŝ_i in the
post-landing test shifts every candidate maximum, and hence the finite
minimum, by O_D(√(w log k)). Any disagreement is therefore in a band
|M−12k|≤k^(1/3) for large k, or in a discarded event. The short-window
theorem bounds this band by a positive power of k. [Late-deadline band bound](../subdiffusive-windows-for-adjacent-meeting-deadlines/README.md)

### Arithmetic restriction on the two restarted sites

At the same polynomial error O_D(k^(−D)), there is a fixed K_D such
that, writing L₀=min(X₀,X₁), U₀=max(X₀,X₁) and h=|o₀−o₁|,

    |L₀−U₀/3^h| ≤ k^K_D.                                               (8)

Thus the lower site belongs to a list of polynomial length specified by
the upper site alone. Take h=0,…,t and allow all integers within the
displayed tolerance. The statement preserves an arithmetic restriction
on the pair even though each marginal site may have exp(Θ(w)) size.

To see it, for a block of ℓ steps let Q=3^(its odd count)/2^ℓ. Under
fresh unbiased parity bits E√Q=ρ^ℓ with ρ=(1+√3)/(2√2)<1. Choose
c>0 so ρ exp(c/2)<1. In addition to the bad sites of a stage of rank j,
mark those with some subblock within its first j clocks satisfying
Q>k^B exp(−cℓ). A union bound and Markov give at most 2^j j² k^(−B/2)
marked sites for j≥2. By (2) applied at the first bad stage, taking B
sufficiently large keeps the additional conditional cost O_D(k^(−D)).
Use these marks on the stages down to the exponential cutoff R. Each
fully traversed stage between the two endpoint stages lasts at least
j−j′−1, since height halves at worst. Such an interior stage is never
the final clipped one, hence has length at least j/8−1≫log k. It
absorbs its factor k^B into exp(cℓ/2). At most two partially used stages
retain their factors. Every subblock up to t consequently satisfies
Q≤k^(2B)exp(−cℓ/2), with constants enlarged for empty blocks.
Iterate the affine recursion from either start. Its additive intercept
is a sum of suffix products with coefficients at most 1/2 and is
nonnegative and O(k^(2B)). The multiplicative terms of the two paths
after division of the higher-count one by 3^h differ by at most
3^min(o₀,o₁)/2^t, since the starts are adjacent. This last quantity
is O(k^(2B)) by the same block estimate. Hence the lower-count state
is within a polynomial of the higher-count state divided by 3^h.
When h≥1 both sites are exponentially larger than that polynomial
by the size bound at t, so the higher-count state is the larger one.
For h=0 either order works. This proves (8).

## Finite checks and scope

The [exploration](explore_restart.py) follows every positive pair at
ranks 12 and 16, and the four positive 3x+d control maps for d=5,7,13,61
at rank 10. It traces through the first repeat on both arms, so its
unrestricted-opposite-clock test includes all later cycle returns. It
records separately whether both clocks or merely one clock are before
each cutoff, and whether removing the prefix loses a full meeting by
12k. These are literal finite comparisons without fitted theorem
constants. The positive-map proof uses its drift γ, its orbit sparsity
and its survival law; the familiar divisibility-by-d obstruction in
each control still permits permanent separation. [Generated counts](explore_restart.json)

A [second exploration](explore_predicted_budgets.py) compares the actual
decision with (6) using a cutoff near k and the explicitly specified
finite restart in the script. The [receipt](explore_predicted_budgets.json)
includes complete small shells, stratified samples through rank 1024,
and six separately selected previously certified genuine misses at ranks
80, 88 and 96. It compares only after recording which first entrances
are available and later than the restart. At rank 35 the sample contains
a genuine miss with entrances at 62 and 52, at clocks 362 and 199. The
predicted ceiling clocks are 205 and 198 and the test predicts a meeting.
Among the six deliberately selected misses, five have both entrances
after restart and the test predicts a meeting on all five. This is an
important limitation of (7): its error is measured among all early
survivors and can account for a large share of their much rarer misses.
Neither finite choice of constants calibrates the asymptotic theorem.
[Original six witnesses](../subdiffusive-windows-for-adjacent-meeting-deadlines/check_large_shell_meetings.json)

Novelty undetermined.
