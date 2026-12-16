# 87. Does the binary hit on a very long trip?

A binary with pericentre only just above the floor can
cross it on one distant trip. The sign of the accumulated
torque matters. For an eccentric binary a single quartic
polynomial gives the minimum of a signed clearance quantity,
up to a uniform error of order S^(−5/2). Its first two
changes have orders S^(−3/2) and S^(−2). Here S is the
initial distance of the far body in inner semimajor axes.

This includes motion in space. The bound covers **all**
of the trip through the maximum and back, or out to
infinity for an escape. The duration need not be bounded.
It gives a further restriction on the two limiting motions
in [note 41](41-b-matched-limits.md), given below.

I read the moment primitive of [note 18](18-b-kepler-mean.md)
and the force and matching arguments of note 41. For
section 10 I read the rational comparison of note 67 and
the energy and spin routines cited in its test. No external
paper is used. [The scalar checks](../b_grazing.totum.py)
cover the spin threshold, moments and polynomial identities.
The dynamics, integrations, existence of pericentre passages
and joins to [the rational test](../b_grazing.py) and
[the examples](../../tests/test_b_grazing.py) are by hand.

## 1. The polynomial

Use the notation of note 18. Scale lengths by the initial
inner Kepler semimajor axis and time so G times total mass
is one. Thus κ and μ = 1−κ are the inner and outer mass
fractions. Write q,u for inner displacement and velocity,
Y,V for the third relative to the pair centre, r,R for
their lengths and N = Y/R. Put

    s = q × u,       h = Y × V,      v = R′,
    b = u × s / κ − q/r,      e = |b|,       1/a = 2/r − |u|²/κ.

A subscript zero means the initial value. Use the following
explicit range for the finite estimates,

    κ ≥ 1/4,      1/10 ≤ e₀ ≤ 9/10,      a₀ = 1,     |h₀| ≤ 4,
    S = R₀ ≥ 10¹²,       2000/S² ≤ v₀ ≤ 2/√S,       0 < d ≤ .95.

With fixed positive κ, a fixed bound on |h₀| and e₀
in any compact subinterval of (0,1), the orders below
hold with modified constants by the same estimates.

Use the **initial** orthonormal axes i = b₀/e₀ and
j = (s₀/|s₀|) × i. Define

    X = N₀ · i,         Y₁ = N₀ · j,       D = h₀ × N₀,
    F = X Y₁,           F₁ = (D · i) Y₁ + X (D · j),
    P(w) = 1/S − v₀ w + w²/2,            w = v₀−v,
    J = |s|² − κ d (2−d/a),
    B(w) = J₀ + 15 μ |s₀| e₀² ∫₀ʷ P(z)(F+z F₁) dz.              (1)

Consider the orbit until it crosses R = S inwards, or
forever if it does not return. For the calculation continue
under Newton's law even past a violation of the floor.
Section 2 gives a separate positive lower bound on all
gaps up to the stated endpoint. The continuation serves
only to locate a strict breach of d. Set

* W = 2v₀ for v₀² S < 2(1−26/S). There is a return.
* W = v₀ − √(v₀²−2/S) for v₀² S > 2(1+26/S). There is
  escape with speed to spare.

For the strip between these cases see
[note 88](88-b-grazing-transition.md). In either case take m to be the minimum of B on
[0,W]. In the escape case W may instead be rounded down
by at most v₀/S.

    m >  10⁸ S^(−5/2)   implies all gaps strictly above d.
    m < −10⁸ S^(−5/2)   implies a strict hit during the trip.     (2)

This gives a permanent verdict in the clear escape case.
It makes no claim about the next close encounter on return.

## 2. A uniform exterior interval

First work up to the first failure of the bounds

    .5 ≤ a ≤ 2,   .05 ≤ e ≤ .95,    |h| ≤ 5.

The instantaneous Kepler inequalities give .025 ≤ r ≤ 4
and |u| ≤ 20. The force estimates of notes 18 and 41 give

    Y″ = −N/R² + U,       |U| ≤ 60/R⁴,
    q″ = −κ q/r³ + T,     |T| ≤ 12/R³,
    |T − μ(3NNᵀ−Id)q/R³| ≤ 300/R⁴.

Indeed for T integrate the derivative of the inverse
square field along the segment between the endpoints
of the binary, at distances at least R−4. Its first
and second derivative norms are at most 2/(R−4)³ and
24/(R−4)⁴. For U use the vanishing linear term at
the centre of mass as in note 41.

Consequently w is strictly increasing, with

    w′ = Λ/R²,        Λ = 1−|h|²/R−R² N·U,     |Λ−1| ≤ 26/S.

By integration from a maximum on descent,
|v| ≤ 2/√S. This also holds on ascent by monotonicity.
For every prefix,

    0 ≤ w ≤ 4/√S,     ∫ dt/R² ≤ 8/√S,       |V| ≤ 3/√S.

Each additional inverse radius in an integral saves
another 1/S. Now |h′| ≤ 60/R³, |s′| ≤ 48/R³ and
|b′| ≤ 2r |u| |T|/κ ≤ 7680/R³. The inner specific
energy ε = −κ/(2a) satisfies |ε′| ≤ 240/R³. These
bounds preclude a first failure. Positive gaps and
bounded velocities give continuation. An unending ascent
has R unbounded by strict radial concavity. A finite
maximum leads back to S since v strictly decreases.

We need a stronger energy estimate. To leading order
u·T is the q derivative along u of

    Ψ = μ (3(q·N)²−r²)/(2 R³).

The acceleration remainder costs at most 6000/R⁴ in
ε′, hence at most 48000 S^(−5/2) in the integral.
This alone suffices for (2). For the sharper order used
below take instead the exact tidal potential, normalized
to vanish at q = 0,

    Ψ*(q,Y) = ∫₀¹ T(tq,Y) · q dt.

The derivative of T in q is symmetric by the two
inverse-distance potentials, so ∇q Ψ* = T. The same
segment estimates as above give |Ψ*| ≤ 32/R³ and
|∇Y Ψ*| ≤ 300/R⁴, using the bound on the second
derivative of the field and the factor t in the integral.
Thus

    |ε−ε₀| ≤ 64/S³ + 300 ∫ |V| dt/R⁴ ≤ 7300/S³.                 (3)

In particular a is above .99, and d < a throughout.

## 3. Averaging the torque

By the integral bounds, |s−s₀| ≤ 384 S^(−3/2).
In expanding |s|² the quadratic error is at most
384²/S³. The leading linear change is

    6 μ ∫ s₀ · ((q qᵀ N) × N) dt/R³.

The integrated error here from the force remainder
is at most 19200 S^(−5/2). The tensor q qᵀ can be
replaced by its initial Kepler mean M₀. To see this use
the tensors M and W₁ in note 18 sections 2 and 3. On
the present bounds they satisfy

    |M| ≤ 12,       |M′| ≤ 10⁴/R³,       |W₁| ≤ 240,
    |W₁′ − (q qᵀ−M)| ≤ 3·10⁵/R³.

The effect of replacing M by M₀ before the factor 6 μ
is at most 8·10⁴ S^(−3/2) times 8 S^(−3/2).
The last remainder similarly costs at most
24·10⁵ S^(−9/2). Integrate W₁′ by parts. The endpoint
cost is at most 480/S³. The weight R⁻³ has total
variation at most 2/S³ and ∫ |N′| dt ≤ 40/√S. Thus
all three errors together before the factor 6 μ
cost at most 10⁶/S³.

In axes i,j the diagonal moments of M₀ are 1/2+2e₀²
and (1−e₀²)/2, with zero mixed term. For instance
use the eccentric anomaly parametrization
(cos t−e₀,√(1−e₀²) sin t) with time weight 1−e₀ cos t.
The remaining integrand after the factor 6 μ is therefore

    (5/2) |s₀| e₀² (N·i)(N·j) / R³.

The sign of this expression records cancellation between
positive and negative instantaneous torques.

## 4. Polynomial dependence on radial speed

Use w as the independent variable. Then

    d(1/R)/dw = −(v₀−w)/Λ,       dN/dw = (h × N)/Λ.

Since |1/Λ−1| ≤ 27/S we obtain

    |1/R−P(w)| ≤ 216/S²,          |N−N₀−wD| ≤ 1000/S.

For the second estimate use |h−h₀| ≤ 480 S^(−3/2),
|N−N₀| ≤ 40/√S and integrate over w ≤ 4/√S.
Hence the product (N·i)(N·j) differs from F+w F₁
by at most 4000/S. Since dt/R³ = dw/(R Λ),
the integral of the product against dt/R³ differs
from the integral in (1) by at most 30000 S^(−5/2).
Combining these bounds with (3) and section 3 yields

    |J−B(w)| ≤ 10⁶ S^(−5/2)                                     (4)

at every time, including on an unending leg. Indeed the
change in the 1/a term of J costs at most 14600/S³.

For the endpoints, integrate d(v²)/dR = −2Λ/R² on
ascent. This gives the two strict tests in section 1 and,
for an escape, |v∞²−(v₀²−2/S)| ≤ 52/S². Thus the
true final value of w differs from the predicted one
by at most 8/S, or 9/S with the allowed rounding.
P vanishes at the unrounded prediction and its derivative
has magnitude at most 2/√S between these endpoints.
Thus |P| ≤ 18 S^(−3/2) on the mismatch. On return at
w = wₑ > 0 we have

    |−v₀ wₑ + wₑ²/2| ≤ (27/S) (2/√S) wₑ,

so |wₑ−2v₀| ≤ 108 S^(−3/2). On this mismatch |P| ≤ 2/S.
With |F+w F₁| ≤ 2 the error in the infimum of B from
either endpoint replacement is below 10⁴ S^(−5/2).

## 5. A negative minimum gives an actual hit

For p = a(1−e) the instantaneous inner pericentre we
have r ≥ p and

    J = κ (p−d)(2−(p+d)/a).

The last factor is positive since d < a. This proves
the clearance assertion by (4) and the endpoint bound.
The other two gaps exceed S−4 throughout.

A negative instantaneous value need not itself be a hit.
Here each time in the interval is within 1000 time units
of a true inner pericentre passage **in the interval**.
Indeed the interval lasts at least 1000, since even the
time to a maximum is at least v₀ S²/2. Use the moving
orthonormal axes b/e and (s/|s|) × (b/e). The continuous
lift of the polar angle of q in this frame has derivative

    |s|/r² − ((s/|s|) × (b/e)) · (b/e)′.

This follows by differentiating the two coordinates of
q/r. Since |s₀| ≥ √(.25 · .19), |s| > .2, r ≤ 4
and |(b/e)′| ≤ 2·10⁵/R³, this derivative exceeds .01.
Every interval of length 1000 therefore contains a
multiple of 2π, where r = p. Over that interval
|J′| ≤ 1000/S³ by the bounds for s′ and ε′. Its
change is at most 10⁶/S³. This and (4) leave slack
in (2), even if the infimum is approached only at
infinity. Thus a strict hit occurs at a finite time.

## 6. Exact input arithmetic

The algorithm assumes the two initial Jacobi lengths are
rational and returns no decision otherwise. Write A for
the physical initial inner semimajor axis and K for G times
total mass. Thus A⁻¹ = 2/r_physical − |u_physical|²/(Kκ).
Divide positions and the floor by A and multiply physical
velocities by √λ with λ = A/K. All normalized spins have
this same radical factor. The eccentricity vector is
rational because its velocity terms contain two factors.

Use z = w/v₀. The integrand of B in z is

    (1/S − v₀² z + v₀² z²/2) (c₀ + c₁ z),

where with b = b₀ and s = s₀,

    c₀ = 15 μ v₀ (b·N₀) ((s×b)·N₀),
    c₁ = 15 μ v₀² [ (b·D)((s×b)·N₀) + (b·N₀)((s×b)·D) ].

Both coefficients are rational since D = h₀ × N₀
supplies a second spin factor in c₁. For a return take
0 ≤ z ≤ 2. On escape use the smaller zero of the first
factor, rounded down by at most 1/S using an integer
square root. The first factor is nonnegative on either
interval. Evaluate the quartic at both endpoints and any
interior root of c₀+c₁ z. Compare m² S⁵ with 10¹⁶ and
use the sign of m. This is a finite test, independent of
the time to apocentre.

## 7. An interior minimum missed by three samples

[This example](../../tests/test_b_grazing_interior.py)
is planar. Take G = 1, masses 1/8,1/8,3/4, and start
the inner centre at rest at zero. Take

    q = (−8/5,0),      u = (0,−1/4),       n = 10¹²,      S = n²,
    t = −1/(6n),       N₀ = (1−t²,2t)/(1+t²),
    Y = S N₀,          V = N₀/n + J₂ N₀/S,      d = 2/5−1/(10 n⁴),

with J₂ the positive quarter turn. Then κ = 1/4,
a₀ = 1, e₀ = 3/5, |s₀| = 2/5 and the signed outer
spin is one. The normalized margin n⁴ B(z/n) equals

    n⁴ J₀ + (81/50) [n X Y₁ (z−z²/2+z³/6)
                      + (X²−Y₁²) (z²/2−z³/3+z⁴/8)].

At z = 0, 1 and 2 it is strictly above 10⁸/n. At
z = 1/3 it is strictly below −10⁸/n. These are exact
comparisons. The three positive values give strict
clearance at the outward crossing, the far maximum and
the inward crossing, the last using the endpoint estimate.
Nevertheless there is a strict hit **before the maximum**.
Indeed at z = 1/3 the margin J is negative with more
than the error needed in section 5. The time still left
to the turn is at least (2/(3n)) S²/2 > 1000. The
inward crossing and the maximum refer to the Newtonian
continuation. No passage through a singularity is needed.

## 8. Changing the sign of the torque

[The remaining examples](../../tests/test_b_grazing.py)
keep q,u,n,S as in section 7. First set h₀ = 0,
d = 2/5−1/n³ and N₀ = (3/5, ±4/5). Compare two radial
speeds. At v₀ = 1/n the positive choice returns safely
and the negative choice gives a hit. At v₀ = 3/(2n)
the positive choice escapes permanently without a hit
and the negative choice gives a hit. For each speed the
two choices have identical centre energy and angular
momentum. Only the direction of the outer motion changes.
The inner binding is 1/128 and the outer kinetic energy
is smaller, so the total energy is strictly negative.

For the second-order term alone take h₀ = 1 in signed
planar units as in section 7 and d = 2/5−1/n⁴.
Use v₀ = 1/n. For N₀ = (1,0) the trip returns safely.
For N₀ = (0,1) it gives a hit. The first-order term F
vanishes in both cases and F₁ has opposite signs.

For a spatial example take masses 1/12,1/6,3/4 with the
same q,u in the horizontal plane and the same initial
pair centre and velocity. Take d = 2/5−1/(2n³) and
N₀ = (2/3, ±2/3, 1/3) with V = 3 N₀/(2n).
All three masses differ. The two choices have identical
energy and angular momentum. Again the positive choice
escapes permanently with no hit and the negative choice
gives a hit. The tests include the same two choices with
all lengths scaled by 1/9 and velocities multiplied by 3.

## 9. A restriction at parabolic infinity

Consider any parabolic end of note 41 with nonradial
eccentric limiting ellipse. Use time units with G times
total mass one. Keep the original length unit. Now use
i,j,X,Y₁,F,F₁,D from the **limiting** data at infinity
instead of the launch data. Let σ = +1 on an outgoing
end and −1 on an incoming end in physical time. If the
limiting binary pericentre equals d, then as R tends to
infinity on that end,

    J = 15 μ |s∞| a∞² e∞²
        [−σ (√2/3) F R^(−3/2) + (F₁/2) R^(−2)]
        + O(R^(−5/2)).                                            (5)

This assertion allows arbitrary fixed positive masses.
It requires no initial rationality, no small mass ratio
and no specified convergence of the inner mean anomaly.

Indeed the elements of the inner ellipse stay in a
compact nonradial elliptic range on the tail by note 41.
Their deviations from their limits are O(R^(−3/2)) by
the element derivative bounds there, and the inner
energy error is O(R⁻³) by (3) with constants for these
compact bounds. The torque averaging of section 3 on the
tail from R to infinity therefore applies with the
limiting moments, which carry the factor a∞². The same
proof works in either time direction. The integral of
dt/R² in absolute time is O(R^(−1/2)) and the oscillatory
primitive costs O(R⁻³). Replacing the squared spin by
its linear expansion about s∞ costs O(R⁻³) as well.

Integrating radial acceleration from infinity gives
v = σ √(2/R) (1+O(1/R)). The exact derivative
dN/dR = (h × N)/(v R²) gives

    N = N∞ − σ √2 D R^(−1/2) + O(R⁻¹)

by integration, using first the O(R^(−1/2)) direction
bound of note 41. Hence (N·i)(N·j) equals
F − σ √2 F₁ R^(−1/2) + O(R⁻¹). To compute J(R)−J∞,
integrate the averaged derivative from infinity down to R
using dt = dR/v. The two powers give (5) since J∞ = 0.

If the first nonzero displayed term is negative then the
binary goes strictly inside the floor infinitely often
on the end. Its polar angle relative to the instantaneous
periapse keeps a positive lower speed for sufficiently
large R, as in section 5, so there are arbitrarily distant
actual passages through r = p. If the term is positive
then the whole sufficiently distant tail clears the floor.
For the negative case one may consider continued motions
with a smaller positive floor, so the calculation does not
require that an orbit violating d respect it.

In particular a **matched pair** of complete safe motions
in note 41 whose limiting binary grazes the floor must have

    F = 0,                 F₁ ≥ 0.                                (6)

The limiting axes and outer spin are exactly the same
in the two descriptions, while σ changes sign. A nonzero
F would force a hit on one end. A negative F₁ with F zero
would force hits on both. In space, (6) says that one
of the two in-plane components of N∞ vanishes, and also
restricts the rotation of N about the outer spin.

In the plane use signed outer specific spin H along the
binary normal. Then F₁ = H (X²−Y₁²). For H nonzero,
only the major axis of the binary is possible for H > 0,
and only the minor axis for H < 0. In particular the sign
test decides the eventual clearance on **either single
planar end** with limiting pericentre d and H nonzero.

These are necessary conditions at a grazing match. They
do not exclude a match whose limiting binary has pericentre
strictly above d. Nor do they prove that any particular
rational start reaches such an end.

## 10. Which levels allow the degenerate cases?

For rational input with G and d rational, suppose at least
one initial distance is irrational. Then E is irrational
by the rational square classes of [note 67](67-b-euler-cone.md).
In brief, the kinetic energy is rational. Each inverse
distance is a positive rational times the square root
of a rational number. The irrational contributions to the
potential all have one sign and cannot cancel within a
square class. The distinct classes are independent by
the sign characters of the multiquadratic field.

Work in physical units with masses mᵢ,mⱼ for the binary.
At a parabolic end the limiting semimajor axis is
a = G mᵢ mⱼ/(−2E). If the binary pericentre tends to d,
a cannot equal d by irrationality, so the limiting ellipse
is eccentric. Also write n = mᵢ mⱼ/(mᵢ+mⱼ). If the
limiting outer spin vanished, conservation would give

    |L|² = n² G (mᵢ+mⱼ) d (2−d/a).                               (7)

This is impossible because the left side is rational
and the right side irrational. Thus in the plane the
sign test (5) has a nonzero deciding term on any such
grazing end. It still takes the limiting orientation
as input. The exact initial fractions alone do not give
that orientation in this argument.

[The census](../../tests/test_b_grazing_levels.py) uses
outward energy bounds and exact spin for the 195 starts
of note 71 at G = 1, d = 1/1000. It checks each possible
binary independently. Of the 585 choices, seven have
a < d, excluding a safe parabolic end with that binary.
The remaining 578 have a > d and none satisfies (7).
Among the 90 choices on planar starts, four have a < d,
84 have a > d and spin squared above the right side of
(7), and two have a > d and spin squared below it.
The two are draw 799 with pair (1,2) and draw 1484 with
pair (0,1), using zero-based indices. In the latter two
cases the signed H must be negative at grazing because
the total spin magnitude is below the binary angular
momentum magnitude. Only a minor-axis match could then
graze safely. These level tests do not decide the fates
of the starts.
