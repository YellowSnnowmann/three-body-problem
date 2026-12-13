# 143. Following a sequence of parabolic matches without resets

Here is a sufficient condition for **one real motion** with
arbitrarily high returns, allowing changes of binary. It is
enough to give a one-sided sequence of parabolic matches
with actual finite passages between them and a nonzero
derivative on each passage. The derivatives need no common
lower bound. With strict clearance, section 7 needs only
one sign nearby and even allows a tangency. The lengths of the passages need no upper bound.
The perturbed orbit can be required to follow the specified
section states with errors tending to zero at any prescribed
rate. The initial state is one of the unknowns.

Compare the induction of [note 39](39-b-reentry.md). There
one needs a passage on a whole region returning its slow
data to the interior. Here one can use an individual sequence,
even a single cycle up to rotations with no such region.
We allow the heights to increase sufficiently fast. The
conclusion does not prescribe arbitrary bounded sequences.

I read [notes 38](38-b-critical-time.md), 39, the compact
relation of [92](92-b-return-graph.md), and the section
coordinates and clearance calculation of
[142](142-b-safe-matches.md). I use their hand arguments.
No outside source is used. The symplectic argument, compactness,
finite fixed point argument and all joins are by hand.
There is no claim here of a verified transverse cycle for
a sample level, or of rationality of the constructed orbit.

## 1. Hypotheses and conclusion

Use the fixed integrals, inequalities (1) and sufficiently
large common S of note 142. For i = 1,2,... take an infinite
edge of note 92. Denote its outgoing and incoming states by
pᵢ and qᵢ. Start with the following assumptions.

* Each leg has all gaps strictly above d, **including** the
  limiting binary pericentre. Section 5 gives an alternative
  for limiting equality.
* There is an actual finite positive-time passage Pᵢ from qᵢ
  to pᵢ₊₁ with all gaps strictly above d. Use a specified
  transverse section crossing. This defines a smooth local
  diffeomorphism between section neighbourhoods. The passage
  can have other excursions along it.
* At qᵢ vary just the incoming phase ψᵢ in the zero-binding
  coordinates, fixing the slow data. The outgoing binding
  βᵢ₊₁ of Pᵢ has nonzero derivative in that direction.

For every sequence of positive tolerances and finite target
heights there is a single orbit on the same E,L which, in
order, makes finite strictly safe trips returning to S. On
trip i the two ends are within the given tolerance of pᵢ,qᵢ
and the maximum exceeds the target. The intervening segments
are actual passages in the specified branches, and can be
required to stay within the same tolerances of the prescribed
segments on rescaling each time interval to [0,1]. The maxima
can be made to tend to infinity. In particular the motion is
unbounded and does not escape. The prescription gives a
subsequence of trips if the intervening passages include
other ones.

## 2. Why a forward derivative lets us solve backwards

First work on sections fixing just E, keeping all rotations.
We show that in the coordinates (β,Z,θ) or (β,Z,ψ) of
note 39 the phase direction spans the kernel of the restricted
symplectic form on the hypersurface β = 0.

Indeed, in centre coordinates the canonical two-form is the
sum of the position and velocity wedge products weighted by
mass. Equivalently in relative Jacobi coordinates use weights
n,f. Both expressions follow from the kinetic form by the
same linear transformation on positions and velocities.
The flow preserves the form. In canonical momenta the
variational matrix is a constant antisymmetric symplectic
matrix times the symmetric energy Hessian. Differentiating
the pairing of any two variations gives zero. Pairing the
flow direction with a vector gives the energy differential
up to sign. Consequently the form on a transverse fixed-E
section is nondegenerate. Indeed the tangent space to the
energy level is spanned by that section and the flow, and
its annihilator for the form is just the flow line. Passage
maps preserve the section form since event-time variations
only add flow vectors.

On the returning side the exterior map in these coordinates
is (β,Z,θ) ↦ (β,Z,ψ). Call the section forms Ω₊ and Ω₋.
Their coefficients extend continuously and nondegenerately
to the boundary by the C¹ charts. Pair the coordinate vectors
∂β and ∂Zⱼ through the map. This gives

    Ω₊(∂β,∂Zⱼ) = Ω₋(∂β,∂Zⱼ)
        + ψβ Ω₋(∂ψ,∂Zⱼ) + ψZⱼ Ω₋(∂β,∂ψ).

At fixed outgoing θ and Z, the derivative ψβ has magnitude
comparable to β^(−5/2) and ψZⱼ/ψβ tends to zero by note 39
(2). Divide by ψβ. Every incoming phase occurs on a sequence
β tending to zero, by the winding estimate. Thus at every
boundary point Ω₋(∂ψ,∂Zⱼ) = 0. The inverse flight gives
the same result on the other side by interchanging the two
halves. This proves the kernel claim since a hypersurface
in a symplectic vector space has a one-dimensional restricted
kernel. In particular pairing a phase vector with any section
vector at the boundary gives a **nonzero multiple** of that
vector's binding differential.

Apply this identity to a finite middle passage P. Write a
for its incoming phase vector and b for the phase vector
at the outgoing end. The pairing of DP a and b is nonzero
exactly by the derivative hypothesis. It equals the pairing
of a and DP⁻¹ b. Thus varying the **outgoing** phase at fixed
zero binding and slow data gives a nonzero derivative of
the **incoming** binding under P⁻¹. This uses no coordinates
common to the two binaries. Both phase directions at zero
binding already preserve L by note 142 section 1. The same
derivative statements therefore hold at fixed E,L with its
coordinates (β,z,phase).

## 3. Solving the middle passages

Write zᵢ⁰, θᵢ⁰, ψᵢ⁰ for the reference coordinates on edge i.
By section 2 and the implicit function theorem the following
are C¹ functions near the reference data,

    (zᵢ, ψᵢ, θᵢ₊₁) = Dᵢ(βᵢ, βᵢ₊₁, zᵢ₊₁).                       (1)

Indeed, at fixed βᵢ₊₁,zᵢ₊₁ vary θᵢ₊₁ to make the incoming
binding under Pᵢ⁻¹ equal βᵢ. The other two outputs are then
read on that incoming section. The C¹ extension across zero
in notes 38 and 39 allows the use of open coordinates here.
Prescribe θ₁ = θ₁⁰. For each i choose compact coordinate
boxes about the reference point with room on all sides in
z and both phases, using lifts. Make them small enough
that the tolerance and safety requirements hold for small
positive bindings. This follows from note 142 section 3
with strict limiting clearance, and continuous dependence
on the finite passage. For the latter, shrink both adjacent
boxes as needed. Each is involved in only finitely many
requirements.

Choose recursively positive radii rᵢ within the z boxes
and positive upper bounds bᵢ on bindings as follows.
Given rᵢ, choose rᵢ₊₁ small enough and require both bᵢ
and bᵢ₊₁ sufficiently small so that (1) is defined for

    0 ≤ βⱼ ≤ bⱼ  (j = i,i+1),        |zᵢ₊₁−zᵢ₊₁⁰| ≤ rᵢ₊₁

and returns zᵢ within rᵢ and the two phases inside their
boxes. This is possible by continuity. Each bᵢ is restricted
by just two adjacent passages and its own edge. Require also
that all positive bindings below bᵢ give maxima above the
target and above i + 2S, by note 38. No uniformity in i
is needed.

Now choose an integer mᵢ so large that Bₘᵢ of note 142 (4)
on the entire ith box takes values in a closed interval
Iᵢ contained in (0,bᵢ). This is possible by the uniform
asymptotic for this one box. The remaining equations are

    βᵢ = Bₘᵢ(zᵢ, θᵢ, ψᵢ).                                     (2)

Every solution of (1) and (2) follows the physical equations
through every join by note 142. In particular the phase
equation reinstates equality of the eliminated components
of Z. No momentum or energy is adjusted at re-entry.

## 4. Closing arbitrarily many joins

For a finite list of length k take zₖ = zₖ⁰ and ψₖ = ψₖ⁰.
For trial bindings in the product of I₁,...,Iₖ solve (1)
in descending order from k−1 through one. Each call has
valid inputs by the choice of radii. This gives every
argument on the right of (2) continuously, and hence a
continuous self-map of the box of trial bindings. It has
a fixed point.

For clarity, the finite fixed point fact follows by rescaling
the box to a unit cube, extending its map to an enclosing
simplex by clamping the input coordinates, and using the
following elementary argument. Repeated barycentric subdivisions
have mesh tending to zero. Indeed vertices of a small simplex
are barycentres of nested faces, whose pairwise distances
are at most k/(k+1) times the previous diameter in dimension
k, by separating off the vertices outside the smaller face.
For each vertex not already fixed label it by any barycentric
coordinate greater than its image coordinate. No coordinate
absent from a face can serve there. The number of fully
labelled small simplices is odd. To see this, count incidences
with facets labelled 0 through k−1. Interior facets count
twice and the boundary count is odd by induction on the face
opposite k, starting at dimension zero. A simplex contributes
one for all labels, two for a repetition with just the first
k labels, and zero otherwise. Fully labelled simplices
therefore have a common subsequential limit of their vertices
as the mesh tends to zero. Every coordinate there is at least
its image coordinate, so all are equal. This fixed point
belongs to the cube.

Take k tending to infinity. For every fixed index the
bindings lie in the **same compact interval bounded away
from zero** and all other variables stay in compact boxes.
Take a diagonal subsequence. Every equation (1),(2) holds
in the limit by continuity, since only finitely many variables
enter it. All safety and tolerance conditions hold with room
by construction. The elapsed times sum to infinity by the
speed bound on the safe level and the growing maxima. The
section states have bounded diameter, so no final departure
occurs. This proves the claim.

## 5. A grazing variant

Keep strict clearance at **every finite point** of the
reference legs and middle passages. On a level satisfying
note 140, allow limiting pericentre d on any of the edges
subject to the following derivative test there. Write Dᵢᶻ
for the first output in (1) and p* for the function in
note 142 section 3. In these charts e is a free component
of z, so p* depends just on β,z at fixed E. Require

    d/dβ p*(β,Dᵢᶻ(β,0,zᵢ₊₁⁰)) at β = 0  >  0.                    (3)

This is a derivative of a single middle passage in the
limiting coordinates. It need not be positive on an
arbitrary grazing edge.

First shrink each phase box around its reference phase.
At fixed zero binding and fixed zᵢ⁰ the parabolic legs
remain strictly clear at finite times for the whole closed
phase box. Indeed the limiting data are unchanged. The
first nonzero term from note 140 on each leg must be
positive in its time orientation, since the original leg
is safe. The error bounds there are uniform in these phases.
The force estimates are on a compact collar, the phase
primitives are bounded on the whole circle, and the powers
of w in the integrated tails are independent of phase.
Thus sufficiently far periapses all clear d. On the
remaining compact parts use the given strict inequalities
and continuous dependence. Transverse crossings of a fixed
outer radius allow the two arguments to overlap.

For phases in these smaller boxes the positive sign in
(3) guarantees strict safety on edge i whenever βᵢ > 0
is sufficiently small, (1) holds and

    βᵢ₊₁ + |zᵢ₊₁−zᵢ₊₁⁰| ≤ εᵢ βᵢ                                (4)

with εᵢ sufficiently small. Indeed (1) and (3) give p*
above d by at least a positive multiple of βᵢ. The
incoming phase differs from reference by O(βᵢ). The
outgoing phase can move in the entire smaller box.
To justify (5) of note 142 uniformly here, compare to the
reference at **the same outgoing phase**. For bounded
minimizing times, compactness of the phase box gives a
uniform strict margin. For unbounded times the derivative
tail estimate (6) there is uniform, with changes of inputs
O(βᵢ) at this fixed phase. At a periapse of the reference
the actual radius is at least d. Thus the lower bound is
p*−o(βᵢ). On the incoming side the same proof applies,
or compare with the central reference as in note 142.
The argument applies to the two half maps even before
their terminal phases have been matched.

To arrange (4), modify the recursion of section 3. Given
rᵢ and any upper bound on bᵢ from the preceding step,
first choose bᵢ small enough for the ith step with the
next input at its reference. Use strict room in all boxes
and impose the smallness needed above. By continuity a
small neighbourhood of the next input will still work
for every βᵢ in [0,bᵢ] for the box requirements. Choose
mᵢ and Iᵢ now, using the larger coordinate boxes already
fixed. Then choose rᵢ₊₁ and impose a bound on bᵢ₊₁ small
enough both for that neighbourhood and for

    bᵢ₊₁ + rᵢ₊₁ ≤ εᵢ min Iᵢ.

Continue inductively. The finite terminal edge in section
4 has no equation (1) of its own and need not itself be
safe in this construction. The half maps are still defined
using the smaller positive floor. For every fixed i the
safety condition holds in every finite construction with
k > i and in its diagonal limit by the uniform requirements.
Thus there is no exception on the infinite orbit.

Conversely if the derivative in (3) is negative, there is
no sequence of safe actual pairs of trips on that branch
tending to the reference data with the left side of (4)
equal to o(βᵢ). Indeed the terminal pericentre falls below
d by order βᵢ and a periapse within bounded time of the
maximum differs from p* by O(βᵢ³). This obstruction concerns
that relative rate of approach. A zero derivative needs
another test.

## 6. A consequence for long finite histories

For an application at the level of real states, fix two
positive times a < b. Consider arbitrarily long finite
blocks of safe large returning trips on the level. Take
all chosen peaks in a block above a common threshold and
require that the time from each chosen re-entry to the
next chosen launch is in [a,b]. Allow the starting state
to vary. Suppose both the length and the threshold tend
to infinity along such blocks.

There is a one-sided infinite path of exact infinite edges
with actual safe middle passages of lengths in [a,b].
Indeed use diagonal compactness of the section states,
pair choices and elapsed times. The limit of each excursion
is an infinite edge by note 92. The intervening pieces
converge by finite time continuous dependence with the
positive floor. The two section crossings of each such
piece are transverse by the parabolic speed bounds.
No errors between successive edges occur in this limit.

If one such limiting path meets the strict and derivative
tests above, a single real oscillating motion exists on
that level, even with successive middle times in any
prescribed open enlargement of [a,b]. This last assertion
uses continuity of the event times. It does not follow
merely from the existence of arbitrarily high individual
periodic motions. In particular, if a passage is known
from the incoming end of one match to its outgoing end
up to an isometry preserving L, the strict and transverse
conditions can be checked just once. Apply successive powers
of the isometry to the edge and the passage. This gives
the required path without any bound on a product of
derivatives.

This criterion is silent about histories with arbitrarily
long gaps between high trips, tangent passages and the
selection of a prescribed rational point. Even if the
finite blocks above all come from one rational orbit, the
new infinite orbit need not be that orbit.

## 7. Crossing without a derivative bound

With the strict clearances of section 1, even the nonzero
derivative can be replaced by this backward sign test.
At fixed βᵢ₊₁ = 0 and zᵢ₊₁ = zᵢ₊₁⁰ consider

    gᵢ(θ) = incoming binding component of Pᵢ⁻¹(0,zᵢ₊₁⁰,θ).

Require just that **positive** values occur arbitrarily close
to θᵢ₊₁⁰. By section 2 a transverse passage passes this test.
Even a strict local minimum at zero suffices. Here is a direct
proof that does not select continuous inverse branches of a
scalar zero.

Keep the initial coordinate boxes of section 3 with slack.
Choose recursively a smaller z radius rᵢ at each step.
Given rᵢ, choose a closed interval Jᵢ₊₁ of θᵢ₊₁ inside its
box. Put one endpoint at the reference phase where gᵢ = 0,
the other very near it with gᵢ = hᵢ > 0. By continuity take
it so short that **throughout** the interval the other two
outputs zᵢ and ψᵢ of the inverse passage fit strictly
in the required radius and phase box.

Choose mᵢ and Iᵢ now, requiring Iᵢ inside (0,hᵢ/2) as
well as below the bounds already imposed on βᵢ. Require
Bₘᵢ to fall strictly inside Iᵢ on the whole coordinate box.
At the reference inputs βᵢ₊₁ = 0 and zᵢ₊₁ = zᵢ₊₁⁰ the
residual gᵢ minus the trial βᵢ is strictly negative at the
first endpoint and strictly positive at the second, with
margins at least min Iᵢ. Only **after** this choice, pick
rᵢ₊₁ and impose an upper bound on bᵢ₊₁ so small that for
every allowed βᵢ₊₁,zᵢ₊₁ the output inclusions still hold
and the computed binding minus βᵢ keeps these strict endpoint
signs. Continue to the next index. There is no lower bound
on the ratio of successive small binding scales.

For a block of length k use as variables the k bindings
in their I intervals and θ₂,...,θₖ in their J intervals.
Keep the same terminal zₖ,ψₖ and initial θ₁. Descend
through the inverse passages using the trial bindings
and phases. Store zᵢ,ψᵢ for the recursion and the residual
of the computed binding against the trial βᵢ as the
equation for θᵢ₊₁. The residual for βᵢ itself is the trial
value minus the right side of (2). All residuals are
continuous on the full box, even when an intermediate
binding output has the escape sign. Only a finite middle
passage is evaluated there. Each residual has opposite
strict signs on its corresponding faces. Negate individual
equations as needed to have positive signs at upper faces.

Subtract the residual vector from the input and clamp each
coordinate to its interval. A fixed point by section 4
cannot be on a face because its own residual there moves
that coordinate inward. It is therefore a simultaneous
zero. All intermediate computed bindings now equal their
positive trial values. Diagonal passage to an infinite
orbit works as in section 4. This variant does not use
the grazing derivative (3).

For either construction, if the physical masses, gravity,
S and L are rational, **every finite prefix** of the
resulting motion can be followed with arbitrarily small
error by a rational start on that section with the same
angular momentum. Use note 142 section 5 and continuous
dependence on that finite time interval. The central orbit
is strictly safe there and the chosen crossings are
transverse. Nonradiality at the launch holds on the chosen
charts. The energy of the fractions can vary. The required
precision can grow with the prefix. This approximation
does not place a fraction on the infinite orbit.
