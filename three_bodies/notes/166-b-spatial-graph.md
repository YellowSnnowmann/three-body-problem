# 166. Two surviving velocities with genuine tilt

The upper bound in [note 165](165-b-spatial-chords.md)
is sharp even if the motion is required to leave the initial
plane. Here we construct a computable velocity graph in
space, prove a region where the graph alone gives strict
clearance for every forward time, and locate a threshold
for the number of solutions at fixed energy and spin.

On one level specified by a rational start with masses 1,2,3
there are exactly two surviving **real** relative velocities.
Neither describes a planar motion. The calculation does not
decide whether either velocity is rational.

I read [notes 80](80-b-triangle-spin.md),
[81](81-b-spatial-spin.md), [83](83-b-velocity-uniqueness.md),
[84](84-b-equilateral-tilt.md), [159](159-b-triangle-margin.md)
and 165. No external source is used. The fixed point, vector
identities, continuation, convexity and joins are by hand.
[Chemlean](../b_triangle_trap.chem.py) checks two scalar
energy identities. [Python](../b_triangle_tilt.py) computes
the input projections in [the tests](../../tests/test_b_triangle_tilt.py).

## 1. The statement

Use the scaled units and mass range of note 80. Fix an
equilateral initial triangle of side r₀. Orient its plane
for positive normal component of spin. The initial velocity
in centre coordinates has the form

    (u+i v)ξ + c     horizontally,       z     vertically,

where ξ is the unit triangle, c belongs to its complex
orthogonal complement and the quarter turn J acts as i.
Write h = |z|. Fix the angular momentum vector. This fixes
v and z by the rank argument in note 83 since r₀ is fixed.
Fixing the centre energy then fixes

    R² = u² + |c|².

Assume for 0 < A ≤ 10⁻⁴¹ that

    |r₀−1−A| ≤ .001 A,      |v²−1+A| ≤ .001 A,     v > 0,
    h ≤ .01 A,               0 ≤ R ≤ .14 A.                      (1)

There is a computable real number m, independent of R, such
that the number of surviving velocities is zero, one or two
according as R² is below, equal to or above m. Each surviving
motion has all gaps strictly above one and bounded diameter.
Also

    10⁻⁸ h⁴ ≤ m ≤ 10⁴ h⁴.                                      (2)

In particular there are two for R > 100 h². If h > 0 their
positions cannot stay in a fixed plane since the three
initial positions already determine that plane. Exact
comparison at equality with the computable threshold is an
open issue in using this result as a decision procedure.

## 2. A velocity graph with a cutoff away from the triangle

Use (C,a,c) in the frame of note 83 and H = c−T a.
We first define a graph for general C,a. In the equations
of note 165 replace the nonlinear terms fᵢ by their values
after radially projecting (C,a,c) onto the closed Euclidean
ball of radius 10⁻¹⁴. Leave the linear part unchanged. Use

    M = max(|C|,|a|,|H|).

The projected nonlinearities are globally Lipschitz with
constant 3 · 10⁻⁷ in M. Indeed the two linear changes of
norm cost at most six and four, radial projection is
nonexpanding in Euclidean norm, and note 83 gives 10⁻⁸
inside the ball. Each projected value also has norm at
most 10⁶ M² by the second derivative estimate in note 165,
since radial projection scales all components together.

Take continuous paths for t ≥ 0 with finite norm

    sup exp(−t/8) max(|C(t)|,|a(t)|,100 |H(t)|).

This is a complete normed space by rescaling. Starting with
the given C₀,a₀, form the following new paths from the old
ones. In this section B,T,U are the three matrices of note 165.

    exp(tB)C₀ + ∫₀ᵗ exp((t−s)B) f₀(s) ds,
    exp(tT)a₀ + ∫₀ᵗ exp((t−s)T) (H(s)+f₁(s)) ds,
    −∫ₜ^∞ exp((t−s)U) f₂(s) ds.

By the exponential bounds of note 165, with η = 3 · 10⁻⁷
the three Lipschitz bounds in this norm are

    160 η,         4 (.01+η),       100 · 2 η/(.5−.125).

All are below .05. Thus geometric iteration yields a unique
fixed point, and its norm is at most 22 M₀ where
M₀ = max(|C₀|,|a₀|). Define G(C₀,a₀) as its initial H.
The graph is continuous by the same contraction estimate.
The last integral using the quadratic bound gives

    |G(C₀,a₀)| ≤ 8 · 10⁶ · 22² M₀² < 5 · 10⁹ M₀²              (3)

for M₀ positive and G(0,0) = 0. Every time translate is
again the fixed point for its new C,a by the integral
equations and finiteness of the translated norm. Every
solution staying in the original ball forever satisfies
these equations since the exponentially damped terminal
term in the H equation vanishes. This includes all survivors
in the binding band by note 83.

For computability the n-th iterate from zero has norm
error at most 22 M₀ (.05)ⁿ. Each earlier iterate obeys the
same 22 M₀ bound on its norm. To evaluate the last integral
at any finite t cut it at t+L. The omitted norm is at most

    2 η · 22 M₀ exp(t/8) exp(−3L/8)/(.5−.125).

The finite integrals can be evaluated recursively by
quadrature. For example each new iterate is differentiable
by the integral formulas. The derivatives are the three
linear matrices applied to the new functions plus the old
forcing terms, including old H in the second line. Thus on
each finite interval the path bound and matrix norms give
a computable Lipschitz bound for the iterates, and hence for
all integrands. The projection is continuous even at the
boundary and can use division by the maximum of one and
the radius ratio. This supplies error bounds at arbitrary
precision without assuming analyticity of a spatial graph.

## 3. The projected spin controls the centre coordinates

For each |u| ≤ .15 A take the graph solution with
C₀ = (r₀−1,u,v−1,0,z) and a₀ = 0. Then c₀ = G(C₀,0).
We show that the cutoff remains inactive forever and
each side stays above one.

Write b for minus twice the scaled energy, ℓ for the fixed
normal component of spin and W for the potential sum of
the weighted inverse distances. At launch

    w = u²+h²+|c₀|²,        b = 2/r₀−v²−w,        ℓ = r₀ v,
    1−bℓ² = (1−r₀ v²)² + r₀² v² w.

By (3) we have |c₀| ≤ 2 · 10¹⁰ A². Thus w ≤ .023 A²,
|1−r₀ v²| < .003 A and

    .99 A < 1−b < 1.01 A,          0 ≤ 1−bℓ² < .024 A².          (4)

For the binding inequality expand 1/r₀ as
1−(r₀−1)+(r₀−1)²/r₀. The same binding band holds for all
launches in (1) since then w = R²+h².

Provisionally take M ≤ 100 A. This keeps the equations
physical by the norm comparison in section 2. Invariance
of the graph gives |H| ≤ 5 · 10¹³ A². Integrating a forwards
from zero using |f₁| ≤ 10¹⁰ A² gives

    |a| ≤ 3 · 10¹⁴ A².

Let x be the mass norm of the configuration Q. Each squared
length differs from r² by at most

    2r √10 |a| + 10 |a|² + 10 |Z|²,

so differs from x², their weighted mean, by at most
10¹⁶ A². All the squared lengths exceed .9 by the provisional
bounds. Taylor expansion of the inverse square root at x²,
with second derivative below two, gives

    0 ≤ W−1/x ≤ 10³² A⁴.

Use the identity of note 81 with J the horizontal quarter
turn extended by zero on the **fixed initial normal**.
No alignment of that normal with the full spin is needed.
Indeed for χ = Q′−(ℓ/x²) JQ,

    x² |Q′|² − ℓ² = x² |χ|² + (ℓ²/x²) |Z|²,
    b (x² |Q′|² − ℓ²) + (1−b x)² = 1−bℓ² + 2 b x² (W−1/x).

This follows from |JQ|² = x²−|Z|², ⟨JQ,Q′⟩ = ℓ and
|Q′|² = 2W−b. Thus (4) gives

    |1−b x|, |χ|, |Z| < .16 A,       1+.8 A < x < 1+1.2 A.

The squared length comparison now puts every side strictly
between 1+.7 A and 1+1.3 A. Also x² = r²+|a|²+|Z|²,
so |r−1| < 2 A. Projection of χ gives |u|, |Z′| < .16 A
and |v−ℓ r/x²| < .16 A for the evolving components. Since
|ℓ−1| < 2 A these imply |v−1| < 10 A. Hence M < 20 A.
This strictly improves the provisional bound and holds for
all times by continuation. Reconstruction uses the angle
rate v/r in the equations of note 83.

## 4. Counting the roots

Set c(u) = G((r₀−1,u,v−1,0,z),0) and k(u) = u²+|c(u)|²
on [−.15 A,.15 A]. Section 3 proves survival for this
whole curve. Conversely every survivor at the fixed
positions and spin in (1) is on it by section 2.

For u₁ < u₂ < u₃ in the interval, put u₂ = p u₁+q u₃
with p+q = 1. Use the infinite-duration limit in (4) of
note 165. That estimate uses common spin and positions,
without needing equal energy. The two-endpoint difference
norm is at most 21 (u₃−u₁) and hence

    |c(u₂)−p c(u₁)−q c(u₃)| ≤ 10¹⁰ p q (u₃−u₁)².

By (3), all three shape speeds are at most 2 · 10¹⁰ A².
The change in the squared norm from the interpolated shape
to the middle shape is therefore less than
.01 p q (u₃−u₁)². The radial contribution to the chord
gap is exactly p q (u₃−u₁)², and interpolation of squared
shape norms adds a nonnegative term. Thus k is strictly
convex. Its minimum m is computable by mesh refinement
using the Lipschitz bound of section 2. Both endpoints
have k ≥ .15² A² > R². At zero k is at most 10⁴ h⁴
by note 84, and the lower bound of that note holds all
along the curve. This proves (2) and the root count.

## 5. The exact spatial level

Take masses 1,2,3 and positions 0,(1,1,0),(1,0,1).
For n = (1,−1,−1), A = 10⁻⁴¹ and N = 10¹⁰⁰ use

    gravity = ceil(N √2)/N,        floor = floor(N √2/(1+A))/N,
    velocity(q) = n × q + (A/5) q + (A/100) qₓ n.

The tests check the radius and speed bounds of (1),
.1 A < R < .13 A, .001 A < h < .01 A, and c = 0.
The projections use the mass norm on pair differences.
Dilation is along q, rotation along n × q and the
vertical component along n for each pair. Their squared
norms are rational, as is the squared speed scale.

The indicated rational start itself violates the floor
in finite time by note 84 since h is positive and c = 0.
Yet R > 100 h², so precisely two other real velocities
with these very positions, centre energy and angular
momentum vector respect it forever. This is an existence
result for genuinely spatial motions on an asymmetric
rationally specified level. It does not produce rational
surviving velocities on that level.
