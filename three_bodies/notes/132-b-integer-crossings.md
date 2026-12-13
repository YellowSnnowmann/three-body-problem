# 132. What unbounded returns require at integer radii

Here is a necessary condition on **actual later crossings**.
It uses no rationality assumption on the crossing times or
states. It restricts how closely some of those states can
approach algebraic data of small height. It does not show
the orbit ever makes such an approximation.

Take planar motion, G = 1, positive rational masses, negative
algebraic energy E in the centre frame, algebraic signed
angular momentum L and a positive distance floor respected
for all future time. These hypotheses on the integrals hold
for the rational initial data of Leaf B. Use the visits of
[note 41](41-b-matched-limits.md). Fix the nearest pair
during one visit and suppose its two masses are unequal.
Write q,u for the inner relative position and velocity,
Y,V for the outer relative position and velocity, R = |Y|.
Let M be the peak radius on a returning visit. For a final
zero-speed departure put M = ∞. Omit positive-speed escapes.

At an integer radius R use axes e = Y/R and its positive
quarter turn Je. Record only the four numbers

    X = (q·e, q·Je, u·e, u·Je).                                  (1)

For fixed η > 0, H > 0 and positive integer D, there are
constants C > 1 and R₀ with the following property on both
halves of returning visits, and on zero-speed departures.
If

    R ≥ R₀,             M ≥ R^C,
    |u × (q × u)/m − q/|q|| ≥ η,                                  (2)

then X has distance **greater** than R^(−C) in maximum norm
from every real algebraic four-tuple of entry degrees ≤ D
and heights ≤ R^H. Here m is the sum of the inner masses.
Height is the largest absolute coefficient of the primitive
minimal polynomial over the integers. For rational numbers
this is the ordinary fraction height.

In particular on a parabolic departure with a noncircular
limiting binary, for any fixed degree bound the heights of
exact algebraic records, if any, eventually exceed every
fixed power of R. There is a similar obstruction on a whole
interval of integer radii on long returning visits, as given
below. This conclusion is conditional on the proposed
first-leg results.

I read notes [15](15-b-excursion.md), 41,
[108](108-b-tail-work.md), [122](122-b-eccentric-clock.md),
[125](125-b-exterior-descent.md), [126](126-b-four-derivatives.md)
and [131](131-b-clock-certificates.md). No external source
is used here. The estimates, reconstruction, arithmetic
argument and joins to later crossings are by hand.

## 1. The velocity and spin conditions

It suffices to use the outward half by reversing time and
negating L for the other half. Both choices have the same
height bounds. Write K for total mass, v = R′, n,f for the
two reduced masses, c for the third mass. Throughout a visit
the binary stays in a fixed compact set with |q| bounded away
from zero, and |Y × V| is bounded by a fixed constant. By
note 41 in the present units,

    R″ = −K/R² + O(R⁻³),
    v² = 2K(1/R−1/M) + O(R⁻²).                                   (3)

For the second line integrate the first in radius using
d(v²)/dR = 2R″ and the terminal zero speed. Thus when
M ≥ R² the radial variable w = √R v tends uniformly to
√(2K), and √R times the transverse velocity tends to zero.

Moreover the inner spin is bounded away from zero on such
crossings for all sufficiently large R. Otherwise take a
sequence of them with R tending to infinity and spin
tending to zero. Take limits of the compact inner data.
On each bounded future time interval the tidal acceleration
tends uniformly to zero because all velocities are bounded
and the outer position starts arbitrarily far away. The
limiting Kepler solution therefore respects the floor and
remains bounded for all future time by continuous dependence
as in note 108. Zero spin forces the distance to have second
derivative −m/|q|² bounded above by a negative constant,
a contradiction. For reversed visits the necessary physical
past intervals exist since those crossings recede arbitrarily
far from the initial time by the velocity bound.

We can now use a smaller fixed positive rational floor in
the comparison theorem. This only asks that theorem to
control the trip to the turn or fast test. The original
floor is respected by hypothesis. In normalized units
λ = −2E/n is fixed and positive, so there is strict spin
slack for the smaller floor. Also the normalized A of
note 122 tends to m by the energy relation and (3).
In those units m times the inner
eccentricity vector is

    (A−m) q/|q| − C₀,       C₀ = (1−u²)q/2 + (q·u)u,

where q,u in this display are normalized. This follows by
expanding the vector product, and eccentricity itself is
unchanged by normalization. By direct squaring,

    |C₀|² = (|q|−A)²+(q·u)².

Hence the eccentricity requirement in (2) gives uniform
slack in the planar condition of note 126.

## 2. Recover the missing velocity

Use the axes of (1), Y = (R,0) and R an exact integer.
Recover V₂ from the signed angular momentum and then V₁
from energy, with positive sign on this half of the visit,

    V₂ = (L−n q × u)/(f R),
    V₁² = (2/f) [E − n (|u|²/2−m/|q|)
                  + c Σᵢ mᵢ/|Y+bᵢq|] − V₂²,

where b₁ = m₂/m, b₂ = −m₁/m and q × u in the first line
is the signed planar determinant. The expressions apart
from the final square root have uniformly bounded first
derivatives in (1) near the compact family for large R.
By (3) the true radicand is at least K/R eventually.
Consequently an error at most R^(−C) in (1), with C ≥ 3,
yields a positive radicand and error O(R^(1−C)) in the
scaled velocity √R V. The earlier strict domain and spin
margins persist on all these reconstructed data. The
normalized radius is exactly λ R for both.

When (1) is replaced by the proposed algebraic approximation,
all reconstructed coordinates obey the arithmetic lower
bound of note 125 section 1 with constants independent of C.
Indeed their total field degree is bounded by a constant
depending on D and the fixed integrals. Each input component
has conjugates bounded by 1+R^H by the polynomial root bound,
and becomes an algebraic integer on multiplication by its
leading coefficient of size at most R^H. The fixed arithmetic
operations, square roots and reciprocals in the reconstruction
and normalized lift preserve polynomial conjugate bounds and
polynomial clearing denominators. For an inverse take a norm
of a cleared nonzero algebraic integer. For a square root
multiply by the same clearing denominator as for the radicand.
Clearing and taking a norm for any rational polynomial of
degree l therefore gives the required nonzero lower bound
R^(−O(l)), eventually for each fixed polynomial.

The proof of note 125 uses exactly this lower bound and the
polynomial identities, so applies to all the reconstructed
data with the planar improvement of note 126. The common
bound on the degrees and heights matters here. Applying the
result separately to each number field with its own constants
would not suffice.

## 3. Compare at the same physical section

By note 131 section 2 there are a fixed clock order p and
a constant c₀ > 0 for which all the reconstructed states
satisfy

    |J_p| > 2 error_p,           error_p ≥ c₀ R^(−(p−2)/2)

for sufficiently large R. Use the order from the original
descent with twice the drift allowance. At this order J_p
is polynomial in the bounded normalized variables including
the scaled velocity. Its difference from the true value is
O_p(R^(1−C)). The exact error bound of note 122 is identical
for the two states since the masses, energy, comparison floor
and radius agree. Choose C > p+3. The true comparison then
has gap at least half c₀ R^(−(p−2)/2). It must either escape
with speed to spare or turn at physical radius at most

    12 K R^((p−2)/2) / (λ c₀)

by note 131 section 1. Both contradict (2) on these visits.
This proves the claim.

## 4. Consequence for the sequence of visits

Suppose returning visits have peaks M tending to infinity
with the same unequal pair. Pass to a subsequence with
limiting binary eccentricity vector at the peaks. If this
limit is nonzero, choose η below half its magnitude.
By note 41 section 2 the vector on either half above
radius R differs from its peak value by O(R^(−3/2)).
After increasing R₀, the exclusion therefore holds at
**every integer radius** in

    R₀ ≤ R ≤ M^(1/C)

on both halves of every sufficiently late selected visit.
On a parabolic end the same estimate uses the limit at
infinity. This proves the stated consequence there too.

Thus even one sufficiently accurate record in that interval
would be incompatible with such a peak. The argument gives
no guarantee of records of this quality. A rational start
alone gives no such guarantee, and a circular limiting
binary is still possible.
