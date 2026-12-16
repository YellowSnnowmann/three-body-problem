# 93. How much independent error a proof of staying can afford

Fix a positive hit floor d and any finite upper diameter D.
Consider a procedure for proving both bounds forever. At
chosen times it encloses the state, then treats some whole
neighbourhood of that state on its energy and angular momentum
level as possible. The procedure may keep the integrals exact.

On a regular level through a noncollinear state, **a divergent
sum of independent error radii is impossible** for such a
proof. In particular an error ε at every step can force a
violation of one of the bounds in at most C/ε steps, for
small ε. Here C depends on the compact region and the level,
without an estimate of sensitivity along the chosen orbit.
Even decreasing the allowed radius as 1/n at step n does
not remove this obstruction.

This is about independently perturbed states. A set can
include the exact trajectory yet omit arbitrarily close states.
The theorem does not assert an exit by the true orbit.
It explains a problem with using a finite directed graph
such as [note 92](92-b-return-graph.md) to control the floor
and diameter simultaneously. That note permits unsafe or
escaping trajectories to leave the graph.

I read the path argument in [note 34](34-b-no-polynomial-region.md),
the volume argument in [note 36](36-b-any-degree.md), the Euler
intervals in [j_hill](../j_hill.totum.py) and note 92.
No outside source is used. The volume growth, paths, critical
state calculation and joins to [the level tests](../../tests/test_b_regular_levels.py)
are by hand.

## 1. Independent changes of the state

Use centre coordinates in two or three dimensions. Let N
be the connected component of the collision-free level of
(E,L) containing the initial state. Assume the differential
of these integrals has full rank everywhere on the level.
Assume also that the component contains a state with
noncollinear positions. Work in any fixed Euclidean norm
on position and velocity. Use

    K = {x in N with all three gaps between d and D inclusive}.

This is compact. The upper diameter bounds centre positions,
the floor and energy bound centre velocities, and the component
is closed relative to the collision-free level. There is a
point of N outside K. Indeed section 3 of note 34 gives a
continuous path of states of the same E,L to arbitrarily small
positive separation. This only uses the path part of that note.
It needs no assumption on polynomials along the orbit.

Fix any finite sequence of durations t₁,...,tₙ ≥ 0, common
to all possible runs. In step j follow Newton's equations for
time tⱼ and then allow any state in N within distance εⱼ
of the endpoint, with 0 ≤ εⱼ ≤ 1. Use an open ball for
positive radius and the unchanged state for zero radius.
The changes can be adversarial. A violation includes leaving
K by a change or during the exact evolution.

**Claim.** There is C < ∞ depending on N,K and the norm
such that if all these runs stay in K, then

    ε₁ + ... + εₙ ≤ C.                                              (1)

There is no dependence on the chosen starting point in K
or on the durations. No conclusion about the elapsed time
of the first violation is intended when durations are large.

## 2. Expansion inside the level

Write k for the dimension of N and ν for its smooth positive
invariant volume. In submersion coordinates (E,L,y) this is
ambient volume density times dy, as in note 36 section 3.
Invariance follows from preservation of ambient volume and
the integrals. For a nonempty compact set A ⊂ K write Aᵣ
for its open r-neighbourhood in N in the ambient norm.
We prove, uniformly in A and all sufficiently small r > 0,

    ν(Aᵣ)^(1/k) ≥ ν(A)^(1/k) + c r                                 (2)

for some c > 0. The use of the root is important for a
sequence starting at a single point.

Cover K by finitely many open inner coordinate cubes with
concentric larger cubes having compact closures in smooth
charts. Use also a cube disjoint from K and finitely many
connecting cubes so that the overlap graph of the larger
open cubes is connected. This is possible by paths in N,
using the point outside K. On each larger cube the density
lies between positive constants and coordinate displacements
of length h give ambient displacements at most Lh with L
uniform, by the derivative bound and convexity. All constants
in this section may depend on the chosen cover.

Let v = ν(A). Each x in A lies in an inner cube. A small
coordinate ball about x shows ν(Aᵣ) ≥ c₁ rᵏ for some c₁ > 0.
It therefore suffices to handle v ≥ c₁ rᵏ/2ᵏ.

First let v be small. One inner cube contains at least a
fixed fraction of v. In its coordinates write E for the
part of A in the inner cube and F for the part in the larger
one. Ordinary Lebesgue volumes satisfy

    |E| ≥ c₂ v,       |F| ≤ c₃ v.

Take a translation vector y uniform in the cube of side
(2c₃v)^(1/k) centred at zero. For small enough v every
translate of E by such a y stays in the larger cube.
For each point of E the probability of landing in F is
at most 1/2. By integration there is a y carrying at least
half the volume of E outside F.

Subdivide that translation into m equal steps of length
less than r/L, with m ≤ 1 + C₂ v^(1/k)/r. At the first
exit from F each translated point is in Aᵣ outside A.
The first exit index partitions the exiting points into
at most m sets. Translation of the largest of these
preserves coordinate volume, so

    ν(Aᵣ) − v ≥ c₄ v/m ≥ c₅ r v^(1−1/k).

The last comparison uses the lower bound on v in terms
of rᵏ. If ν(Aᵣ) ≤ 2v, take the difference of kth roots
to get (2). If ν(Aᵣ) > 2v use the same lower bound on v
directly.

For v bounded below, some larger cube has both its
intersection with A and its complement in that cube
of volume bounded below uniformly. To see this, choose
a positive threshold less than the lower bound on v
divided by twice the number of cubes, less than half
the volume of every cube and less than half the volume
of every nonempty open overlap. Some cube has more than
this amount of A and the disjoint cube has none. If no
cube had both amounts at least the threshold, a path in
the overlap graph would have to cross from almost full
to almost empty, which violates the overlap bound.

In this cube take all translations in the difference
cube. The integral over translations of the coordinate
volume moved from A into the complement within the cube
is the product of the two coordinate volumes by integration
in the two endpoints. Some translation moves a fixed
positive volume. Its selected segments stay inside by
convexity. The first exit argument with m = O(1/r) now
gives ν(Aᵣ)−v ≥ c₆ r. For small r the neighbourhoods
lie in the fixed finite cover, by compactness of K.
Their volumes are bounded, so (2) follows also here.

## 3. Adding the radii

Choose a fixed θ in (0,1) small enough for (2) at radii
up to θ. From the singleton start propagate compact sets
of reachable states. At each step the exact flow maps
the current compact set to another of the same volume
in K if no violation is possible. A compact safe run
has a flow neighbourhood through each fixed finite time,
and the time map is injective by uniqueness.

For εⱼ > 0 take the closure in N of the neighbourhood
of radius θ εⱼ of this image. It consists of allowed
next states since θ < 1. It is compact as a closed subset
of K under our assumption. For εⱼ = 0 just take the image.
By (2) the kth root of the volume has increased by at
least c θ εⱼ. Adding gives (1) with C = ν(K)^(1/k)/(c θ).
In particular a proof allowing a fixed radius in every
step cannot certify both bounds indefinitely, even using
arbitrary sets to represent the reachable states.

## 4. The obstruction on a section with variable return times

The same budget (1) applies to a proof that must keep
making distant returns. In this version a step is a whole
return, with **no limit on how long it takes**. Changes
occur only at the section, at fixed energy, spin and
outer radius. The binary is allowed to change before
the next section event.

Use the radius S and units of note 92. Take the disjoint
union Σ of the three sections on N with a specified
strictly nearest pair, R = S and v = R′ > 0. A change
stays on the same sheet of this union. Fix any η > 0.
Let K be the section states respecting d with v ≥ η.
These form a compact subset of Σ. Indeed positions are
bounded by S plus the nearest gap bound of note 41,
velocities by the floor, and at the limit there is no
tie for nearest by the choice of S. For example take
η = 1/(2√S). Every returning visit with peak at least
2S has outward speed at least 1/√(2S), by integrating
the acceleration estimate of note 41.

From each state in K take the **first positive return
to K**. Require a safe intervening motion. Then allow
any change in Σ within the prescribed radius. Leaving K,
hitting in between, or lacking a next return counts as
failure of this prescription. In particular a small
bounded orbit ceasing to make these crossings need not
fail the original STAY question.

Each component of Σ meeting K also contains points outside
K. At one of its states, keep positions and transverse
outer velocity fixed. Add a multiple of q to the binary
relative velocity u. Choose the sign so that the kinetic
energy of this pair increases. The angular momentum is
unchanged. Decrease the outer radial speed to restore
the energy exactly, continuously down to η/2. This is
possible because the added inner kinetic energy increases
without bound. All intermediate points are on Σ. This
argument uses the full velocity freedom on the level.
An additional exact constraint can change the conclusion.

There is a smooth positive volume on Σ preserved by the
first return wherever it occurs. Here are details to cover
possible boundary cases in the selection of the crossings.

* The flow field is transverse since v > 0. Contract
  the invariant volume element on N with this field and
  take absolute values. This gives the section density.
  Any local map following the flow to a specified nearby
  branch of a later transverse crossing preserves it.
  Indeed the extra time derivative terms in the differential
  are multiples of the flow field, which drop out of the
  determinant with that field as the first column.
* The domain of the first return is measurable. For each
  positive rational b, occurrence of a visit to K in
  (0,b] is a countable union of compact conditions.
  Take the lower endpoint 1/j, restrict the motion before
  the event to gaps at least 1/j and use a Lipschitz
  cutoff below 1/j. The initial point ranges over K
  and the unknown time over [1/j,b]. Projection of the
  compact feasible set is compact. A first positive
  return exists whenever a return exists since K is closed
  and the initial crossing is transverse. The return time
  is therefore measurable. Safety up to that time is
  measurable too, by testing a dense set of time fractions
  along the continuous solution.
* Each pair of an initial state and its return time lies
  in an open neighbourhood with a smooth crossing branch
  by transversality at the return. A countable collection
  covers the graph, by a countable topological basis.
  Partition the domain measurably according to the first
  chart containing the pair. The local maps are invertible
  after shrinking charts, by the reverse crossing. The
  first return is injective even across charts. Two
  unequal return times to a common target would place one
  source strictly inside the other's first return segment.
  The images of the pieces are therefore disjoint and their
  volumes add.

Thus the argument of section 3 applies on Σ with this
density. Use measurable reachable sets instead of compact
ones when taking first returns. Section 2 works for any
nonempty Borel subset of K by the same proof. A finite
number of components meet K by a finite cover by connected
charts. Use the expansion estimate in each, combining
them by applying (2) on a component carrying a largest
share of the volume and retaining the other volumes.
For zero volume use any occupied component. This proves
(1) on the section. In particular there can be no
invariant test that both guarantees endless such visits
and admits independent open balls of a fixed radius at
every return.

## 5. Checking regularity on the sampled levels

Here is a direct test of the full-rank assumption,
using the notation of note 13 on Hill stability. Let
U be positive potential magnitude, I the moment of
inertia and P the sum of pair mass products. Suppose
L ≠ 0. Then the angular momentum differential is onto.
In space a nonzero annihilating rotation vector would
force every position and velocity in centre coordinates
parallel to it, hence L = 0. In the plane the corresponding
rotation has trivial kernel.

At a failure of full rank one therefore has dE = ω·dL
for some rotation vector ω. Differentiate in velocities
and positions, respectively. This gives

    vᵢ = ω × xᵢ,       accelerationᵢ = ω × vᵢ

in the centre frame. The equations have no extra common
translation term since the mass averages vanish. In the
plane take ω normal to it. The case ω = 0 is impossible
since the sum of the mass weighted position-acceleration
products is −U. In space all positions are perpendicular
to ω. Project accelerations on ω at a body of greatest
projected height. All forces there have nonpositive
projection, with strict inequality unless all heights
coincide. Thus all heights are zero in the centre frame.

Consequently |ω|² I = U, E = −U/2, L = I ω and

    −2 E |L|² = U² I.

The shape is stationary for U² I, since
∇U = −|ω|² ∇I/2. For a noncollinear triangle the
three side lengths vary independently locally. In
U = Σ G mᵢ mⱼ/rᵢⱼ and I = Σ mᵢ mⱼ rᵢⱼ²/(Σ mᵢ),
the three stationarity equations force equal lengths.
The critical value is then G²P³/(Σ mᵢ).

For collinear positions fix the middle body, set one
adjacent gap to one by scaling, and denote the other
by t. The derivative of U² I has the sign polynomial
in `euler_polynomial` of j_hill after removing the
positive factors, by the product rule there. The code
checks a single sign change and brackets its positive
zero. Uniqueness also follows directly by dividing
by the first positive power with positive coefficient.
The negative terms then strictly increase and the
nonnegative terms do not decrease. The bounds on U² I
use decreasing U and increasing I on the bracket.

Thus strict separation from these four critical values
suffices. The test uses the generator of note 71 only to
choose rational inputs. It compares the energy interval
times −2|L|² strictly to the equilateral value and to
both sides of each Euler enclosure as appropriate. It
also checks nonzero spin and a nonzero squared cross
product of the initial side vectors.

All 195 original starts pass these exact checks, so the
hypotheses apply to each of their levels in its original
dimension. This says nothing about the fates of the 195
unperturbed orbits. In particular, summable radii are a
necessary condition for the indicated type of independent
enclosure. The argument gives no sufficiency for them.
