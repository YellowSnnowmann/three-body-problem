# 171. Raising a survivor's floor

In the mass and binding band of [note 80](80-b-triangle-spin.md)
there is a computable improvement of the all-time lower
distance bound. It leads to a test even when the mixed
residual is exactly zero. Use the units of the original
floor d. Write b = 1−δ, K for the energy-spin product
of note 81, μ = 1−K and A₀ for the initial weighted
variance of squared distances.

If the weak floor holds for the entire future, then
μ ≥ 0 and every scaled distance always satisfies

    rᵢ ≥ 1/b − 16 √(μ+A₀).                                      (1)

In particular, for rational input, positive s as in note 169
and **exactly zero mixed residual**, survival requires

    μ+A₀ > 10⁻⁵² δ².                                            (2)

This treats both exceptional square classes of note 169.
Consequently in the complementary range its height bound
applies without an exception for zero residual.

I read notes [79](79-b-high-binding.md),
[81](81-b-spatial-spin.md), [82](82-b-quarter-turn.md),
[85](85-b-shape-variance.md), [168](168-b-tilt-angle.md),
[169](169-b-mixed-tilt.md) and [170](170-b-rational-tilt.md).
No external sources are used. [Chemlean](../b_tilt_floor.chem.py)
checks the covariance determinant and the rescaling identity.
The dynamical argument, inequalities, changes of variables
and joins to [the code](../b_tilt_shift.py) are by hand.

## 1. A uniform bound on shape variance

By notes 81 and 82, 0 ≤ μ ≤ 2000 δ. Let h be the mass norm
of velocity normal to the instantaneous triangle plane.
We claim h² ≤ 1000 (μ+A) at every time, with A the current
variance. Use the planar covariance matrix
Σ wᵢ qᵢ qᵢᵀ of pair vectors qᵢ with normalized pair weights
wᵢ. Its trace is I ≤ 1+5δ. Its determinant is

    (w₁w₂+w₂w₃+w₃w₁) |q₁ × q₂|² > .01,

since each weight is at least .1 and the cross product
square is above .7 by the cosine formula and note 79.
The smaller eigenvalue is above .005.

Write l for the scaled total spin magnitude. Its component
along the normal has square at most I (|Q′|²−h²) by
Cauchy–Schwarz. The in-plane spin, up to a quarter turn,
is Σ wᵢ Δzᵢ qᵢ where Δzᵢ is the signed pair normal velocity.
Taking the dot product with any planar unit vector and
applying Cauchy–Schwarz bounds its square by (I−.005) h².
Hence

    .005 h² ≤ I |Q′|²−l² ≤ (μ+A)/b

by note 81 (2), as claimed.

If √A > 2 · 10⁹ μ then 10⁶ h² ≤ 10⁹ (μ+A) < √A,
using √A ≤ 50δ. By note 85 the variance has negative
derivative throughout that open region. Thus

    √A ≤ max(√A₀, 2 · 10⁹ μ) ≤ √A₀+√μ.

In particular |√I−1/b| ≤ 2(√μ+√A) by the same spin
identity. Each squared distance differs from I by at
most √(10 A), so |rᵢ−√I| ≤ 2√A. This implies (1).

## 2. What a change of length unit does

Let R denote the mixed residual in note 169 (4), with
the following names for its three summands,

    R = F k + D + E,     D = (3/2)(U²+4 Id) B g,     E = 3 B y.

Increasing the length unit by a factor f ≥ 1 multiplies
g,k,y by f⁻², f⁻¹ᐟ², f respectively. Write t = f^(3/2).
Without any dynamical assumption,

    f² R(f) = t R + (t−1)(t E−D).                               (3)

For rational data with R = 0 and s > 0 we show

    |t E−D| ≥ s/100.                                            (4)

First the symmetric part of U²+4 Id dominates the identity.
Indeed U² = 2α U−ρ Id, and note 168 gives
U = α(Id+S)+J(S−Id), where ‖S‖ < .4 since ρ² ≥ 1.35.
The symmetric part of U is at least −.4 Id. Use ρ ≤ 1.5
and α < 1.

Next, in a principal basis of B, the components of y are
nonpositive multiples of the corresponding components of
g, with multipliers of absolute value at most 16. In the
first case of note 169 this follows from y = −C B g and
C < 15. For the second case put d₁ = 1.5+ρ. We have k = α w
and w = ρ(3B+ρ) Q⁻¹ g. On an axis with eigenvalue λ of B,
the multiplier w/g lies in [−1,0] since

    −Q = 9+6ρ+ρ²−(9+3ρ)λ ≥ ρ(3+ρ).

Here and below an operator in a scalar inequality denotes
its eigenvalue on that axis. Taking the rational part of
d₁ R = 0 as in note 169 gives

    3 d₁ λ y = −α² P w
               − (3/2) ((ρ−.5)(3λ+ρ)+d₁(4−ρ)) λ g.

The first term has multiplier in [0,6.75 λ], since
0 < P ≤ 13.5 λ and α² ≤ .5. The subtracted coefficient
is between 9 λ and 21 λ. This proves the assertion also
when g vanishes on one axis.

Consequently [Bg,By] ≤ 0 and s ≤ 16 |g|. Taking the
inner product of D−tE with Bg gives at least 1.5 |Bg|².
Since |Bg| ≥ .15 |g|, this proves (4).

## 3. Applying the bound twice

Suppose (2) fails. Set f = 1/b − 16 √(μ+A₀). Then

    1+δ/2 ≤ f < 1/b,     0 < δ₁ = 1−f b ≤ 16 · 10⁻²⁶ δ.

The inequalities are strict at 1/b because g is nonzero
by section 2. Survival implies the weak floor f by (1).
The dynamical estimate of note 169 (1) holds for real
floors as well. Only its later arithmetic uses rationality.
Since s(f) ≤ f s, it gives

    (δ/2) s/100 ≤ f² |R(f)| ≤ 10²⁰ f³ δ₁ s,

by (3) and (4). This is impossible, proving (2).

For general launches the classifier tries the same idea
without requiring exact cancellation. It encloses δ and
1−K with outward dyadic intervals and uses the lower bound
on δ and upper bound on μ+A₀ in (1). The upper bound is
increased to at least the fourth power of the lower bound
on δ to stay strictly below 1/b. Refinement terminates
since δ is positive. If the resulting lower bound rounded
down exceeds one, the test of note 170 applies at that
rational factor, with δ₁ computed by exact radical sums.
A failure implies a hit at the original floor by (1).
