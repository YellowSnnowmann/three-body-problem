# 142. Which matches at infinity are limits of safe returns?

Fix a negative centre energy E, angular momentum L, positive
masses and floor d. Work in the plane or in space. Use the
sections R = S of [note 92](92-b-return-graph.md). We give
a converse to its limiting argument. Assume the three
inequalities of section 1 below. They hold on all 195 sample
levels.

For sufficiently large S, **every infinite excursion edge**
of that note is a limit of actual strictly safe finite
excursions on the **same E,L**. This includes weak contacts
on the two legs and grazing at infinity. The two section
states can both be approximated to order 1/M at a maximum
radius of order M. We also describe all first order directions
in which such returns can approach the edge.

For rational masses, gravity, L and S one can take exact rational
launches with the same L if one allows E to change slightly.
These launches can have bit length O(log M). Equality of
energy is a serious restriction here, by note 45. Neither
approximation identifies an orbit of one prescribed fraction.

This is a hand proof. I read and use the derivative arguments
of [notes 38](38-b-critical-time.md) and [39](39-b-reentry.md),
the matching and safety arguments of [41](41-b-matched-limits.md),
[90](90-b-turn-phase.md) and 92, the arithmetic in
[45](45-b-distant-states.md) and [140](140-b-grazing-tilt.md).
No outside source is used. The uniform estimates, minima,
implicit equations, phase choices and joins to the
[rounding code](../b_section_round.py), [algebra](../b_section_round.totum.py)
and [tests](../../tests/test_b_section_round.py) are by reading.
The algebra checks three scalar identities only.

## 1. Fixed integrals at the section and at the maximum

Use time units with G times total mass one. Take one nearest
binary with mass fraction κ and inner and outer reduced masses
n,f. Denote specific spins by s,h as in note 41. At a parabolic
end set

    a = −κ n/(2E),      L = n s + f h.

For each binary require

    a ≠ d,        |L|² ≠ n² κ a,        |L|² ≠ n² κ d (2−d/a).       (1)

On rational input with irrational physical energy and rational
G,d these all follow from irrationality. The change of units
multiplies energy and squared spin by the same rational factor.
Note 140 gives the sample check. A safe end needs limiting
pericentre at least d by note 41, so we can discard a < d.

An infinite edge consists of an outgoing and an incoming
parabolic leg, safe down to S, with matching slow data at
infinity. Their binary ellipses are the same, including sense
of travel. Denote their common eccentricity by e. Allow a
smaller positive floor when varying the states. All limiting
binaries are in a compact nonradial elliptic family and outer
spins are bounded. On both legs the initial data at S are
in the common charts of notes 38 and 39 for large S. Indeed
the slow variations from infinity are uniformly small by
note 41 and the scaled radial speed tends uniformly in
magnitude to √2 by integrating the radial acceleration.
One may use finitely many charts with slack.

Use the coordinates of note 39, with scaled binding β,
terminal slow data Z and section phase θ on each half.
Use physical h, so the terminal data include a unit direction
N and h perpendicular to N. They also include binary elements
other than energy and phase. Near grazing take e and the
oriented binary frame as those elements. Use mean anomaly in
turns for θ there. Write I for specific binary energy. At the
maximum, or at infinity if β = 0,

    I = I* + O_S(β³),              I* = (E + f β/S)/n.              (2)

Indeed the scaled maximum radius is asymptotic to 1/β and
the interaction remainder in energy is of inverse cubic
order. A subscript S permits dependence on fixed S.

The maps from (E,β,Z,θ) to the two section states extend
in C¹ to β = 0. This uses note 39 section 2 on each half.
Thus so does L computed at either section. At zero its value
is n s(E/n,Z) + f h. Moreover the first derivatives there
are those of

    L* = n s(I*,Z) + f h,

by (2), since the difference is O_S(β³). There is no need
to differentiate the maximum phase in this calculation.

Solve for components of Z by imposing L. If h ≠ 0 in space,
the projection (N,h) ↦ h has full rank since N·h = 0
can be maintained by moving N along h. In the plane the
signed h is already free. If h = 0, the binary cannot be
circular by (1). Varying its eccentricity and spin direction
then varies s through full rank at fixed I. Thus in either
case there are remaining coordinates z and local C¹ solutions

    Z = Z₊(β,z,θ),              Z = Z₋(β,z,ψ)

on the two halves at fixed E,L. Use the same eliminated
components on both halves. The solutions agree to first
order at zero, independently of the two phases. Near
limiting pericentre d we may always keep e free. In fact
there e is bounded away from zero and h is bounded away
from zero by the last inequality of (1) and compactness.
The inverse derivatives used here are bounded uniformly
as S increases on suitable smaller charts, by note 39
and the limiting rank bounds.

## 2. Fixing the number of revolutions

Use lifts of the terminal phase functions α₊,α₋ of note 39.
For given (β,z,θ,ψ), insert Z₊ in **both** functions, at
the fixed E. Put

    A(β,z,θ,ψ) = α₊(E,β,Z₊,θ) − α₋(E,β,Z₊,ψ).

The condition for a real finite trip is A an integer. Indeed
the two maximum states then agree. This implies the incoming
L condition automatically, so Z₊ = Z₋ by local uniqueness.
Conversely a real trip has matching maximum states.

Write u = (z,θ,ψ). On small compact boxes around the
infinite edge, uniformly as β decreases to zero,

    β^(5/2) ∂β A → −2c(E) < 0,      β^(5/2) Dᵤ A → 0,             (3)
    β^(3/2) A → 4c(E)/3.

The first line follows by the chain rule from note 39 (1),
and integration gives the second. In particular for every
large integer m there is a unique small solution β = Bₘ(u)
of A = m, with

    Bₘ ∼ (4c(E)/(3m))^(2/3),                  D Bₘ = o(1).         (4)

For a prescribed small b > 0 and u, rounding A(b,u) to the
nearest integer costs O_S(b^(5/2)) in β, by the derivative
bound on [b/2,2b]. These facts keep the phases at both
sections free while making an exact trip. The price is that
the allowed bindings at fixed u form a discrete sequence.

## 3. First variation of the minimum on one half

Here is the safety issue near zero binding. We first allow
all (E,β,Z,θ) independently in one of the full charts. Take
a safe parabolic leg with some contact, including a limiting
contact. For S sufficiently large it is in the eccentric
collar above. Indeed the actual radii are at least their
instantaneous osculating pericentres. Those pericentres
differ uniformly little from the limiting one by note 41
and energy conservation, also near a circle by continuity.

List the following functions at this reference leg.

* At contact at S take the section radius of the binary.
* At each interior contact take the radius at the continued
  local minimum. This is a smooth event in physical section
  data by the strictly positive radial acceleration near
  periapse, as in note 90.
* If the limiting pericentre is d include
  p* = −κ(1−e)/(2 I*), using the terminal e in Z.

Take differentials of this list in the input chart, evaluated
at β = 0. For a perturbation t v + o(t), t decreasing to
zero through positive values and β ≥ 0, the infimum of the
binary radius on the perturbed half is

    d + t min over listed differentials λ of λ(v) + o(t).        (5)

At β > 0 include the turn in the half. When there is no
contact, including at infinity, clearance persists uniformly.
Only the binary matters since the other gaps exceed S minus
a fixed bound. On the levels of note 140 the contact lists
are finite, by its eventual strict sign and isolation of
contacts on compact time intervals. The proof below also
covers accumulation at infinity.

### Derivatives along the leg

At elapsed time τ in physical units, in either orientation,
let r = R/S as in note 38. Uniformly up to the turn or on
the parabolic leg the instantaneous osculating pericentre p
satisfies, at fixed elapsed time,

    Dp − Dp* → 0 as r → ∞                                         (6)

for fixed large S. For the eccentricity and other slow
elements in Z this is the derivative tail estimate in
note 39 section 2. More explicitly, differentiate the
integral of the element rate after the fixed time. The
centred phase variation is integrated by parts there, the
remaining integrands have uniformly vanishing tails, and
the moving endpoint term at a turn is O_S(Mₛ^(−1/4)),
where Mₛ is the scaled maximum. At a parabolic endpoint
use the cutoff limit in that section. For I use the
fixed-time outer energy derivative in note 38 section 4.
The derivative of the scaled excess potential is bounded
by a constant depending on S times

    r⁻³ (1+τ) + r⁻⁴ r^(9/4),

by note 38 (3), and τ = O_S(r^(3/2)). Hence DI−DI* tends
to zero. This proves (6) by smoothness. The same conclusion
holds at a specified lifted binary phase. Its rate is bounded
away from zero. The time derivative with respect to input
at the phase event costs O_S(1+τ), since the phase differential
on the binary chart is bounded and the fixed-time variation
of that state is O_S(1+τ). Multiplication by the physical
rate of p, of order R⁻³, gives a vanishing correction.

### Passing to the minimum

Any fixed finite contact gives the upper bound in (5) by
evaluation at its time. At an interior minimum the time
correction to its radius vanishes. For limiting contact
use a periapse within bounded time before the turn. Its
radius is p* + O_S(β³) by (2) and the slow rates. At zero
binding take a limit of periapses. This proves all the
upper bounds.

For the lower bound take minimizing points, or points with
error o(t). On a bounded time interval pass to a convergent
subsequence of times. Uniform differentiability at fixed
time and reference safety give the asserted lower bound
at any limiting contact, including an endpoint. For times
diverging to infinity the radii R must diverge by the time
bound above. Then limiting contact is necessary to approach
d. Use the lower bound by p. For r ≥ t^(−3/4) the difference
from p* is O_S(r^(−3/2)) = o(t) by the element tail bounds
and (2). Otherwise compare p to the reference at the same
lifted phase, with a common choice of lifts at S. This phase
exists along the whole straight interpolation of inputs.
Indeed the phase advance in question is O_S(t^(−9/8)),
while a finite turn with β = O(t) requires at least
a constant times t^(−3/2) turns of the binary, by note 38.
These events go uniformly to infinity since the phase speeds
are bounded above and below and time is bounded at bounded r.
Consequently (6) at fixed phase applies along the interpolation.

For this last comparison one needs the **reference p** to
be at least d. At an arbitrary phase that need not hold.
Choose the minimizing points to be actual minima, or a
sequence of periapses approaching the infimum on an infinite
half. In the regime r < t^(−3/4) they cannot be at the turn.
Every interior minimum is a periapse with integer lifted
phase. At this phase on the reference p is the actual
radius and safety gives the required inequality. This proves
(5). It also shows that accumulating finite contact gradients
converge to Dp*, so the displayed minimum exists. With
strictly positive reference margin the same bounded and
unbounded time split gives persistence.

## 4. The cone of limits at an infinite edge

Use (5) on both halves in their fixed E,L coordinates
(β,u), by the C¹ substitutions of section 1. Call a vector
v attainable if there are strictly safe genuine finite
returns with coordinates

    (0,u₀) + t v + o(t),           t ↓ 0.

The answer is exactly the closed cone

    vβ ≥ 0,         λ(v) ≥ 0 for every contact on either leg.      (7)

Necessity follows by (5). With all inequalities strict,
first prescribe those coordinates linearly, then round the
winding as in section 2. The change is o(t), so (5) gives
strict clearance. There is no problem with a shared maximum,
as the two C¹ section maps used for (5) give the actual
states whenever the phase equation is satisfied.

It remains to exhibit one direction strict in every
inequality. If there are no contacts just increase β.
Otherwise use the free terminal eccentricity in both charts.
Decreasing it at unit rate with β and the section phases
fixed increases every active radius by an amount bounded
below in the differential, for S sufficiently large.

Here are details of the uniformity in that last assertion.
Take the derivative along the zero-binding face. The derivatives
of the section inputs in note 38 coordinates are bounded
independently of S by section 1. Along the parabolic leg
the change of eccentricity between any fixed time and the
terminal data is O(S^(−3/2)) in C¹. This is the estimate
of note 39 section 2 for the binary elements, before
converting the outer direction. The integration by parts
there holds also with a fixed lower endpoint anywhere on
the leg, since the additional boundary term λJ in that
note is uniformly bounded. The derivative of I is O(1/S)
by the uniform bounds on δB and the potential in note 38
and fixed E. In particular the potential derivative includes
at most O(S⁻² r⁻³ (1+S^(3/2) r^(3/2))) from the binary
variation. Hence the derivative of p at fixed time is
a + o(1) as S increases. At an interior periapse the radius
and p have the same differential, since the phase derivative
of the radius vanishes there. At infinity use p* directly.

For a section contact the starting eccentricity differs
from the terminal one by o(1) also in C¹. The radius is
a₀(1−e₀ cos η) in instantaneous elements, with η the eccentric
anomaly. Since the limiting pericentre is at least d and
the actual radius is d, cos η tends uniformly to one as S
increases. At fixed mean anomaly the derivative of
1−e₀ cos η with respect to e₀ is

    (e₀−cos η)/(1−e₀ cos η).

This tends to −1 since the eccentricities stay away from
one. The derivative of the section radius under the same
decrease is therefore again a + o(1). These estimates apply
in both physical time orientations.

Add a sufficiently small positive β component to the
direction. For fixed S all the contact derivatives are
bounded by (6) and compactness on bounded times. Thus the
result is strictly feasible. Adding successively smaller
positive multiples of it to any vector satisfying (7)
and choosing t sufficiently small at each stage proves
attainability by a diagonal sequence. In particular on
the levels of note 140 this cone is given by finitely many
linear inequalities. Their coefficients need not be rational
or known exactly from the original launch.

Choosing a strict direction with vβ = 1 gives a family of
finite trips for every sufficiently small t with

    β = t + O_S(t^(5/2)),    R_max ∼ S/t,    minimum gap ≥ d + c t

for some c > 0. Both section states differ from their
respective limits by O_S(t). Together with note 92 this
identifies the infinite edges exactly as limits at label
zero of strictly safe finite excursion edges. For example
the chain criterion (1) of note 92 is unchanged if **all
edges in the approximating chains are required to be
finite**. Replace each infinite edge in a chain by a finite
one with endpoints within a third of the available error,
starting with a chain at one third of that error. No bound
on the chain length is needed. The distinguished match
itself is still required in that criterion. Errors between
edges have not been eliminated.

## 5. Exact fractions near the two endpoints

Keep the strict family with β ∼ t. An o(t^(7/2)) perturbation
of the outgoing state on the section, even allowing E,L
to vary, preserves a strict return and the endpoint estimates.
Indeed the full coordinates (E,β,Z,θ) change by o(t^(7/2)).
Throughout this perturbation β stays comparable to t.
The incoming phase changes by o(t) by the derivative bound
O_S(t^(−5/2)) in note 39 (2). Thus on each half the change
in the full input chart is o(t). Apply (5) to the same first
order direction, or use persistence when there are no contacts.
Here the strict margin can be reduced by a fixed factor.

Round in **physical** units with rational masses, G, S and
physical L. Take Q = ⌈t⁻⁴⌉. Supply rational approximations
within 1/Q of q,u, the outer unit direction N and physical
radial speed v at the desired launch. The approximations
need not already obey the constraints. The code first
rounds the direction to a rational unit vector N₁. Choose
an axis j of largest absolute component and its sign σ.
The two other components divided by 1+|Nⱼ| are rounded to
mesh 1/Q as x,y. Invert by

    N₁ = (2x, 2y, σ(1−x²−y²))/(1+x²+y²)

with the last component placed on axis j. On exact unit
vectors this chart inverts the projection. Uniformly on
the chosen charts the error is O(1/Q). Set Y₁ = S N₁.
Round q,u,v to the same mesh, then correct one component
of q or u to solve

    n (q × u)·N₁ = L·N₁.

Use the largest absolute component of n(u × N₁, N₁ × q)
as pivot, with its sign. The constraint is linear in
that component of the state. The pivot stays bounded
away from zero since q,u limit to a nonradial binary,
so they cannot both be parallel to N. The correction is
O(1/Q). Using the corrected vectors set

    h₁ = (L−n q × u)/f,       V₁ = v₁ N₁ + (h₁ × N₁)/S.

Now N₁·h₁ = 0 and Y₁ × V₁ = h₁. In the plane embed the
data horizontally with L normal. The projection preserves
a zero third component. Only a normal component of q or
u could be chosen as pivot, and its correction is zero
because the scalar constraint already holds.

All errors are O(1/Q), including on return to centre
coordinates by the rational Jacobi transformation. The
output fractions have O(log Q) bits since after the mesh
steps only a fixed number of rational operations on numbers
of that size occur. The energy changes by O(1/Q) and stays
negative. This proves the bit claim, including when the
two positions q,Y are parallel. It does not bound the
time needed to locate the approximations. For example
at rank three in note 45 one cannot insist on rational
launches arbitrarily far out on the same energy level.
Nor does taking a sequence of different fractions prove
an infinite itinerary for any one of them.
