# 80. A necessary spin interval for survival near the equilateral limit

Here is a proposed planar result, with no initial shape
or time horizon specified. Use the notation of
[note 79](79-b-high-binding.md). Assume

    p ≥ 1/10,      P/M² ≥ 1/5,      0 < δ ≤ 10⁻⁴⁰.

These hypotheses allow unequal masses, for example 1,2,3.
Let L be the angular momentum about the centre and put

    K = 2 W M L² / (G² P³).

For a motion keeping all distances at least d for all
forward time the following conditions are necessary.

* The motion approaches an equilateral Kepler motion
  exponentially in position and velocity.
* Its limiting eccentricity is √(1−K) and is at most δ.
  **Equality forces the original motion to be equilateral.**

Consequently a planar rational start in this range with
K > 1 or K ≤ 1−δ² has a strict hit in finite time. A
nondegenerate equilateral triangle is impossible with
rational planar coordinates, since the absolute determinant
of two sides divided by the squared side length is √3/2.
We do not settle all starts with 1−δ² < K ≤ 1. Section 5
treats three explicit starts passing the size test of note 79.

I read the proof of note 79 and the projector argument
of [note 65](65-b-euler-exit.md). No external paper is used.
The shape instability calculation, nonlinear estimates,
limiting orbit argument and joins to the input inequalities
are by hand. [The input tests](../../tests/test_b_high_spin_examples.py)
use exact fractions and integer square roots. They do not
integrate to the hits.

## 1. All future states have small shape error

Use the units of note 79. Let Q be the planar centre
configuration, with norm

    |Q|² = (M/P) Σ mᵢ |Qᵢ|² = Σ bᵢⱼ |Qᵢ−Qⱼ|².

Planar vectors may be written as complex numbers, with
J the positive quarter turn. The energy and signed spin
in these units are

    |Q′|²/2 − Σ bᵢⱼ/rᵢⱼ = −(1−δ)/2,       l = ⟨JQ,Q′⟩.

Thus (1−δ) l² = K. The forces are the gradient in this norm
of the positive potential, explicitly

    Qᵢ″ = Σ_{j≠i} (mⱼ/M)(Qⱼ−Qᵢ)/rᵢⱼ³.

Suppose the floor holds throughout the future. By note 79,
at every time

    |Q|²−1 ≤ 5δ,     1 ≤ rᵢⱼ² ≤ 1+50δ.

Hence ||Q′|−1| ≤ 100δ by energy. The second derivative
of a squared gap has magnitude below 110. Indeed each
relative speed is at most 2/√p < 7 and each relative
acceleration at most two. Taking a forward difference
over time √δ gives |(rᵢⱼ²)′| ≤ 200√δ, also at launch.

Use the differences A = Q₂−Q₁ and B = Q₃−Q₁.
Let Ω = ⟨JA,A′⟩/|A|². Then |A′−Ω JA| ≤ 100√δ.
We have |⟨B,B′⟩| ≤ 100√δ and
|⟨A,B′⟩+⟨A′,B⟩| ≤ 300√δ by the third gap.
The absolute determinant of A,B exceeds .8 by the
three squared lengths. Thus |B′−Ω JB| ≤ 2000√δ
by resolving its two dot products. This proves

    |Q′−Ω JQ| ≤ 3000√δ,       ||Ω|−1| ≤ 5000√δ.

The sign is constant. Reflect the plane if necessary so
Ω is positive.

Fix a unit-side equilateral centre configuration ξ of the
same orientation as the triangle, with first difference
along the first axis. The orientation cannot change.
Up to a rotation Q is within 1000δ of ξ. Indeed rotate A
to that axis. Its length differs from one by at most 50δ.
The first component of B is obtained by dividing
(|A|²+|B|²−|B−A|²)/2 by |A|. It differs from 1/2
by at most 150δ. The second component follows by a
square root bounded away from zero, with error at most
400δ by rationalization. Use the pair norm.

Decompose into the complex line of ξ and its orthogonal
complement, also a complex line,

    Q = Z ξ + w,       Z = r exp(i φ).

Thus |w| ≤ 1000δ, |r−1| ≤ 10δ and
|φ′−1| ≤ 2·10⁴ √δ, by the velocity bound.
Here r is the common scale, distinct from a pair gap.

## 2. The linear shape equation

At ξ the derivative of acceleration on the four real
configuration coordinates is −Id+3B₀, where

    ⟨X,B₀X⟩ = Σ bᵢⱼ [(ξᵢ−ξⱼ)·(Xᵢ−Xⱼ)]².

This follows by differentiating each inverse cube. The
operator B₀ has eigenvalues one on ξ and zero on Jξ.
Its other two eigenvalues are positive, with sum one
and product 3P/(4M²). Here is the trace calculation.

Each summand is a rank one operator of trace (mᵢ+mⱼ)/M,
by taking the squared norm of the difference functional
in the mass metric. For two distinct pairs sharing i,
the trace of their product is mⱼ mₖ/(4 M²). Indeed the
inner product of the two difference functionals in the
dual metric has magnitude P/(2 M mᵢ), using the cosine
of the angle at i. Multiply its square by the two weights.
Therefore

    tr B₀ = 2,       tr(B₀²) = 2 − 3P/(2M²).

Subtract the two known eigenvalues and use the square
of the remaining sum to get the product.

Write Bₛ for the restriction to the shape line over
the reals. In the rotating axes take

    a = exp(−iφ) w,      b = exp(−iφ) w′ − J a,     X = (a,b).
    A₀ X = (b, 3Bₛ a − 2J b).

In the rest of the note the norm on X is Euclidean.
In orthonormal principal axes of Bₛ, the characteristic
polynomial is

    det(t² Id + 2t J − 3 Bₛ) = t⁴ + t² + 27P/(4M²).

Since 1/5 ≤ P/M² ≤ 1/3 the roots are ±α ± iβ, with
α > 1/2, β > 4/5 and α²+β² ≤ 3/2. Indeed their squares
have real part −1/2 and modulus √(27P/(4M²)).
Let P₋,P₊ be the projectors onto the negative and positive
real parts. For t ≥ 0,

    |exp(t A₀) P₋|, |exp(−t A₀) P₊| ≤ 1024 exp(−t/2).

Each individual spectral projector is the product of
three factors (A₀−λ Id) divided by three root differences.
Use |A₀| ≤ 6, |λ| < 2 and root differences above one
in magnitude. Add two such bounds.

## 3. Forward safety forces decay

On the actual trajectory

    X′ = A₀ X + R,            |R| ≤ 10⁻¹² |X|.                    (1)

To verify this, for a common configuration Z ξ the force
is −Z ξ/r³, with no shape part. At r ξ the derivative
is r⁻³ times the derivative at ξ. By self-adjointness
it preserves both orthogonal subspaces. The nonlinear
Taylor remainder about r ξ in the rotated frame has
norm at most 10⁵ |w|². Indeed on the segment all gaps
exceed .9, a pair displacement is at most |w|/√p,
and the second derivative of the inverse square vector
field has norm at most 24/.9⁴ by differentiation.
The mass fractions sum to one and the norm can be
estimated on differences. The only rotation corrections
in the two equations are −(φ′−1) Ja and −(φ′−1) Jb,
respectively, by differentiating a,b. Section 1 now
gives (1).

At each time choose a matrix C of norm at most 10⁻¹²
taking X to R, for example R Xᵀ/|X|² and zero at zeros.
For any starting time use t ≥ 0 relative to that time.
Since X stays bounded, integration on the two spectral
spaces gives

    X(t) = exp(t A₀) P₋ X(0)
         + ∫₀ᵗ exp((t−u) A₀) P₋ C(u) X(u) du
         − ∫ₜ^∞ exp((t−u) A₀) P₊ C(u) X(u) du.

With C fixed along this motion it is a contraction both
in the supremum norm and in the norm with weight exp(t/4).
Indeed the sum of the kernel bounds after weighting is
at most 8192 before multiplication by 10⁻¹². Iteration
in the latter space therefore gives a bounded solution,
which agrees with the original by uniqueness in the former.
In particular

    |X(t)| ≤ 2048 exp(−t/4) |X(0)|,
    |P₊ X(0)| ≤ 10⁻⁵ |X(0)|.

The second bound follows from the last integral at zero.
It applies at every starting time.

The position part alone controls the entire error,

    |X| ≤ 5 |a|.                                                   (2)

Indeed on the negative space the polynomial
A₀²+2α A₀+(α²+β²) Id vanishes. Its first component says

    (2α Id − 2J)b = −(3Bₛ + (α²+β²) Id)a

on that space, so there |b| ≤ 2.25 |a|. Use the small
positive component just bounded to get (2) on the orbit.
If X vanishes even once the solution is equilateral for
its full duration by uniqueness. Otherwise the position
error is nonzero at every time.

## 4. The pericentre of the limiting ellipse

The common equation and energy have only quadratic
shape errors. In fact orthogonality removes the cross
terms in kinetic energy and spin. The potential gradient
at a common configuration is common, and the acceleration
derivative there preserves shape as shown above. Hence

    Z″ = −Z/r³ + O(|X|²),
    |Z′|²/2 − 1/r = −(1−δ)/2 + O(|X|²),
    ⟨JZ,Z′⟩ = l + O(|X|²).

In particular the Kepler eccentricity vector of Z,Z′
has squared length tending to 1−(1−δ)l² = 1−K, using
the energy and spin identity. This excludes K > 1.

For completeness one can compare with a **single**
limiting Kepler orbit including the phase. Write Φ_t
for the unit Kepler flow on position and velocity.
The osculating states (Z,Z′) lie in a compact set of
negative Kepler energy and positive spin bounded away
from zero by section 1. The derivative of Φ_t on a
slightly larger such set is O(1+|t|). Indeed the Kepler
period for specific energy E is 2π(−2E)^(−3/2), by
the eccentric anomaly formulas in note 77. Subtract
an integer multiple of the period to leave bounded
time, keeping that integer fixed on differentiation.
The period derivative costs at most a constant times
the integer. The short-time derivatives are uniformly
bounded by compactness and nonzero pericentre.

The derivative in t of Φ_(−t)(Z(t),Z′(t)) thus has
norm O((1+t)|X(t)|²), by cancellation of the Kepler
part. This is integrable with an exponentially small
tail. The states lie in a compact elliptic family by
their Kepler energies and spins. There is a limit and
applying Φ_t again loses only another factor O(1+t).
This gives the claimed exponential approach.

The limiting semimajor axis is 1/(1−δ) and its
eccentricity is e = √(1−K). A smaller pericentre
than one would repeatedly violate the floor by convergence.
Hence e ≤ δ.

Suppose e = δ > 0, so the limiting pericentre equals one.
Near each sufficiently late pericentre, the actual common
radius r has a local minimum with r′ = 0 and r tending
to one along these minima. Indeed choose fixed small time
intervals about the limiting minima with strictly larger
endpoint radii and use uniform convergence there. At each
such minimum,

    l²/(2r²) − 1/r + (1−δ)/2 = O(|X|²).

The left side vanishes at one with derivative −δ since
l² = 1+δ. Thus r = 1 + O(|X|²) there. The constant can
depend on the fixed positive δ.

But the linear changes in the three side lengths are

    cᵢⱼ = (ξᵢ−ξⱼ)·(aᵢ−aⱼ).

They have weighted mean zero by orthogonality to ξ and
weighted sum of squares ⟨a,Bₛ a⟩. This is bounded below
by a positive constant times |a|². Hence one is at most
−c |a| for some fixed c > 0, for instance by compactness
on the unit circle of shape vectors. The corresponding
gap is r + cᵢⱼ + O(|a|²). By (2) this is strictly less
than one at sufficiently late minima unless the motion
is equilateral. This proves the endpoint exclusion.

## 5. Three inputs and a velocity test

Take masses 1,2,3, floor 1 and vertices

    0,    (r,0),    (r/2, r t/(1−t²)),
    r = 1+10⁻⁵⁰,    t = floor(10⁶⁰/√3)/10⁶⁰.

Set velocities to J times the positions plus k times
the positions, for k = 0 or k = 3·10⁻⁵⁰. Compute the
centre kinetic energy T and take G = 2T/U with
U = Σ mᵢ mⱼ/rᵢⱼ. This is rational, since the two
equal sides have length r(1+t²)/(2(1−t²)).
The tests check that all gaps exceed one and both
starts satisfy (1) of note 79 strictly. We have
0 < δ < 10⁻⁴⁸. The first start has K > 1, the second
K < 1−δ². Both therefore have strict hits.

There is also an exclusion **inside the spin interval**.
In the entire regime of this note, suppose the initial
centre velocities are a common combination of the positions
and their quarter turns. Then only an equilateral start
can respect the floor forever. To see this, on the negative
space the relation in section 3 also gives

    |b| ≥ (α²+β²) |a| / (2√(1+α²)) > .3 |a|.

Thus on the actual orbit |b| ≥ .25 |a| by the small
positive component and (2). Yet if Q′ = λ Q with a
complex scalar λ, section 1 gives |λ−i| ≤ 10⁴√δ after
the possible reflection. Consequently |b| = |λ−i| |a|
at launch and a must vanish. This rules out every
rational planar start with this velocity condition,
including those with K strictly inside the interval.
For instance take the same data as above with
k = 1/(2·10⁵⁰). The exact comparisons give 1−δ² < K < 1
and the same strict size and gap inequalities.

~~~sh
uv run pytest tests/test_b_high_spin_examples.py
~~~
