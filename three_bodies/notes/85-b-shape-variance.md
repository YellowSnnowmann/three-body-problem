# 85. The squared gaps must converge when tilt is small

Keep the mass and binding range of [note 80](80-b-triangle-spin.md).
There is no requirement of equal sides. In the scaled units
of that note let

    I = Σ bᵢⱼ rᵢⱼ²,        A = Σ bᵢⱼ (rᵢⱼ²−I)²,
    C = Σ bᵢⱼ (rᵢⱼ²−I) (ΔQ · ΔQ′) = A′/4,

where Δ takes the indicated pair difference. At any time
let h be the mass norm of the centre velocities projected
onto the normal to the triangle **at that time**.

If all distances stay at least d throughout the future,
then at each time with √A ≥ 10⁶ h² we must have

    −20 A ≤ C ≤ −A/2000.                                         (1)

In particular for planar motions with unequal sides this
forces strict decrease of the weighted variance, with an
exponential bound both ways. A single violation suffices
for a strict future hit. The input comparison uses no
equilateral reference coordinates.

I read notes 80 to [84](84-b-equilateral-tilt.md). No
external paper is used. The matrix estimate, the extension
from equal sides, and the joins to the rational comparisons
in [the classifier](../b_high_binding.py) are by hand.

## 1. A bound for the shape velocity

Start the frame of [note 83](83-b-velocity-uniqueness.md)
at the time under consideration. Use a,c,T,H,U as there.
The proof of note 84 through (3) still holds. In particular
Z(0) = 0 and |Z′(0)| = h. Write a₀ = a(0).
In section 2 of that note, the estimate for [a] now
has one additional term,

    [a] ≤ 10 |a₀| + 20 ([H] + 2·10⁻¹² N).

The estimate for [H] is unchanged since it is integrated
from infinity. Thus N ≤ 5000 (|a₀|+h²). The proof of
(4) and (5) there gives, at the chosen time,

    |c − T a + 2 U⁻¹ (U²+4 Id)⁻¹ D(z)| ≤ 10⁻⁶ (|a|+h²).

Here D(z) is the quadratic vector of note 84. The matrix
in front of it has norm at most 20 and |D(z)| ≤ 4.8 h².
Hence

    |c−T a| ≤ 10⁻⁶ |a| + 100 h².                                 (2)

## 2. The sign of the leading term

Let Lₛ b have components Δξ · Δb for a shape vector b,
with the pair weights on the range. Thus Bₛ = Lₛᵀ Lₛ
in orthonormal coordinates. We claim

    ⟨a,Bₛ T a⟩ ≤ −.01 |a|².                                     (3)

Choose oriented principal axes so Bₛ = diag(t,1−t).
Put x = t(1−t) in [3/20,1/4], ρ = 3√x, α² = (ρ−1/2)/2.
The symmetric part of −Bₛ T is, from note 83,

    1/(2(1+α²)) times
    [ α t(3t+ρ)          ρ(1−2t)/2           ]
    [ ρ(1−2t)/2          α (1−t)(3−3t+ρ)     ].

The determinant before the factor is

    α² x (18x+9√x) − 9 x (1−4x)/4 > .171.

Indeed √x > .387, α² > .33 and x(1−4x) ≤ .06 since
the last product decreases on this interval. After the
factor the determinant exceeds .019 since α² ≤ .5. The
trace is α [3(1−2x)+ρ]/(2(1+α²)) < 1.275 by α < .708.
Both eigenvalues are positive, and the smaller is at
least the determinant divided by the trace. This gives (3).

## 3. Returning to squared distances

At the chosen time Z = 0. Let P₀ remove the weighted
mean of three entries. In the rotating frame the horizontal
position and velocity are r ξ + a and (u+i v) ξ + c + Ja.
Write g for the triple of squared lengths minus I and
k for the triple of position-velocity dot products with
mean removed. Direct multiplication gives

    g = 2r Lₛ a + P₀ (|Δa|²),
    k = r Lₛ c + u Lₛ a + (v−r) P₀ (JΔξ · Δa) + P₀ (Δa · Δc).

Since the least singular value of Lₛ is at least √.15
and the largest at most one, note 83 section 1 gives

    .7 |a| ≤ √A ≤ 3 |a|,
    |g−2Lₛ a| ≤ 10⁻²⁶ |a|,       |k−Lₛ c| ≤ 10⁻¹⁴ |a|.

For the product errors use |Δa| ≤ √10 |a| and
|c| ≤ 10⁻¹⁶. The hypothesis on h now gives
h² ≤ 3·10⁻⁶ |a|. By (2), |c−T a| ≤ .0004 |a|,
so |c| ≤ 2.3 |a|. Thus C = ⟨g,k⟩ differs from
2 ⟨a,Bₛ T a⟩ by at most .001 |a|². In particular

    −5 |a|² ≤ C ≤ −.019 |a|²

by (3) and ‖T‖ ≤ 2.25. This implies (1).
The argument applies from any new starting time since
the floor assumption is forward in time.

## 4. Exact comparisons

For physical data let gᵢⱼ = |Δq|²/d²−I. Then A is the
weighted sum of their squares and

    C = Σ bᵢⱼ gᵢⱼ (Δq · Δv) / √(GMd).

The value of h² is rational by the projection in note 84.
When A > 0 the code first compares A with 10¹² h⁴.
If the hypothesis holds, it checks the sign of the
numerator of C and compares C²/A² with 1/2000² and 400.
The case A = 0 is covered separately in note 84.

## 5. The shape has to turn as it contracts

There is also a transverse condition. In the same range
√A ≥ 10⁶ h² with A positive,

    A |k|² − C² ≥ A²/10000.                                     (4)

In fact the two mean-zero vectors g,k in section 3
span an area at least A/100 in their weighted plane.
For the leading term we have

    −⟨Ja,T a⟩ =
        (⟨a,(3Bₛ+ρ Id)a⟩ + 3α ⟨Ja,Bₛ a⟩) / (2(1+α²))
        ≥ .25 |a|².

Indeed the least eigenvalue of Bₛ is at least .15, and
|⟨Ja,Bₛ a⟩| ≤ √(1−4x) |a|²/2 by subtracting half
the identity. Use ρ > 1.161, α < .708 and √(1−4x) < .633.
The area of 2Lₛ a and Lₛ T a is at least
2 √x · .25 |a|² since the absolute determinant of Lₛ
is √x. Replacing the second vector by Lₛ c costs at
most .0008 |a|² by (2) and the hypothesis on h.
By the bounds in section 3, replacement of these two
vectors by g,k costs less than another .001 |a|².
The area therefore exceeds .18 |a|², while A ≤ 9 |a|².
Squaring gives (4). In the code |k|² is the weighted
variance of the physical dot products divided by GMd.

For a planar survivor with initially unequal sides,
h is always zero. The lower bound in (1) gives
A′ ≥ −80 A, so A(t) ≥ A(0) exp(−80 t) remains positive.
Thus g never vanishes and g′ = 2k. In orthonormal
coordinates on its fixed mean-zero plane the angular
speed has magnitude at least .02 by (4). Its sign
cannot change by continuity. Consequently in every
interval of scaled length 315 the direction covers
the full circle, since 315 · .02 > 2π.

Subtracting I from all squared gaps does not change
their order. Each of the six strict orderings occurs
on an open sector of the weighted mean-zero plane,
as one sees by subtracting the weighted mean from a
triple with that ordering. Thus every pair becomes
uniquely closest in each such interval. This is a
necessary condition on a planar survivor, without any
claim of existence of a rational one of unequal shape.

## 6. Two exact starts

[The spatial test](../../tests/test_b_shape_variance.py)
uses masses 1,2,3 and all three lengths different.
The two base angles are specified by rational half-angle
tangents. Thus all sides, the binding and the choice of G
as in note 80 are rational. The initial spin satisfies
1−δ² < K < 1 and the normal velocity is nonzero, but
the covariance is positive. Condition (1) fails.

[The planar test](../../tests/test_b_shape_turn.py)
uses an isosceles triangle and an initially contracting
variance. All three physical pair dot products are the
same affine function of the respective squared gap,
with slope −1+1/(2·10⁵⁰). Thus (1) holds, but the area
in (4) is zero. Both inputs give strict hits.
