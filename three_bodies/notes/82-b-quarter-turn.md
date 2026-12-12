# 82. The spin restriction needs no initial spin hypothesis

For **any three positive masses**, take p and δ from
[note 79](79-b-high-binding.md) and K from
[note 81](81-b-spatial-spin.md). In the range

    0 ≤ δ ≤ p/410

every motion in at most three dimensions keeping all
distances at least d for all future time satisfies

    K ≥ 1−200 δ/p.                                                (1)

Also, for each pair difference A in the units of note 79,

    | |A′|²−1 | ≤ 21 δ/p,       |A·A′| ≤ 29 δ/p.                   (2)

These hold at every time. Under the mass and binding
hypotheses of [note 80](80-b-triangle-spin.md), (1)
implies K ≥ 1−2·10⁻³⁷. Thus the full spatial conclusion
of note 81 applies with no further restriction on K.

I read notes 79 to 81. No external paper is used. The
matrix argument, the comparison with a harmonic oscillator
and the joins to [the exact tests](../b_high_binding.py)
are by hand. No integration of a sampled motion is used.

## 1. A matrix for the triangle

We may embed the motion in three dimensions. Let D be
the three by two matrix with columns A and (2B−A)/√3,
where A = Q₂−Q₁, B = Q₃−Q₁. Then each oriented pair
difference is D n for one of

    n = (1,0), (1/2,√3/2), (−1/2,√3/2).

Set ε = 4 p δ/(p−δ)². We have ε ≤ 4.1 δ/p and ε ≤ .01
by direct substitution at δ/p = 1/410. By note 79,
each squared length excess sₙ = |Dn|²−1 lies in [0,ε]
and their weighted sum is at most p ε.

Use operator norms for matrices. The symmetric matrix
DᵀD−Id has norm at most 2ε. Indeed for its entries in
order along the diagonal we have s₁ and (2s₂+2s₃−s₁)/3.
The off-diagonal is (s₂−s₃)/√3. Bound each absolute
row sum. In particular D always has rank two.

The residual acceleration satisfies

    ‖D″+D‖ ≤ 1.25 ε.                                              (3)

To see this, the configuration residual Q″+Q paired with
an arbitrary unit vector of configurations is a sum of
the weighted pair dot products against
(1−|Dn|⁻³)Dn, by the equations of note 80. Cauchy–Schwarz
bounds its mass norm by

    (3/2) √[(1+ε) Σ bₙ sₙ²] ≤ (3/2) √[(1+ε) p] ε.

Here bₙ is the corresponding pair weight. Its squared
mass norm is Σ bₙ |(D″+D)n|², at least 3p/2 times
the squared Frobenius norm of D″+D because
Σ n nᵀ = (3/2) Id. This proves (3).

## 2. Recovering velocity from future positions

Take any time as zero. Write D and E for the initial
matrix and its derivative, and F(t) = D cos t + E sin t.
The forced oscillator formula and (3) give

    ‖D(t)−F(t)‖ ≤ 1.25 ε (1−cos t),       0 ≤ t ≤ π/2.

Since ‖D(t)‖ ≤ 1.01, at π/2 and π/4 respectively we get

    ‖Eᵀ E−Id‖ ≤ 5 ε,     ‖F(π/4)ᵀ F(π/4)−Id‖ ≤ 3 ε.

Indeed a displacement of norm u changes the Gram matrix
by at most (2.02+u)u, here with u ≤ 1.25 ε and u ≤ .4 ε
respectively. Expanding the second Gram matrix gives

    Dᵀ E = ω J + H,       H symmetric,      ‖H‖ ≤ 7 ε,

where J is a quarter turn in the two-dimensional parameter
plane. Applying these estimates to n gives (2).

## 3. Why a low spin cannot persist

There is a unit vector v with Ev in the image of D.
This uses that the perpendicular direction has dimension
only one. Then

    |Dᵀ Ev| ≥ √[(1−2ε)(1−5ε)] ≥ 1−4ε.

Thus |ω| ≥ 1−11ε. Write C = DᵀD. Project En onto the
image of D to get D C⁻¹(ω J + H)n. The component of
Dn × En along the oriented unit normal to that plane is

    √det(C) (Jn)ᵀ C⁻¹ (ω J + H)n.

After multiplying by the sign of ω each of these
components is at least

    (1−2ε)/(1+2ε) |ω| − (1+2ε)/(1−2ε) 7ε ≥ 1−23ε.

Their weighted sum is the same component of the scaled
angular momentum, by the centre-of-mass identity. Hence

    K ≥ (1−δ)(1−23ε)² ≥ 1−δ−46ε ≥ 1−200 δ/p.

This proves (1) and finishes the spatial reduction.

## 4. Rational starts

For physical pair differences q,v the quantities in (2)
are obtained from d |v|²/(GM) and (q·v)/√(GMd).
[The classifier](../b_high_binding.py) tests the size
bound first, then (1) and (2), then the tighter conditions
of notes 80 and 81 when their hypotheses apply.

At δ = 0 a rational start with rational d cannot keep the
floor, even in space. Note 79 would force an equilateral
triangle of side d. Divide by d and send the first unit
side to the first coordinate axis by a rational orthogonal
matrix. Reflection in the plane normal to the difference
of those two unit vectors works if they differ. Twice the
other unit side must now have first coordinate one, leaving
two rational squares summing to three. Clearing denominators
in lowest terms and reducing modulo three forces both
numerators and then the denominator divisible by three.

For the small positive δ of note 80, the spin is nonzero
by (1). If all centre positions and velocities are
perpendicular to it, we apply the planar results in that
plane. The velocity condition of note 80 section 5 is
equivalent to equal fractional length rates for all three
pairs. Indeed the velocities of two independent differences
define a linear map of the plane. Subtract the common
dilation. The remaining symmetric quadratic form vanishes
on three distinct directions and is therefore zero. The
triangle is noncollinear by section 1. An equilateral
triangle with irrational side is possible in rational
spatial coordinates, so the code checks the shape before
applying the endpoint and velocity exclusions.

[The low spin example](../../tests/test_b_high_binding.py)
uses the positions and masses of note 81 with velocities
(−y,x,x) and G recomputed. It passes the size test with
0 < δ < 10⁻⁴⁸ yet K < 9/10. This gives a strict future hit.

[Another example](../../tests/test_b_quarter_turn.py) uses
the planar data of note 80 with r = 1+10⁻⁷, k = 10⁻⁴
and t rounded down to 14 decimal places. Here
10⁻⁸ < δ < 10⁻⁶. The size bound and (1) pass, but the
first pair violates the radial inequality in (2).
