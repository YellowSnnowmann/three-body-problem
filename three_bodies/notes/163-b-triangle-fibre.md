# 163. At most two velocities with the same energy and spin

Fix planar relative positions, centre energy and signed angular
momentum. Use the masses and binding band of
[note 133](133-b-shape-lines.md). There are **at most two**
relative velocities keeping every distance above the weak floor
for all future time. No height bound is required. Both solutions
can occur for real velocities, even with positions and invariant
values taken from one asymmetric rational start.

At any denominator bound on rational velocities, a finite order
of the [graph test](../b_triangle_graph.py) leaves at most two
undecided. We give an explicit order. This differs from the
plane of [note 83](83-b-velocity-uniqueness.md), where the
initial rate of expansion is fixed instead of the energy.

I read notes 83, 133, [158](158-b-triangle-refinement.md),
[160](160-b-triangle-graph.md), [161](161-b-triangle-series.md)
and [162](162-b-triangle-lifetime.md). No external source is
used. The analytic estimates, geometry and joins to the
calculations are by hand. [Chemlean](../b_triangle_fibre.chem.py)
checks two scalar reflection identities with denominators
cleared. The Python checks are linked below.

## 1. A curve at fixed angular momentum

Reflect to positive total spin ℓ and use scaled units. A zero
spin or collinear launch is already excluded. Follow note 161.
Suppress the fixed common angle by rotation. The velocity V
in the two orthonormal complex directions ξ,η and its spin
are given by

    V = (u+i h/r)(ξ+η w) + (h/r) η p,
    ℓ = h (1+|w|²+w×p),                                        (1)

where u is radial speed and × is the planar determinant.
Indeed take the mass inner product with the quarter turn
of the position. Fixing energy fixes the squared mass norm
of V since positions are fixed.

In what follows the quantities

    |r−1|, |w|, |h−1|, |u|, |p|, |ℓ−1|

are each below 10⁻³⁰. This holds for every survivor by
note 160 and (1). It also holds after the initial rational
screen of note 158. Indeed after rotation, position and
velocity are within 2 · 10⁴ H of ξ and iξ, respectively,
where H < 2 · 10⁻⁴⁰. Project and use the formulas of note 161.

For given u solve the spin equation on the graph by

    P(h,u) = g(h²/r−1,h u,w),
    h = ℓ/(1+|w|²+w×P(h,u)).                                   (2)

In the complex discs |h−1|, |u| ≤ 10⁻¹⁶, the common argument
has norm below 4 · 10⁻¹⁶. By note 161 or the same shape
factor applied to g on the ball of radius 10⁻¹⁵,

    |P| ≤ 10 |w|,       |∂h P| ≤ 10¹⁸ |w|.

For the derivative enlarge the h disc by 10⁻¹⁶ and apply
Cauchy's estimate. In complexification the real vector w
stays fixed and the determinant is bilinear. The right side
of (2) differs from ℓ by at most 20 |w|² and has derivative
of norm below 1/2 in h. Iteration thus gives a unique
holomorphic h*(u), real on the real interval. Write V*(u)
for (1) with h*, P(h*,u) and k(u) for its squared mass norm,
extended by bilinearity.

## 2. Strict convexity

Throughout the u disc we have

    |V*(u)−(u+iℓ/r)ξ| ≤ 30 |w|,
    |k(u)−u²−ℓ²/r²| ≤ 1000 |w|².

For the second bound use orthogonality. The shape component
has norm at most 15 |w| and |h*−ℓ| ≤ 20 |w|². There is
no first order cross term. On |u| ≤ 10⁻³⁰ Cauchy's estimate
with radius 5 · 10⁻¹⁷ gives

    |V*′(u)| ≤ 2,          |k″(u)−2| < 1.                       (3)

Thus any fixed squared speed cuts this curve at most twice.
Every survivor is on the curve by note 160 and uniqueness in
(2). This proves the first assertion.

A velocity V in the launch bounds of section 1 with graph
error D = |p−P(h,u)| also satisfies

    |h−h*(u)| ≤ 4 |w| D,       |V−V*(u)| ≤ 4 D,
    | |V|²−k(u) | ≤ 16 D.                                      (4)

Indeed substitution into the fixed point formula costs at
most 2 |w| D, and summing the contraction gives the first
bound. Then |p−P(h*,u)| ≤ 2 D by the derivative estimate.
Substitute in (1) and use both speeds below two.

## 3. A finite order for rational data

Suppose each of the four unscaled relative velocity entries
from body zero has denominator at most B. Put

    s² = min(1, floor/(G M B⁴)),         ε = s²/10⁶.

Distinct rational velocities have scaled mass distance at
least √.1 s by the pair weights. If three such velocities
with the same invariants pass the initial screen and have
D ≤ ε, their u entries differ pairwise by more than .1 s
by (3) and (4). Order them u₁ < u₂ < u₃. At u₂ the chord of
k between the outer two lies above k by at least

    (u₂−u₁)(u₃−u₂)/2 > .005 s²

by convexity of k(u)−u²/2. But each value differs by at
most 16 ε from the same squared speed, an impossibility.

[The order calculation](../b_triangle_separation.py) takes
the first positive n with 3 · 10^(−25−5n) < ε.
Indeed in note 161 the shape bound is at most 10⁻²⁰
and the ratio at most 10⁻⁵. Each returned interval has
width at most three times the tail bound (1) there. If both
contain zero, the error norm is at most √2 times that width,
below 3 · 10^(−25−5n). Thus at most two rational velocities
can pass at that order. This is a sufficient order. Large
orders may be expensive for the interval linear solves.

## 4. Attaining two on one asymmetric level

Take the m = 3 rational rows of note 162 with nonzero
radial speed, masses 1,2,3 and A = 10⁻⁴¹. Keep their
positions, energy and angular momentum. Denote the given
speed vector by V₀ and radial component by u₀.
[The launch check](../../tests/test_b_triangle_candidates.py)
gives

    |h₀²−1−A| < .001 A,   |X₀| < .001 A,
    .099 A < u₀ < .101 A,    |w| < .051 A,    D₀ < 2 A³.

The graph check also verifies the mass and binding band.
Equation (4) gives |k(u₀)−|V₀|²| ≤ 32 A³. On |u| ≤ .12 A
the derivative of k(u)−u² is bounded by
2 · 10¹⁹ |w|² by the disc estimate in section 2.
Its variation here is below .0001 A². Hence k is below
|V₀|² at both ±.09 A and above it at both ±.11 A.
There are exactly two roots, one on each side of zero.

Both give survivors. Indeed |h*−h₀| ≤ 40 |w|² + 4 |w| D₀
using the uniform bound about ℓ and (4). Thus
|h*²−1−A| < .002 A, |X| < .002 A and |Y| < .12 A.
The hypotheses of note 162 hold with zero error. This proves
strict clearance at every time for each of the two **real**
velocities. The rational launch used to specify this level
itself has nonzero error.

## 5. Arbitrarily late hits on that same level

Here the speed sphere and spin hyperplane in the four real
velocity coordinates have rational coefficients. Their
intersection is a two-sphere in the mass metric. To see it
directly, write j = JQ for the fixed positions turned through
a right angle, and decompose V₀ = l j + R orthogonally.
Then l = ℓ/|j|² is fixed. The solutions are l j plus the
sphere of radius |R| in the three-space perpendicular to j.
The radius is positive since we already found two solutions.

Reflect V₀ across a hyperplane normal to any nonzero vector
L perpendicular to j. This preserves the two invariants.
Rational choices of L give rational velocities since the
mass product uses only rational weights. They are dense on
the sphere. Indeed any other point is obtained by taking L
to be its difference from V₀. Approximate L by rational
vectors and project off j. The projection has rational
coefficients and reflection varies continuously away from
the zero normal.

In a neighbourhood on this sphere of each of the two
survivors, the strict launch inequalities in note 162 persist.
Every other point there except the two roots has positive
D by section 2. Thus there are rational velocities at the
**same positions, energy and spin** giving strict violations
arbitrarily late, by the lower bound in note 162. This
conclusion does not require either root to be rational.

For a size estimate take either survivor W. The direction
W−V₀ is nonzero by note 162. Round it to a grid of step
1/N before projecting off j. To avoid returning exactly W,
also try adding each of the four coordinate vectors divided
by N before projection. For large N the projected directions
are nonzero and cannot all be parallel since their differences
span the three-space. At least one reflection differs from W.
All five velocities are within O(1/N) of W, so D = O(1/N)
by smoothness. Their rational heights are O(N²) since the
direction enters through quotients of quadratic forms with
fixed rational coefficients. One therefore gets rational
hits delayed by at least a positive constant times log N
with those heights. All constants here may depend on the
one fixed launch. Equivalently one can search rational
directions and certify a requested delay by the two-sided
time estimate. D positive and sufficiently small is an open
condition detected eventually by the converging enclosures.

## 6. Two exact rational examples

[The reflection test](../../tests/test_b_triangle_fibre.py)
uses L = D₁ + 20 R, with D₁ the projection of the first
coordinate vector off both j and R. Put d₁ = |D₁|²,
r₁ = |R|². For L = D₁+tR the reflected velocity is

    l j + ((d₁−t²r₁) R − 2t r₁ D₁)/(d₁+t²r₁).

The squared distance from the original is
4t²r₁²/(d₁+t²r₁). The scalar identities are the two
checks in the chemlean file. The Python test reconstructs
the three velocities keeping the centre velocity fixed.
It checks the positions, kinetic energy, centre velocity
and spin by exact comparison. The first violation times
satisfy

    268 < τ_original < 284,       129 < τ_reflected < 145.

The velocities at the two real roots in section 4 have
neither of these finite times. The test does not determine
whether they have rational entries.
