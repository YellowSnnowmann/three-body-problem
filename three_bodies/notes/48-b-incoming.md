# 48. A backward test against forward traps

For **draws 300, 379, 1072, 1181, 1922, 1965 and 1996**, no set J of this kind can work,
even on its own energy and angular momentum level.

* It contains the exact start and is forward invariant for the
  physical equations.
* From each member the solution exists without collision for
  all future time and **does not escape with positive speed**.
  This includes bounded motion with no prescribed distance
  floor, unbounded returns and final escape at zero speed.
* J is a **countable union** of sets each described by finitely
  many polynomial signs and Boolean operations. Coefficients
  are unrestricted real numbers. There is no degree bound.

We can also rule out such a J with the specified floor 1/1000
on **1484, 1625 and 1835**, by strict past hits in section 4. A past hit
there means a separation below that floor, not a singularity.
The same argument works for a collection of sufficient tests
covering just an arc of the orbit. They need not return the
same test at the next instant.

There is a quantitative reason. In a neighbourhood on the exact
level, the volume still avoiding both a hit and a sufficient
condition for fast escape at time t is O(t^(−2/3)). For the
incoming cases even a classical solution with arbitrarily small
positive gaps is allowed in this estimate. The conclusion is
about volume. It leaves the given fraction itself undecided.

This proposed obstruction uses the all-degree hand proof of
[note 46](46-b-orbit-closure.md), its input from
[note 47](47-b-repulsive.md) and the invariant volume argument of
[note 36](36-b-any-degree.md). I read those arguments, the
hand proof in [b_departure](../b_departure.py), the step checks
in [settled_by](../settled_by.totum.py) and the replay description
in [note 37](37-b-transit.md). No external paper is used. The
volume estimate, flow argument and joins to the integration
and departure checks are by hand.
[b_survivor_volume](../b_survivor_volume.totum.py) checks scalar
identities in sections 1 and 2. [b_past](../b_past.py) uses the original fractions, with velocities
negated only to run **backward**. The initial choice of fractions
uses floats. All inequalities for the certificates are exact.

## 1. Finite volume even near critical points

Use the mass coordinates X,V of note 33. Work on the regular
part N of any fixed level of energy and angular momentum.
Regular means the differential of (E,L) has full rank k.
This property is preserved for every finite collision-free
time since the flow is a local diffeomorphism preserving E,L.
There is a smooth positive invariant volume μ here. Indeed
in a local chart with the k integrals as the first coordinates,
take the ambient volume density times the differentials of the
remaining coordinates on the level. The triangular Jacobian
shows consistency and invariance as in note 36 section 3.

At negative energy the part of N of diameter at most D has
volume **O(D)** for D ≥ 1. We impose no cut on velocity or
distance from collision. To prove this, bound the ordinary
volume with diameter below 2D, each integral within δ of its
specified value and energy still below E/2 < 0. We claim
this is O(D δ^k) for sufficiently small δ.

Fix a rank-two X. Write C for the linear map from V to L.
Orthogonally split off its three-dimensional kernel. Changing
variables on the complement to L costs the factor

    1 / √det(C Cᵀ).

Partition by a nearest pair with gap ρ. If P is the sum of
the three mass products, the positive potential sum is at most
P/ρ. Thus ρ ≤ 2P/|E| and |V| ≤ √(2P/ρ). At fixed L the energy
window on the kernel is an interval of length 2δ on half the
squared radius plus a constant. In dimension three the radial
volume element is proportional to r d(r²/2), so the window
costs O(δ/√ρ). The spin windows give the other k−1 powers.

Choose the first mass coordinate along the pair axis as in
note 33. Thus X₁ is a constant multiple of the pair vector,
|X₁| is bounded and |X₂| = O(D). In the plane the determinant
factor is 1/|X| ≤ 1/|X₂|. Integrating |X₁|^(−1/2) |X₂|^(−1)
in the two planes costs O(D). In space C Cᵀ = |X|² Id − XXᵀ,
with |X| the matrix norm from the sum of squares. The factor is

    1 / (|X| |X₁ × X₂|) ≤ 1 / (|X₁| |X₂|² sin θ),

by the two singular values of X, with θ the angle between
columns. The extra |X₁|^(−1/2) still leaves an integrable
power at zero. The sine cancels the angular volume factor of
X₂ and its radial integral is O(D). Rank-deficient X itself
has zero ambient measure. This proves the volume estimate.

To pass to μ, take any compact subset of the regular part
whose states have diameter at most D. Use regular charts and
use continuous nonnegative cutoffs, compactly supported in
the charts with diameter below 2D, summing to one on this
subset and at most one elsewhere. For each cutoff integrate
over the δ windows and divide by (2δ)^k. In chart coordinates
the limit is its μ-integral by continuity. Their sum is bounded
by a constant times D independent of the compact subset.
Exhaustion proves finiteness. No regular-value assumption
about the entire level is needed.

**A sharper estimate for slow radial motion.** In the region
where the third body is far out, let R be its distance from
the centre of the nearest pair, so R is a fixed multiple of
|X₂| in these mass coordinates. Indeed the orthonormal mass
axes decompose the kinetic form into the inner and outer
relative motions, weighted by their reduced masses. This also
follows by taking the difference functional of the third body
and the pair centre, which is orthogonal to the inner pair
functional. Restrict for R above a fixed large constant to

    |R′| ≤ C₀ / √R.

Then the volume up to diameter D is **O(√D)**. At fixed X the
unit velocity axis with first column zero and second column
X₂/|X₂| lies in the kernel of the spin map. Its scalar
component is a fixed multiple of R′. Integrate first over
this component in an interval of length O(1/√R). The remaining
kernel is two-dimensional, so its area for an energy window
of width 2δ is at most 4πδ, independently of radius.
In the preceding integrals drop the factor ρ^(−1/2) and
insert |X₂|^(−1/2). The radial integral in X₂ now costs
O(√D). For the cutoff argument use open windows with twice
the allowed radial speed and half the lower R threshold,
summing over the three choices of bounded inner pair. Also
enlarge the fixed inner distance bound by a constant factor.
The remaining bounded-diameter region costs O(1) as before.

## 2. What a past failure implies locally

First suppose a point escapes with positive speed in backward time. Near any
regular point on its motion, choose a small bounded open set
W in N with a common backward time T > 0 such that

    Φ_{−s}(W) ∩ W = ∅      for every s ≥ T.                         (1)

Here the image uses just the points where the flow exists.
For a certified departure in sections 3 and 4 take a backward
time so far out that the outer distance exceeds the initial
diameter bound in W and the strict fast escape test below
passes in reversed time. This is possible by the positive
lower bound on outward speed. Both conditions persist by
continuous dependence on the finite interval after shrinking W.
The radial estimate below then prevents any return as long
as the solution exists, proving (1).

For a past hit below a prescribed floor d use instead a single
common time T > 0 such that Φ_{−T}(W) has a gap below d. This
too follows from continuity when the witnessed gap is positive
and below d. In this case consider only survivors respecting d.

Here is a simple fast escape test. Put a = P/|E|. There is
always a pair at distance at most a. For any pair with gap
at most a let R measure the distance of the third body from
its centre of mass. While R > 3a this pair is uniquely nearest,
and it must remain so and keep gap at most a until R falls
to 3a. Each outer distance exceeds R−a. For total mass M
the acceleration of the outer relative vector has norm at
most M/(R−a)² by Newton's equations. Hence

    R″ ≥ −4M/R².

Thus R > 3a and R′ > √(8M/R) imply permanent fast escape
on any future-complete collision-free motion. Indeed
R′² − 8M/R cannot decrease during ascent, and the acceleration
then has integrable norm, giving a limiting velocity with
positive outward speed.

Until this test passes, (R^(3/2))′ ≤ (3/2)√(8M) throughout
each such excursion. Start the estimate either at the initial
time or at R = 3a, with any choice of the nearest pair for
the new excursion. At all other times the diameter is at
most 4a. Thus from bounded W, diameter up to time t before
a first successful test is O((1+t)^(2/3)), uniformly and
independently of the number of returns.

For R larger than both 3a and the initial diameter bound of W
we also have |R′| ≤ √(8M/R) on the **inward** portions. In fact
on any interval of strict descent R′² − 8M/R is nonincreasing.
Trace back to its beginning, where R′ = 0 since the current
R is above the initial bound and the pair stays nearest all
the way back to that point. The estimate holds at stationary
points too.

In W let S_j consist of states that exist until jT without
passing the test and, in the past hit case, respect the
floor over that time. These sets are measurable by continuous
dependence. For example, on the level one may test the open
fast escape condition with the strict requirement that the
chosen pair be uniquely nearest, which implies its gap is at
most a. Test at a countable dense set of times. The j+1
images of S_j at times 0,T,…,jT are disjoint. An overlap
would place two starts of S_j on one motion separated by iT
for some positive i ≤ j. In the escape case use (1). In the
hit case the earlier start would violate the floor at (i−1)T.
The union of these images is in the slow region of section 1.
Its volume therefore gives

    (j+1) μ(S_j) ≤ C (1+jT)^(1/3).                                 (2)

This proves the stated volume decay by monotonicity between
multiples of T. In particular the infinite survivor set in W
has volume zero. For the incoming cases one may also impose
any positive hit threshold. With a positive threshold a finite
breakdown without hitting it is impossible by energy and
continuation. The bound does not give a stopping time for a
specific survivor.

Suppose now a J as above existed. Take a short future arc.
Regularity holds on it. Indeed the positions start noncollinear,
and nonzero radial motion suffices for regularity by note 34.
Even if the derivative of the moment of inertia initially
vanished, it could not vanish throughout the arc by note 46.
It is polynomial, and on the level there exist noncollinear
states with nonzero radial motion as in section 7 there.

Take all polynomial tests in the countable description. For
each one, either it vanishes on the whole noncollinear level
or it has only isolated zeros on the arc, by note 46.
Avoid their countable union of isolated zeros. The chosen
point belongs to one piece of J. Its finitely many tests
have locally constant signs on the level. Thus J contains a
relative neighbourhood in W of positive volume, contradicting
(2). The backward failure persists at the chosen point by first
going back along the short arc.

In fact the same proof works if each piece tests the state
after a fixed finite time of flow, possibly different for each
piece. Use this extension on a collision-free forward orbit,
with each test time nonnegative. An equation on the shifted
arc continues analytically back to the original arc. To infer
local constancy of such an equation from note 46, avoid also
the isolated collinear times on each shifted arc. Collinearity
is detected by a polynomial Gram determinant nonzero initially.
The finite flow is continuous nearby. This extension concerns
fixed observation times, not the varying time to a turn.

## 3. The incoming trajectory of draw 1181

Use the 110 steps of `incoming` with all signs −1, order 22
and the time step of note 47. At every step r−E in section 3
there exceeds U/1000, so all three gaps exceed 1/1000 on the
entire prefix. Put body 0 at rest at the origin at the endpoint
by subtracting its position and velocity from all three entries.
The remaining two entries are minus edge 01 and edge 20,
respectively, using the directed differences of note 47.
Use component intervals from the Euclidean errors. The energy
in b_departure is in the centre frame and its tests use
differences, so this change of frame is harmless.

The elapsed time is between 6.378 and 6.379. From there on
into the past the departure test certifies body 1 recedes from
the centre of bodies 0 and 2 with radial speed above 0.534.
The pair stays more than 0.241 apart and both other gaps
exceed 2.825. In particular the original exact start has
arrived from infinity, with no backward hit at 1/1000.
[Note 43](43-b-sign-reversal.md) follows this very body back
out and through a distant return in positive time. The next
encounters are still an issue.

## 4. Nine longer backward checks

Use the ellipsoid solver at 160 bits with near distance
99/100000. Its 1 percent hit tolerance still ends below
1/1000. Replay from the exact start, with no earlier hit
report. At the endpoint either check a strictly positive
distance with upper bound below 1/1000 or apply b_departure
with threshold 1/1000. In the latter case the prefix only
needs to clear 99/100000 for the backward argument. Thus we
claim no 1/1000 floor on these incoming prefixes. For any
earlier zero distance the verified solver could not have
continued. The close approaches are for the mathematical
point masses, without stopping at the first threshold crossing.

In the table times are elapsed times into the past rounded
down to integers. A body index gives a lower bound on its
subsequent outward radial speed in backward time. A pair of
indices gives an upper bound on its gap at the reported step.
All indices start at zero.

| Draw | Steps | Time | Incoming body | Speed lower | Close pair | Gap upper |
| --- | --- | --- | --- | --- | --- | --- |
| 300 | 800 | 406 | 1 | 0.110 | — | — |
| 379 | 3800 | 212 | 1 | 1.716 | — | — |
| 1072 | 3400 | 776 | 2 | 0.226 | — | — |
| 1922 | 2800 | 666 | 1 | 0.546 | — | — |
| 1965 | 4400 | 514 | 1 | 0.451 | — | — |
| 1996 | 4800 | 484 | 0 | 0.758 | — | — |
| 1484 | 4301 | 84 | — | — | 0, 1 | 0.000958 |
| 1625 | 859 | 18 | — | — | 0, 1 | 0.000928 |
| 1835 | 5575 | 311 | — | — | 0, 2 | 0.000857 |

~~~sh
uv run python three_bodies/b_past.py --replay --jobs 5
uv run pytest tests/test_b_repulsive.py
~~~

Without `--replay` the script checks only section 3. The other
nine certificates require the longer run. No conclusion is
drawn from a search that timed out or lost precision.

## 5. Counting nearby fractions

Here is a local consequence for rational inputs. Keep the
masses fixed at any one of the ten draws. In a sufficiently
small fixed open box about its relative positions and
velocities take **all** starts on the grid (1/Q)ℤ in every
coordinate. Energy and spin now vary. With the required
floor d = 1/1000, at most

    O(Q^(4d₀) / (log Q)^(2/3))                                     (3)

of them can still need a decision about safe boundedness
after the following finite test. Here d₀ denotes the spatial
dimension, two or three, and Q tends to infinity. The test reports
a gap below d or the radial escape condition of section 2,
which ensures escape if no hit intervenes. This is a count
in a box of fixed positive size. There is no assertion about
the particular fraction at its centre.

First take a slightly larger neighbourhood where the same
backward witness works. Keep energy in a compact negative
interval. Choose an integer B larger than ten times the
maximum of P/|E| there and larger than the initial diameters.
In the past hit case shrink the neighbourhood so the common
past gap is below 96/100000. This is possible by section 4.
Use a forward floor of 97/100000 for a volume estimate and
a weaker escape detector

    unique nearest pair,   R > 2B,    √R R′ > 4√M.

The same volume decay holds in the **ambient** relative
coordinates. For (1) use the original strict backward escape
test, or use the common past gap. The argument of (2) needs
only the diameter and radial estimates with larger constants.
In the region R > 2B use the new speed cap on ascent and
the old bound on descent. For section 1 integrate on a fixed
bounded range of spins and a fixed negative energy interval
instead of δ windows. All constants are then uniform. Ambient
volume is invariant, and the linear change from relative to
mass coordinates costs only a constant factor.

Here are details to make the grid comparison effective over
a logarithmic time interval. Use Euler steps of length 1/Q,
rounding updated entries to absolute error ≤ 1/Q² each.
The acceleration uses only rational operations and square
roots, so this step is finite, for instance by rational
intervals until an output grid point is within tolerance.
At each node, including the last, stop for either of these
tests at the computed state, in this order.

* a gap below 98/100000,
* a unique nearest pair with R > B and √R R′ > √(12M).

At these rational states the comparisons can be made by
squaring with sign checks. Run through time c log Q, rounded
down to a step, with c small enough. One may equivalently
use a small rational times the bit length of Q.

For clarity, on gaps at least 96/100000 the field is
Lipschitz with a fixed computable bound L ≥ 1. One may
bound the change of z/|z|³ by splitting into the change of
unit direction and of inverse square length. These cost
at most 2 and 2 times the change of z divided by the cubed
distance floor, respectively. Add the linear velocity part
and sum over the masses. Speeds on the exact trajectory
before a floor failure are bounded by energy, so one exact
Euler step costs O(Q⁻²) in local error by integrating the
Lipschitz bound. Including rounding, the error satisfies

    e_{k+1} ≤ (1 + L/Q) e_k + C/Q².

Compare the computed motion at the grid centre simultaneously
to exact motions from its whole cube of side 1/Q. The initial
error is O(1/Q). Up to time c log Q the error stays
O(Q^(−1/2)) by the geometric sum if c L < 1/2. This includes
comparison of a computed node with any exact time in the next
step by the speed and acceleration bounds. Use the estimate
only until the first stopping node or first loss of the
96/100000 floor. The latter cannot occur first since every
continuing node has all gaps at least 98/100000.

Thus for sufficiently large Q a hit report is sound at the
grid centre. So is an escape report. At large R the nearest
pair is unambiguous for both motions. An exact gap is at
most B/10, so the computed nearest gap is at most B/10 + o(1).
For computed R > B the other two gaps exceed 0.8 B for
large Q. The same pair is therefore nearest in both states.
The converse comparison works at exact R > 2B.
The error in R and R′ is O(Q^(−1/2)) there,
by the uniform speed bound and the formula for a radial
component. R is at most O(1+log Q), so even after multiplying
speed by √R the error tends uniformly to zero. The test
thresholds leave fixed slack on both sides. With no report,
every point in the cube therefore survives the volume test
through the last node, including between nodes. The disjoint
cube interiors each have volume Q^(−4d₀), proving (3).

This is a hand complexity estimate with unspecified constants.
It does not use the speed of the production solver. It gives
no algorithm that must decide a survivor, even among the ten
named fractions. Nor does the countable-union obstruction
exclude tests only at turning times or nonalgebraic barriers.
