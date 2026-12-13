# 111. Fixing both energy and angular momentum

Here is a proposed extension of [note 110](110-b-fixed-complexity.md)
to a **single prescribed negative energy and angular momentum**.
It has no exceptional values of the nonzero spin. In the plane
it includes zero spin. Spatial zero spin is treated separately.

1. On the ordinary noncollinear part of this level a rational
   first integral in positions, velocities and distances is
   constant. The proof uses complex time at an auxiliary positive
   energy. The spin there can be imaginary.
2. On any open box of the exterior chart below, fixed-degree
   corrections to the binary energy cannot achieve uniformly
   superpolynomially small instantaneous drift, even if fitted
   separately for each radius. This does not forbid cancellation
   along one motion.
3. There is a test on the level for the existence of safe distant
   returns, safe escapes with speed to spare and safe escapes with
   zero limiting speed. These use different initial states. The
   escape solutions are safe forever forward. The returning
   solution is certified through its return to the section.

I read the chart, loop argument and field calculation of
[note 46](46-b-orbit-closure.md), the radial estimates in
[notes 15](15-b-excursion.md) and [41](41-b-matched-limits.md),
the elimination procedure of [note 109](109-b-work-power.md)
and note 110. No external paper is used. The argument is by
hand, including analytic continuation, the restriction of rational
functions to the level, estimates and joins to the sample.
[Chemlean](../b_level_drift.chem.py) checks scalar energy and
root identities. It does not check the complex argument.

## 1. Passing to positive energy

Fix positive masses. Use centre coordinates in dimension two
or three, and write E < 0 and L for the physical energy and spin.
For now require L nonzero in space. All products in complex
coordinates are bilinear. Include the three distances as
variables satisfying the three squared distance equations.

We use the field argument in note 46 section 6 over the complex
numbers. In the plane a squared distance now splits into two
distinct linear factors. Neither factor occurs for a different
pair, since two pair displacements are independent coordinates.
In space each quadratic is irreducible by rank three. Thus the
eight square-free distance products still form a field basis
over the rational position field. The field embeds into the
meromorphic germs on any open position patch with analytic
lengths. Solve the spin equations on a nonzero minor. There
are three free velocity coordinates. The energy equation in
them has quadratic part of rank three over the position field,
since it has that rank on real noncollinear configurations.
It is irreducible even after adjoining distances.

It follows by division as in note 46 that any identity between
rational functions on an open level patch is a field identity.
Here use noncollinear positions, a nonzero spin minor and a
nonzero partial derivative of the remaining energy equation
in a free velocity coordinate. Such patches will suffice.
In particular this applies to D F = 0 for a rational expression
F defined on the patch, where D is Newtonian differentiation.
The same identity holds on complex charts of this level wherever
defined. Conversely an identity on a complex open patch of
the same regular kind holds in the field. This avoids assuming
connectedness of the real level.

Use new coordinates x,v,r for positions, velocities and distances
and substitute

    X = −x,        V = i v,        distances = −r.

The new equations are attractive Newtonian equations with
energy −E > 0 and spin J = i L. Indeed physical energy is
minus the new energy, physical spin is −i times the new spin
and the physical derivative is −i times the new derivative
on transformed functions. The negative choices of the lengths
are permitted by the field identity. We will use the rational
first integral on this auxiliary level with **positive** length
branches near real scattering lines. No real physical solution
at negative energy is asserted to scatter into three free bodies.

## 2. Offsets on a complex spin level

Use the scattering coordinates of note 46 sections 1 to 3,
with all forces attractive. Write w for limiting velocity
in physical time on either end τ = ±1, A for the vector of
accelerations evaluated at the configuration w and B for the
mass-weighted wedge product. At the end the positions are

    x(t) = t w − τ A log |t| + b + O(log |t| / |t|),
    T(w) = −E,              B(b,w) = J.

Start with w real, noncollinear and scalene. In space also
require that L is not normal to its plane. These restrictions
give an open set on the real kinetic sphere. The offsets b
are complex. The analytic chart quoted here uses the convergent
integral equation (2) of note 46. In particular w can also
vary in a complex neighbourhood and any bounded set of complex
offsets can be used by taking time sufficiently large.

We recall the precise consequence needed from that proof.
If a polynomial in the state and its **distances** vanishes
identically on one such tail for a real w and complex b, it
vanishes on every tail with that w, end and B(b,w). Here are
the checks on extending the argument to these polynomials.

* On putting t = τ λ s, x = λ y, ε = 1/λ, the scaled offset
  is c = ε(b − τ A log λ). At a large fixed s, scaled distances
  are analytic roots of squared lengths, nonzero at the free
  line. Clear the finite powers of ε. The expansion after
  substitution gives equations polynomial in b and analytic
  in w, just as in note 46. They are jointly closed locally
  and allow translation of b by any multiple of A.
* Take a = A and start with b + λ a + τ A log λ so c = a+ε b.
  For the real free line τs w+a one pair e has its two simple
  roots disjoint from the other four, by note 46 section 3.
  Continue around both its roots and no others. All three
  distance branches return to the local choices at the free
  state. The same holds for small ε by continuity of the
  lifts along this fixed path. No representation with real
  b is needed. The first-order changes of limiting velocity
  and scaled offset are zero and −2πi ε Aₑ respectively,
  where Aₑ is the acceleration from that pair alone. This
  follows by integrating the force and minus s times the force
  on the loop as in note 46. The changes in w are O(ε²).
* Subtract the allowed (λ+τ log λ) A at the new velocity.
  Taking the limit gives the admissible offset b−2πi Aₑ
  at w. The equations in b give the whole line by repetition.
  Translation in time gives the line along w. These directions
  together with A span the complex kernel of B(·,w), by the
  three distinct inverse cubes of the side lengths. Thus the
  claimed offset independence follows.

## 3. A first integral depends only on the end velocity

Write the transformed first integral as P/Q, clearing denominators
so P,Q are polynomials in positions, velocities and distances.
Take Q nonzero in the level field. On the scattering chart at
either end, the value is a meromorphic function of w,b. Wherever
Q is nonzero at some time, the integral has a locally holomorphic
value obtained by evaluation at that time. Constancy on a small
time interval implies that P minus that value times Q vanishes
on the entire tail.

Here is how to choose a common open patch for both ends. For w
near any allowed real w, solve B(b,w) = J by a nonsingular minor
and take three remaining offset parameters free. At a sufficiently
large fixed absolute time the resulting chart has open image
in the complex level. Indeed the scaled state map has invertible
derivative at ε = 0, and the change to scaled parameters at fixed
small ε is invertible. It carries the kinetic energy and B to the
two prescribed integrals. Positions are noncollinear, and velocity
is not critical on the spin fibre since the derivative in the
radial direction is nonzero there. Thus Q cannot vanish on the
entire chart by section 1. In particular, for each end one can
fix the free offset parameters so the evaluation of Q is nonzero
on a dense open part of the real velocity patch. A holomorphic
identity on this real patch of the smooth quadric extends to
its complex neighbourhood by local coordinates. Intersect
the two dense open sets and shrink around a common point.

Denote the resulting holomorphic values by Φ₊(w), Φ₋(w).
For real w the identity

    P − Φ_τ(w) Q = 0                                                (1)

holds on the tail for **every** offset on the fibre by section 2.
It also holds for nearby complex w and every complex offset.
Indeed the coefficient equations there are holomorphic in w
after solving for the dependent components of b. Each coefficient
of each polynomial in the three free parameters vanishes on the
real patch and thus on the complex patch. There is no bound
required on the size of a particular b. One takes the starting
time far enough out for that offset. This use of identities
avoids dividing by Q at a possible pole.

## 4. The velocity dependence is constant too

Use a real incoming w in that patch. Let Π be its plane, and J₀
a quarter turn in this plane. Take a real centred a in Π with
B(a,w) = 0 and all three transverse components

    rᵢⱼ = |wᵢⱼ|,           hᵢⱼ = aᵢⱼ·J₀wᵢⱼ/rᵢⱼ

nonzero. They range over the plane Σ mᵢmⱼ rᵢⱼ hᵢⱼ = 0
with the three coordinate lines removed. This follows by the
triangle closure argument of note 46 section 4. Fix a complex
offset b₀ with B(b₀,w) = J. Use the incoming scaled motion
with ε > 0 small, increasing scaled time and offset a+ε b₀.
The unscaled offset includes the log correction, which has
zero wedge with w. The free line avoids every collision, so
for small ε the motion continues along the whole real time
axis near this line and has an outgoing chart with velocity
w⁺ close to w. This assertion uses the charts at both ends
and a compact intermediate time interval. All length branches
agree with the positive ones along the reference free line.

For this passage

    Φ₋(w) = Φ₊(w⁺).                                                (2)

In fact (1) continues from both ends to the same finite patch.
If Q vanishes identically on this particular path, vary w and
the three offset parameters slightly for fixed ε. They are
local coordinates on the incoming level, so the comparison
holds on a dense open set and then by continuity. The allowed
holomorphic values are defined on the w patch even at such
exceptional offsets. Letting ε tend to zero gives Φ₋ = Φ₊
on the real patch and hence holomorphically. Write Φ for both.

By note 46 equations (3) and (4), now with complex b₀,

    w⁺ᵢ − wᵢ = −ε Σ_{j≠i} 2mⱼ J₀wᵢⱼ/(rᵢⱼ² hᵢⱼ) + O(ε²).

In space let n be a unit normal to Π, ηᵢ = n·(b₀)ᵢ. Then

    n·(w⁺ᵢ − wᵢ) = −ε² Σ_{j≠i} 2mⱼ(ηᵢ−ηⱼ)/(rᵢⱼ hᵢⱼ²) + O(ε³).

Indeed the normal part of the first variation of the position
is the constant ηᵢ because the free force is planar. Differentiation
of the force integral uses the same integrable complex estimates
as in note 46. No reality of η is needed.

The differential of Φ kills the first coefficient by (2).
Multiply by any one hᵢⱼ and let it tend to zero with the
others bounded away from zero. This isolates each of three
independent pair vectors rotated by J₀. They span the tangent
to the kinetic sphere in the fixed plane. Thus Φ is constant
on each small real patch of this planar sphere and also on its
complexification. This finishes the planar argument.

In space project w⁺ to the complexified Π and rescale to the
same kinetic energy, choosing the branch near one. The scaling
changes the projection by O(ε⁴) by the normal estimate. Φ at
this comparison point equals Φ(w). Subtract from (2) and
divide by ε². The differential therefore kills the normal
coefficient too. Multiplication by hᵢⱼ² and passage to zero
isolates each normal pair difference with ηᵢ ≠ ηⱼ. At least
two such pairs exist. Otherwise the centred offsets would all
lie in Π and J = i L would be normal to Π. Two distinct normal
pair vectors span the remaining two dimensions. This proves
constancy on the complex velocity patch. By (1) and the field
identity of section 1 the original integral is constant.

For spatial L = 0 there can be extra integrals giving the plane.
At noncollinear positions all velocities belong to that plane,
by the same zero wedge argument with positions and velocities
interchanged. The motion stays in it by uniqueness. Apply the
planar statement separately on a fixed plane. We make no claim
of constancy across different planes in this case.

## 5. The exterior chart on the level

Use units with G times total mass one. Write q,u and Y,V
for the inner and outer relative states. The inner mass
fraction is κ, the outer c = 1−κ, and the two reduced masses
are n,f. Use the following parameters, with s = 1/√S:

    Y = s⁻² y,       N = y/|y|,        1 < |y| < 2,
    u = w + z q/|q|,                   w·q = 0,
    h = (L−n q × w)/f,                 h·N = 0,
    V = s v N + s² h × N / |y|.

Use the normal embedding in three dimensions for planar cross
products. Take q and y independent. In the plane take the
component of w perpendicular to q as one free coordinate.
In space solve n w·(N × q) = L·N; the other component in
the plane perpendicular to q is free. If L = 0 in space, use
a fixed plane throughout. Let U be the full positive potential.
For the last coordinate take either sign of the square root

    z² = 2(E+U)/n − |w|² − (f/n)(s² v²+s⁴ |h|²/|y|²).              (3)

Use a parameter box with compact closure inside a single
regular chart and with (3) strictly positive at s = 0, where
U = nκ/|q|. Such boxes exist for any prescribed L. For instance
start with q,y in a plane perpendicular to L, small nonzero w
in that plane and small |q|. For fixed s the construction is
invertible onto an open part of the level. Read off q,y, the
projection w and radial coefficient v. The radial degree of
freedom z has a nonzero energy derivative and the spin equations
are independent. Varying v alone changes the physical inner
Kepler energy H by exactly

    −f s² (v₂²−v₁²)/2.                                             (4)

Thus no constant can approximate H uniformly within c₀ s²
for a sufficiently small fixed c₀ > 0. The assertion persists
on smaller boxes with their own c₀.

## 6. A power law for the drift on this one level

As in note 110, allow polynomials F of degree ≤ d in physical
relative positions, velocities, inverse pair distances and unit
pair directions, with arbitrary real coefficients depending on
S. On the preceding box for large S there exist c₀,c₁ > 0
independent of S and F such that

    sup |F−H| ≤ c₀/S     implies     sup |D F| ≥ c₁ S^(−32d−94).   (5)

Pass to polynomial functions restricted to this level. Choose
a fixed linear complement to the constants, with a coefficient
norm. By sections 1 to 4, D is injective on this complement.
As before m = d+3 bounds the degree after differentiation.

Fix the chart parameters, varying s. Write p₁,p₂ for the two
polynomials of degree at most four given by the squared lengths
of y plus the two signed mass-share multiples of s² q. Put

    t₁ = √p₁,     t₂ = √p₂,     Z = t₁ t₂ z.

By (3), Z² is a polynomial in s,t₁,t₂ of weight at most 12
when these variables have weights 1,2,2 respectively. Indeed
the outer potential terms contain only s²/tᵢ times constants.
Give Z weight six. The expression

    U_F(s) = s^(2m) (t₁ t₂)^m D F

is polynomial in s,t₁,t₂,Z of weight at most 8m. To check,
distribute s² t₁ t₂ to each of m factors, padding by ones.
A position component needs at most weight six, a velocity at
most eight, including the term s² Z. An outer inverse gap
or unit component uses only one denominator tᵢ and numerator
degree at most two in s. Inner distances are fixed on this ray.

Form the monic product of T−U_F over both signs of each tᵢ
and, for each pair of signs, both square roots defining Z.
The coefficients are polynomials in s of degree at most 64m.
First eliminate Z² and then tᵢ² without increasing weight.
The other branches need not be real. As in note 110, removing
any identically zero roots of the product shows that a nonzero
analytic U_F vanishes to order at most 64m at s = 0.

For unit members of the complement the supremum of |D F|
is at least a positive constant times s^(62m). Indeed otherwise
take a converging subsequence of unit coefficients with
supremum o(s^(62m)). On each interior ray, the evaluation
at τs is still in the original box at scale s for τ near one:
use y/τ² and τ v, leaving q,w fixed. This preserves N,h and
the chosen branch of (3). Thus U_F at τs is o(s^(64m)).
Interpolate the Taylor polynomial through degree 64m using
64m+1 distinct such τ, with remainder O(s^(64m+1)) uniform
on the coefficient sphere. Each coefficient tends to zero
by the Vandermonde argument of note 110. The unit limit has
identically zero derivative along every ray and therefore on
an open patch, a contradiction.

By (4) and the O(s^(−2d)) bound on each fixed basis polynomial,
the nonconstant part must have norm at least a constant times
s^(2d+2) when the approximation in (5) holds. Multiplication
gives s^(62m+2d+2) = S^(−32d−94), as claimed.

For quotients of degree-bounded polynomials with denominator
nonzero on a closed box the same statement holds with some
power. Indeed at fixed s normalize the denominator to unit
norm in the space of restrictions. A sequence with derivative
tending uniformly to zero has bounded numerators by equivalence
of norms on the box. Its coefficient limit gives a rational
first integral with denominator not identically zero. By
sections 1 to 4 this integral is constant. By continuity the
approximation inequality then holds for that constant everywhere
on the box, contradicting (4). Take the infimum of the derivative
norm truncated at one, with value one if no expression qualifies.
This positive function of s is semialgebraic when using the
linear-equation chart described above with algebraic choices
of basis, for example via normalized cross products. Sections
3 and 4 of note 109 give the power bound. All claims are on
a full box of the level. An individual orbit can avoid the
points witnessing the supremum.

## 7. Three launches on one level

Here take G and total mass one. Let d now denote a positive hit
floor. Write W = −E and b = nκ/(2W). Assume b > d and put

    e = (1−d/b)/2,        σ = √(κ b (1−e²)),        a = 3b.

Choose a plane perpendicular to L, or any plane at zero spin.
In a plane take the normal to give nonnegative signed L.
Take |q| = b and Y perpendicular to q in the plane, |Y| = S.
Use inner tangential speed σ/b with positive signed spin and
outer signed spin (|L|−nσ)/f. Give the outer body radial
speed v/√S with 1 ≤ v ≤ 2. Use the positive inner radial
root in (3), now with |y| = 1. Its square is at least

    κ e²/b − (f/n)(4/S + h₀²/S²),       h₀ = (|L|+nσ)/f.

Indeed the potential of the outer body contributes positively
to the available kinetic energy. Require this lower bound
strictly positive. Also require

    4a < S,     S−a > d,       Δ = 30 c a²/S^(3/2) < σ,
    H₀ = h₀ + nΔ/f,            C = 3a²/(1−a/S)⁴,
    H₀²/S + C/S² < 1/4,
    P = W − f/(S−a) > 0,       Pa > nκ,
    P d² − nκ d + n(σ−Δ)²/2 > 0.

All these tests pass for sufficiently large S. The last limiting
quadratic in d has roots b(1±e), both above d.

While R ≥ S try d < |q| < a and inner specific spin variation
less than Δ. The force bounds of note 41 imply

    −5/(4R²) < R″ < −3/(4R²).

Thus there is at most one turn. On any descending part
integration from the turn gives |R′| ≤ √(5/(2S)). Integrating
the acceleration over both parts gives ∫ dt/R² ≤ 6/√S.
By the field derivative bound 2c|q|/(R−a)³ < 5c a/R³,
spin variation is strictly below Δ. By energy the physical
inner energy is at most −P. The tangential kinetic energy
therefore gives, with r = |q|,

    P r² − nκ r + n(σ−Δ)²/2 ≤ 0.

Both endpoints d,a are excluded. The two other gaps exceed
S−a. This prevents a first failure and ensures continuation
through the whole exterior visit, however long.

At v = 1 the ascent must turn, by integration of the upper
acceleration bound. After the turn it returns to S in finite
time. At v = 2 the lower acceleration bound gives R′² ≥ 3/(2S)
throughout the ascent. More generally a finite turn is open
in v by strict negative acceleration. Departure with positive
limiting speed is also open, since eventually R′ > 0 and
R′² > 5/(2R) certify it by the same lower bound. These two
disjoint open subsets cannot cover [1,2]. At an intermediate
parameter the solution continues on a strictly increasing
unbounded ascent with R′ tending to zero. Bounded increasing
radius is impossible by strict concavity, and the transverse
speed tends to zero by bounded spin. This gives a safe
parabolic departure. Approaching a boundary of the turn set
from inside it gives arbitrarily high returning maxima by
continuous dependence at every finite time of that departure.

[The code](../b_level_shot.py) tries powers of four, rounding
a up using the upper interval endpoint of b. It uses outward
bounds from the exact level computation of note 42 and first
checks the strict limiting inequalities with those bounds.
For d = 1/1000, 188 of the 195 sampled levels pass on all
three pairs, seven on two pairs each. The largest section used
is 1048576. These are 578 choices of level and pair. Floats
in the draw generator only choose the original fractions.
The launches just constructed need not be rational, and their
presence on a level says nothing about accessibility from
its original draw. In particular they do not solve the
rational zero-speed equality test.

~~~sh
uv run python three_bodies/b_level_shot.py
uv run pytest tests/test_b_level_shot.py
uv run chemlean --sorries three_bodies/b_level_drift.chem.py
~~~
