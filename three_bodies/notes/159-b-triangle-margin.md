# 159. Clearance at the limiting pericentre costs initial shape

Here is a proposed planar strict-hit test with **no input height
condition**. Use the mass and binding band of
[note 80](80-b-triangle-spin.md) and its units. Let

    K = (1−δ) l²,        I = Σ bᵢⱼ rᵢⱼ²,
    A = Σ bᵢⱼ (rᵢⱼ²−I)²,

where l is the scaled spin and the rᵢⱼ are initial distances
in units of the floor. For unequal initial sides, keeping every
distance at least one for all forward time requires K ≤ 1 and

    δ − √(1−K) > √A / 5000.                                     (1)

This strengthens the open endpoint condition in note 80.
A second result is conditional on staying close to the rotating
triangles in the precise sense of section 1. Within that class,
checking the floor for **one full revolution of the common
direction** suffices for the whole future. At the same angle
one revolution later the shortest distance strictly increases
unless the shape error vanishes.

I read notes 80, [82](82-b-quarter-turn.md),
[85](85-b-shape-variance.md) and [158](158-b-triangle-refinement.md).
No outside paper is used. [Chemlean](../b_triangle_margin.chem.py)
checks scalar eccentricity identities after hand differentiation.
[The classifier](../b_high_binding.py) compares radical sums.
[The tests](../../tests/test_b_triangle_margin.py) cover individual
comparisons and launches. The estimates, dynamical interpretation
and joins are by hand.

## 1. A condition on the full motion

Use positive spin after reflection. Follow the decomposition
and notation of note 80,

    Q = Z ξ + w,        Z = r exp(iφ),
    a = exp(−iφ) w,     b = exp(−iφ) w′ − J a,      X = (a,b).

In this note primes are scaled physical time derivatives and J
is the positive quarter turn. The following condition on the
whole forward trajectory will suffice for the estimates,

    |r−1|, |X| ≤ 10⁻³⁰,      |r′| ≤ 10⁻¹²,     |φ′−1| ≤ 10⁻¹⁴.     (2)

Every survivor satisfies (2). Indeed note 80 section 1 gives
the common estimates including the radial speed by projection
of Q′−JQ, and |a| ≤ 1000δ. Section 3 there gives |X| ≤ 5|a|.

Conversely assume (2) without assuming the floor. The proof
of note 80 section 3 still gives, starting at any t ≥ 0,

    |X(t+s)| ≤ 2048 exp(−s/4) |X(t)|,     |X(t)| ≤ 5 |a(t)|,
    |P₊ X(t)| ≤ 10⁻⁵ |X(t)|.                                    (3)

Indeed (2) provides the bounded solution required there. The
linear coefficients altered by the scale r cost at most
100 |r−1|, the angular terms at most 2 |φ′−1|, and the quadratic
force error is bounded by 10⁵ |a|² since the gaps exceed .9.
Thus the 10⁻¹² perturbation bound in that section holds as well.

## 2. The shape cannot disappear during the first revolution

Let T be the matrix of the negative spectral plane, b = T a
on that plane. By note 80, ‖T‖ ≤ 2.25. Its eigenvalues are
−α ± iβ, with 1/2 < α ≤ 1/√2 and β > .8, by the characteristic
polynomial there. Since b−T a vanishes on the negative plane,
(3) and a′ = b − (φ′−1) J a give

    |a′−T a| ≤ (3.25 · 10⁻⁵ · 5 + 10⁻¹⁴) |a| < .0002 |a|

when a is nonzero, and zero error at zero.

We need the distortion of the stable evolution. Put
ρ = α²+β², so 1.16 < ρ ≤ 1.5 by note 80 section 2,
α² = (ρ−.5)/2 and β² = (ρ+.5)/2. In particular α > .574
and β² > .83. From the relation in note 80 section 3,

    T = −(α Id+J)(3Bₛ+ρ Id)/(2(1+α²)).

Its skew part is exactly −J since tr(Bₛ) = 1 and
3+2ρ = 4(1+α²). Write N = T + α Id = −J + S, where S is
symmetric with trace zero. Such S anticommutes with J and
squares to ‖S‖² Id. Thus N² = −β² Id gives ‖S‖ < .42.
The symmetric positive matrix JN = Id + JS is preserved as a
quadratic form by exp(t N), since Nᵀ JN + JN² = 0.
Its eigenvalues are between .58 and 1.42. Hence

    ‖exp(t T)‖ ≤ 1.57 exp(−α t)

for either sign of t, using 1.42/.58 < 1.57². Applying the
integral Gronwall inequality forwards and backwards, for s ≥ 0,

    |a(t+s)| ≤ 1.57 exp((−α+.0004)s) |a(t)|,
    |a(t)| ≤ 1.57 exp((α+.0004)s) |a(t+s)|.

One full revolution takes s between 6.28 and 6.3 by (2).
For nonzero shape we obtain

    |a(t+s)| < .045 |a(t)|,      |a(t)| < 160 |a(t+s)|.           (4)

The second estimate applies at intermediate times as well.
For the numerical comparisons use exp(.57 · 6.28) > 35
by summing through degree ten and (.71+.001) · 6.3 < 4.5
with exp(4.5) < 100 by exp(1) < 2.72.

## 3. Compare the radius at the actual common angle

The common acceleration satisfies

    Z″ = −Z/r³ + F,         |F| ≤ 10⁵ |a|²

by the orthogonal projection in note 80. Write n = Z/r and
L = Z × Z′. With Z = (x,y), Z′ = (u,v), form the eccentricity
vector

    e = (v L,−u L) − n.

Then

    1 + e·n = L²/r,       |e|² = 1 + (|Z′|²−2/r)L²,
    L′ = Z × F,            e′ = −L J F − L′ J Z′.

The scalar checks use an indeterminate inverse radius and leave
multiples of w²r²−1 to cancel, with w here the inverse radius. In (2), |Z′|, |L|, r are
less than two. Thus |L′| ≤ 2 |F| and |e′| ≤ 6 |F|.
From (3) the integral of |a|² from t to infinity is at most
2 · 2048² |X(t)|². Consequently both quantities converge and

    |L(t)−L∞|, |e(t)−e∞| ≤ 10¹³ |X(t)|².

The limits satisfy L∞ = l, |e∞|² = 1−K by decay and the
energy and spin identities of note 80 section 4. In particular
K ≤ 1. The initial bounds (2) at every time imply |e| < .01
by the component formula using r′ and r φ′. The same holds
with a weak inequality at the limit. Since both denominators
are at least .99,

    |r(t) − l²/(1+e∞·n(t))| ≤ 10¹⁵ |X(t)|².                       (5)

The minimum of this comparison radius is

    R = l²/(1+|e∞|) = (1−|e∞|)/(1−δ).

It is attained at some actual common angle by time 6.3, also
when e∞ vanishes. No division by the eccentricity appears
in the error bound.

## 4. The shortest side

The three linear side changes cᵢⱼ of note 80 section 4 have
weighted mean zero and weighted second moment ⟨a,Bₛ a⟩.
This lies between .18 |a|² and .82 |a|² since the eigenvalues
sum to one and their product is at least .15 > .18 · .82.
Put u = −min cᵢⱼ and v = max cᵢⱼ. The weight at the maximum
is at least .1 so v ≤ 9u. Averaging (cᵢⱼ+u)(v−cᵢⱼ) ≥ 0
bounds the second moment by uv ≤ 9u². Thus u ≥ .14 |a|.
Also u ≤ 2.72 |a|. Indeed if the minimum has weight p ≥ .1
then the second moment is at least

    p u² + (p u)²/(1−p) ≥ u²/9

by the mean constraint and Cauchy–Schwarz. Each length differs
from r + cᵢⱼ by at most 20 |a|² by comparing squares, since the
pair displacement has norm at most √10 |a| and r + cᵢⱼ > .9.

At any time t write Rₜ for the comparison radius in (5) and
mₜ for the shortest side. By (3) and (5),

    Rₜ − 2.73 |a(t)| ≤ mₜ ≤ Rₜ − .139 |a(t)|.

Indeed the error (20 + 25 · 10¹⁵) |a|² is at most .001 |a|
by (2). At the same angle one revolution later Rₜ is unchanged,
and (4) bounds the new deficit by 2.73 · .045 |a(t)|.
This is less than .139 |a(t)| for nonzero shape. The minimum
therefore increases at each fixed angle. Checking one full
revolution suffices under (2). If a vanishes once, (3) and
uniqueness give a common Kepler motion and the conclusion
still holds with equality of corresponding distances.

At an angle attaining the minimum R of the comparison radius
during that first revolution, the floor requires

    R−1 ≥ .139 |a(t)| > (.139/160) |a(0)|

for nonzero shape. The initial squared lengths after removal
of their mean have weighted norm √A ≤ 3 |a(0)| by the expansion
in note 85 section 3, also directly by 2r times the linear
changes and an error of norm ≤ 10 |a|². Multiplication by
1−δ proves (1).

## 5. Exact comparisons

For a planar input with unequal sides the program has already
checked K ≤ 1. For the new test compare

    U = δ − √A/5000

with zero and then U² + K − 1 with zero. A nonpositive result
at either comparison proves a strict hit. All terms are sums
of rational multiples of square roots of rationals, including
the products from squaring. The test applies also to planar
motion supplied in three coordinates when all centred positions
and velocities are perpendicular to the nonzero spin.

Use the two shapes c = 1 and c = −1/2 of note 158 section 5,
now taking b = 999999/1000000 in both. The earlier conditions
leave both undecided. Inequality (1) fails, giving strict hits.
This test does not require trajectory integration. Condition
(2) itself is an all-time requirement and is not inferred
from a finite interval.
