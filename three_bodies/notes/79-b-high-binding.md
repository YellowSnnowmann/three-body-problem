# 79. An all-time restriction from the distance floor

There is a size constraint with no dependence on the
initial diameter when the binding energy is large enough.
It applies at **every** point of a motion that respects
the floor forever. It makes no assumption on the earlier
motion. In particular it applies through changes of pair,
without a trip decomposition.

Use positive masses, gravity constant G, distance floor
d > 0 and negative centre energy −W. Write

    M = Σ mᵢ,        P = Σ_{i<j} mᵢ mⱼ,
    bᵢⱼ = mᵢ mⱼ/P,      p = min bᵢⱼ,
    δ = 1 − 2 W d/(G P),
    y = Σ bᵢⱼ (rᵢⱼ²/d² − 1).

If δ < 0, every start has a strict hit in finite forward
time. For 0 ≤ δ < p every forward motion keeping the
three distances at least d must have

    0 ≤ y ≤ 4 p² δ/(p−δ)².                                        (1)

Thus violation at a single time proves a future hit,
including for rational starts in three dimensions with
no symmetry. If δ = 0 the only way to keep the weak
floor is rigid equilateral rotation at distance d.

I read the virial calculation in [note 15](15-b-excursion.md)
and the diameter argument in [note 17](17-b-diameter.md).
No external paper is used. The differential inequality,
integration, equality case and joins to the mechanical
quantities are by hand. [The scalar identities](../b_high_binding.totum.py)
check the factorization and threshold arithmetic.
[b_high_binding](../b_high_binding.py) applies the test for
rational input data, including irrational binding. It
collects radical terms by rational square class as in
note 67. Distinct classes are linearly independent over
the rationals by the sign characters of a multiquadratic
field. Thus cancellation is detected exactly. For the
remaining nonzero sums, increasing the precision of
integer square roots eventually resolves the sign.

## 1. The weighted deficit in attraction

Measure distances in units of d, time in units of
√(d³/(GM)) and energy in units of GP/d. For this proof
rᵢⱼ denotes a scaled distance. On a motion above the
weak floor the virial identity gives

    y″/2 = δ − Σ bᵢⱼ (1−1/rᵢⱼ).

Indeed 1+y is the scaled barycentric second moment,
with the mass inner product multiplied by M/P. This
proves the assertion for negative δ by strict concavity.
Here and below existence for all forward time under the
weak floor follows from bounded force and kinetic energy.
A singularity cannot precede a strict violation.

For a single gap with excess x = b(r²−1), its contribution
is b φ(x/b), with φ(u) = 1−1/√(1+u). On u ≥ 0 this
function is increasing and concave and φ(0) = 0.
Thus b φ(x/b) ≥ p φ(x/p) by concavity at proportion
p/b. Also Σ φ(xᵢ/p) ≥ φ(Σ xᵢ/p), by applying concavity
to each proportion xᵢ/Σ xᵢ when the sum is positive.
Consequently

    y″/2 ≤ −F′(y),     F(y) = p² (√(1+y/p)−1)² − δ y.

For t = √(1+y/p), F factors as

    p(t−1)[(p−δ)t − p−δ].

For δ ≥ 0 its last zero on y ≥ 0 is exactly the right
side of (1). It is nonpositive from zero up to that
point and strictly increasing beyond it.

## 2. There is no excursion outside the bound

Suppose y exceeds the last zero at some time. If y is
still increasing, y″ has a strictly negative upper bound
until y stops increasing, since F′ is increasing. Thus
we may start on a descending piece at a value y₀ above
the zero, including an initial horizontal tangent.

While y decreases,

    (y′)²/4 + F(y)

is nondecreasing, by multiplying the differential
inequality by y′. Thus the speed downwards is at least
2√(F(y₀)−F(y)) until reaching zero. The expression
under the root is positive for every 0 ≤ y < y₀.
After any initial decrease this gives a positive minimum
speed on the remaining closed interval by continuity.
The initial decrease is forced by y″ < 0 at y₀. Hence
y reaches zero with strictly negative derivative, which
is impossible on a full forward motion with y ≥ 0.

If δ = 0, (1) forces every gap to be one. In centre
coordinates each body then satisfies q″ = −q. The two
independent difference columns A,B obey the same
oscillator, with constant Gram matrix. At time π/2 the
initial velocity columns have this same Gram matrix.
The mixed term in the Gram matrix is skew before
symmetrization. To see that this gives a planar rotation
even in space, orthonormalize the columns by a fixed
linear change. Their initial velocities are orthonormal
with tangential parts given by a two by two skew matrix.
The normal parts therefore have Gram matrix (1−c²) Id
for a scalar c, but have rank at most one. Thus c² = 1
and both normal parts vanish. Conversely these rotations
are exact solutions.

The interval 0 ≤ δ < p is narrower than the energy
range in note 17. The gain here is a bound that tends
to the equilateral value and yields a strict-hit test
from arbitrary initial size. [Note 80](80-b-triangle-spin.md)
uses this bound to examine the spin at a small positive δ.
