# 65. An exact local decision around a rotating line

There is a rational start with three unequal masses at which
we can decide **every planar rational direction**, including
directions tangent to the family of collinear solutions. The
method uses a growing mode and two finite interval calculations.
Waiting for the growing mode takes arbitrarily long. Only the
last parts of the two motions need step enclosures.

Here are the quantifiers. All data are planar with G = 1 and
the masses fixed below. The floor is 1/1000.

* Take any curve of positions and velocities given by rational
  functions with rational coefficients, regular at zero, through
  the specified start. On each side of zero the outcome is
  constant sufficiently close to zero and can be calculated
  from the coefficients. The possibilities are bounded forever
  with no hit, a strict hit, or permanent escape with no hit.
* There is also a pointwise test. It succeeds eventually on
  **every** such curve, even at arbitrarily high orders of
  contact with the collinear family. For every fixed α > 4/5
  it decides **all** inputs of common denominator Q within
  Q^(−α) of the specified start for Q large enough.
* In particular every neighbourhood of this rational bounded
  start contains rational starts with both other outcomes.
  Even changing only one component of one velocity suffices.

The bounded answers use the Euler shape. The escaping and
hitting starts need no symmetry. There remains a thin set of
unclassified rational points near the rotating line. The
statements about each curve have no common radius for all
directions.

I read the Euler construction in [note 44](44-b-velocity-fibres.md),
[b_departure](../b_departure.py), the error coordinates of
[three_body_ellipsoid](../three_body_ellipsoid.totum.py), the
clearance calculation in [settled_by](../settled_by.totum.py)
and [b_branch_box](../b_branch_box.py). No paper is used.
[b_euler_mode](../b_euler_mode.totum.py) checks scalar identities.
[b_euler_exit](../b_euler_exit.py) uses rational arithmetic.
The equations, spectral decomposition, nonlinear comparison,
number theory and joins to the ellipsoid and escape proofs are
by hand. The proof assumes the validity of those solver steps
including the initial error cover. Floats helped choose the
masses and times only.

## 1. Units and the central configuration

Do the calculations before scaling. Use indices 0,1,2. Set

    m = (1657/2050, 4193/18450, 1/100),
    x = (−19/82, 63/82, 52/41),    d = 1/2,
    w = (171913/29625503, −1107/17879, 16772/17879),
    D = 60224/27675.

The reference positions are (xᵢ,0), velocities (0,xᵢ).
For the actual input divide positions by 484 and multiply
velocities by 22. In fact the rescaled orbit is r(22³ t)/484
by substitution in the forces. The original floor in these
calculation units is .484. In particular all three initial
distances .5, 1, 1.5 clear it. The reference kinetic energy
is half the potential magnitude, by dotting the accelerations
with the mass weighted positions. Energy stays negative on
the small neighbourhood used below.

Define the matrix B by

    (Bv)ᵢ = Σ_{j ≠ i} mⱼ (vᵢ−vⱼ)/|xᵢ−xⱼ|³.

Direct fraction checks give Bx = x, Bw = D w. Both vectors
have mass weighted sum zero. Thus the reference orbit rotates
rigidly at unit speed. In a frame rotating at that speed,
remove the centre and write positions as

    rᵢ = xᵢ (e₁+X) + wᵢ W.

Here X,W are planar vectors. Indeed x₁−x₀ = w₂−w₁ = 1,
x₂−x₁ = d and −.1 < g = w₁−w₀ < 0. If the two successive
position differences are a,b the inverse is

    W = (b−d a)/(1−d g),      X = a−g W−e₁.

For derivatives use the differences of v−Jr at launch, where
v is inertial velocity and J is a quarter turn anticlockwise.
Omit the subtraction of e₁ for these derivatives.

Write U = (X,X′), V = (W,W′), with maximum component norms.
If V is zero at launch it stays zero. The inertial common
vector then solves the Kepler problem with mass one, by Bx = x.
For |U| ≤ 10⁻⁴⁶ its initial position and velocity are within
10⁻⁶ of the circular ones. Its specific energy differs from
−1/2 by less than 10⁻⁵ and its angular momentum from 1 by
less than 10⁻⁵ by substitution. Thus the semimajor axis is
between .999 and 1.001 and the eccentricity below .01 by
e² = 1 + 2 I h². The minimum gap exceeds .484 forever.

## 2. The coefficient that chooses the exit

In the rotating frame r″ = r−2Jr′ + gravitational pull.
The derivative of the field z/|z|³ along the reference
line is diag(−2,1)/|z|³. Hence the equations are

    U′ = A₁ U + N₁,        V′ = A_D V + N_D,
    A_k (x,y,p,q) = (p,q,(1+2k)x+2q,(1−k)y−2p).

The N terms start at degree two. A_k has characteristic
polynomial

    t⁴ + (2−k)t² + (1+2k)(1−k).

For k = D the roots are ±λ, ±iω with

    λ² = (D−2 + √(9D²−8D))/2,      ω² = λ²+2−D.

Here 3/2 < λ,ω < 7/4 and 5 < λ²+ω² < 6. With A = A_D
the growing projector is

    P = (λ + A)(A²+ω²)/(2λ(λ²+ω²)),

where scalars stand for multiples of the identity. This
follows by evaluation at the four roots. The normalized
growing vector is

    v = (1,s,λ,λs),          s = −2λ/(λ²−1+D).

We have |s| < 1 and |v| < 2. Put PV(0) = a v. The numerator
of a with denominator 2λ(λ²+ω²) for V(0) = (x,y,p,q) is

    f(λ) = xλ³ + pλ² + [(3+D)x+2q] λ + (D−1)(p−2y).             (1)

The discriminant 9D²−8D is 2145419776/85100625, in lowest
terms with nonsquare numerator. So λ² generates a real
quadratic field. The other embedding sends λ² to −ω²,
which is negative. Thus λ² has no square root in this
field and λ has degree four over the rationals. For rational
data (1) can vanish only if all four coefficients vanish,
which gives V(0) = 0. This is the arithmetic step.

The code bisects the positive root of the quartic, evaluating
(1) with the derivative bound Σ j 2^(j−1) |fⱼ| for j = 1,2,3.
It stops when the error is at most half the nonzero midpoint
value in magnitude. Dividing the resulting lower magnitude
by 24 gives a bound L with

    |a|/10 ≤ L ≤ |a|.

Indeed the lower numerator bound is at least a third of the
true magnitude and the denominator is between 15 and 21.
This also decides the sign without a fixed precision cutoff.

## 3. Control before the box

Use δ = 10⁻²⁴, ρ = max(|U(0)|,|V(0)|) ≤ 10⁻⁴⁶ and
w₀ = |V(0)| > 0. Choose H as in the code, two plus the
bit length of the denominator of L less that of its
numerator, with minimum one. Then 2ᴴ L ≥ 1. Put

    b = 1000(1+H)ρ,        c = 1000 w₀.

Require the two tests

    b ≤ 10⁻⁴³,       500000(6bH² + bc/L) ≤ 10⁻¹⁹.                (2)

Let z(t) = |a| exp(λt). It reaches δ at some T ≤ H.
The comparison below proves that this time is available on
the true motion. There is no need to enclose T or the angle
turned through it.

Here are elementary propagator bounds for t ≥ 0 in the
maximum row sum norm.

    |exp(A₁ t)| ≤ 100(1+t),
    |exp(A_D t)−exp(λt) P| ≤ 100,     |exp(A_D t)| ≤ 100 exp(λt).

For A₁ the exponential equals
Id + t A₁ + (1−cos t) A₁² + (t−sin t) A₁³ by the polynomial
identity, with the three matrix norms at most 5,10,10.
For A_D the first two norms are at most 8,16 by substitution.
Thus Q = (A²+ω²)/(λ²+ω²) has norm at most 4. On Q the
two projectors (Id ± A/λ)Q/2 have norms below 13 each.
The other term is (cos(ωt) Id + sin(ωt) A/ω)(Id−Q),
of norm below 32. This also gives |a| ≤ 13 w₀.

For r = max(|U|,|V|) ≤ .001, all segments from the reference
to the new pair differences have length from the origin
above .48. The displacement of a difference has Euclidean
norm at most 2.5√2 r since all w differences are at most
one. The force z/|z|³ has second derivative of norm at most
6/|z|⁴. In a repeated unit direction the squared numerator
is 9−18s²+45s⁴ with s the cosine to z, at most 36.
Polarizing at the sum and difference of two unit vectors
gives the same bound on mixed derivatives. The mass sum is
below 1.1 and both inverse projections from body coordinates
have row sum at most 3. Thus the second derivative norm
of either nonlinear term is below
3·1.1·6·12.5/.48⁴ < 5000. Since N_D(U,0) = 0,

    |N₁| ≤ 2500 r²,         |N_D| ≤ 5000 r |V|.

The latter follows by subtracting at fixed U and bounding
the first derivative by 5000 r along this segment.

Try |U| ≤ 3z+b, |V| ≤ 3z+c up to time T. Then r ≤ 3z+b.
Variation of constants gives

    |U| ≤ b/10 + 3000000 z² + 500000 b²(1+H)²,
    |V−sign(a) z v| ≤ c/10 + 3000000 z²
                           + 500000 z (6bH + bc/L).              (3)

Indeed for the first use (3z+b)² ≤ 18z²+2b², the propagator
bound 100 exp(λt) on the square of z and 100(1+t) on the
constant. The convolution of exp(λt) with z² is at most
z²/λ. For the second expand (3z+b)(3z+c) ≤ 9z²+6bz+bc.
The convolution with z is tz and with 1 at most z/|a|.
The free nongrowing terms are covered by b/10,c/10.

Since (1+H)² ≤ 4H², (2) makes the last contribution to
the first bound less than b/10. In the second it gives
at most 10⁻¹⁹ z. These estimates strictly improve the trial
bounds since |v| < 2 and 3000000 δ < 1. All gaps stay
above .49 and the velocities stay bounded. This excludes a
first failure or a breakdown of the solution before T.

At T both |U| and |V−sign(a) δ v| are below 4·10⁻⁴².
Use the frame at T to orient the inertial axes for the next
calculation. To get positions combine the two errors with
weights xᵢ and wᵢ. For inertial velocities also add J times
the position error. Since |xᵢ| < 1.3 and |wᵢ| < 1, every
component lies within 10⁻⁴⁰ of the corresponding centre
computed with U = 0 and V = sign(a) δ v. These are the
two boxes in `branch_box`, rounded out further for the
square roots. The centre of mass has been removed throughout.

## 4. Two finite checks

Start from the full boxes of section 3. The interval calculation
uses 160 bits. Its time is measured from the box in the original
units before scaling. The following inequalities are rational
comparisons.

| Sign of a | Time | Steps | Certified conclusion |
| --- | --- | --- | --- |
| Positive | 49 | 60 | All gaps above .498 through 49, then permanent escape of body 2 |
| Negative | 33 | 35 | At 33 the gap between 1 and 2 is below .36 |

On the positive side the departure bound gives radial speed
above .344, inner gap above .902 and both outer gaps above
9.7 thereafter. On the negative side the solver continues
the point mass equations with a lower clearance check of .001
in the calculation units. A gap strictly below .36 on this
continuation proves an earlier crossing of .484. There is
no assumption that the physical bodies keep moving after
a threshold hit. Even the 1% tolerance around the floor
does not overlap the positive clearance.

The error cover matters here. The input to a step solver
ordinarily describes one start. In `b_branch_box` use the
midpoints and bound the error of each scaled Jacobi component
by tᵢ, summing the input radii with absolute coefficients
and allowing an extra rounding unit. At the second Jacobi
coordinate the two downward rounding errors enter with
opposite signs and weights 1 and a fraction in [0,1].
The error cover with diagonal entries n tᵢ² for n coordinates
bounds every squared linear functional by Cauchy. Round the
diagonal additions up in the solver units. This covers both
rounding and input error at once. The centre error is added
separately using its uniform motion. At each accepted step use
the polynomial length bound times 255/256 as in settled_by.
For the departure criterion bound the energy of **all** starts
in the initial box, using upper bounds on relative speeds and
distances in the pair formula for centre energy. An energy
computed at the midpoint would not suffice.

## 5. What the test decides

On a rational function curve as in the introduction use the
first nonzero coefficient of V at zero. If V vanishes identically
the answer is the Kepler case. Otherwise its first term is
tʲ Vⱼ for some j ≥ 1 and nonzero rational Vⱼ. The rational
coefficient is essential. By (1) the sign of a for small
nonzero t is the sign given by Vⱼ times the sign of tʲ.
Moreover |a| and w₀ are comparable to |t|ʲ, whereas ρ is
O(|t|). Thus H is O(1+|log |t||) and (2) holds eventually.
The leading coefficient sign test is finite. The pointwise
test needs no knowledge of the curve. For example adding
±10⁻⁵⁰ to the last body's first velocity component at the
scaled reference start passes it, giving escape for plus
and hit for minus.

Here is a uniform version using the denominator. Suppose
all the input positions and velocities are integral multiples
of 1/Q. Fixed rational factors in the scaling and inverse
projection cost a fixed denominator. For V nonzero,

    |a| ≥ C Q⁻⁴ w₀⁻³                                           (4)

with C > 0 independent of the input. Indeed the four
coefficients of f in (1) have magnitudes at most a fixed
constant times w₀ and denominators dividing a fixed multiple
of Q. Form the rational matrix f(A_D). Its determinant is
the product of f over the four roots. It is nonzero by
irreducibility and has denominator dividing a fixed multiple
of Q⁴. The other three values have magnitude at most a fixed
constant times w₀. This proves (4).

When ρ = O(Q^(−α)) for fixed α > 4/5 we get H = O(log Q)
and bc/L = O((1+log Q) Q⁴ ρ⁵), tending to zero uniformly.
All the tests then pass for large Q. This applies in particular
to distance at most Q^(−α) from the scaled reference start
by the fixed linear changes. No assumption is needed on
which body is far or whether a handover occurs.

Approximation to the kernel of the growing projector is still
an issue outside these ranges. There is no fixed punctured
ball on which (2) has been justified for every fraction.
A sequence with varying direction can approach that kernel
far faster than any of the fixed curves considered here.
Nothing in the calculation proves that such starts must
have either exit.

~~~sh
uv run pytest tests/test_b_euler_exit.py tests/test_b_branch_box.py
uv run totum --evidence three_bodies/b_euler_mode.totum.py
~~~
