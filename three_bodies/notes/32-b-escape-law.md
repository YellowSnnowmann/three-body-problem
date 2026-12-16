# 32. How often does a rational launch escape?

Here is a proposed asymptotic answer on the rational curve of
[note 24](24-b-steering.md). It concerns **all** fractions in a
launch interval, including those outside the nested choices in
[note 27](27-b-return-codes.md).

For each fixed k ≥ 0, the limiting fraction that returns again
after k close passages is

    u_k = binom(2k,k) / 4^k.

The complementary fraction escapes with positive speed by then,
with no hit ever. For example the limiting shares returning again
are 1, 1/2, 3/8 and 5/16 for k = 0,1,2,3. In particular, given
any positive tolerance, **one fixed rational choice** of masses,
positions, negative energy and angular momentum has an interval
where all but that tolerance of the rational launches escape,
for every sufficiently large denominator cutoff. On that same
interval note 27 gives arbitrarily prescribed sequences of returns
for real parameters.

These are limiting statements with an order of choices. They give
no answer for an individual fraction in the remaining set. They
also give no assertion of probability one for any fixed masses.

I read [note 23](23-b-long-flight.md) on exterior derivatives, note
24 on the launch and close passage, and the relevant parts of
[notes 26](26-b-uniform-twist.md) and 27. No external source is
needed. The symmetric random walk calculation is included below.
This is a hand argument for review. The ODE estimates, changes of
variables, limiting argument and counts are joined by reading.
[b_escape_law.totum.py](../b_escape_law.totum.py) checks scalar
algebra. [b_escape_law.py](../b_escape_law.py) computes the
limiting shares and a separate sampling error. No finite choice of
physical constants is certified by these programs.

## 1. What is counted

Take the rational choices of note 24 section 1, with the same
order of smallness. The first flight starts at R = S outward
with β ≤ b ≤ 2β. One trip goes from there to a maximum and
back to S. One passage then goes through periapsis to S outward.
Repeat, numbering the passages from one.

Use the **original launch parameter t** of note 24. Sample each
reduced fraction in the closed launch interval with positive
denominator at most Q exactly once. All initial Cartesian data
are rational. No probability measure on the space of all possible
starts is involved.

Fix k and an error allowance. Choose β sufficiently small, S
sufficiently large, λ sufficiently small, ε sufficiently small,
then Q sufficiently large. Each choice can depend on the earlier
ones. For these choices the following disjoint groups have shares
within the allowance of the listed numbers.

| Outcome | Limiting share |
| --- | --- |
| First j trips return, fast permanent escape immediately after passage j, 1 ≤ j ≤ k | u_(j−1) − u_j |
| First k+1 trips return | u_k |

In both groups require all preceding trips and passages to be
safe, with every distance above 1/1000. In the escape group
require safety for all future time. We make no hypothesis on
the later fate in the last row. The proof constructs subsets
with strict inequalities of nearly these shares. As the targets
sum to one this also bounds everything left out, including any
ill-defined crossing histories.

The result persists if Q is chosen together with ε, with
Q ≥ ε^(−(3k+2)/2) for sufficiently small ε after the preceding
choices. This sufficient scale is quite large. Section 6 gives
the argument.

## 2. Work on one passage

Use M for the work integral of note 24 section 2, with ψ equal
to the incoming phase plus T_S. At any fixed compact range of
section bindings, the change in b over the passage is

    −M(ψ) + o(1)

in value and first derivative in the section chart. As throughout
this note, o(1) here means arbitrarily small by taking S large,
then λ small, then ε small. The change in z is O(ε) in value and
first derivatives, with φ_out = φ_in + 2T_S + o(1) on a lift.
The compact range can be chosen in advance for any fixed k,
for instance |b| ≤ 4 + k(2 + max |M|). In the limiting equations
b appears in the initial velocity only through εb. The same
compact physical-time passage proof therefore applies. It gives
one periapsis and no near collision. The initial z tends to zero.
Over finitely many trips and passages it stays well inside the
collar on all histories used below.

The function M is odd and 2π-periodic. Reflection in the horizontal
axis and reversal of the time on the reference parabola take ψ
to −ψ and reverse the work. It is real analytic. To see this,
continue sin and cos to a sufficiently narrow complex strip in
ψ. The real reference separation |Y−q| is at least R−1 ≥ 7R/32.
For a small uniform strip the bilinear square (Y−q)·(Y−q)
therefore has real part at least a positive constant times R²,
by bounding the change in q by a constant times the strip width.
The inverse powers use the positive real branch continued in that
half-plane. At large R the Taylor cancellation in W₁ still gives
O(R⁻⁴), uniformly on this strip. Hence the integral converges
locally uniformly there by the tail bound of note 24. This proves
analyticity by integration of the analytic functions, or by
integrating their Cauchy formulas on a smaller strip.

M'(0) > 1 by the interval calculation in note 24, so the function
is nonconstant. Each level set and the zero set of M' are finite
on the phase circle, by the isolated-zero property of a nonzero
analytic function. In particular if ψ is uniform then −M(ψ) has
a symmetric distribution without atoms. This step needs no
count of the roots of M.

## 3. How one long trip distributes the next phase

Consider an outgoing graph over an interval of b in a fixed
compact subset of (0,∞). Assume |z| ≤ 6 and a fixed bound on
the slopes of z and φ, which can be large but is independent
of ε. Write ψ(b) for the actual next incoming phase shifted
by T_S, using a continuous lift. We claim

    ε^(3/2) |ψ'(b)| = 2|P'(b)| + o(1),     P(b) = π/(2b)^(3/2).     (1)

The error is uniform in such graphs. The lower end of the
compact subset can be chosen separately for each fixed β.
The initial and later binding intervals can be treated separately.
For a fixed positive compact band the estimates of note 23 apply
by taking a slightly larger band with a positive lower endpoint
and choosing its cut η sufficiently small for its upper endpoint.
Only these finite-band estimates are needed here.

First sharpen the flux bound in note 23 section 5 to

    |∂α_in/∂φ at fixed a,Z| = 1 + o(1).

Here are the factors in that argument. The inner density in
(I,c,ℓ) tends at both endpoints to the same positive constant.
Indeed I tends to −1/2 and c to zero as the parameters shrink,
and at c = 0 the density is independent of longitude by rotational
invariance. The absolute determinant eliminating E,L, divided
by nf, is 1 + O(S⁻²) + o(1). In the notation of that proof
E_I/n tends to one, L_h/f = 1, L_I/n is bounded, and
E_h/f = h/R² + O(ε/R³) at fixed R,p. At S, divide the normal
factor |p p_b| by ε to get 1 + O(S⁻²), using h_b = O(ε)
uniformly for large S from the chart equations. At the maximum,
|p'| = (K + O(1/R))/R² and |R_a| = εR²(1+o(1))/K. The product
divided by ε tends to one. The common factors cancel. Thus the
absolute full determinant tends to one, as does the determinant
of the slow block by note 23 (1). Their ratio gives the claim.

Match the two halves at a,Z as in note 24 section 5. The lifts
locally differ by a constant integer multiple of 2π. Along the
outgoing graph a = b + o(1), a' = 1 + o(1), Z' is bounded and
the scaled outgoing derivative equals P'(a)a' + o(1). For the
incoming map expressed in a,Z,φ the scaled derivative along
a,Z at **fixed** φ equals −P'(a)a' + o(1), by the bounded
inverse of the slow block. Subtract and divide by the unscaled
fixed-a,Z phase derivative above. This proves (1). In particular
the phase winds monotonically. Working with local lifts avoids
any assumption about a bounded total number of windings.

There is another useful derivative, taken along this graph with
ψ as coordinate. The incoming b₁,z₁ differ from the original
b,z in value by o(1), and

    db₁/dψ = o(1),        dz₁/dψ = O(ε).

Indeed the target a,Z moves by O(ε^(3/2)) per radian by (1).
The incoming inverse at fixed a,Z contributes O(S⁻²)+o(1)
and O(ε), respectively. This follows from the inverse slow
block just as in note 24. Hence after the close passage

    b₂ = b − M(ψ) + o(1),       db₂/dψ = −M'(ψ) + o(1),
    dz₂/dψ = O(ε),              |dφ₂/dψ| ≤ 2.                       (2)

On any interval where |M'| has a fixed positive lower bound
this gives another outgoing graph with uniformly bounded slopes.
When b₂ is negative by a fixed margin, note 23 section 6 gives
fast escape and safety forever. When positive by a fixed margin,
the next trip returns safely.

## 4. Why successive phases have a product law in the limit

There is only one freely chosen parameter. Independence must be
proved as a limit. We give a lower bound by pulling back finitely
many small boxes. No density or independence assumption on a
finite-mass orbit is used.

For comparison take k independent uniform angles ψ₁,…,ψ_k and
set

    B_j = −Σ_(i=1)^j M(ψ_i),       B₀ = 0.

Use the first j with B_j < 0 as the exit passage, or record
survival if all k sums are positive. The sets where M'(ψ_i) = 0
or B_j = 0 have measure zero by section 2, conditioning on
the previous angles for each B_j. For any prescribed small loss
discard small neighbourhoods of those sets. We get compact
pieces with positive margins for the required signs and for
|M'|. Only the first j coordinates matter on an exit at j.

More explicitly, in the j-dimensional space for each first exit
and the k-dimensional space for survival, take finitely many
disjoint closed product boxes strictly inside the corresponding
open sets. Exclude the critical phases in each used coordinate.
Their normalized volumes can approach the required probabilities
from below. Indeed a fine grid covers any compact subset with
cells inside the open set, and shrinking finitely many cells
slightly loses arbitrarily little. The boxes can be as small as
desired after fixing the margins. The unused later coordinates
are unrestricted. Boxes for distinct outcomes are incompatible
on a used prefix by the strict sign conditions.

Choose β so small that the shift b_initial ∈ [β,2β] is negligible
against these margins. Equations (1) and (2), applied successively
for fixed k, give the following facts on all the used boxes.

* At each step reached, the outgoing binding before the trip is
  b_initial + B_(i−1) + o(1). After the passage it is
  b_initial + B_i + o(1). The phase coordinates here are the
  actual angles in the specified intervals. All required positive
  bindings after the initial one stay in a fixed positive compact
  band. A terminal negative binding has a fixed negative margin.
* Each full interval of one specified phase produces a graph
  over the resulting binding with length bounded below by a
  positive constant times the interval width, and bounded slopes
  by (2). These constants can depend on the finite boxes. No
  bound for arbitrarily many passages is required.

We detail the distortion estimate. Write κ₀ > 1 for a factor
arbitrarily close to one. In each box make the ratio of maximum
to minimum of |M'| on each interval less than κ₀, allowing room
for the o(1) in (2). For each positive B_i make the analogous
ratio for 2|P'(B_i)| less than κ₀, allowing for the initial
shift and errors. This is possible by continuity away from zero,
first using small boxes and then small β. For the first trip
split the launch interval into a fixed finite number of bands
in b/β. On each require that both 2|P'(b)| and dt/db have
ratios less than κ₀ with slack. For the latter, note 24 gives

    b = (1+λ)/S + 2ρ v₀² t² / (ε(1+ρt²)²).

For fixed sufficiently large S and small λ, t is asymptotic
in relative value and derivative to a constant times
√ε √(b−(1+λ)/S) on this band. Take (1+λ)/S below β/2.
The relative variation of dt/db can thus be made small by
the fixed subdivision. Also the whole t interval has length
comparable to √ε, with constants depending on β,S,λ.

On one current graph let I be its binding interval. If the
ratio of extrema of |dt/db| there is at most D, then (1)
bounds the ratio of extrema of |dt/dψ| by D κ₀. Use the
initial t as the measure coordinate throughout. On each full
translate of the requested phase interval J retained inside
the monotone lift, (2) bounds the new ratio of extrema of
|dt/db₂| by D κ₀². Thus after at most k passages all these
ratios are at most κ₀^(2k+1). The outgoing coordinate may
reverse orientation. All statements use absolute derivatives.

The phase lift has length at least c ε^(−3/2)|I|. Every
interval I used here has a fixed positive lower length bound
after the earlier choices. For the first bands this follows
from the subdivision and for each subsequent one from (2)
on a full translate. Keeping just translates of J in full
periods loses at most two end periods. Consequently the
fraction of the current t interval retained is at least

    (1 − o(1)) κ₀^(−2k−2) |J|/(2π).

This follows by integrating |dt/dψ| over the retained set and
the whole lift, using their minimum and maximum respectively.
The loss from the end periods tends to zero uniformly as ε
decreases after the finite choices above. The same lift has
length at most C ε^(−3/2). Each prescribed box therefore uses
at most C ε^(−3k/2) disjoint t intervals through depth k.
The constants may depend on all earlier choices including k.

Multiply the lower fractions and sum over the starting bands
and boxes. The actual phases determine a unique history, so
there is no double counting. Take κ₀ close enough to one and
the omitted volume small enough. We obtain at least the
comparison probability minus an arbitrary error **in relative
t length**, for each outcome. This proves the claimed product
law for the events in section 1. It also supplies finite unions
witnessing the lower bounds. No exchange of the k and ε limits
has been made.

## 5. The survival probability

Write u_j for the probability that B₁,…,B_j are strictly
positive, with u₀ = 1. The increments are independent, identically
distributed, symmetric and atomless. Among B₀,…,B_k the minimum
is attained at a unique time almost surely, by conditioning on
the last increment of each nonempty difference.

The minimum occurs at j exactly when both of the following
partial-sum lists are positive. The first uses the first j
increments in reverse order with signs changed. The second uses
the remaining k−j increments in forward order. The two lists
use disjoint increments, and by symmetry the probability is
u_j u_(k−j). Hence

    Σ_(j=0)^k u_j u_(k−j) = 1.

In formal power series U(x) = Σ u_j x^j this reads
(1−x)U² = 1. Differentiate and cancel U, a unit since u₀ = 1.
Thus 2(1−x)U' = U. Comparing coefficients gives

    u_(j+1) = (2j+1) u_j / (2j+2),       u_j = binom(2j,j)/4^j.

First exit at j has probability u_(j−1)/(2j). Also
(j+1)u_j² is decreasing, since its drop in one step is
(3j+2)u_j²/(4(j+1)²). Thus u_j ≤ 1/√(j+1), which suffices to
make the limiting escape share arbitrarily high. The calculation
concerns the comparison increments. A physical orbit receives
no random kicks.

## 6. Counting rational initial data

Here is an elementary discrepancy estimate. Let Φ(Q) count
coprime pairs 1 ≤ p ≤ q ≤ Q. It is at least Q²/8. Indeed
the fraction of the full Q by Q square with a common divisor
greater than one is at most

    Σ_(d=2)^∞ 1/d² ≤ 1/4 + Σ_(d=3)^∞ 1/(d(d−1)) = 3/4.

At least half of the remaining square lies in p ≤ q.

For any real interval of length L and q fixed, the count of
integers p in the scaled interval with gcd(p,q) = 1 differs
from L times the number of coprime residues modulo q by at
most the number of divisors of q. Indeed include and exclude
multiples of the distinct primes dividing q. Each square-free
divisor contributes a count with error at most one for any
endpoint convention. The main term is exact on the half-open
unit interval, which gives the asserted coefficient. Summing
over q ≤ Q yields

    count = L Φ(Q) + error,       |error| ≤ E_Q = Q bit_length(Q),

since the divisor counts sum to Σ_(d≤Q) floor(Q/d) and the
harmonic sum is bounded by grouping in powers of two.

For m disjoint subintervals of a launch interval of length L,
the difference between relative fraction count and relative
length is consequently at most

    (m+1) E_Q / (L Q²/8 − E_Q)

when the denominator is positive. Apply this to the finite
unions in section 4. For each fixed system the error tends to
zero with Q. Moreover L ≥ c√ε and m ≤ C ε^(−3k/2) with the
earlier choices fixed. The displayed bound therefore tends
to zero uniformly for Q ≥ ε^(−(3k+2)/2) as ε tends to zero.
This proves the rational version including the simultaneous
cutoff in section 1.

Finally choose k with u_k below half the desired tolerance,
then choose the parameters and sampling errors as above.
The resulting fixed launch arc has the stated high escape
share. For the escaping intervals the estimates give a common
finite upper time to their final outward crossing, since every
binding before the exit has a fixed positive lower bound for
the chosen system. This argument gives neither a bound uniform
in k nor a way of classifying every fraction in the complement.

## 7. Getting finite witnesses without knowing the mass thresholds

The existence proof also gives a terminating search for a system
meeting any prescribed finite list of the share targets in section 1
at a given rational tolerance. The search need only certify lower
shares to sufficiently small individual errors since the disjoint
targets sum to one. This concerns the finite share claims alone.
It cannot verify that the same tuple meets the infinite construction
of note 27.

Enumerate rational parameters of note 24 and finite lists of
disjoint closed rational subintervals in the launch band, labelled
by outcomes. Require strictly negative E. Bracket the full band
endpoints using [bracket_b_band](../b_launch.py). Certify the
initial inclusion, event order, strict transversality and safety
up to the required events by the finite interval search of note 24
section 8. For a return require a maximum and re-entry. For an
escape continue outward beyond the last passage to a strict witness
as follows.

Use the distance, outward speed and spin tests in
[note 15](15-b-excursion.md), sections on the distance threshold
and spin loss. I read those arguments. Choose rational W strictly
between zero and |E|, as close to |E| as necessary. Require strict
slack on the exterior radius, pair separation and spin safety
inequalities there, and p > 0 with p² > 4K/R. Use the current R
as that note's exterior threshold. This certifies an ascent forever
with positive limiting speed and safety thereafter.

Such witnesses exist on the escape pieces used above. In the
family here |E|/n is close to 1/2 and A/n in note 15 is close
to one, so its a = 2A/W can be taken above three while the
binary separation stays below two. The prograde pair spin
divided by n stays near one by the orbital chart of note 23.
The required floor divided by n is √(2Ad/n), below 1/10 for
d = 1/1000. The extra spin allowance divided by n tends to
zero as R tends to infinity since it is a constant times
R^(−3/2)(p√R + O(1)) and p stays bounded. The fixed radius
requirements eventually hold, and p has a positive limit.
Require these tests at a finite time, allowing different times
on different rational subintervals.

Strict witnesses persist in neighbourhoods. The finite unions
constructed in section 4 can be shrunk slightly, covered by
finitely many such neighbourhoods and subdivided, losing
arbitrarily little measure. Dovetail all proposed lists, band
bracket precisions and finite enclosure attempts. Strict
inequalities with enough slack therefore succeed, including
a comparison of total lengths with a rational upper bound on
the full band length.

Finally, for a positive rational lower length bound L and a
union of m intervals, [sampling_cutoff](../b_escape_law.py)
finds a power of two Q₀ satisfying

    8(m+1+η) bit_length(Q₀) < η L Q₀

for any rational sampling tolerance 0 < η < 1. The maximum of
bit_length(Q)/Q on each dyadic block is at its left endpoint,
and the successive maxima decrease weakly. Section 6 thus bounds
the sampling error by η for **every** Q ≥ Q₀. Allocate slack
for this error when testing the length shares.

This is a computability argument with no running time estimate.
Only the band and sampling arithmetic are implemented for this
search. No successful tuple from a trajectory search is claimed.
