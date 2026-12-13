# 167. The direction of the tilt response

For spatial equilateral starts in the band of
[note 84](84-b-equilateral-tilt.md), the plane velocity
needed for survival can be tested component by component.
The calculation is insensitive to how small the nonzero
tilt speed h is. On the levels of
[note 166](166-b-spatial-graph.md) the same calculation
encloses the threshold for the number of surviving velocities.

I read [notes 79](79-b-high-binding.md),
[81](81-b-spatial-spin.md), [82](82-b-quarter-turn.md),
[83](83-b-velocity-uniqueness.md), 84,
[133](133-b-shape-lines.md), [159](159-b-triangle-margin.md),
[161](161-b-triangle-series.md) and 166.
No external sources are used. The estimates, identification
of the projected matrices and joins to the physical inputs
are by hand. [The pair rates](../b_triangle_tilt_rates.py)
and [response](../b_triangle_tilt_force.py) use rational
intervals. [The classifier](../b_high_binding.py) uses
the necessary condition for a single launch. The separate
function `survivor_count` tests a whole level.

## 1. A sharper form of the quadratic approximation

Use the fixed initial plane of note 83. At launch the
vertical configuration is zero and its derivative z has
norm h. Let D be the quadratic vector of note 84 and
U = −2J−T. Set

    C* = −2 (U³+4U)⁻¹ D(z/h).

We claim that every survivor with h > 0 satisfies

    |c(0)/h²−C*| ≤ 10¹⁶ δ.                                     (1)

In the region of note 166 this improves to 10¹⁰ A. These
are bounds on the error in the two-component shape speed
after removing dilation and rotation.

First we give all-time estimates for the original band.
By note 82 section 3, at launch the spin component ℓ along
the fixed unit normal, oriented for positive spin, exceeds
1−1000δ. It is conserved. With x the mass norm of position,
the projected identity of note 166 applies. Indeed the
squared side lengths are in [1,1+50δ] and x² ≤ 1+5δ.
Thus ℓ ≤ x |Q′| ≤ 1+10δ by the energy. The weighted variance
of squared lengths is at most (50δ)². As in note 81 this
gives

    |Z|², |χ|² ≤ 3000δ.

The squared horizontal lengths differ from one by at most
4 · 10⁴ δ. Align the first side with the first axis. If
each squared length differs by at most ε, then its length
differs by at most ε. The projection of the second side
along the first differs from 1/2 by at most 3 ε using the
cosine formula. The perpendicular component differs from
the appropriate signed √3/2 by at most 10 ε by comparing
squares. Taking the third side by subtraction and projecting
onto shape gives |a| ≤ 10⁶ δ. Also
r² = x²−|a|²−|Z|², so |r−1| ≤ 10⁴ δ. From

    ℓ = r v + ⟨Ja,c+Ja⟩

and |c| ≤ 10⁻¹⁶ by note 83 we get |v/r−1| ≤ 10⁵ δ.
These estimates use a fixed normal throughout.

In the following bounds let s = δ and K = 10¹² in this
original case. For the solutions constructed on the graph
of note 166 with |u(0)| ≤ .15 A take s = A and K = 10⁶.
In that case section 3 there gives
|r−1| ≤ 2 A, |v/r−1| ≤ 14 A, |Z| ≤ .16 A and
|a| ≤ 3 · 10¹⁴ A². In both cases the terms of note 83 obey

    |f₁| ≤ K s |a|,
    |f₂ − D(Z)| ≤ K s (|a|+|H|+|Z|²).                          (2)

Here the horizontal force derivative must use the **square**
of the vertical displacement. For one pair write X for its
horizontal difference, t for the squared vertical difference
and l = |X|²+t. The derivative with respect to X of the
negative pair force is

    −l^(−3/2) Id + 3 l^(−5/2) X Xᵀ.

On the segment from the unit reference to X and from zero
to t, l > .99. The change in this matrix has norm at most
100 (|X−Δξ|+t) by the product rule. In the mass metric the
operator defined by all these changes costs at most their
maximum by weighted Cauchy–Schwarz. For the variation from
zero a use |X−Δξ| ≤ |r−1|+√10 |a| and t ≤ 10 |Z|².
At zero a the constant horizontal force has zero shape
projection. Its quadratic term is r⁻⁴ D(Z), and the
remainder is bounded by 10⁴ |Z|⁴ using the scalar expansion
in note 84 section 2. The coefficient change costs at most
5 |r−1| · 4.8 |Z|². Finally the rotation terms in f₂ cost
at most |v/r−1| (|H|+4.5 |a|), including subtraction of
T f₁. These bounds give (2) for both choices.

## 2. The backward integral

The vertical equation has |Z″+Z| ≤ 100 s |Z| by the
inverse cubes and the side bounds above. As in note 84,

    |Z| ≤ h exp(100 s t),
    |Z−z sin t| ≤ 100 s t h exp(100 s t).

Use brackets for the supremum weighted by exp(−t/4). Then
[ |Z|² ] ≤ h² and [D(Z)−D(z) sin² t] ≤ 10⁴ s h² by the
bilinear bound 4.8. For N = max([a],[H]), integrate forwards
on a and backwards on H. The two kernels have unweighted
norm at most 2 exp(−t/2) by note 159. Thus

    [a] ≤ 4 ([H]+K s N),
    [H] ≤ 8 (5 h² + K s (2 N+h²)).

In particular N ≤ 200 h². Substitution in (2) gives

    [f₂−D(z) sin² t] ≤ 500 K s h².

The integral to recover H at zero costs at most eight times
this bound. Since a(0) = 0 we have c(0) = H(0). The integral
of exp(−Ut) sin² t is 2 (U³+4U)⁻¹ by note 84. This proves
(1) and the stronger estimate stated for note 166.

## 3. Comparing exact data

Let bᵢ be the three pair weights. Use the axes ξ,η of
note 161, with the sign of the normal spin relative to
the ordered triangle. A zero normal component is already
excluded by note 82. For side i write

    Lᵢ = (ξᵢ·ηᵢ, ξᵢ·Jηᵢ),        tᵢ = (Δzᵢ)²/h².

Here Δzᵢ is the corresponding difference in the normal
velocity. Then D(z/h) = (3/2) Σ bᵢ tᵢ Lᵢ as a column.
The matrix U is −Tᵀ by note 159. The determinant in the
solve is nonzero since the eigenvalues of U have positive
real part. The program doubles precision if the determinant
interval contains zero.

Let yᵢ be the physical pair dot product of displacement and
velocity with its weighted mean removed. Multiply by the
speed scale and divide by the physical side and h². This
gives Lᵢ c(0)/h² because the common radial rate was removed
and rotation and normal velocity contribute zero. Its sign
and square are rational. The signed comparison allows
4 times the error bound since ‖Lᵢ‖ ≤ √10. We also compare
the shape norm directly. Outside the region of note 166 the
classifier retains the conservative error 10⁻⁶ of note 84.
Within that region it uses 10¹⁰ A. It tries
A = min(10⁻⁴¹,(r₀²−1)/2) and verifies all of (1) of note
166 explicitly.

On that region, if e = 10¹⁰ A, the threshold m of note
166 satisfies

    max(0,|C*|−e)² ≤ m/h⁴ ≤ (|C*|+e)².

The lower bound holds along the entire graph interval,
and the upper uses u = 0. The strict tests against R²/h⁴
therefore certify zero or two surviving real velocities.
A result of `None` says nothing about the count.

## 4. Tests of the sign and the threshold

[One rational reflection](../../tests/test_b_triangle_tilt_family.py)
on the level in note 166 preserves the centre energy and all
three spin components. Its shape speed passes the old bounds
of note 84. The new test proves a strict hit.

[Another family](../../tests/test_b_triangle_tilt_force.py)
keeps v and z from note 166, sets u to zero and adds a
rational shape direction times a scalar t. The integer
direction in the test was chosen by approximating the three
predicted pair rates, projecting off dilation and rotation,
rounding the last body's two free plane coordinates on a
grid of step 10⁻³⁵ and solving the two projection equations
for the other body. The resulting inputs are tested afresh.

At t = 1 the sign test leaves the launch undecided. At
t = −1 the speed norms are unchanged and the new signed
test proves a hit. All six orderings agree. The enclosed
value |C*| lies between .488599467025 and .488599467026.
At t = 1−10⁻²⁰ the entire level has zero surviving velocities.
At t = 1+10⁻²⁰ there are two, though the particular launch
is again excluded. The two count comparisons also apply on
the intervals |t| ≤ 1−10⁻²⁰ and 1+10⁻²⁰ ≤ |t| ≤ 2,
respectively, by the quadratic dependence of R² and the
unchanged spin. Throughout, R < 2 h² < .14 A.
