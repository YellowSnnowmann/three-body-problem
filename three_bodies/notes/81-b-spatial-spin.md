# 81. Motion along the spin axis near the equilateral limit

Use the masses, units and hypotheses of
[note 80](80-b-triangle-spin.md), now in three dimensions.
Use the magnitude of the angular momentum L to define K.
If all distances stay at least d throughout the future,
then K ≤ 1. For K ≥ 1−10⁻³⁶ we have at **every** time

    S ≤ (1+10⁻⁶)(1−K).                                          (1)

Here S measures both position and velocity along the fixed
spin axis. With physical centre positions q and velocities v,

    S = Σ mᵢ [M (qᵢ·L)²/d² + d (vᵢ·L)²/G] / (P |L|²).

In particular K = 1 forces planarity. Violation of (1)
or K > 1 proves a strict hit. The estimate allows the
instantaneous triangle plane to tilt.

I read [note 79](79-b-high-binding.md) and note 80.
No external paper is used. The mechanics, differential
inequalities, spectral argument and joins to the inputs
are by hand. [The scalar checks](../b_spin_defect.totum.py)
include the spin identity. [The classifier](../b_high_binding.py)
uses rational square classes. [The example](../../tests/test_b_spatial_defect.py)
checks its initial data exactly.

## 1. A spin identity

Assume the weak floor holds and K ≥ 1−10⁻³⁶. Work in
the mass norm of note 80. Put b = 1−δ and choose the
positive vertical axis along L. Write Q = Y + Z with
Y horizontal and Z vertical. Thus S = |Z|²+|Z′|².
Let J be the positive horizontal quarter turn, zero on
the vertical axis. Define

    l = ⟨JQ,Q′⟩ = |L| √(M/(G d))/P,     K = b l²,
    I = |Q|² = x²,       U = Σ bᵢⱼ/rᵢⱼ,
    A = Σ bᵢⱼ (rᵢⱼ²−I)²,      μ = max(0,1−K).

By note 79 we have 1 ≤ I ≤ 1+5δ and all squared distances
lie in [1,1+50δ], so A ≤ (50δ)². With χ = Q′−(l/I)JQ,

    D = I |Q′|² − l² = I |χ|² + (l²/I) |Z|²,
    b D + (1−b x)² = 1−K + 2 b I (U−1/x) ≤ 1−K + A.              (2)

Indeed |JQ|² = I−|Z|² and |Q′|² = 2U−b. Taylor expansion
of t^(−1/2) at I gives U−1/x ≤ 3A/8, since the linear
term averages to zero and t ≥ 1. Thus K ≤ 1+A and
|l/I−1| ≤ 10⁻³⁴. The vertical part of χ is Z′, so

    S ≤ (1+10⁻³⁰)(μ+A) ≤ 2·10⁻³⁶,     |χ| ≤ 2√(μ+A).           (3)

## 2. Controlling the horizontal shape

The projected squared lengths differ from one by at most
50δ + 10S ≤ 3·10⁻³⁵ since every pair weight is at least
1/10. They describe a noncollinear triangle of constant
orientation. Fix its unit equilateral reference ξ as in
note 80 and write

    Y = r exp(iφ) ξ + w,       w orthogonal to the complex line of ξ,
    a = exp(−iφ) w,      c = exp(−iφ) w′ − J a,     X = (a,c).

By the two-column estimate of note 80 section 1, applied
with squared length error 3·10⁻³⁵, both |w| and |r−1|
are at most 10⁻³¹. Projecting χ onto the two complex
lines shows |φ′−1| and |X| are at most 10⁻¹⁶.

The weighted variance A is minimized over the choice of
centre at I. Using r² instead, each squared distance
differs from r² by at most

    2 r √10 |w| + 10 |w|² + 10 |Z|².

Consequently √A ≤ 10 |w| + 20 S. Squaring, applying (3)
and absorbing the term in S² using S ≤ 2·10⁻³⁶ gives

    S ≤ 2 μ + 400 |w|².                                         (4)

For the matrix A₀ in note 80 section 2 we get

    X′ = A₀ X + R,          |R| ≤ 10⁻¹² |X| + 10⁶ μ.             (5)

In fact the vertical derivative contributes zero to
horizontal acceleration at the horizontal reference by
reflection. The horizontal shape derivative at scale r
is r⁻³ times that at unit scale. As in note 80 the force
remainder has norm ≤ 10⁵ (|w|²+|Z|²), using the same
second derivative bound on segments with gaps above .9.
Use (4), |w| ≤ 10⁻³¹, |r−1| ≤ 10⁻³¹ and rotation corrections
of norm ≤ |φ′−1| |X| to get (5).

From any new time origin we obtain

    |X(t)| ≤ 2048 exp(−t/4) |X(0)| + 10¹⁰ μ,          t ≥ 0.      (6)

Indeed integrate on the two spectral spaces as in note 80
section 3, using boundedness at infinity. This bounds
|X| by 1024 exp(−t/2) |X(0)| plus the integral of the
right side of (5) for |R| against 1024 exp(−|t−u|/2)
on u ≥ 0. This kernel takes 1 to at most 4096 and
exp(−u/4) to at most 8192 exp(−t/4). The right side of
(6) is thus a supersolution. The supremum of the positive
part of the excess is at most 4096·10⁻¹² times itself.

## 3. Transporting the vertical energy

By (2), |I−b⁻²| ≤ 5(√μ+√A). Each squared distance
differs from I by at most √(10 A). Also (4) gives
√A ≤ 11 |X| + 40 μ. Therefore

    |Z″ + b³ Z| ≤ 10⁴ (√μ+|X|) |Z|.

Indeed t^(−3/2) has derivative of magnitude at most 3/2
for t ≥ 1. The force error on Z is a weighted difference
operator with coefficients rᵢⱼ^(−3)−b³. Its norm is at
most their largest absolute value by the pair formula
for the mass inner product and Cauchy–Schwarz.
For H = b³ |Z|² + |Z′|² this gives

    |H′| ≤ 2·10⁴ (√μ+|X|) H.                                    (7)

If μ = 0, (6) and (4) give X, S and A tending to zero.
Then (2) excludes K > 1. The coefficient in (7) is
integrable, so H tending to zero forces H identically
zero. This proves the assertion at K = 1.

For μ > 0 take T = 4 log(1/μ). Then |X(T)| ≤ 2·10¹⁰ μ,
so √A(T) ≤ 3·10¹¹ μ and (3) gives S(T) ≤ (1+10⁻¹⁰) μ.
Moreover

    ∫₀ᵀ |X| ≤ 8192·10⁻¹⁶ + 10¹⁰ μ T ≤ 9·10⁻¹³,
    T √μ ≤ 4·10⁻¹⁶.

Both logarithmic products are largest at μ = 10⁻³⁶.
Integrate (7) backwards to obtain

    S(0) ≤ b⁻³ H(0) ≤ b⁻³ exp(2·10⁻⁸) H(T) ≤ (1+10⁻⁶) μ.

The time origin was arbitrary. This proves (1).

## 4. An exact spatial input

Use the masses, r and vertices of note 80 section 5 in
the horizontal plane, replacing t by

    (floor(10⁶⁰/√3)−1)/10⁶⁰.

At (x,y,0) use velocity (−y,x,10⁻⁵⁹ x). Choose G from
the new kinetic energy as there. All gaps exceed one
and the size passes note 79. The exact comparisons give

    0 < δ < 10⁻⁴⁸,       1−δ² < K < 1,
    131/100 < S/(1−K) < 132/100.

Thus there is a strict future hit despite the small tilt
and the spin being inside the planar interval. The test
does not give the hitting time.
