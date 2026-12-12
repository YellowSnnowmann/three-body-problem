# 54. Bounded future motion after arrival from infinity

The obstruction in [note 48](48-b-incoming.md) can occur on
motions that **do stay bounded forever in forward time**. Here is
a proposed hand proof in the plane, with G = 1.

There are three different positive rational masses, fixed rational
positions and a rational curve of velocities in the centre frame.
On a closed parameter interval the energy is a single negative
irrational number and the angular momentum is a single rational
number. The launches have noncollinear positions and changing
shape. All come from infinity with positive speed in the past.

* A Cantor set of parameters gives bounded future motions with
  every separation above 1/1000. Its dimension can be made as
  close to one as desired. We can take all its parameters
  transcendental. There is also a computable transcendental
  parameter giving such a bounded motion.
* For each of these motions, no countable union of semialgebraic
  sets of states, even with arbitrary real coefficients on this
  very level, can cover a short forward arc and guarantee
  collision-free future motion without positive-speed escape
  from each member. This rules out such a forward invariant
  trap containing the launch.
* The same obstruction holds at **every rational parameter**
  in the interval. Rational parameters giving positive-speed
  escape after arbitrarily many returns approach each of the
  bounded launches. We do not know if a rational parameter
  gives bounded motion.

I read [notes 23](23-b-long-flight.md), [24](24-b-steering.md),
[46](46-b-orbit-closure.md) and 48 and the relevant parts of
[45](45-b-distant-states.md) and [47](47-b-repulsive.md).
No external paper is used. This depends on the proposed hand
proofs in those notes, including the use of the integral checks
in note 24. The choice of phase, the change of launch data, the
two scattering arguments, the field extension and all joins
below are by hand. The smallness thresholds are existential.

## 1. Choose the phase of the preceding passage

Use the notation of notes 23 and 24. The masses are 1, ε, λε.
Put

    κ = 1+ε,    K = κ+λε,    n = ε/κ,    f = κλε/K,    ρ = f/n,
    H = 8/5,    S = (m²+H²)/2,    v₀ = m/S,

where m is a large positive integer. Let e₁,e₂ be the coordinate
vectors and J the positive quarter turn. Write q,u for position
and velocity of body 2 relative to 1 and Y,V for those of body 3
relative to their centre. Write R = |Y|. First use

    q = O e₁,        u = O(P e₁ + e₂),
    Y = S e₁,        V = v e₁ + (H/S)e₂,
    P = 2ρt v₀/(1+ρt²),       v = (1−ρt²)v₀/(1+ρt²).

Here t in (0,1/√ρ) is a launch parameter. O is a rational
rotation of angle θ to be chosen. We have L = n + fH. Since
P²+ρv² = ρv₀², the kinetic energy is constant. The potential
is constant on this curve too. As in note 24 use

    b = (K/R − |V|²/2)/ε = (1+λ)/S + (v₀²−v²)/(2ε).

Choose β as in note 24 section 4, then S large, λ small and
ε small, all rational with 0 < λ,ε < 1. Require (1+λ)/S < β/4.
Use the enlarged interval β/2 ≤ b ≤ 3β. On it b increases
strictly with t. For fixed S,λ both P and t are O(√ε) in
C¹ in b, directly from the formulas. We have E/n = −1/2 + O(ε)
by note 23 section 2 since the inner Kepler energy is
−1/2 − ε + P²/2 and the tidal potential is O(ε/S³).

In the outer apsis frame the scaled inner eccentricity z tends
to zero and the inner mean longitude φ tends modulo 2π to

    θ − arg A₀,          A₀ = (H²/S−1, −H v₀).

Both limits hold in C¹ in b for fixed S,λ. Indeed the inner
data tend to circular data, the outer eccentricity vector
tends to A₀ and the angle chart of note 23 is smooth even at
zero inner eccentricity.

Let T_S be the parabolic time from periapsis to S in note 24.
Its passage integral M has M(0) = 0 and M′(0) > 1 there.
Shrink β if necessary. Fix a closed interval of positive length
near zero on which M < −12β. For each large S choose O so that

    ψ₀ = θ − arg A₀ − T_S

lies in that interval modulo 2π. Also keep θ away from 0 and
π and θ+π/3 away from all multiples of π/2. The exclusions can
have a fixed positive angular margin independent of S. Take
neighbourhoods of these finitely many angles of total length
less than half the interval length. Rational rotations are
dense by the rational parametrization of the unit circle.

## 2. Every launch has a fast incoming past

Reverse time and reflect across the first axis, writing C for
the reflection. This sends

    (q,u,Y,V) ↦ (Cq,−Cu,CY,−CV).

It preserves E,L,b and the prograde branch, reflects both
eccentricity vectors and sends φ to −φ. The last fact follows
also by reflecting the eccentric longitude equation in note 23.
The new crossing is incoming. Its limiting phase at periapsis
is −ψ₀. The integral M is odd. Indeed reflecting the limiting
parabola and circle while reversing time changes ψ to −ψ,
reflects the perturbing force and negates the reflected velocity
in the integrand V·W₁.

Thus M(−ψ₀) > 12β. Apply the close passage estimate (2) of
note 24. At exit on this reversed motion we have

    b_exit = b − M(−ψ₀) + error,        |error| < β.

The phase error tends to zero and the passage estimate is
uniform in phase, so the choices of S,λ,ε in that order suffice.
In particular b_exit < −7β and is bounded in absolute value.
The exit z has norm below 8 since it starts near zero and
changes by O(ε). Note 23 section 6 gives permanent escape
with positive speed and no collision in this reversed time.
The passage and the exterior bounds keep all gaps above 1/1000.

Forward in time the graph over β ≤ b ≤ 2β starts strictly
inside the allowed z region with both slopes below 100. The
transition of note 24 sections 5 and 6 works for any such
outgoing graph. In particular the initial angle chosen for the
past places no constraint on the choice of the next passage.

## 3. A different motion with all three forces reversed

To apply note 46 we will need a property of the **repulsive**
motion with unchanged initial positions and velocities. We
show that its three limiting velocities form a noncollinear
scalene triangle. This is independent of the time reversal
in section 2.

First let ε tend to zero for fixed S,λ. The limiting vector
field on collision-free states has

    q″ = q/|q|³,           Y″ = Y/|Y|³.

The initial velocities are O e₂ and v₀ e₁ + (H/S)e₂.
We check that the limiting path avoids all three collisions,
including q = Y. Use s for physical time here.

For q the repulsive energy is 3/2 and the momentum q × q′
is 1. The radius has positive second derivative
1/|q|³ + 1/|q|² and starts with zero slope. It grows at
least linearly for large s. Integrating the acceleration
gives q′ → w, |w| = √3 and q = sw + O(log(2+s)). The
constant vector −Jq′ + q/|q| equals 2 O e₁ by differentiation
and the initial data. Hence

    (Id − √3 J) w/|w| = 2 O e₁,

so w has direction θ+π/3. All error bounds for q are
independent of θ by rotation.

For Y the repulsive energy is 2/S, and R ≥ S + v₀s by
positive radial acceleration. Thus V tends to a vector W
of length 2/√S. The direction of Y stays within

    ∫₀^∞ H/(S+v₀s)² ds = H/(S v₀)

of e₁. The same holds for W since Y/s tends to W. Before
|q| reaches S it cannot meet Y. Reaching S takes at least
(S−1)/√3 by the speed bound. For all later times the direction
of q is uniformly close to that of w for large S, whereas Y
stays close in direction to e₁. Section 1 separates these
directions. This proves the collision check.

In relative velocities the limiting triangle has vertices
0,w,W. The angular exclusions keep |w × W| and |w·W|
above fixed positive multiples of |W|. In particular
|w−W|²−|w|² = |W|²−2w·W is nonzero for large S.
Both long sides differ from the short one. These conditions
were obtained with S chosen before λ and ε.

Here is the continuation to positive masses. At some late
time suppose all gaps are at least r and their outward radial
speeds are at least a > 0 with r a² > 8K. While these speeds
stay above a/2 the norm of each relative acceleration is at
most 2K/(r+as/2)², resetting the clock there. Its integral
is at most 4K/(ra) < a/2. Radial acceleration is at least
minus that norm. Thus the speeds stay above a/2 forever,
and the same integral bounds every remaining change in
relative velocity. This is the tail argument of note 47 with
total mass K.

On the limiting motion all gaps grow linearly with positive
limiting radial speeds. Choose a late time with strict slack
in this test and with the velocity error balls small enough
to preserve the strict triangle inequalities on area and
unequal sides. On the preceding finite interval the limiting
gaps have positive minima. The equations and initial data
converge there, uniformly over the enlarged launch interval,
by smooth dependence away from collisions. Thus the test
and the triangle conclusion hold for all sufficiently small
positive ε. Fix such ε, also meeting sections 1 and 2.

## 4. Ensure that the three distance signs can flip together

Make one small rational change. Write D = 1+η² and U = Id+ηJ.
Use the actual launches

    q = U O e₁,       u = U O(P e₁ + e₂/D),
    Y = U S e₁,       V = U(v e₁ + H e₂/(SD)).

Keep P,v as before. The determinant of U is D, so the two
specific momenta remain 1 and H. Twice the kinetic energy
divided by n is

    Dρv₀² + (1 + ρH²/S²)/D.

The potential is the old one divided by √D. Energy and spin
therefore remain constant along the new curve. Require
|E_new−E_old| < nε so the same near-circular estimates apply.
All centre coordinates are rational functions over ℚ of t.
The two position vectors remain nonparallel and rotate at
different rates 1/D and H/(DS²). Thus the shape changes.

Let d₁,d₂,d₃ be the original three rational squared gaps.
The new ones are Ddᵢ. Choose an odd prime p dividing none
of their **original** numerators or denominators, and η
arbitrarily small with D of p-adic valuation one. For example
take h a positive multiple of twice all excluded primes and p
a prime divisor of h²+1. Choose j so that (h+jp)²+1 is
divisible by p exactly once, possible since 2h is a unit
modulo p. Put η = (h+jp)/Q with arbitrarily large Q congruent
to 1 modulo p². This gives the required valuation.

For t rational or transcendental, or algebraic of odd degree,
put F = ℚ(t) inside ℝ. No odd subproduct of the Ddᵢ is a
square in F. Its valuation at p is odd in ℚ. A nonsquare
rational cannot acquire a square root in an odd-degree
extension by the tower law. For transcendental t, a rational
function of t squaring to a rational would give the same
identity in an indeterminate. Cancelling coprime numerator
and denominator forces both to be constant.

Consequently every relation among these three square classes
over F uses an even number of them. Sending each class to −1
defines a character of their span. Choose a basis and flip
its roots according to this character. The square-free product
basis argument of note 45 section 2 gives an automorphism of

    F(√(Dd₁), √(Dd₂), √(Dd₃))

over F negating all three distances, even if they are dependent.
In particular the energy is irrational since its positive
potential sum changes sign and the kinetic term is rational.

## 5. Return to the section and steer the future

The new launches have R = S√D. For fixed S,λ,ε take η small
enough that a short backward integration reaches R = S with
positive radial speed. This is a transverse crossing at η = 0
for every launch on the enlarged compact interval. The crossing
map tends in C¹ to the old launch map by the implicit function
theorem. In particular the new section binding tends in C¹
to the old coordinate b. It increases strictly with t and
covers [β,2β] with room. Restrict t to the closed interval
mapping onto that band. Both the change of parameter and its
inverse have bounded derivatives there for the fixed system.

The strict slope and region conditions of section 2 persist.
So does the reversed passage bound b_exit < −7β, by continuity
on a finite time interval, followed again by note 23 section 6.
The repulsive finite interval and tail test of section 3 persist
as well, applied directly at the new launches. All these open
conditions are compatible with the arbitrarily small choices
in section 4. For future motion apply note 24 afresh at the
new section. The energy bound of section 4 suffices for note 23,
whose estimates are uniform under a fixed bound on
|E/n + 1/2|/ε. The short arc from the section through the
actual launch still lies on the first ascent.

By note 24 sections 5–7 there are at least N ≥ c ε^(−3/2)
returning children per graph. Each inverse change in binding
has absolute derivative at least d = c₁ ε^(3/2) and below 1/2,
with gaps between children at least d in the parent coordinate.
The constants are uniform for the graphs used here. Take
N ≥ 3. List the real algebraic numbers. At generation k
discard any child containing the kth number in the original
t coordinate. There is at most one such child per parent.
Keep exactly N−1 per parent. The nested limit is a Cantor
set of transcendental parameters. In the initial section
coordinate the level-k gaps are at least d^k. The equal-mass
argument of note 24 gives dimension at least

    log(N−1) / log(1/d),

still tending to one as ε decreases. The smooth parameter
change preserves this bound. Every infinite path gives bounded
future motion with gaps above 1/1000 by the same flight and
passage estimates. The graph argument also gives open escape
intervals after each finite prefix. As in note 24 section 7
one can choose dyadic t of O(k) bits with k maxima followed
by inward crossings before permanent escape. The intervals
after successive prefixes shrink towards any chosen infinite
path. These rational launches have the very same E,L.

One can also adapt the computable path search of note 24
section 8. Fix rational parameters in the proved regime.
At the first graph include the short backward step to the
section, which has a transverse event and strict margins.
List real algebraic numbers effectively, for example by
enumerating integer polynomials with rational brackets
having opposite endpoint signs and derivative of one strict
sign throughout. Interval subdivision certifies these strict
conditions and every real algebraic number is a simple root
of its minimal polynomial. Refine a bracket by bisection,
allowing an exact rational midpoint root.

At stage k add to the finite graph tests of note 24 the
requirement that the proposed closed parameter interval
exclude the kth root. This is a strict test by refining its
bracket. Of three disjoint children at least two miss the
root. One of these occupies at most half the parent length.
It still misses the root after a small enlargement with
rational endpoints giving strict overshoot at both ends
of the new binding band and length below 3/4 of the parent
length. Hence the search terminates at every stage, by the
finite-time verification argument there. The limit is
computable and transcendental. This search need not follow
the particular pruned tree above.

## 6. Why a safe countable union cannot cover an arc

Apply note 46 over the field in section 4. Here are the changes
for transcendental t. The launch coordinates and masses belong
to F. All Taylor coefficients lie in the displayed extension
by the square root recursion. The automorphism fixes the launch
coordinates and sends the Taylor series to the repulsive one.
At each degree the linear equations for a vanishing polynomial
have finitely many columns, hence a basis of solutions over this
extension still spans all real solutions. The analytic argument
of note 46 sections 2–5 uses only the repulsive tail of section 3.

For the transfer back in note 46 section 6 the variable
positions are indeterminates over this same real field.
The three variable squared lengths are still nonassociate
irreducible quadratics. Each is a sum of two independent
linear squares and cannot factor into real linear forms.
Thus the variable roots admit all eight sign choices over
the rational function field in the positions. Extend the
coefficient automorphism by negating all three variable roots
as well. The spin substitution and quadratic division in that
section then apply unchanged. In particular no independence
assumption on the three **initial** roots is needed.
Every polynomial vanishing on a short physical arc therefore
vanishes on the entire noncollinear part of its physical level.

The level is regular near the launch. Varying the radial part
of V changes energy to first order and leaves spin fixed,
and varying its transverse part changes spin. Take a short
noncollinear forward arc. Every point has the same past escape.
By note 48 sections 1 and 2, near each point the future-complete
collision-free states without positive-speed escape have zero
volume on the level. Indeed the past radial speed stays
bounded away from zero far out, so the strict backward
departure test there eventually holds.

In a countable family of finite polynomial tests, each
polynomial either vanishes on the whole noncollinear level
or has only isolated zeros on the arc. Avoid those countably
many zeros. A member covering that point has locally constant
test signs on the level and covers a relative neighbourhood
of positive volume. This contradicts the volume result.
The argument applies to every parameter allowed in section 4,
including every rational candidate and every point of the
pruned Cantor set.

For tests on the launch curve **alone**, a separate observation
is useful. A finite Boolean combination of polynomial signs
with real algebraic coefficients pulls back to intervals and
points with algebraic boundaries in the interior of the
parameter domain, by clearing denominators. If it certifies
boundedness, it cannot contain a transcendental point of the
constructed set. Such a point would be interior to the test,
yet escaping fractions approach it. A rational point can be
singled out by an equality. Neither argument decides whether
one of those fractions stays bounded forever.
