# 86. A rational obstruction to the required rate of shape change

Keep the mass and binding range of [note 80](80-b-triangle-spin.md).
Take positive rational masses and rational positions and
velocities **in two coordinates**.
For every such survivor there is a computable **nonzero rational**
F built out of the masses and position and velocity ratios with

    0 < |F| ≤ 10³² δ.                                             (1)

The ratios require no gravity constant or distance floor.
In particular the denominator of F in lowest terms has
to be at least 10⁻³²/δ. Section 4 gives a height test on
the ratios themselves. This leaves high denominators open.

I read notes 79 to [85](85-b-shape-variance.md).
No outside source is used. The dynamical error, rational
metric, conjugation and joins to the comparison in
[b_high_binding](../b_high_binding.py) are by hand.
The code uses the rational expression for F directly.

## 1. The rational metric of the squared gaps

Use the weighted mean-zero plane of triples in note 85,
with its weighted dot product denoted by a dot. Write
L for the shape-to-gap map Lₛ there. In this note B is
L Lᵀ on that plane, with adjoints in the respective
metrics. Its rational formula is simple. Index a pair
by the mass m it omits. If y is a triple, then

    (B y)ₘ = [(M−m)yₘ + (m/2) Σ_{j≠m} yⱼ] / M.                   (2)

Here the indices refer to bodies even when masses agree.
Indeed extend the shape functional b ↦ Δξ · Δb to
all planar centre configurations. Its adjoint on mean-zero
triples already takes values in shape since dilation maps
to constants and rotation to zero. The diagonal entries
of the extended product are (M−m)/M. For two pairs
sharing body i the inner product of the difference
functionals is P/(2 M mᵢ), as in note 80. Multiply
by the column weight to get m/(2M) in that row.

Set x = 3P/(4M²), ρ = 3√x, α² = (ρ−1/2)/2, α > 0.
On the mean-zero plane tr B = 1, det B = x. Thus

    [y,z] = y · B⁻¹ z = y · (Id−B) z / x

is a rational metric making L an isometry from shape.
Denote its norm by | |₀. In coordinates using the first
two entries of a triple the determinant of the weighted
dot product is b₁ b₂/b₃, by eliminating the last entry
with the mean-zero constraint. For pairs 12,13,23 this
is m₁²/P. The determinant of the new metric is therefore

    (2 M m₁/P)² / 3.                                              (3)

In particular a unit quarter turn for this metric cannot
take a nonzero rational vector to a rational vector. More
precisely, the squared area of any two rational vectors
is a rational square divided by three. This rules out
a nonzero rational value for the area itself.

## 2. An error proportional to δ

Use the scaled g,k of note 85 section 3. Put ω equal
to the magnitude of the angular momentum divided by
the second moment, in the same units. Let κ = k/ω.
Both g and κ are rational. Indeed the physical angular
frequency is |Σ mᵢ qᵢ × vᵢ| / Σ mᵢ |qᵢ|² in centre
coordinates, a rational number in two dimensions.
Divide the mean-removed physical dot products by this
frequency and by d² to get κ. Similarly divide the
mean-removed squared distances by d² to get g.
The common division by d² cancels in the final ratios.

Assume survival. Choose axes so the planar spin is
positive. Put R = L J L⁻¹, a quarter turn for [ , ].
We claim that κ is nonzero and

    |(3B+ρ Id)g + 4(α Id−R)κ|₀ ≤ 10²⁰ δ |κ|₀.                    (4)

Here are quantitative details improving the constant
error in note 85 to one tending to zero with δ.
By note 80, 1−δ² ≤ K ≤ 1. In the spin identity of
note 81, A ≤ (50δ)². Thus |ω−1| ≤ 10δ by the bounds on
K and I. More precisely (2) of note 81 gives
|Q′−ω JQ|² ≤ (δ²+A)/((1−δ) I) ≤ (51δ)², hence
|Q′−JQ| ≤ 100δ. In the planar decomposition of note 80
this gives |u|, |v−1|, |φ′−1| ≤ 500δ with u,v as in
note 83. Also |a| ≤ 1000δ and |r−1| ≤ 10δ.

With X = (a,c) as in note 83 the shape remainder after
linearization at the rotating equilateral configuration
is at most 10⁹ δ |X|. Indeed the force remainder in
note 80 is at most 10⁵ |a|², the change of the linear
coefficient costs at most 200δ |a| by the r⁻³ factor,
and the rotation errors cost at most 500δ |X|.
For H = c−Ta the nonlinear term therefore has norm
at most 4·10⁹ δ |X|. By note 80 section 3 we have

    |X(t)| ≤ 2048 exp(−t/4) · 5 |a(0)|.

Integrate H backwards with the kernel of note 83 to get
|c−Ta| ≤ 10¹⁶ δ |a| at zero. In particular |c| ≥ .25 |a|
by note 80 section 5. Also a is nonzero, since a planar
rational equilateral triangle is impossible.

The expansions in note 85 section 3 now give

    |g−2La|₀ ≤ 10⁵ δ |a|,      |κ−Lc|₀ ≤ 10⁶ δ |a|.

Use |Δa| ≤ √10 |a|, |c| ≤ 5 |a| and the change of norm
from the weighted plane costing at most 1/√.15.
Thus |κ|₀ ≥ .2 |a| and |g|₀ ≤ 11 |κ|₀.
The defining relation
2(α Id−J)T = −(3Bₛ+ρ Id) in note 83, transported by L,
proves (4) using these errors.

## 3. Two rational obstructions

Write N = [κ,κ], w = (3B+ρ Id)g. First suppose ρ is
rational. In this case use

    F = [w,w]/N − ([κ,w]/N)² − 16.

Indeed by (4) the component of w perpendicular to κ
has length within 10²⁰ δ |κ|₀ of 4 |κ|₀. Squaring gives
(1)'s upper bound. Equality F = 0 would say that the
area of κ,w is 4N, a nonzero rational number, excluded
by (3). This works whether or not α is rational.

For irrational ρ put

    p₀ = 3 κ · g / N,       r₀ = [κ,g]/N.
    F = (p₀²+ρ² r₀²+4)² − ρ² (2p₀ r₀−8)².

Taking the component along κ in (4) gives

    |4α + p₀ + ρ r₀| ≤ 10²⁰ δ.

Now F is the product of (p₀+ρ r₀)²−8ρ+4 and its conjugate
under ρ ↦ −ρ. The first factor is bounded in magnitude
by 10²¹ δ since (4α)² = 8ρ−4. The conjugate is positive
and below 10⁵ since |p₀| ≤ 33 and |r₀| ≤ 11 by section 2.
This proves the upper bound. If the first factor vanished
so would its conjugate, impossible since the latter is
a real square plus 8ρ+4. This proves (1) in both cases.

## 4. A denominator consequence

In the irrational case let D be a common denominator of
p₀ and r₀, and m the denominator of ρ². The denominator
of F divides m² D⁴. Thus every such input with

    10³² δ m² D⁴ < 1

has a strict future hit. In the rational case let D clear
[w,w]/N and [κ,w]/N. The corresponding criterion is
10³² δ D² < 1. No lower bound on a nonzero shape deviation
is needed. The test compares |F| directly with 10³² δ,
so it can also exclude inputs beyond these height bounds.

## 5. A planar motion specified in three coordinates

We still have the dynamical estimate (4) when the initial
positions and velocities lie in a plane perpendicular to the
spin. Write Ω for the physical angular frequency. It is
positive and Ω² is rational even if Ω is irrational. Then
g is rational and κ is a rational vector divided by Ω.
The rational formula for F works unchanged. In the first
case each term involving κ has an even net power of Ω.
In the second p₀ and r₀ are Ω times rationals, so p₀²,
r₀² and p₀ r₀ are rational. In either case the necessary
upper bound |F| ≤ 10³² δ still holds.

For irrational ρ, the positive conjugate argument still
excludes F = 0. For rational ρ the area obstruction can
fail when Ω² is three times a rational square. Indeed,
writing κ = k₀/Ω for rational k₀, equality F = 0 would
give Ω times the area of k₀,w equal to 4 [k₀,k₀].
Equation (3) would then require Ω² to be in that square
class. The code uses only the upper bound, so does not
exclude a start merely because F vanishes.

[The example](../../tests/test_b_planar_rate.py) uses the
scalene positions of note 85 section 6 with the third
coordinate removed. There is no normal velocity, and
the extra horizontal stretch coefficient in the first
velocity component changes from 10⁻⁶⁰ to −10⁻⁶⁰.
The stored energy and G are recomputed from the new
kinetic energy. The variance is decreasing and the
test of note 85 is inconclusive, but (1) fails. The
same calculation gives a hit after an isometric embedding
in three coordinates. A second rational embedding in a
plane with irrational unit normal, with a very small
change in lengths, gives a hit as well.
