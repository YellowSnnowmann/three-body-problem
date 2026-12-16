# 84. A tilt requires an initial change of shape

Suppose the initial triangle is equilateral. Use the mass
and binding range of [note 80](80-b-triangle-spin.md).
Project the initial centre velocities onto the plane of
the triangle. Remove their common dilation and rotation
by orthogonal projection in the mass norm. Let s be the
norm of the remaining shape velocity and h the norm of
the velocities perpendicular to the initial plane. Use
the scaled units of note 80 for both speeds.

If the three distances stay at least d forever then

    10⁻⁴ h² ≤ s ≤ 100 h².                                         (1)

Thus for a planar start only the Kepler family survives
the test. In space, **any nonzero tilt speed with zero
shape speed forces a strict hit**. This applies even when
the tilt is arbitrarily small compared with the clearance.
The direction of the required velocity is also constrained,
as in (5) below.

I read notes 80 to [83](83-b-velocity-uniqueness.md).
No external paper is used. [Three scalar identities](../b_tilt.totum.py)
check variance, a rational function and an eccentricity
comparison. The force expansion, spectral integrals and
joins to [the classifier](../b_high_binding.py) and
[the inputs](../../tests/test_b_high_binding.py) are by hand.

## 1. The vertical forcing

Suppose the weak floor holds. Use the fixed initial plane
and the variables of note 83. We have

    a(0) = Z(0) = 0,      Z′(0) = z,     |z| = h,
    H(0) = c(0),         |c(0)| = s.

For real vertical configurations W define a quadratic
shape vector D(W) by its pairing with any horizontal
shape vector b. Write Δ for a pair difference, with
weights pᵢⱼ = mᵢ mⱼ/P. Then

    ⟨b,D(W)⟩ = (3/2) Σ pᵢⱼ (Δξ · Δb) (ΔW)².

The sign comes from expanding the negative inverse cube
at squared horizontal distance one. We have

    .04 |W|² ≤ |D(W)| ≤ 4.8 |W|².                                (2)

For the upper bound use |ΔW| ≤ √10 |W| and Cauchy–Schwarz.
The same bound holds for the bilinear form with two
different inputs, replacing |W|² by the product of norms.
For the lower bound the map b ↦ (Δξ · Δb) takes the shape
plane into the weighted mean-zero plane of three real
numbers. Its squared singular values are the eigenvalues
of Bₛ in note 80, with sum one and product at least .15.
Hence it is onto and its adjoint there has least singular
value at least √.15.

Of the three squared differences of the three real heights,
the largest is at least |W|² and the smallest is at most
a quarter of the largest, by ordering the heights. The
weighted variance is the sum over unordered pairs of entries
of the product of their weights times the squared difference
of the entries. Thus the norm after removal of the weighted
mean is at least .1 · .75 |W|². Multiplying by 1.5 √.15
proves the lower bound.

## 2. An estimate relative to the tilt itself

For all t ≥ 0 in these fixed axes,

    |Z″+Z| ≤ 10⁻³⁷ |Z|.

Indeed each squared distance is in [1,1+50δ] and the
pair operator bound of note 81 section 3 applies. Put
λ = 10⁻³⁷. The harmonic oscillator integral and the
exponential bound for a scalar integral inequality give

    |Z(t)| ≤ h exp(λt),     |Z(t)−z sin t| ≤ h λt exp(λt).

For the nonlinear terms of note 83 section 2,

    |f₁| ≤ 10⁻¹² (|a|+|H|),
    |f₂ − D(Z)| ≤ 10⁻¹² (|a|+|H|) + 10⁻²⁴ |Z|².                 (3)

Here are the details. For a = 0 the shape force is the
projection onto shape of the pair force with factors
−r(r²+(ΔZ)²)^(−3/2) multiplying Δξ. The constant term
has zero projection. The linear coefficient in (ΔZ)² is
(3/2) r⁻⁴. It differs from 3/2 by less than 10⁻²⁷ since
|r−1| ≤ 10⁻²⁹. The scalar remainder is bounded by
10 (ΔZ)⁴ by the second derivative near one. Now use
|ΔZ|² ≤ 10 |Z|², |Z| < 10⁻¹⁷ and the same weighted
Cauchy–Schwarz bound as for (2).

Changing a from zero adds the shape linearization at ξ
plus an error at most 10⁴ (|r−1|+|Z|+|a|) |a|, from
the force Hessian bound of note 83. This is below
2·10⁻¹³ |a|. The remaining errors are the rotation
terms with |v/r−1| ≤ 2·10⁻¹⁶, and the subtraction of
T f₁. Use c = H + T a and ‖T‖ ≤ 2.25. This proves (3).

Use [W] = sup exp(−t/4) |W(t)| over t ≥ 0. By the
vertical estimates and bilinearity,

    [D(Z) − D(z) sin² t] ≤ 10⁻³⁴ h²,       [ |Z|² ] ≤ h².

Set N = max([a],[H]). Integrate a from zero and H from
infinity, using boundedness and the kernels of note 83.
There is no initial a term. We obtain

    [a] ≤ 20 ([H] + 2·10⁻¹² N),
    [H] ≤ 40 (5 h² + 2·10⁻¹² N).

Thus N ≤ 5000 h². In particular

    [f₂ − D(z) sin² t] ≤ 2·10⁻⁸ h².                              (4)

The relative error is essential when h can tend to zero
with the binding parameter held fixed.

## 3. Integrating the unstable component

Evaluating the backward integral at zero gives

    |c(0) + A D(z)| ≤ 10⁻⁶ h²,                                 (5)
    A = ∫₀^∞ exp(−Ut) sin² t dt = 2 U⁻¹ (U²+4 Id)⁻¹.

The bound follows from (4) with kernel integral at most
40 after weighting. For the formula use sin² t =
(1−cos 2t)/2 and integrate the exponentials. The
eigenvalues of U have positive real part so all inverses
exist. The scalar rational identity in b_tilt applies
after clearing denominators, also for these matrices.

We have ‖A‖ ≤ 20 directly from the integral. Also

    ‖A⁻¹‖ ≤ (4.25²+4) 4.25 / 2 < 50

by note 83. Combining (5) and (2) gives (1).

## 4. Exact decisions and a grid consequence

For physical velocities the squared speeds s²,h² are
obtained by multiplying the respective mass-weighted
sums of squared components by d/(GP). All projections
are rational. For example let n be any rational normal.
The common components removed are along q and n × q.
These are orthogonal and have squared norms in ratio
1 to |n|². [The code](../b_high_binding.py) compares
the squares of both sides of (1).

If h = 0 we must have s = 0 to avoid a hit. The resulting
equilateral Kepler solution has pericentre in floor units
(1−√(1−K))/(1−δ). Thus K > 1−δ² gives a bounded motion
strictly above the floor and K < 1−δ² gives a strict hit.
Equality cannot occur here on rational input. Indeed with
K = ratio · W and δ = 1−βW for positive binding W and
rational ratio and β > 0, equality forces W rational.
The kinetic energy is rational, so the equilateral side
is rational too, impossible by note 82 section 4.

Fix the rational masses, positions, G and d. On a grid
of velocities with common denominator D, nonzero s is
at least c/D for some effective c > 0 depending only
on these fixed data. This follows by clearing the fixed
denominators of the rational projection matrix and
using the minimum mass. Consequently (1) and the Kepler
test decide **every** such start in the binding band with
h² < c/(100 D). No upper bound on D is needed.

For an example use masses 1,2,3 and positions 0,(1,1,0),
(1,0,1). Put n = (1,−1,−1) and take

    G = (floor(10⁶⁰ √2)+1)/10⁶⁰,
    d = (floor(10⁴⁵ √2)−1)/10⁴⁵.

For velocity n × q at each vertex the initial side √2
is the apocentre. The pericentre is 2/(2G−√2), strictly
above d by rational squaring. For the second start add
10⁻⁵⁰ qₓ n to each velocity. The shape speed remains
zero while h becomes positive. The two exact tests give
a stay and a strict hit respectively. Both conclusions
use the hand arguments above.
