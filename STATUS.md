# Where the work stands, and how to take it up

Read [`AGENTS.md`](AGENTS.md) and [the research guide](three_bodies/README.md).

## The question

For an exact rational start with E < 0 and no hit, do the three bodies stay together for ever?
Beyond a size S1, STAY holds iff the far body turns back every trip and there is e > 0 with
E_pair(n) ≥ E + e at each turn (proved). The tree has three leaves over those turns:

- **A:** the start is in a set J. A finite exact check. Closed relative to J.
- **B:** J is carried from turn to turn for ever. **Open for general rational starts without symmetry.**
- **C:** J gives the margin e, and no hit at *any* moment, not only at turns. Closed for the margin;
  the no-hit part needs a spin floor and belongs with B.

## What is closed

E ≥ 0; every hit and every escape with speed to spare (a certificate per start); leaves A and C
relative to J; symmetric families; three closed motions in boxes (note 12, not exact fractions).
For mirror start B2 (masses 1, 1, 1/10), [note 22](three_bodies/notes/22-b2-barrier.md)
gives a computer-assisted argument for 121/280 < every distance < 242/35 for all time.
It uses the Taylor models of note 9 and a separate invariant circle proof.
The analytic and topological steps are by hand.
[`distance_bounds`](three_bodies/b2_stay.py) tests a family of exact starts near B2.

## What is open, and what a J cannot be

Of the 89 historically late or waiting starts, 81 remain outside the new forward certificates. A J must be made of whole motions. So it is
not a box, a funnel, energy and spin alone, or a sign-only monotone number (notes 8, 10, 13).
Without mirror symmetry the torus of note 22 cannot separate the exits.
For the 195 sampled, note 9 found no applicable KAM theorem.

## The core every case reduces to

1. **Summable loss.** The per-trip loss of u (the far-turn margin) is summable, or at least
   inf u_n > 0. A bound of the one-trip tide better than the a-priori one is needed
   (`b_oneenergy`, B2e). **No bound taken one trip at a time can do this** (`j_trip`): on motions
   that stay, u goes up and down by about the size of the tide for ever, and the sum of the changes
   is 26 to 2,300 times the net change (floats). The proof has to use cancellation between trips, or
   a correction to the energy. [Notes 110](three_bodies/notes/110-b-fixed-complexity.md) and [111](three_bodies/notes/111-b-level-drift.md) limit fixed-degree corrections.
2. **Spin floor.** The near pair's spin stays above s_hit = √(2nkd) on every trip, so there is no
   hit between turns (`j_nohit`; `b_planar` P3.5; `b_oneenergy` B3d). The torque has to cancel
   between trips, because the sum of per-trip bounds diverges.
3. **Handover.** The far body is the same on every trip. Proved for the 8 starts with a Hill-kept
   pair (`j_hill`). [Note 107](three_bodies/notes/107-b-handover-gate.md) requires intermediate binding on four more levels.

For the any-pair case `b_anypair` states the whole of B as one claim H: a fixed φ0 > 0 with
−Φ ≥ φ0 at every outward crossing of S1, by whichever body (Φ is the energy of the far body in
`fact_what_is_left`). H is enough; it is not shown to be needed. Its open half is B2d: a different
body goes out. In the float runs the margin stays within a factor of 2 in 99.8% of steps with the
same far body, and in only 33% across a handover.

[Note 108](three_bodies/notes/108-b-tail-work.md) shows that unbounded returns force infinite absolute
work on every pair. [Note 109](three_bodies/notes/109-b-work-power.md) bounds local work from below.

## One excursion at a time

[Note 15](three_bodies/notes/15-b-excursion.md) gives a smaller distance threshold,
a test for safe return and a bound on spin loss independent of travel time.
All 76 qualifying windows from 14 starts pass the spin test. The note also gives
a hand argument that arbitrarily large returning excursions require a zero-speed
escape in the closure of the outward crossings. Controlling that closure through
the next close encounter remains open.

[Note 17](three_bodies/notes/17-b-diameter.md) gives a conditional bound
for all time. If every separation stays at least d and 2 |E| d is **at least**
every G m_i m_j for E < 0, the diameter stays bounded. This includes equality
and a small interval below it, by a tidal estimate on half a turn of the
binary. No fixed pair is needed. The proof is by hand with scalar checks.
None of the 195 meets even the improved condition at d = 1/1000.
It does not show that a given start avoids a hit.

## The critical speed

[Note 16](three_bodies/notes/16-b-radial-graph.md) gives a hand proof with scalar
checks. At a sufficiently distant section, fix the pair state, outer direction
and transverse velocity. There is a unique radial speed giving zero-speed
escape. A cone estimate bounds how long two distinct speeds can both remain
undecided. Section 9 bounds the effect of changing the other data.

Under NOHIT and no fast escape, the remaining question is whether the gaps
below the critical speed at **all** future crossings have a positive lower
bound. Zero at a crossing means parabolic escape. Positive gaps with infimum
zero mean unbounded returns. The trial-speed search for one crossing does
not decide that infimum.

[Note 18](three_bodies/notes/18-b-kepler-mean.md) averages the tide over
the inner Kepler ellipse. On each exterior leg it bounds the drift of
the corrected outer energy by a constant times S^−4 for fixed masses
and a bounded inner semimajor axis. The exact test now separates return
from escape for some rational starts at the two-body escape speed.
It does not control the motion between exterior legs.

[Note 19](three_bodies/notes/19-b-phase.md) gives two rational starts
with identical energy, angular momentum, three distances, inner orbit
and radial speed. Changing the outward direction gives a return in one
case and permanent escape in the other. The proof uses the phase term
that the ellipse average omits. It does not decide the returning start
after re-entry. A separate hand argument constructs corrections to any
fixed order on an exterior leg. Note 19 alone gives no uniform bound
in that order and stops at re-entry.

## Through periapsis and back

[Note 20](three_bodies/notes/20-b-passage.md) gives a hand argument
for exponentially many full returns in a planar hierarchy near the
parabolic threshold. The outer periapsis must still be far from the
inner pair. The proof uses a regular clock and approximate integrals for
the binding and spin. Its small-parameter threshold is unquantified.

[Note 21](three_bodies/notes/21-b-circuit.md) gives a separate explicit
bound. At N = 10^8 one rational start has at least 34,899,376 complete
returns with no hit, covering more than 10^79 physical time units.
A second start at the same outer two-body escape
speed escapes permanently. Neither argument controls infinitely many
returns for one fixed input. Close encounters involving all three
bodies also remain open.

## A family without mirror symmetry

[Note 23](three_bodies/notes/23-b-long-flight.md) estimates the derivatives of a very long
exterior trip. [Note 24](three_bodies/notes/24-b-steering.md) proposes a proof by hand
with interval checks for two possible close passages. The binary's phase selects the
passage. Repeatedly restricting a velocity interval gives bounded trajectories on a
Cantor set for three different masses. With one fixed rational choice of masses,
positions, energy and angular momentum, there are also rational velocities of O(k)
bits giving k returns and then permanent escape. The small mass thresholds are
existential. The test numbers alone do not certify any of these trajectories.

[Note 25](three_bodies/notes/25-b-unbounded-returns.md) gives a separate construction
of arbitrarily large returns on that same curve. It would rule out a total decision
algorithm for velocities supplied by approximation programs even with no hits and
every trip returning. **The infinite paths need not have rational parameters.**
There is no decision procedure here for the exact fractions of the general theorem.

## Prescribing the radius of each return

[Note 26](three_bodies/notes/26-b-uniform-twist.md) proposes a uniform derivative
estimate even as the turn radius tends to infinity at fixed masses.
[Note 27](three_bodies/notes/27-b-return-codes.md) uses it to prescribe any
sequence of radius bands. This would give Σ₂-completeness of STAY and
Π₂-completeness of oscillation for approximation programs under the promise
of safe repeated returns. The reduction and analytic estimates are by hand.
The successful small rational mass parameters are existential.

For the exact launch parameter with denominator at most Q, [note 28](three_bodies/notes/28-b-rational-launches.md)
counts at least c Q^(6/5) fractions giving a return from radius at least
c Q^(4/5) and then permanent escape, for every sufficiently large Q.
[Note 29](three_bodies/notes/29-b-threshold.md) reduces the fate of the
next trip on one fixed graph to comparison with a single computable
threshold. At most one fraction up to Q remains in a bracket of width
1/Q². The proposed search needs O(Q) total physical time on that
branch. This gives no bound on computing time. Deciding equality
uniformly and treating infinitely many returns of the same fraction
are still open.

## Counting exact fractions

[Note 31](three_bodies/notes/31-b-survivor-count.md) studies every
return in a specified region near the escape threshold. The limiting
work integral has four simple zeros per period. The proposed bound
counts at most C Q^(2s) launches with denominator up to Q that make
C(1+log Q) consecutive returns in this region, for a fixed s < 1.
Leaving the region may take a launch deeper into negative binding.
The proof also estimates the total duration of completed trips.

[Note 32](three_bodies/notes/32-b-escape-law.md) proposes a separate
escape law. For fixed k, as the launch binding and masses shrink
in the order specified there and the denominator limit increases,
the fraction returning again after k close passages tends to
binom(2k,k)/4^k. The complementary fraction escapes with positive
speed and no hit. For any positive tolerance one can thus choose
a fixed system where the escaping share exceeds one minus that
tolerance for all large Q. The limit and parameter choices are
by hand. This leaves the fate of individual exceptional fractions
open.

## Polynomial tests on the whole motion

[Note 33](three_bodies/notes/33-b-algebraic-boundaries.md) proposes a
classification of algebraic hypersurfaces tangent to the flow. By
[note 34](three_bodies/notes/34-b-no-polynomial-region.md) a compact
collision-free forward invariant set described by polynomial signs
cannot have interior, even relative to fixed nonzero angular momentum.

[Note 35](three_bodies/notes/35-b-orbit-jets.md) uses exact ranks
for all 195 original starts to exclude such sets through degree six
in the plane and four in space, even with empty interior.
[Note 36](three_bodies/notes/36-b-any-degree.md) gives a proposed
restriction for every fixed degree. All starts admitting such a set
lie in one proper algebraic subset depending on the degree and masses.
It may contain rational points. At fixed degree, off a finite
list of possible values of E|L|², any such set has codimension at
least two on the energy and spin level. Section 6 gives a finite
procedure for algebraic masses, not run here.
[Notes 120](three_bodies/notes/120-b-planar-walls.md) and [121](three_bodies/notes/121-b-spatial-walls.md)
propose excluding every nonempty trap interior in [note 112](three_bodies/notes/112-b-level-divisors.md)
on regular negative levels (nonzero spin in space). With note 46 this would
exclude continuous-time semialgebraic traps through all 195 starts, at every degree.
These hand proofs leave tests at turns with nonalgebraic extensions open.

## Following a whole distant trip

[Note 37](three_bodies/notes/37-b-transit.md) encloses eight trips on
draws 380, 554, 1181, 1625, 1867, 1922 and 1965. Two earlier float
events on 554 and 1625 are ruled out at the reported times. On 554
two consecutive turns beyond radius 64 have the same far body. The
second radius is more than 89 times the first and the pair's energy
margin is smaller by a factor between 87.889 and 89.529. This is
well below the original S1 section. See the note for the replay and
hand argument. No eventual fate is inferred.

[Note 38](three_bodies/notes/38-b-critical-time.md) proposes a C¹
energy coordinate through the parabolic transition for arbitrary
positive masses and compact nonradial elliptic binary data. As the
binding β at maximum goes to zero, the turn time grows as β^(−3/2)
and its derivative in a transverse direction as β^(−5/2).
[Note 39](three_bodies/notes/39-b-reentry.md) gives the limiting distribution of re-entry states.
[Note 142](three_bodies/notes/142-b-safe-matches.md) approximates safe parabolic matches by
strictly safe trips on the same levels under three inequalities.
[Note 143](three_bodies/notes/143-b-infinite-matches.md) joins an infinite path into one
oscillating motion under passage and clearance tests. These hand arguments
choose a real initial state. The prescribed rational case remains open.

## Fractions and limits of many returns

[Note 40](three_bodies/notes/40-b-many-fractions.md) counts fractions
in the special family of note 24 following any finite list of large
returns. With P the product of the requested radius factors and k
their number, the denominator scale is P^(5/4) and the count scale
is P^(3/2), up to factors exponential in k. The lower count includes
permanent escape after one extra trip. In the region of note 31 the
real launches whose turn radii tend to infinity have Hausdorff
dimension 3/5 under the proposed hand proofs. This leaves membership
of individual fractions open.

[Note 41](three_bodies/notes/41-b-matched-limits.md) gives a necessary
condition for unbounded returns under NOHIT at arbitrary masses. Two
complete safe motions must match at parabolic infinity, including
the binary ellipse. A finite search can rule this out if no such
match exists. It has not been run on the sample. It would still
be necessary to exclude a final departure.

## Testing the match on actual levels

[Note 42](three_bodies/notes/42-b-retrograde.md) proposes a hand
proof of a match on 20 sampled energy and spin levels. They include
ten historically unresolved draws, 300, 1126, 1149, 1329, 1557, 1564, 1641,
1772, 1799 and 1916. Draw 1799 now has a forward departure. Each level has safe repeating motions with
unbounded peaks across the family, limiting on a parabolic escape.
Thus the full-level exclusion of note 41 cannot decide these draws.

[Note 43](three_bodies/notes/43-b-sign-reversal.md) certifies reversal
of both raw energy signs on a single ascent from draw 1181, with safe
return through its original radius. A separate rational family has
arbitrarily many reversals. [Note 44](three_bodies/notes/44-b-velocity-fibres.md)
gives two exact starts where changing only the inner radial sign
changes boundedness. It also certifies 179 escapes at the original
sample positions and integrals with **changed velocities**.

[Note 45](three_bodies/notes/45-b-distant-states.md) gives both sign
reversals on every repetition of large members of the new family.
Arithmetic rules out rational states anywhere on these constructed
motions for all 20 levels. For 129 draws the energy and masses already
fix all three distances at any rational state of the same dimension.
These statements put no such restriction on real intermediate states.
No new original draw has an all-time answer here.

## What the rational orbit can satisfy

[Note 46](three_bodies/notes/46-b-orbit-closure.md) proposes an
all-degree result for the 195 draws. Every polynomial equation
on an orbit arc holds throughout the noncollinear part of its
energy and spin level. [Note 47](three_bodies/notes/47-b-repulsive.md)
checks the limiting velocity hypotheses with integer bounds on
auxiliary motions obtained by changing force signs. Transferring
the equations back to physical gravity is a hand proof. It gives
no transfer of bounds.

[Note 48](three_bodies/notes/48-b-incoming.md) checks seven
escapes and three strict hits in **backward** time under ordinary
gravity. Near these starts, on the same level, the volume still
avoiding a hit and a fast escape test is O(t^(−2/3)). Together
the arguments rule out even a countable union of semialgebraic
pieces as a forward invariant safe trap through these ten draws.
The estimate also bounds the fraction of nearby grid inputs
left undecided at logarithmic time, with varying energy and spin.
It leaves the forward fate of the ten exact starts open.

## Through a distant turn

[Note 49](three_bodies/notes/49-b-trip-clock.md) and
[note 50](three_bodies/notes/50-b-inner-phase.md) enclose the time
and phase on all eight trips. Even the long 554 phase width is below 1/32.
[Note 105](three_bodies/notes/105-b-trip-impulse.md) signs the net changes in spin and pericentre.
[Note 51](three_bodies/notes/51-b-reentry-box.md)
encloses all re-entry coordinates and checks two short trips by
direct propagation. [Note 52](three_bodies/notes/52-b-averaging.md)
proposes an exponentially small bound on the drift of a corrected
energy on one exterior trip.

[Note 53](three_bodies/notes/53-b-nested-time.md) uses two averages
to control nested planar triples for exponentially long times.
[Notes 55](three_bodies/notes/55-b-resonant-drift.md) and
[56](three_bodies/notes/56-b-resonance.md) give a second exponential
away from circles. [Notes 57](three_bodies/notes/57-b-nonresonance.md)
and [58](three_bodies/notes/58-b-velocity-curve.md) propose all-time
control outside an exponentially small set on a velocity curve.
The good real starts cross S1 infinitely often with positive Φ.
The separate rational count only covers finite time. We cannot
exclude every rational parameter lying in the exceptional set.
[Note 54](three_bodies/notes/54-b-captured.md) gives a different
family of real bounded captures that defeat the traps of note 48.

## Rational tests

[Notes 59](three_bodies/notes/59-b-planar-threshold.md) and
[60](three_bodies/notes/60-b-spatial-sign.md) give a first-trip
decision on rational rays at outer point-mass escape speed.
[Note 61](three_bodies/notes/61-b-work-tail.md) gives an explicit
cutoff in space. [Note 62](three_bodies/notes/62-b-spatial-quadrupole.md)
excludes cancellation of the first mean if the binary distance
is rational and exhibits cancellation at an irrational distance.

[Notes 63](three_bodies/notes/63-b-integer-launch.md) and
[64](three_bodies/notes/64-b-hit-window.md) follow a single integer
sequence of rational inputs through close passages. The hand
argument gives arbitrarily many turns before permanent escape,
and after rescaling gives hits and clear escapes of positive
lower density in every arithmetic progression. It gives no
integer with infinitely many turns.

[Note 65](three_bodies/notes/65-b-euler-exit.md) gives a local
decision along every planar rational function curve approaching
one rational rotating line. Two interval propagations certify
opposite exits. A fourth degree equation rules out rational
directions that change the shape but miss the growing mode.
The radius depends on the direction. The bounded answers are still Euler motions.

[Note 66](three_bodies/notes/66-b-euler-space.md) treats every
rational straight direction in space at the same start.
[Note 67](three_bodies/notes/67-b-euler-cone.md) gives a local test
for **all** inputs below its critical energy and all genuinely spatial ones at equality.
Two explicit spatial fractions on the critical level give a hit and a clear escape.
[Note 68](three_bodies/notes/68-b-stay-graph.md) proposes a local
description on both energy sides. The starts that stay form one graph. Its two sides hit and escape.
Testing equality to the graph for arbitrary rational data remains open.
[Note 138](three_bodies/notes/138-b-euler-refinement.md) gives a [finite test](three_bodies/b_euler_refine.py) up to any requested graph error in the plane or space.

[Note 69](three_bodies/notes/69-b-critical-points.md) counts the remaining rational states on the critical level.
[Note 70](three_bodies/notes/70-b-critical-series.md) gives a
series test. It finds opposite outcomes for two noncollinear
planar starts at equality. [Note 71](three_bodies/notes/71-b-forward-fates.md)
records the long forward scan of the 195-start sample.
The interval calculation gives hits for 317, 829 and 1639 and permanent
departures for 350, 1390, 1769, 1799 and 1991. This leaves 81 of the 89 waiting starts. The historical CSV labels remain intact.

[Note 72](three_bodies/notes/72-b-growing-series.md) gives higher order tests.
The quadratic test corrects four linear signs. [Note 73](three_bodies/notes/73-b-two-equations.md)
confines exceptions to two coprime equations in a box shrinking at any fixed inverse power of the height.
[Notes 113](three_bodies/notes/113-b-euler-phase.md) and [114](three_bodies/notes/114-b-phase-reversal.md) study phase changes near a noncircular Euler motion.
[Notes 115](three_bodies/notes/115-b-bounded-phase-count.md) and [116](three_bodies/notes/116-b-reciprocal-eccentricity.md)
bound the exception count and treat reciprocal eccentricities with a fixed perturbation law.
[Note 137](three_bodies/notes/137-b-moving-amplitude.md) allows changing laws with small coefficients.
[Notes 139](three_bodies/notes/139-b-phase-amplitude.md) and [144](three_bodies/notes/144-b-euler-phase-laws.md) bound phase and amplitude exceptions.
[Note 145](three_bodies/notes/145-b-euler-twist.md) checks a twist of the shape equation.
[Note 146](three_bodies/notes/146-b-euler-full-table.md) proposes eventual decisions for the entire shrinking Euler table.
[Note 147](three_bodies/notes/147-b-euler-planes.md) includes triangles. [Note 148](three_bodies/notes/148-b-euler-split.md) splits the linear system.
For slower shrinkage [note 149](three_bodies/notes/149-b-euler-slow-count.md) bounds exceptions across all slopes.
[Note 150](three_bodies/notes/150-b-euler-numerators.md) restricts the primes in their eccentricity numerators.
[Note 151](three_bodies/notes/151-b-quadratic-obstruction.md) rules out a quadratic correction on the full oscillating plane.
[Notes 152](three_bodies/notes/152-b-planar-dimension.md) and [153](three_bodies/notes/153-b-spatial-dimension.md) propose bounds on exceptions of dimension three in the plane and five in space.
[Note 154](three_bodies/notes/154-b-individual-directions.md) treats individual algebraic directions over the common variables.
[Note 155](three_bodies/notes/155-b-shape-families.md) bounds the exceptions within varying families of shapes.

[Notes 74](three_bodies/notes/74-b-prime-frequencies.md) and [75](three_bodies/notes/75-b-fixed-spin.md) propose a first-trip decision
on two spatial families for speeds of any fixed polynomial height.
[Note 76](three_bodies/notes/76-b-launch-height.md) extends the height bound and estimates bit cost.
[Note 77](three_bodies/notes/77-b-launch-series.md) implements the series for one choice of masses and directions.
[Note 78](three_bodies/notes/78-b-variable-order.md) gives an explicit error for two fixed-spin launches.
[Note 122](three_bodies/notes/122-b-eccentric-clock.md) gives an arbitrary-order test on eccentric binaries.
[Note 123](three_bodies/notes/123-b-exterior-height.md) restricts possible exceptions by two polynomials.
[Notes 124](three_bodies/notes/124-b-prime-clock.md), [125](three_bodies/notes/125-b-exterior-descent.md) and [126](three_bodies/notes/126-b-four-derivatives.md) propose removing them for eccentric launches with unequal masses.
[Notes 127](three_bodies/notes/127-b-even-residue.md) and [128](three_bodies/notes/128-b-transverse-launches.md) allow any masses with transverse motion. Both results need height and separation bounds and stop at re-entry.
[Notes 129](three_bodies/notes/129-b-circular-transverse.md) and [130](three_bodies/notes/130-b-near-circles.md) address nearly circular binaries. [Note 181](three_bodies/notes/181-b-cubic-transition.md) joins the two eccentricity ranges for unequal masses and tilted transverse motion.
[Note 131](three_bodies/notes/131-b-clock-certificates.md) gives a [Python test](three_bodies/b_clock_trip.py) with physical radius and time bounds.
[Notes 177](three_bodies/notes/177-b-axis-log.md), [179](three_bodies/notes/179-b-axis-trace.md) and [180](three_bodies/notes/180-b-moving-masses.md) propose a uniform eccentric first-leg test for all directions and mass ratios under the height bounds.
[Notes 132](three_bodies/notes/132-b-integer-crossings.md), [178](three_bodies/notes/178-b-space-record.md) and [182](three_bodies/notes/182-b-small-spin-transition.md) restrict arithmetic approximations at later planar and spatial crossings.

[Note 79](three_bodies/notes/79-b-high-binding.md) gives an all-time size constraint at high binding energy. [Note 80](three_bodies/notes/80-b-triangle-spin.md)
uses planar shape instability for a tighter spin interval near the equilateral limit. [Note 81](three_bodies/notes/81-b-spatial-spin.md)
bounds motion along the spin axis in space.
[Note 82](three_bodies/notes/82-b-quarter-turn.md) gives lower spin and pair velocity tests for arbitrary positive masses.
[Note 83](three_bodies/notes/83-b-velocity-uniqueness.md) leaves at most one surviving velocity at fixed positions, spin and expansion rate in the small binding band.
[Note 84](three_bodies/notes/84-b-equilateral-tilt.md) gives a quadratic velocity constraint at equilateral positions.
Two rational inputs differing by a tiny normal velocity give a stay and a strict hit. These are hand proofs.
[The exact classifier](three_bodies/b_high_binding.py) returns a strict hit, an equilateral stay or no decision.
[Note 85](three_bodies/notes/85-b-shape-variance.md) forces squared-gap variance to decrease for unequal sides at sufficiently small tilt.
For planar survivors with unequal sides each pair is closest at some time in each interval of 315 scaled time units.
[Note 86](three_bodies/notes/86-b-planar-rate.md) bounds a nonzero rational expression.
[Note 117](three_bodies/notes/117-b-equilateral-height.md) adds a planar input grid test and a bound on rational shape directions. [Note 118](three_bodies/notes/118-b-rate-planes.md) uses two directions in any plane. [Note 119](three_bodies/notes/119-b-shape-products.md) improves the planar grid exponent by hand.
[Note 133](three_bodies/notes/133-b-shape-lines.md) tests the signed shape velocity.
[Note 134](three_bodies/notes/134-b-family-height.md) gives a [cutoff](three_bodies/b_shape_family.py) for whole rational launch families.
[Note 135](three_bodies/notes/135-b-launch-direction.md) improves the grid exponent for equal masses or a fixed launch equation.
[Note 136](three_bodies/notes/136-b-elliptic-shape.md) restricts survivors at every fixed polynomial height near equilateral rotation.
[Notes 156](three_bodies/notes/156-b-triangle-split.md) and [157](three_bodies/notes/157-b-finite-velocities.md) propose a uniform bound on surviving planar velocities at each fixed triangle under that height condition.
[Note 158](three_bodies/notes/158-b-triangle-refinement.md) gives a [finite test](three_bodies/b_triangle_refine.py) with the same proposed bound on undecided velocities.
[Note 159](three_bodies/notes/159-b-triangle-margin.md) gives a clearance test and a conditional reduction to the first revolution.
[Note 160](three_bodies/notes/160-b-triangle-graph.md) reduces the planar band to a convergent velocity series and seven scaled units of clearance. Exact equality remains open.
[Note 161](three_bodies/notes/161-b-triangle-series.md) tests the velocity series. [Note 162](three_bodies/notes/162-b-triangle-lifetime.md) bounds the time to a strict hit.
[Notes 163](three_bodies/notes/163-b-triangle-fibre.md) and [165](three_bodies/notes/165-b-spatial-chords.md) leave at most two real velocities at fixed positions, energy and spin in this band, including space.
[Note 164](three_bodies/notes/164-b-triangle-roots.md) excludes denominators through 10⁹³ on one asymmetric level. Larger denominators remain open.
[Note 166](three_bodies/notes/166-b-spatial-graph.md) constructs two real tilted survivors. [Note 167](three_bodies/notes/167-b-signed-tilt.md) tests the required shape velocity.
[Note 168](three_bodies/notes/168-b-tilt-angle.md) excludes fixed rational directions at high binding. [Note 169](three_bodies/notes/169-b-mixed-tilt.md) separates tilt from unequal sides.
[Note 170](three_bodies/notes/170-b-rational-tilt.md) constructs exact rational cancellation. [Note 171](three_bodies/notes/171-b-raised-floor.md) raises the distance bound under survival.
[Note 172](three_bodies/notes/172-b-local-tilt.md) proves strict hits in a family with simultaneous distortion and tilt, even at exact cancellation.
[Note 173](three_bodies/notes/173-b-gram-graph.md) gives a [quadratic test](three_bodies/b_gram_graph.py) for tilted spatial launches. [Note 174](three_bodies/notes/174-b-gram-directions.md) bounds the height of tilt directions in the cancellation family.
[Note 175](three_bodies/notes/175-b-gram-clearance.md) excludes all tilt directions near four mass ratios. [Note 176](three_bodies/notes/176-b-gram-rates.md) isolates the growing modes in pair data.
[The energy intervals](tests/test_b_original_rows.py) give δ > .976 for all 195 original starts at d = 1/1000, outside these binding tests.

[Notes 87](three_bodies/notes/87-b-grazing.md) and
[88](three_bodies/notes/88-b-grazing-transition.md) test clearance on a full distant trip.
[Note 89](three_bodies/notes/89-b-binary-clock.md) gives a [low spin hit test](three_bodies/b_binary_clock.py).
[Notes 90](three_bodies/notes/90-b-turn-phase.md) and [106](three_bodies/notes/106-b-turn-sextic.md) test phase and clearance at turns.
[Notes 91](three_bodies/notes/91-b-grazing-end.md) and [140](three_bodies/notes/140-b-grazing-tilt.md) test grazing ends.
[Note 141](three_bodies/notes/141-b-periapse-count.md) bounds contacts per distant trip on all 195 levels.
[Note 92](three_bodies/notes/92-b-return-graph.md) bounds exceptional returns with a finite graph.
[Note 93](three_bodies/notes/93-b-state-errors.md) bounds independent errors on all 195 levels.
[Note 94](three_bodies/notes/94-b-exact-tracking.md) bounds the volume tracking an unbounded orbit.
[Note 95](three_bodies/notes/95-b-forced-pair.md) gives a planar clearance test and a spatial resonance.
[Notes 96](three_bodies/notes/96-b-forced-diameter.md) and [102](three_bodies/notes/102-b-cubic-diameter.md)
give [exact diameter and hit tests](three_bodies/b_forced_diameter.py) for unequal pairs.
[Notes 97](three_bodies/notes/97-b-angular-growth.md) and [98](three_bodies/notes/98-b-parabolic-growth.md)
trace growth from circularity to a strict hit. [Notes 99](three_bodies/notes/99-b-polar-survival.md),
[100](three_bodies/notes/100-b-polar-alignment.md) and [101](three_bodies/notes/101-b-cubic-clearance.md)
constrain late polar returns. [Note 103](three_bodies/notes/103-b-pericentre-clearance.md) gives a
[test including equal pairs](three_bodies/b_pericentre_clearance.py). [Note 104](three_bodies/notes/104-b-inclination-barrier.md)
sharpens the necessary clearance by inclination. The general decision remains open.

## Where to attack first

Starts that are both slow in the box follower and nested: **376, 1320, 1955, 1126, 1532**
(`j_horizon`, `j_secular`, `b_nested`). Planar start **1772** looks like a regular secular cycle
(`b_planar`). Idea not yet tried: the orbit-averaged secular energy of the nested orbits with the
octupole term (`j_secular`, `j_data`). Do not chase starts 35, 61, 199, 280: they leave.
Starts 1743 and 1102 may be a counterexample to a hierarchy J (floats, unconfirmed).

## The loose ends

Many textbook steps that were a `sorry` are now shown, in the `fact_*`, `joins_*` and `tree_*`
files. Each file lists its joins by reading. Things to know:

- **One claim was false and is replaced.** `b_oneenergy` B3b said that with spin, the three are
  never all within a size made from spin, G and the masses. The floor depends on the start
  (`fact_sundman`). The new claim covers the 6 open one-energy starts, for d up to 1/2500, until
  two of them first meet. It does not reach the 1/1000 at which 314 hits.
- **A gap under the solver.** `for_ever_step` and `proof_of_the_ellipsoid` show the solver's bounds
  for places of three parts only. Starts in four directions rest on what is not shown.
- **Sources.** [Note 30](three_bodies/notes/30-sources-checked.md) says which cited theorems were
  read, and where our use differs. `b_planar` draws more from dimension theory than it gives.
- **Audit of notes 15 and 16.** No error was found that breaks a conclusion, by reading and by
  float tests. The constants that come from compactness are still not explicit.
- **Still textbook and not shown:** Brouwer, Jordan, Weierstrass in three places, Cauchy's bound in
  complex time, and Fubini in `rare_starts`. Run `--sorries` on a file to list its own.

## Map of the files

| Folder item | What it is |
| --- | --- |
| `notes/13-j-*.md` | Seven ingredient studies for J: monotone, trip, secular, hill, data, horizon, nohit |
| `data/b_spins/` | Exact runs made for `b_spins`, kept apart from note 8's `data/what_could_be_kept/` |
| `notes/14-b-*.md` | Leaf B cut by kind of start: comparable, nested, planar, oneenergy, spins, anypair |
| `j_*.chem.py`, `b_*.chem.py` | The programs. Each has a `# Prints:` comment from a real run |
| `*_map.py`, `j_data_*.py`, `j_nohit_table.py` | Scripts that make the data. Slow; run by hand |
| `data/j_*`, `data/b_*` | Their output. Floats are guesses; exact rows say so |
| `tests/test_b_nested.py`, `tests/test_j_trip_map.py` | Tests of `b_nested.py` and `j_trip_map.py` |

Several research programs end "not finished" with the `sorry` they name. Run one with
`uv run chemlean three_bodies/<name>.chem.py` (from a machine that is not loaded; some take minutes).

## Honest limits

- There is no general test for Leaf B. The B2 argument relies on mirror symmetry.
  It does not decide the asymmetric rational starts in the sample.
- Many sources were cited from memory and never read; each note marks which. Notes 5 and 7 are
  hand arguments no expert has checked.
- Float runs are guesses. Runs in these notes were cut by wall time on a machine at load 250 to
  300, so turn counts are lower than an idle run would give.
- Theorem counts and assumption counts are not comparable between programs.
- Files that use `repeats(..., using=[earlier])` need the chemlean PR `induction-rests-on-induction`.
  Until it merges they do not check against chemlean `main`.

## Cheap things to try next

- **Done since:** [note 31](three_bodies/notes/31-settled-by-runs.md) proves 9 more starts hit and
  14 leave, at d = 1/1000, which takes those open among them from 88 to 65. The 65 stopped at a
  time limit, which shows nothing. The counts in the next item are from before these runs.
- Floats say 33 open any-pair starts leave and 2 (317, 1743) hit, and in 18 two bodies come within
  1/1000. The exact forward run confirms the hit of 317. Draws 350, 1390, 1769, 1799 and 1991 depart permanently,
  and 829 and 1639 hit. The remaining float predictions still need exact outcomes (`b_anypair`). 11 exact
  runs there were stopped after an hour with no result.
- 7 of the 12 open three-spins starts lose the spin floor inside S1, with exact bounds
  (`b_spins`). So the floor over all three spins at the start does not imply B.
