# Leaf B proof tree

**D is open.** The target is the finite calculation in
[`what_is_left_is_open`](three_bodies/general_theorem.totum.py#L325).

**The tree is code.** Each node below is a `node_<id>` theorem in
[`three_bodies/tree/`](three_bodies/tree/), built from its children.
Each open step is a named `sorry` in a `leaf_<id>` theorem there,
or in a leaf program that such a theorem calls.
`what_is_left_is_open` returns `node_d`. So
`uv run totum --sorries three_bodies/general_theorem.totum.py`
lists the open leaves, and
`uv run python three_bodies/tree/frontier.py` prints them by node.
The joins from children to parent stay hand steps; each node's
docstring lists its join. Children follow
[the parent inventory](three_bodies/leaves/m1-micro-inventory.md),
plus the round 1 leaves of F3, P, O and T. H6 and H7 sit under M1.
When this file and the tree disagree, fix both in one change.
Keep the exact rational masses, positions, velocities, gravity and hit
distance of that file. Allow asymmetric data and all three choices of
the far body. Finite integration, however long, is evidence only up to
its certified endpoint unless joined to a theorem about the future.

I read [the end state](three_bodies/the_end_state.totum.py),
[the negative energy tree](three_bodies/negative_energy_tree.totum.py),
[the arbitrary-pair tree](three_bodies/b_anypair.totum.py) and the
general theorem. This tree records the logical joins by reading.
It introduces no external mathematical premises. The linked notes
list their own sources. The tree does not discharge any `sorry`.

## How to read the tree

An indent means the child supplies a premise or a case of its parent.
A restricted case never covers the unlisted inputs. **Open** requires
a new argument. **Hand** means there is a proposed proof to audit.
**Checked** applies only to the stated program result. **Reduction**
means the parent follows if the listed obligations hold. Named
certificates below are one sufficient route to D. A proof of
impossibility would have to treat exact fractions as well.

```text
D   Decide every required fate in finite time                      OPEN
├─ F   Route cases with a finite witness or a settled energy sign
│  ├─ F1   Exact sign and finite tracking
│  ├─ F2   Hit or positive-speed escape
│  └─ F3   Zero-energy classification and clearance
├─ Q   Separate the remaining negative-energy motions             OPEN
│  ├─ B   Safe and bounded                                        OPEN
│  │  ├─ A   Verify the initial state meets the certificate
│  │  ├─ S   Keep the distance floor at every time                OPEN
│  │  │  ├─ S1   Inner passages during an excursion
│  │  │  └─ S2   Compact encounters and transfers
│  │  ├─ R   Exclude a last outward leg with no return            OPEN
│  │  └─ M   Keep a common positive margin on all turns           OPEN
│  │     ├─ M0   No more distant excursions
│  │     ├─ M1   Same inner pair on consecutive trips
│  │     │  └─ H   High angular momentum, unequal pair           OPEN
│  │     └─ M2   Changes of the inner pair
│  ├─ P   Recognize a final zero-speed escape                    OPEN
│  │  ├─ P1   Locate the last outward leg
│  │  ├─ P2   Certify equality at the escape threshold
│  │  └─ P3   Certify future clearance of the remaining binary
│  └─ O   Recognize arbitrarily large returns                    OPEN
│     ├─ O1   Certify infinitely many returns of this orbit
│     ├─ O2   Certify that a subsequence of their peaks diverges
│     └─ O3   Verify the transitions through close encounters
└─ T   Combine sound certificates with a proof of termination      OPEN
   ├─ T1   Every accepted certificate implies its stated answer
   ├─ T2   Finite enumeration and validation
   └─ T3   Coverage of every remaining rational input
```

## D to Q

* **F1 and F2.** For a valid exact start the finite-time theorem
  supplies the finite checks. To decide the initial energy sign,
  write the kinetic and potential terms as rational combinations
  of square roots of positive rationals. Clear squares and group
  by square-free parts. Distinct square-free radicals are linearly
  independent over the rationals by the sign characters of the
  multiquadratic field. Thus equality is decidable first, then
  rational intervals settle either strict sign. Under a hit or a positive-speed
  escape from a bound pair, the corresponding search ends.
  See [parts 1 and 3](three_bodies/general_theorem.totum.py).
  Preserve the repository's hit reporting convention. In particular
  a positive-speed escape alone does not certify the later binary
  clearance. The additional checks and hand joins are in that file.
* **F3.** On the residual zero-energy branch, assuming no hit and
  no escape with speed to spare, all three part by
  [the zero-energy theorem](three_bodies/fact_what_is_left.totum.py).
  A conditional classification does not license inferring absence
  of a later hit from a timeout. If the output requires a clearance
  verdict this must be supplied too. This additional step remains
  open here. The strict speed test in [the parting program](three_bodies/for_ever_parting.totum.py)
  cannot certify the case of all limiting speeds zero. The sign
  alone settles the boundedness question at zero since even a hit
  rules out the conjunction STAY and NOHIT. The distinct case of
  zero pair energy after an escape at **positive total energy**
  lies outside D.
* **Q.** Under negative energy, no hit and no positive-speed
  departure, the alternatives are B, P and O by
  [the classification](three_bodies/general_theorem.totum.py).
  These are promises for the mathematical split, not an oracle
  available to a solver. For example a bounded orbit staying
  inside the distant section has no turns there to inspect.

## B to the encounter problems

Write S₁ for a sufficiently large section as in
[the end state](three_bodies/the_end_state.totum.py). At a turn let
u be the energy of the inner pair minus the total energy. Under
NOHIT, **R and M together are equivalent to bounded diameter**.
With no final departure and a positive lower bound for u, the turn
radii have a finite upper bound. Conversely a diameter bound gives
such a margin. A single bound on every safe prefix, as in H, supplies
both R and M conditional on S.

| Node | Assume | Required conclusion and use |
| --- | --- | --- |
| A | Exact input and a specified family or invariant set | Decide membership with its actual hypotheses. This starts the induction, but does not prove a suitable set exists. |
| S1 | An admitted exterior launch | Keep all gaps ≥ d up to re-entry, or for the entire final leg. A spin value at one endpoint does not suffice. [Note 89](three_bodies/notes/89-b-binary-clock.md) gives a test in the opposite direction. |
| S2 | An admitted inward crossing, or the initial compact state | Keep all gaps ≥ d until the next launch, including an infinite compact tail if there is none. Return a valid certificate for the next launch. A transfer must use the new Jacobi variables. |
| R | A launch reached by the same orbit, at any trip index | Force a return or already have a global radius bound. [Note 180](three_bodies/notes/180-b-moving-masses.md) controls one outward leg with extra height and eccentricity hypotheses. These hypotheses are missing at later crossings. |
| M0 | No subsequent passage beyond S₁ | Prove confinement for all later times and still prove S2. Silence from an event search does not prove this case. |
| M1 | Same binary and a returning visit | Propagate membership through re-entry and the next launch, preserving one common margin. A sum of independent absolute error bounds can diverge. See [note 108](three_bodies/notes/108-b-tail-work.md). |
| M2 | A change of the nearest binary | Carry the same margin across every change, or rule the changes out. [Note 107](three_bodies/notes/107-b-handover-gate.md) constrains some transfers but allows further ones. |

## P, O and termination

| Node | Assume | Required conclusion and use |
| --- | --- | --- |
| P1 | A candidate rational start for P | Find an outward crossing whose entire past since launch is certified and for which P2 and P3 can be checked. |
| P2 | The actual crossing state, usually known only by approximation | Prove the radial speed equals the critical value of [note 16](three_bodies/notes/16-b-radial-graph.md), or give another proof of departure with speed tending to zero. Narrow brackets do not prove equality. |
| P3 | That departure | Verify the floor on the whole tail including equality at the limiting periapse. |
| O1 | An exact start and a proposed infinite itinerary | Prove every chosen excursion returns safely and the intervening times tend to infinity. |
| O2 | The returns of O1 | For every bound prove some return peak exceeds it. [Note 41](three_bodies/notes/41-b-matched-limits.md) supplies necessary matching data. [Note 182](three_bodies/notes/182-b-small-spin-transition.md) restricts arithmetic approximations at crossings, without guaranteeing such approximations. |
| O3 | The proposed passage rule of O1 | Validate all compact transitions including changes of pair. [Note 143](three_bodies/notes/143-b-infinite-matches.md) constructs a real start under hypotheses. One must still identify the prescribed rational start. |
| T1 | A candidate verifier for any output | Check that its hypotheses refer to this exact input and its whole relevant future. Conditional statements require independent proofs of their conditions. |
| T2 | Finite certificates for the positive answers of each branch | Dovetail all searches by code length and running time. Check each returned witness in finitely many operations. No branch waits for a failed search to terminate. |
| T3 | The actual verifier list | Prove that at least one valid certificate exists for every input. Exceptional sets of zero measure can contain every rational point. Ineffective thresholds require a separate effective way to recognize a certificate. |

## H. An all-time bound through one energy interval

This is the active subproblem under M1. It addresses arbitrarily
many returns by forbidding **one crossing** of a fixed interval of
outer binding. It does not add the assumption of safety to D.
The derivation below is a hand proposal. H remains open pending
its dynamical joins. It is separate from the finite comparisons
for individual samples.

```text
H    Bound the diameter of every safe prefix in the stated family
├─ H1   Trap the identity of the nearest pair and find a compact band
├─ H2   Compute the motion over one revolution in the band
│  ├─ H21   Remove the inner phase to arbitrary fixed order
│  ├─ H22   Determine the orientation and spin rates
│  ├─ H23   Compute the averaged torque at the locked orientation
│  └─ H24   Find the two expanding and two contracting directions
├─ H3   Force a long safe crossing into the local neighborhood
│  ├─ H31   Small binary eccentricity from the distance floor
│  ├─ H32   Alignment on the first two time scales
│  └─ H33   Control the scaled spin mismatch on the longer time scale
├─ H4   Prevent drift across the neighborhood for unbounded time
│  ├─ H41   Construct an invariant surface for the exact map
│  ├─ H42   Verify the area and intersection conditions
│  ├─ H43   Obtain a separating invariant circle on the surface
│  └─ H44   Compare a finite crossing to one orbit on that surface
└─ H5   Exclude a crossing and convert binding to a radius bound
```

The precise local statements, assumptions and dependencies are in
[the torque calculation](three_bodies/notes/183-b-polar-torque.md)
and [the crossing argument](three_bodies/notes/184-b-polar-band.md).
The numerical order tests and hand proofs are distinct. In particular
**H does not supply S, T2 or T3**. Outside the band and for equal
inner masses the general M1 problem is also open.

## H6 and H7. What if the outer binding tends to zero?

These are **hand proposals** extending H. The floor is still
one and the inner masses are unequal. The first extension
uses the corrected action measured from the value at infinite
separation. The second uses the height of the initial fractions
only. Neither supplies a general finite certificate.

```text
H6   Keep the barrier as its width shrinks                    HAND
├─ H61   Center the action and bound its angular drift
├─ H62   Extend the slow equations to the limiting apocentre
├─ H63   Control the long period and its derivatives
├─ H64   Carry H3 and H4 through the loss of powers of width
├─ H65   Convert one physical maximum to a bound on all turns
└─ H66   Confine any unbounded recurrent survivor to a thin interval
H7   Exclude that interval on a family of rational inputs     HAND
├─ H71   Reach any fixed power of the launch radius in one circuit
├─ H72   Transport both finite energy expansions back to launch
├─ H73   Exclude their simultaneous vanishing by height descent
├─ H74   Deduce the all-time alternatives under NOHIT
├─ H75   Force finite detection when the spin misses its target
├─ H76   Bound all later excursions by a power of the launch radius
└─ H77   Handle exact outer apsides for separated spin projections
   ├─ H771   Reflect the two signed-time branches into one chart
   ├─ H772   Compare poles at distinct quadratic zeros
   ├─ H773   Compare the highest poles at both shared critical points
   └─ H774   Carry the power margin back to the orbit
```

* [H61 to H66](three_bodies/notes/185-b-shrinking-band.md)
  assume high angular momentum and energy close to the binary
  circular value. H64 needs uniform differentiated estimates
  and the full invariant circle argument of H4. H65 would give
  a diameter bound proportional to one turn radius below an
  exponential cutoff. H66 would restrict O to the thinner range.
* [H71 to H75](three_bodies/notes/186-b-rational-returns.md)
  require polynomial height and nonvanishing scaled radial and
  transverse speeds. H73 also needs tilt and projection bounds.
  H74 derives these bounds for a putative unbounded recurrent
  survivor. With the bounds at launch it would exclude P as well.
  H75 uses a further spin inequality to exclude the bounded
  survivor and invoke F2. It uses H61 to H63 and H71 to H73
  without the invariant circle. The example in section 7 uses just
  finite angular windows, independently of the circle and descent.
  H76 combines the launch height bound with H64 for a polynomial
  diameter bound if the safe orbit reaches the stated angle.
* [The scalar induction](three_bodies/b_polar_shadow.totum.py)
  checks that the comparison error stays bounded for any number
  of steps given its recurrence. [Other scalar checks](three_bodies/b_shrinking_band.totum.py)
  include the leading twist and example identities. The recurrence
  for real trajectories, the arithmetic argument and the claim
  about a hit are all hand joins.

[H771 to H774](three_bodies/notes/187-b-apsidal-reflection.md)
give a hand proposal for exact apsides with separated spin
projections. The pole argument uses the common time chart and
requires the two quadratics to have distinct zeros.

The next unresolved cases include degenerate apsidal launches,
vanishing scaled transverse speed, exact spin tracking, and the distance
floor on the surviving bounded set. The thresholds in H6 and H7
are ineffective. The tree still requires S and T3 for D.
