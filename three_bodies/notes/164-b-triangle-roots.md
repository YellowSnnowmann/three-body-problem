# 164. Excluding rational velocities on an entire level

Here are two levels with unequal masses, each specified by
a rational start. A level fixes the positions, centre energy
and signed angular momentum. On each there are exactly two
real relative velocities keeping all distances above the
floor forever. On the second level **each component** of the
velocity of body 1 relative to body 0 at either survivor
lies outside all rational numbers of denominator at most
10⁹³. This holds with no bound at all on the other entries.
The level includes at least 10²² distinct rational launches
within the denominator bound, all of which have strict hits.

The first level is that of [note 163](163-b-triangle-fibre.md).
For it we check the exclusion through 10⁶⁰. Both results
use the mass and binding band of [note 133](133-b-shape-lines.md).
They leave the possibility of larger rational denominators.

I read notes 133, [161](161-b-triangle-series.md),
[162](162-b-triangle-lifetime.md) and 163. No outside source
is used. The branch argument, error estimates, Farey argument
and family count are by hand. The [exact tests](../../tests/test_b_triangle_roots.py)
check the launch bounds and the gap certificates for both
levels. They also check three individual reflections.

## 1. Enclosing both velocities

Use the scaled coordinates of note 163. Given a rational
start passing the initial screen of note 158, determine the
fixed positions, squared speed and spin from its relative
entries. [The invariant calculation](../b_triangle_level.py)
uses the weighted pair product, reflects to positive spin,
and leaves the square root of the speed scale squared to
the interval calculation. The given velocity need not be
one of the survivors. All velocities on its level have the
same binding parameter.

Try two rational radial speed intervals inside |u| ≤ 10⁻³⁰,

    [−outer,−inner],      [inner,outer],       0 < inner < outer.

The [branch calculation](../b_triangle_roots.py) requires
opposite strict signs at the endpoints of each interval for

    f(u) = k(u) − squared speed,

using k of note 163. Failure to certify both returns `None`.
Success gives one root in each, and no other possible
surviving velocity, by strict convexity. This does not by
itself check clearance of the two candidates.

For clarity, k is evaluated as follows. Enclose the common
angular momentum h* initially by ℓ ± 20 |w|² as in
note 163. Given enclosures of u and h*, evaluate p by
the graph series at

    X = h*²/r−1,    Y = h* u,     w,

including the tail in note 161 equation (1). Recompute h*
by the spin equation (2) of note 163 using this enclosure
of p. Each step preserves inclusion. After n+1 steps for
series order n, take v = h*/r and evaluate

    k = u²+v² + |(u+i v)w + v p|².

The last h* and p enclosures may come from successive steps
since each contains the true value. The finite iteration
requires no assumption about the rounding error of a limit.

The derivative on [l,b] lies in

    [2l,2b] + [−e,e],     e = 2 · 10¹⁹ |w|²,

by the Cauchy estimate of note 163 section 4. For an interval
not containing zero in this derivative range, take midpoint
m of [l,b] and intersect [l,b] with

    m − f(m) / ([2l,2b] + [−e,e]).

The mean value theorem keeps the root in the intersection.
Ten iterations suffice for the examples below. None of these
steps needs exact equality or a comparison of two nearly
equal unknown real numbers.

To return to the original axes let Q be the scaled, reflected
first side 10 and η₁ its shape axis entry. With complex
multiplication the common unit direction is

    z = (Q/r)/(1+η₁ w).

The first relative velocity in scaled axes is
(u+i v)Q/r + v z η₁ p. Undo the reflection and speed scale.
The program returns the two component intervals for each
branch. For the first example, at order three, the signs
separate with inner = .09 A, outer = .11 A, A = 10⁻⁴¹.
The denominators through 10⁶⁰ are excluded in all four
component intervals by section 2.

## 2. A certificate that one component excludes a denominator range

For a component interval [l,b] and positive integer B, find

    a/q < l ≤ b < c/s,        cq−as = 1,
    1 ≤ q,s ≤ B,              q+s > B.

Then every rational m/n in the interval with n positive
has n ≥ q+s, since

    n = q(cn−ms) + s(mq−an)

and both parentheses are positive integers.
[The gap routine](../b_triangle_rational.py) takes a nearest
fraction of denominator at most B to the midpoint. If it
lies inside, no exclusion is possible. Otherwise it tries
the neighbour toward the interval, using the determinant
equation modulo the first denominator and taking the largest
allowed second denominator. It verifies all displayed
conditions before returning a certificate. Soundness thus
does not depend on the midpoint search.

## 3. A level given by short fractions

Keep A = 10⁻⁴¹, take masses 1,2,3, G = 1/6 and floor one.
Let N = 10⁴⁶, let T(x) = floor(N x)/N and put

    z = floor(√(3 N²))/(2N),         b = 1−A/2.

Body zero is at rest at the origin. The other two rows of
positions and velocities are

    Q₁ = (1+A, 0),                  V₁ = (A/10, b),
    Q₂ = ((1+A)/2, T((1+A)z)),      V₂ = (T(A/20−b z), T(b/2+A z/10)).

The test checks the initial screen and the bounds

    |X| < .001 A,     |h²−1−A| < .001 A,
    |w| < .001 A,     |p| < .001 A.

The branch calculation at order five certifies both roots
using the same brackets as in section 1. For either root
|h*−h| ≤ 20 |w|² + |h| (|w|²+|w| |p|) by the spin formula.
Thus |h*²−1−A| < .002 A, |X*| < .002 A and |Y*| < .12 A.
Both real velocities satisfy note 162 with zero error.
Each of the four unscaled component intervals has width
below 10⁻¹⁸⁶ and passes the certificate in section 2 with
B = 10⁹³. The widths alone would not suffice.

## 4. Many rational launches with these invariants

Use four relative entries in order 10,20 and the pair mass
product multiplied by 11, so the weights are 2,3,6.
Set

    U = (3,0,2,0),          W = (0,3,0,10),         L = U+t W.

Both U and W are perpendicular to JQ, as one sees by
substitution using Q₁ horizontal and Q₂ at half its first
coordinate. They are perpendicular to each other, with
squared norms 36 and 612. Reflect the given relative
velocity V by

    V − 2 ⟨V,L⟩ L/(36+612t²).

This keeps energy and spin. As t runs from zero through
10²² in integer steps the directions are distinct. At most
one can give zero displacement, since ⟨V,U⟩ = 12 A/10
is nonzero. Every nonzero displacement specifies its line,
so we get at least 10²² different velocities. Each entry
has denominator at most

    10⁴⁶ (36+612 · 10⁴⁴) < 10⁹³.

All therefore violate the weak floor at some finite forward
time. The argument covers simultaneous changes of both
relative velocities and does not rely on a fixed future
ordering of the three sides.

## 5. A common time bound for the second level

In fact every velocity excluded in section 3 gives a strict
hit **before scaled time 520**. Here are details connecting
the denominator gap with time. Let V₀ be the launch of
section 3 and V any velocity on that level. In the mass
metric put j = JQ and R = V−ℓ j/|j|². The test checks

    |R|² = |V|² − ℓ²/|j|² < (.11 A)².

This number is fixed on the whole level. Hence |V−V₀| < .22 A.
For the radial speed |u| < .11 A since j has no common
radial component. Project the difference onto the common
transverse axis to get |h−h₀| < .23 A, so h is positive.
Since |ℓ|/|j|² < 2 and the shape component of j has norm
r |w|, the shape speed is less than .113 A. By (1) of
note 163 this gives |p| < .12 A. In particular

    |ℓ−h| ≤ |h| (|w|²+|w| |p|) < .001 A²

and likewise for h₀. Thus for a = h²−1 we have
.998 A < a < 1.002 A, |X| < .002 A and |Y| < .12 A.
The graph has norm at most 10 |w| here. All these launches
satisfy note 162 equation (1), with D = |p−g| ≤ .13 A.

For the lower bound D > 10⁻¹⁹¹ it suffices to consider
D < .01 A. The distance from V to V*(u) of note 163 is
at most 4 D. Both have the same spin. Subtract their common
projection onto j before comparing squared norms to obtain

    |k(u)−|V|²| ≤ 4 D (2 · .11 A + 4 D) < 2 A D

when D > 0, with equality to zero for D = 0.
Write u₋,u₊ for the two roots. By k″ ≥ 1,

    |k(u)−|V|²| ≥ |(u−u₋)(u−u₊)|/2.

Indeed subtract the quadratic on the right before taking
absolute values. The resulting convex function vanishes
at both roots and lies below zero between and above zero
outside. At least one root is at distance ≥ .09 A from u.
Consequently u is within 45 D of the other root. Using
|V*′| ≤ 2, the distance of V from a survivor is at most
4 D + 90 D.

The gap tests in section 3 also check that both Farey
endpoints are more than 10⁻¹⁸⁸ from the whole component
interval in every case. If either component is rational of
denominator at most 10⁹³, the mass distance from each
survivor is therefore greater than √.1 times 10⁻¹⁸⁸.
This proves the claimed lower bound on D, including
exclusion of D = 0.

Finally α−2 · 10²¹ a > .68 for these masses by squaring.
The upper estimate (2) of note 162 gives

    τ ≤ 1.001 log(162 · 10¹⁵⁰)/.68 < 520.

The last comparison uses the rational log bound in the test.
No separate orbit integration for each reflection is needed.

## 6. The entire reflection circle

For the reflections in section 4 we can drop the denominator
bound completely. Even for **real** t, including the limiting
line W, a strict hit occurs before scaled time 43.

Let (x,y) be the change in the first relative velocity from
the given start. The full change is (x U + y W)/3. For this
plane of changes, conservation of kinetic energy gives

    E(x,y) = 36 x² + 612 y² + 6 c x + 6 d y = 0,

where c = 12 V₁ₓ, d = 72 V₂ᵧ − 36 V₁ᵧ are the products
of V with U,W in section 4. The test checks |c|+|d| < 8 A.
Using even the order-three intervals at the two survivors
gives E(x,y) > 7 · 10⁻⁵ A² at both.

The first relative velocity of any point on the level
differs from the given one by at most .22 A / √(2/11)
in norm, below .52 A. The gradient norm of E on that ball
is below 1000 A. Hence every point of the circle has first
relative velocity at distance greater than 7 · 10⁻⁸ A
from each survivor, and mass distance greater than 2 · 10⁻⁸ A.
Section 5 gives D > 10⁻¹⁰ A. The time bound follows from
1.001 log(162 · 10¹⁰)/.68 < 43, checked in the test.
This covers the full circle because every point on the
level with displacement in the indicated plane is either
the given velocity or its reflection in the direction of
that displacement.
