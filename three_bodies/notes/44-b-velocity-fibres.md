# 44. The same energy, spin and positions with different fates

Here are two rational starts. They have the same masses, positions,
linear and angular momenta, and negative energy. Even the individual
Kepler energies and spin vectors in the chosen Jacobi coordinates
agree. One stays bounded and the other has a permanent escape.
All distances stay above 1/1000 on both.

A second calculation finds a rational escape at the **original
positions and integrals** for 179 of the 195 sampled starts.
It changes the velocities. This tests proposed criteria based on
the common data. It does not give a verdict on the original motion.

I read [b_departure](../b_departure.py), [b_transit_sample](../b_transit_sample.py),
the step interface in [settled_by](../settled_by.totum.py)
and [note 42](42-b-retrograde.md). No external source is used.
The reflection identity, Euler solution, validity of the ellipsoid
steps and future estimates of the departure test are hand joins.
The code checks rational data and inequalities.

## 1. Changing one sign

Set G = 1. Use the following masses and positions on the x axis.
For the first start take velocity (x/2,x) for a body at (x,0).
For the second change only the first two horizontal velocities.

| Index | Mass | x | First horizontal velocity | Second horizontal velocity |
| --- | --- | --- | --- | --- |
| 0 | 6341/8200 | 0 | 0 | 1777/8118 |
| 1 | 1777/8200 | 1 | 1/2 | 1/2 − 6341/8118 |
| 2 | 1/100 | 3/2 | 3/4 | 3/4 |

With bodies 0,1 as the pair, the transformation changes its
relative velocity from (1/2,1) to (−1/2,1). The pair centre
velocity stays fixed. Thus the outer position and velocity,
including positive radial speed, are identical. The kinetic
energy of each part, both spins and both potential terms agree.
The first start is expanding in both radii. On the second the
inner pair initially contracts.

For the first start let X be the centre coordinate on the line.
The initial horizontal pull per unit mass on each body is

    −k (x−X),        k = 859/900.

This is checked directly by [b_radial_flip](../b_radial_flip.py).
Subtract the uniform centre motion. Put the relative position
of each body at time t equal to (x−X) times the same planar
vector z(t), initially (1,0) with derivative (1/2,1).
The pull formula gives the three equations exactly provided

    z'' = −k z / |z|³.

Indeed the difference vectors are scalar multiples of z, and
the denominators scale by |z|³. This Kepler solution has
specific spin one and energy 5/8 − k < 0. Writing ρ = |z|,
the transverse term and energy give

    1/2 < 1/(2k) ≤ ρ ≤ k/(k−5/8) < 3.

Velocity stays bounded, so the solution continues for all
time and uniqueness identifies the three-body motion. Every
distance stays strictly between 1/4 and 9/2. This is an Euler
solution of fixed shape, with varying size.

For the second start the program checks the same level by
reflection and takes 20 accepted steps at 96 bits. Every step
must clear 1/1000 for every pair. From the resulting enclosure
the departure test gives body 2 a radial speed above 0.56
forever. The binary distance then remains above 0.67 and the
two other distances above 4. The proof uses the hand estimates
of b_departure including the bound on future spin loss.

Both starts also pass the hypotheses of note 42 for pair 0,1.
Thus even on a level supporting that construction, there can
be **rational** bounded and escaping starts, in addition to
the real parabolic motion and repeating motions there. The
Euler motion uses a symmetry. These examples do not supply
a rational bounded solution without symmetry.

## 2. Reflecting velocities in the mass metric

Let mᵢ, xᵢ, vᵢ be the original rational data. For rational
weights on pairs 01, 02, 12 form the velocity direction u
by adding for each i < j the impulses

    mᵢ uᵢ += wᵢⱼ (xᵢ−xⱼ),      mⱼ uⱼ −= wᵢⱼ (xᵢ−xⱼ).

Each contribution has zero total momentum and zero angular
momentum about any point. Take a nonzero such u. In the inner
product ⟨v,u⟩ = Σ mᵢ vᵢ·uᵢ set

    v* = v − (2 ⟨v,u⟩ / ⟨u,u⟩) u.

Expansion gives ⟨v*,v*⟩ = ⟨v,v⟩. Positions and total momentum
are unchanged, so the centre energy is the same even when
the potential is irrational. Section 1 uses weights (1,0,0).

For a noncollinear triangle these reflections actually reach
**every** other velocity with the same energy and momenta.
The three edge directions are independent, by looking at two
edges at one vertex and then at the remaining edge. In the
plane, after translation removal four velocity coordinates
remain and the spin has rank one. In space six remain and
the spin has rank three. Indeed the image is the sum of the
two planes perpendicular to the independent relative position
vectors, using velocities relative to one body with total
momentum fixed. Equivalently one can use the two Jacobi
velocities, with the same span of positions. Thus the kernel
has dimension three in either case. Given an alternative v*,
take u = v−v*. Equality of the kinetic energies gives exactly
the reflection formula. For rational v* the edge coefficients
can be chosen rational by elimination, then scaled to integers.

Unless there is just one allowed velocity, the full set is a
sphere of dimension two, obtained by intersecting an affine
three-plane with the kinetic energy sphere. Rational velocities
are dense on it by rational approximation of the weights.
This permits searching with floats, then checking the proposed
integer weights independently. Density alone says nothing about
an infinite-time condition without an open certificate.

## 3. Replaying the sample

[The witness list and checker](../b_level_escape.py) contain
45 departures certified immediately and 134 using an initial
segment. The generator uses floats only to select the original
fractions. Float forecasts used in finding weights are guesses.
The checker recomputes the exact velocities, total momenta and
kinetic energy. It takes 9077 accepted ellipsoid steps in total,
96 bits except on draw 1799 with 160 bits. It rejects any report
of a possible hit. Only after those steps does it apply the
permanent departure and spin estimates. Printed speed and
distance floors refer to the subsequent motion.

~~~sh
uv run python three_bodies/b_radial_flip.py
uv run python three_bodies/b_level_escape.py --replay
uv run pytest tests/test_b_level_escape.py tests/test_b_match_level.py
~~~

Without `--replay` the second command checks only the 45 immediate
certificates. The labels in this table describe **the old starts**
in [any_start_longer](../data/any_start_longer.csv).

| Historical label | Reflected escapes certified |
| --- | --- |
| leaves | 74 |
| late | 64 |
| hit | 24 |
| waiting | 17 |

For example on draw 1772, 16 accepted steps suffice for the
new velocities. The radial speed of body 1 then stays above
0.60. Of the 20 levels in note 42, only 1126 lacks a reflected
escape witness here. No failure of the search rules out escape.
