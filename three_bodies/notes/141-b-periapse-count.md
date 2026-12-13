# 141. How many times can a distant trip touch the floor?

Use the rational level and positive conjugate hypothesis of
[note 140](140-b-grazing-tilt.md), fixing also the angular
momentum. A returning visit goes from outer radius S back to S
with one specified binary nearest throughout. Suppose every
gap stays at least d on the visit. Count **distinct times** at
which any gap equals d in its interior. For all sufficiently
large S the count per visit is at most

* eight in space,
* seven in space if the pole equality in section 5 is excluded,
* six in that case if the trip also clears the floor on both
  sides back to a fixed large section S₀ independent of S,
* four in the plane.

The six and four bounds apply to complete trips from S₀ on
all 195 sample levels in their respective dimensions, counting
contacts in the part above S. The number of inner revolutions
can be arbitrarily large in the argument. A contact need
have no sign change. The bounds also limit how many separate
groups of nearly grazing periapses are possible.

This is a hand proof. I read [note 41](41-b-matched-limits.md),
the apoapse and periapse argument in [note 90](90-b-turn-phase.md),
[note 91](91-b-grazing-end.md) and note 140. The compactness,
smooth flow, divided differences, limits and joins to the
[pole test](../../tests/test_b_grazing_tilt.py) are by reading.
No outside source is used. The argument gives no numerical S
for a sample. It concerns each exterior trip separately.

## 1. A smooth difference operation at infinity

Use the units and symbols of note 140. Work near a fixed
eccentric elliptic binary with positive spin magnitude. Use
a local chart of slow elements (axis length, eccentricity
and oriented frame), and take **actual periapses** as a
section. In particular the radial derivative vanishes there
and the radial acceleration is strictly positive. Near the
chosen orbit these events are exactly the osculating Kepler
periapses. At a radial stationary point q is parallel or
antiparallel to the eccentricity vector. The two Kepler
radial accelerations are separated from zero with opposite
signs, and the tidal term tends to zero. One return to this
section takes a time tending to the Kepler period. This follows
by smooth dependence and transverse zeros, since the two
simple zeros per period persist and there are no others off
small neighbourhoods of them.

Include the outer variables z = 1/R, w = −R′, N and h in
the section, with N unit and h perpendicular to N. Use any
smooth local coordinates for the latter constraints. In
physical time,

    z′ = w z²,       w′ = z² (1−|h|² z + O(z²)),
    N′ = z² h × N,            h′ = O(z³).

All remainders after removing the indicated powers are smooth
even at z = 0. Indeed write the outer forces with denominators
built from |N + c z q| for fixed mass shares c. Their first
moment cancels about the binary centre. The perturbing force
on the binary is z³ times a smooth function. The inner slow
elements therefore have the same factor in their rates. These
formulas give a smooth extension through zero, without requiring
a physical meaning for negative z.

Let P be the map to the next periapse. In section coordinates

    P(x) = x + z² B(x),       w(Pʲ x)−w(x) = z² bⱼ(x).

Here B and bⱼ are smooth. At z = w = 0, bⱼ is j times the
positive period. Indeed over a fixed finite time z(t)/z(0)
extends smoothly with value one by the first equation.
Integrate the rates and use the smooth time to the event.
Only fixed j up to eight are needed. The construction takes
place before restricting to any level of the integrals.

For f(x) equal to the periapse gap minus d, define successive
functions on this section by

    f₀ = f,       fⱼ(x) = [fⱼ₋₁(Px)−fⱼ₋₁(x)] / [w(Pʲ x)−w(x)].

Each extends smoothly near the boundary point, inductively.
The numerator is z² times the integral of the derivative of
fⱼ₋₁ along the straight coordinate segment applied to B(x).
The other factor bⱼ in the denominator is nonzero. Shrink
charts finitely often. For z > 0 these are the usual divided
differences on consecutive w values.

## 2. Reading the boundary values on one parabolic leg

Any prescribed boundary point x* with z = w = 0 as above
can be realized as the limiting periapse data of an incoming
parabolic leg. Only an exterior solution is needed. For
completeness, set maxima R = T tending to infinity with
the prescribed elements at periapse and the prescribed N,h,
and integrate **forwards** until reaching a fixed large S.
Allow a compact collar around the ellipse away from circularity,
collision and zero binding, and a little room in the spin bound.
Throughout this collar 1/2 ≤ w′/z² ≤ 2. Hence w² ≤ 4/R,
the change in N is O(1/√R), and the changes in h and inner
elements are O(R^(−3/2)) by integration in w. For S large
this precludes a first exit. Reaching S takes finite time
since w′ ≥ 1/(2T²). The construction need only respect a
smaller positive floor.

Shift time to the inward crossings of S and take a convergent
subsequence there. Time from the maxima diverges. Smooth
dependence on every finite backward interval gives a whole
incoming leg. Positive w′ and w ≥ 0 force unbounded R into
the past, and the speed bound gives parabolic approach.
The estimates above give exactly the prescribed limiting
data. The finite T approximants did not need the prescribed
energy or total spin. The limiting leg has both by continuity
at infinity.

Suppose its actual periapses satisfy

    f = c wᵏ + o(wᵏ),          c ≠ 0,        1 ≤ k ≤ 8.

Then fₖ(x*) = c. To prove this without differentiating any
asymptotic error, choose k+1 periapses with w values

    wᵢ = (i+1)ρ + O(ρ⁴),         i = 0,...,k,

as ρ decreases to zero. This is possible since the period is
bounded and w′ = O(w⁴) there. The order k divided difference
on these nodes tends to c by the interpolation formula

    Σᵢ f(wᵢ) / ∏ⱼ≠ᵢ (wᵢ−wⱼ).

Indeed the expression returns the leading coefficient of the
degree at most k interpolant by expanding its Lagrange basis.
The errors divided by the products tend to zero.

This divided difference is a convex combination of consecutive
ones between the extreme nodes. Insert a missing node y between
the extremes a,b. Take the new lists obtained by dropping b
or dropping a, respectively. Their divided differences with
weights (y−a)/(b−a) and (b−y)/(b−a) give the original one,
as follows by collecting coefficients in the formula. Iterate
on the shorter index spans. All the consecutive differences
tend uniformly to fₖ(x*) by section 1 since all these states
approach x*. This proves the identity. The same reasoning
for lower positive orders gives zero.

## 3. One strict sign on a whole visit

Take any sequence of safe returning visits with section radii
S tending to infinity. Pass to a subsequence with the same
binary. With fixed energy, spin and floor, the bounds of note
41 are uniform over the visits. In particular the inner size,
velocities and h are bounded, and w² ≤ 4/R. The full variations
of N, h, the inner spin and eccentricity vector tend to zero.
The energy identity forces a uniform limit of inner specific
energy, namely E divided by the inner reduced mass in the same
units. Extract limits of the other slow data.

If periapses approach d, or there are interior contacts with
d, the limiting orbit has pericentre d. Indeed such a contact
is a radial minimum. At these minima the limiting Kepler radial
acceleration is nonnegative. Equality would force a circular
orbit at d, impossible by the conjugate condition. Thus the
limiting orbit is eccentric with positive spin. All periapse
states of the visit now approach the **same** x* in the section
of section 1, including across the maximum. In particular the
possibly large number of complete revolutions causes no growth
of the required chart. The osculating ellipse itself stays in
the chosen collar by the slow bounds.

By note 140 and section 2 some fₖ has a nonzero value at x*.
It follows that all consecutive differences of this order on
the visit have one strict sign and are bounded away from zero.
The same holds for any k+1 of its periapses, by the convex
combination argument. They cannot all have f = 0. This proves
the eight bound by contradiction, and seven when the pole
equality is excluded. The same argument on planar
visits uses only orders three and four by note 87, since h
cannot vanish and the limiting direction lies in the plane.

For the six bound an odd order seven must also be excluded.
Here the **location** of the outer section matters. An arbitrary
short safe segment near a maximum need not have safe limiting
legs down to a fixed radius. In the six bound require that the
visit extend safely on both sides to a common fixed exterior
section S₀, with S₀ satisfying note 41. Then the two limiting
legs are safe by the compactness argument of that note. Their
slow data agree with x* by its uniform variation bounds above
each large radius. An odd leading order gives a strict breach
on one of them. With the pole equality excluded, order eight
is also impossible. This proves the six bound with the fixed
section extension. For an orbit in note 41 starting inside S₀,
every complete returning visit already has this extension.

## 4. Near contacts and the time spent near the floor

Write K for the appropriate bound. The proof gives constants
c > 0, η₀ > 0 and S large enough so that on any qualifying
visit with a periapse within η₀ of d, some order 1 ≤ k ≤ K
has **all** divided differences of that order of magnitude
at least c and of one sign. Otherwise let S increase, c and
η₀ decrease to zero, and use the subsequence proof. The
order can vary between visits. For lists shorter than k+1
the divided difference condition is vacuous.

For 0 < η ≤ min(η₀,1), all periapses within η of the floor
can be covered on the w line by at most K intervals of length
C η^(1/K), for a uniform C. Indeed if k+1 of these nodes have
mutual spacing at least b, the interpolation formula gives

    c ≤ (k+1) η / bᵏ.

Choose b = C η^(1/K) so the reverse strict inequality holds
for every k from one to K. Starting at the first near node,
cover length b to its right and repeat at the next uncovered
one. More than k intervals would contradict the inequality.

In particular at a maximum T with T ≥ 2S, among periapses
above T/2 the number within η of d is at most

    C₁ (1 + T² η^(1/K)).                                          (1)

Here w′ ≥ 1/(2T²) and the time between periapses has a fixed
positive lower bound on the compact eccentric charts. These
charts apply whenever a near node exists, by the compactness
argument of section 3. In that case the number of periapses
above T/2 is at least a constant times T^(3/2) for large T.
Indeed the radial speed bound gives this much time even on
one half, and the period stays bounded above. Thus one can
choose a fixed small positive c₁ so that at least half the
periapses there have gap at least d + c₁ T^(−K/2). If no
near node exists that assertion is immediate. For the spatial
sample levels and complete returns the power is three.

## 5. Excluding the pole equality on a level

In physical units put M equal to total mass, p = m₁+m₂,
n = m₁m₂/p, f = p(M−p)/M and L equal to total angular momentum.
At the pole in section 6 of note 140 the two spins are
perpendicular. In its normalized time units,

    |s|² = (p/M) d (1+e),        |L|²/(G M) = n² |s|² + f² V²,
    Q₁ = 3D M₀  implies  5 δ |s| V (4+3e²) = 4 d (1−e)(e+4).

Squaring and eliminating V therefore requires

    25 δ² (1+e)(4+3e²)² [|L|²/(G p d) − n²(1+e)]
        − 16 (f M/p)² (1−e)²(e+4)² = 0.

This is a nonzero polynomial of degree at most six over the
rationals, as seen at e = −1. Thus degree eight of the energy
is already sufficient to exclude it. With three independent
distance classes every sign change gives a different energy
by independence of the three basis radicals, so the degree
is eight. The interval test also works directly, including
draw 1694. For the 578 choices with positive e it finds 556
strictly positive and 22 strictly negative values.

These bounds restrict how often a safe distant binary can
graze the floor. They do not give a positive minimum gap
above d independent of the peak, or bound the sequence of
peaks. Nothing here rules out a first strict hit on a later
trip or supplies a decision for infinite returns.

## 6. Finding a section by finite tests

Here is a way to make the eight bound effective, also seven
when the pole equality is excluded and four in the plane.
These three searches do not need the fixed-section extension.
It is a mathematical algorithm. No cutoffs have been computed
with it. Keep the level data algebraic with the hypotheses
above. Use the explicit bounds a, V₀ and H of note 41,
where a in that note bounds the nearest gap.

For each pair make a compact boundary set from the limiting
states at an inner periapse of gap d. Set z = w = 0 and use
the prescribed integrals, the closed bounds on h and inner
velocity, the frame equations and N·h = 0. The periapse
velocity is perpendicular to the gap with specific spin
satisfying |s|² = κ d (1+e). Skip the pair if its limiting
axis is below d. Equivalently use the inner vectors s and
the eccentricity vector together with N,h, and reconstruct
the periapse using the unit axes. The limiting e is known,
strictly between zero and one. All conditions are algebraic.

Search for a finite cover by open coordinate boxes on the
periapse section. On the closure of each box verify that the
next K returns are defined in the extended chart and that
one order j ≤ K has fⱼ strictly separated from zero with
a fixed sign. The order may depend on the box. Use smaller
concentric boxes still covering the boundary set. Uncovered
boundary points can be ruled out by subdividing bounded
coordinates and excluding each closed cell by a strict failure
of a constraint or containment in a smaller open box.

Here are details of evaluating the smooth extensions, since
ordinary interval division by w(Pʲ x)−w(x) need not work.

* Obtain B and bⱼ by integrating the factored rates in
  section 1. For the extra factor u = z(t)/z(0) integrate
  u′ = w z u with u(0) = 1. In the rates divided by z(0)²
  replace z(t)²/z(0)² by u². Any force quotient removing a
  vanishing power of z can also be evaluated by Taylor's
  integral remainder on the segment from zero to z.
* Enclose section maps and derivatives to finite order by
  adjoining the differentiated equations, then implicitly
  differentiating the transverse event. To isolate successive
  zeros of the radial velocity use strict signs away from
  short windows and a strict derivative sign inside each
  window, with the known zero at the initial endpoint.
  At the boundary orbit these checks succeed by the two
  simple zeros per period. The implicit derivatives use
  only division by the nonzero event derivative. All needed
  flow enclosures are over finitely many periods. On compact
  charts away from singularities Euler steps with a derivative
  bound for the local error and a Lipschitz bound for propagation
  converge also for the enlarged system. One can enumerate
  enclosing tubes with slack and verify containment by these
  steps, subdividing the input boxes and time intervals.
* To evaluate fⱼ and its derivatives, use the segment integral
  in section 1 and divide by bⱼ. Each recursion needs one
  additional derivative of the preceding function. Bound
  integrals by interval sums with subdivision. The maps,
  derivatives and denominators are continuous near the
  boundary point and the chart may be enlarged slightly to
  contain the segments. Thus as boxes and meshes shrink these
  enclosures converge at every boundary point. This suffices
  for a search by interleaving candidate covers and refinements.

Sections 1 and 2 guarantee success by compactness. To pass
from a cover to a section choose S large and η₀ small. Apply
the following compact test to a candidate periapse within
η₀ of d, using the exact energy, spin and radial stationarity,
nonnegative radial acceleration, 0 ≤ z ≤ 1/S, w² ≤ 4z,
and the closed bounds above. The full energy is smooth here
since the outer kinetic term is proportional to w²+z²|h|²
and the outer potential has a factor z. Require that all
periapse states in its possible slow range fit together in
one certified box. Use note 41 (2) at S for the range of
s, the eccentricity vector, h and N, and the displayed
bounds for w,z. The periapse coordinates follow continuously
from these vectors near the boundary, with semimajor axis
|s|²/[κ(1−e²)] using the instantaneous eccentricity. Also
check the whole slow range lies in an eccentric collar
where radial minima are periapses. These are strict inclusion
tests on small cells of possible initial data. Cells failing
a necessary condition strictly may be discarded.

As S tends to infinity and η₀ to zero every surviving candidate
approaches the boundary set by the radial minimum argument
of section 3. Its possible range shrinks uniformly to a point.
The smaller boxes in the cover supply slack. Hence interleaving
these finite searches terminates and gives usable S, η₀ and
c for the indicated K. This neither assumes a bound on the
number of periapses nor simulates a trip to an unknown peak.

For the stronger six bound with a fixed S₀ and pole exclusion,
one can include finite leg tests in the cover search. At an
integer B > S₀ retain a boundary candidate only if there are
two safe legs from S₀ to B, one in each time direction as in
note 41 section 4. Require each to have slow data at B within
the note 41 (2) bounds Δ(B) of the candidate. Use the same
time bounds and physical orientations as there. Require
w² ≤ 4z on each leg, and the prescribed energy, spin and
closed velocity bounds at S₀. No other visits are tested.
Test these compact constraints by subdivision including
the additional initial states and event times. Use the cutoff
flow of note 41 for testing the paths.

For some finite B all retained boundary points have an order
at most six with a nonzero difference. Otherwise take a sequence
with B increasing and all first six differences zero. A convergent
subsequence yields two safe parabolic legs with the limiting
candidate data, by the argument of note 41 comparing at each
intermediate radius. The six equalities persist by continuity.
The first nonzero coefficient would have order seven, impossible
on the two safe legs. Thus the open cover search with K = 6
succeeds for some B. For passage to S > B impose the same
two leg tests with Δ(B) measured to the near periapse itself.
They hold on a true visit by the variation bound from B up
to that point on the excursion. For fixed B every limiting
candidate as S increases and η₀ shrinks is then in the retained
boundary set by compactness. This gives the required slack
for the final inclusion test as before.
