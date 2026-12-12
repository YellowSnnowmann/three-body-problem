# 39. The phase on re-entry for arbitrary positive masses

[Note 38](38-b-critical-time.md) measured time to maximum radius.
Here we join the two halves to control the **actual re-entry
state**, including the fast phase, for the same range of masses,
dimensions and binary states. On approach to the parabolic graph
the returning states wind around an entire circle of incoming
states. We give both their limiting distribution and a way to
pass a transverse crossing on to the next encounter.

This is a proposed hand proof. I read note 38 and the matching
and flux arguments of [notes 23](23-b-long-flight.md),
[26](26-b-uniform-twist.md) and [27](27-b-return-codes.md).
The coordinates, volume densities, derivatives, limits and sampling
are all joined by reading. No external source is used. The result
is local near the parabolic graph. In particular, we do not
assume that the next passage takes an incoming state back to
that graph.

## 1. The two maps to a maximum

Use the units and notation of note 38 with S sufficiently large
and then fixed. In the plane take cross products in the ambient
three-space, with the plane horizontal. Keep the original
orientation of the binary motion on both halves. From an
outgoing point take the flow forwards. From an incoming point
take it backwards. Denote the choice by σ = +1 or −1. At the
section p₀ = σ x with x positive. The bounds of note 38 work
for both choices by time reversal, but the elapsed physical
time has sign σ.

Near one unforced binary orbit use local coordinates I,z,θ
with θ a phase in turns, Kepler rate ω(I) and z the other
orbit parameters (dimension 2d−2 in dimension d). To construct
these take a small transverse disk to the Kepler field, using
I as one coordinate on the disk. Flow through a fraction θ
of the period. The resulting map on disk times circle is a
local diffeomorphism along the central orbit by transversality.
It is one-to-one after shrinking the disk, since otherwise
compactness of the circle gives two limiting angles of the
same state. They agree by minimality of the period, contradicting
local injectivity. This works at circular orbits too.

Use a smooth local orthonormal tangent frame on the sphere of
outer directions to give components to b. Write w = (z,e,b).
The section variables can be taken to be

    E, x, w, θ.

Indeed E_I = n + O(S⁻³) at fixed other coordinates. Work
on boxes in these coordinates with a little extra room.
Near the threshold the changes of I and z are small on each
leg by energy and the integral of the perturbation, so the
same binary chart covers it. Outer direction changes by
O(S^(−1/2)) from integrating |h|/r². These estimates apply
up to first exit from the enlarged charts.

At the maximum use the coordinates

    E, β, Z, α

where β = −F as in note 38, Z consists of the binary z,
outer unit direction and physical transverse momentum per
unit reduced mass times radius (the counterpart of b), and
α is the binary phase there. Indeed

    β = 1/M − |b_M|²/(2S M²)

determines M on its large root and energy again determines I.
The target coordinates agree for both halves. Small changes
of β and Z in these charts are allowed even at fixed E.

We shall use the following two estimates for either half.

1. The map (E,x,w,θ) ↦ (E,β,Z,θ) extends C¹ to β = 0, and
   differs from (E,1−x²/2,w,θ) by O(S^(−1/2)) in C¹.
2. After this change of variables write the maximum angle
   as α_σ(E,β,Z,θ), lifted in turns. Then with
   c(E) = 3π N ω(E/n)/(4√2),

       β^(5/2) Dα_σ → −σ c(E) Dβ,
       ∂θ α_σ → l_σ(E,Z,θ) > 0.                                 (1)

   The second limit is continuous, has integral one over
   a phase circle, and is 1 + O(S^(−1/2)). Both limits
   are uniform on smaller compact boxes.

## 2. Extending the slow coordinates

Use the outer eccentricity vector

    A = ζ × h − ξ/r.

In the pure Kepler field this is constant. At the maximum,
A = (|h|²/M−1) ξ/M, so the direction there is −A/|A|. At
the starting section −A/|A| = e + O(S^(−1/2)) in C¹. Also
A·h = 0. Thus the terminal direction and transverse coordinate
are recovered from A and √S h at the endpoint, by taking
(√S h) × (−A/|A|) in the chosen tangent frame. This formula
extends the coordinates also to escaping shots.

For each of z, √S h and A the scaled time derivative is
S^(−3/2) J with

    J, D_y J, D_ζ J = O(r⁻³),       D_ξ J = O(r⁻⁴).

For z this follows from D_y z H = 0 and the tide. For √S h
use h' = ξ × W. For A use A' = W × h + ζ × (ξ × W),
expressing h as ξ × ζ in the partial derivatives. These
estimates include the case of zero outer angular momentum.
The integral bounds of note 38 give the desired C⁰ estimates.

Here is the C¹ detail. The bound |δy| ≤ C(1+|t|) alone
would give a logarithmic loss. Instead use note 38 section 4,

    δy = λ N H + O(1+log r),     |λ| ≤ C r^(3/2),    |λ'| ≤ C.

For either time direction use signed time in this identity.
In the integral of δJ substitute

    N D_y J H = J' − D_ξ J ζ − D_ζ J ζ' − N D_y J (0,U).

Integrate λ J' by parts. On the part r ≥ L the boundary
terms are O(L^(−3/2)). The integral of |λ' J| has the same
bound. For the other terms with λ use the bounds
C |ζ| r^(−5/2), C r^(−7/2), C r^(−9/2) respectively.
The remainder from δy is bounded by C r⁻³(1+log r).
Finally |D_ξ J δξ| ≤ C r^(−7/4) and
|D_ζ J δζ| ≤ C r^(−9/4). All these tails tend uniformly
to zero by note 38 section 2.

For the smooth cutoff of note 38 section 4 the extra differentiated
term costs O(L^(−1/4)) on L ≤ r ≤ 2L by (3) there, and the
cutoff derivative in the integration by parts costs at most
C L^(−3/2) since its total variation is bounded. The moving
turn contributes O(M^(−1/4)) from M⁻³ times M^(11/4).
Thus the terminal slow variables have C¹ changes O(S^(−3/2))
before converting A and √S h back to direction and tangent
coordinates. Together with note 38 equation (1) this proves
estimate 1.

For each θ one can therefore invert for x,w on common smaller
target boxes near β = 0. For example use u = 1−x²/2 as
coordinate first. Then the map in u,w is identity plus a C¹
correction of norm less than the room, with derivative norm
below 1/2. Subtracting it from the specified target gives a
contraction on an enlarged closed box. Near β = 0 this uses
the extension on the escaping side. The inverse derivatives
are bounded and continuous up to β = 0. Shrink the boxes
also in E if necessary. No phase angles are lost.

## 3. The two angle derivatives

The phase at the maximum equals its starting angle plus the
signed count of note 38 section 6 plus the integral of
D_y θ (0,U) in physical time. The latter has bounded value.
Its fixed-time differential costs O(1+log M) by (3) of note
38 and the first variation bound on U. The upper limit costs
O_S(M^(−1/4)). This proves the first limit of (1) by the chain
rule in the inverted coordinates.

For the second limit, keep all coordinates including E in
the volume calculation. In the binary chart Euclidean volume
is J(I,z) dI dz dθ with J positive smooth and independent of θ,
since Kepler motion preserves volume and translates θ at fixed
I,z. In the outer variables Euclidean volume is

    dR dV_rad dΩ(e) db.

Indeed the polar factor R^(d−1) cancels the velocity factor
R^(1−d) at fixed position. Here dΩ is sphere area in the
chosen chart and V_rad is physical radial velocity. The
Cartesian relative-coordinate flow has zero divergence.

On the starting section, multiply the remaining density by
|V_rad| and use |dV_rad/dx| = 1/√S. Thus in E,x,w,θ the flux
density, in units 1/S, is

    x J(I,z) area(e) / |E_I|.

On converting to E,β,Z,θ multiply by the absolute determinant
of ∂(x,w)/∂(β,Z) holding E,θ fixed. The resulting density
ρ_σ extends continuously to β = 0 by section 2.

At the maximum use V_rad = 0. Multiply by the physical
acceleration magnitude g/(S² M²). Change dR to S dM and
use |∂β/∂M| = (1−|h|²/M)/M² at fixed Z. In the same units
the resulting density in E,β,Z,α is

    ρ_M = J(I_M,z_M) area(e_M) g_M / (|E_I| (1−|h|²/M)).

Uniformly even when α winds without a limit this tends to

    ρ₀(E,Z) = J(E/n,z_M) area(e_M) / n.

Here I_M → E/n, E_I → n and g_M → 1. The same leading density
approximates ρ_σ at β = 0 with relative error O(S^(−1/2)),
by section 2 and the cancellation of x against 1/x in the
inverse determinant.

Flow between the two transverse sections preserves this flux.
Indeed augment any section patch by a short flow-time coordinate.
The Jacobian is the absolute normal speed times the section
density, and changing the time origin by the travel time
leaves the augmented volume unchanged. Thus at fixed E,β,Z,

    |∂θ α_σ| = ρ_σ / ρ_M.

The circle map has degree one since its lift is θ plus a periodic
function of θ, by the integral formula for the phase. Its
derivative is nowhere zero, so it is an increasing diffeomorphism.
This proves the second limit of (1) with
l_σ = ρ_σ(E,0,Z,θ)/ρ₀(E,Z). Its integral is one by uniform
convergence.

## 4. Matching and the next passage

Given outgoing E,β,Z,θ with β > 0 small, the incoming phase ψ
on re-entry at S is specified by

    α₊(E,β,Z,θ) = α₋(E,β,Z,ψ) modulo one.

There is exactly one such ψ modulo one. The two maxima then
agree in every coordinate, so uniqueness joins the actual
motion. In particular the re-entry phase cannot be chosen
independently of the initial state.

On local lifts, uniformly on the boxes,

    β^(5/2) l₋(E,Z,ψ) Dψ = −2 c(E) Dβ + o(1).                    (2)

This follows by implicit differentiation and both limits of
(1). In particular along any C¹ launch curve transverse to
β = 0, use β itself as parameter. E,Z,θ have bounded derivatives
and ψ winds strictly with speed comparable to β^(−5/2).

At the limiting values E₀,Z₀ put

    L(u) = ∫₀ᵘ l₋(E₀,Z₀,v) dv.

Then L(u+1) = L(u)+1. On δ ≤ β ≤ 2δ the derivative of L(ψ)
is −2 c(E₀) β^(−5/2)(1+o(1)). This proves a limiting distribution
for **the full re-entry state**. For uniform launch parameter
in the strip, its limit is the incoming section curve
(E₀,0,Z₀,ψ) with probability element l₋(E₀,Z₀,ψ) dψ in the
inverted section coordinates. To see this, divide the strip into
whole periods of L(ψ) and at most two partial periods. A period
uses O(δ^(5/2)) in β, so the absolute slope divided by its
initial magnitude tends uniformly to one on that period. The
partial periods have vanishing relative length. The same argument
works in the original launch parameter since its derivative with
respect to β tends to a nonzero constant. Continuity of the
inverse section chart gives the state assertion.

Suppose now that on a closed interval of incoming phases the
limiting states make a collision-free passage to a specified
transverse outgoing section. This section may use **another
near pair**. Require a smooth choice of that passage on a
neighbourhood, for example a first crossing with no intervening
contact and a strictly safe compact segment. The re-entry
interval in each full winding, parametrized by ψ, converges
in C¹ to the limiting curve. Indeed (2) makes the derivatives
of the other coordinates with respect to ψ O(δ^(5/2)).
Composition with the passage therefore gives C¹ convergence
on that interval. In particular:

* If an open subinterval leads to a strict escape certificate,
  a closed subinterval gives a positive lower bound on the
  escaping share in the strip. For a claim of safety at cutoff
  d, require the initial prefix and both exterior legs to clear
  d uniformly. Also require strict clearance on the limiting
  compact passage and a strict future test such as the one in
  [b_departure](../b_departure.py). These last two properties
  persist on a neighbourhood by continuous dependence and the
  strict inequalities.
* If the next binding crosses zero with nonzero phase derivative
  at an interior point, each full winding has a subinterval
  crossing the next threshold. After shortening the phase
  interval around that point, the new binding is a coordinate
  with inverse derivative bounded uniformly in the winding.
  The launch interval per unit of new binding has length
  comparable to δ^(5/2), by (2).

The hypothesis concerns the **incoming parabolic family followed
through the middle**. No transversality of that second passage
is inferred from the large derivative of the first flight.

## 5. Exact fractions on a transverse launch

Take a real launch parameter t for which rational values give
rational data, with dβ/dt nonzero at the transition. For example
with rational masses and gravity 1, vary the physical outward
velocity along a rational unit direction at fixed rational
transverse velocity and fixed rational positions
and binary data. A sufficiently large rational S with physical
transverse velocity b/S works. The rescaling of units used in
the proof need not be rational.

The law of section 4 for a fixed phase interval still holds on
the grid t = j/Q in the strip provided Q δ^(5/2) → ∞.
Indeed the accepted set is a union of O(δ^(−3/2)) intervals
by (2). On each the count differs from Q times length by at
most two, against order Qδ grid points overall. This gives
an asymptotic sample law without a probability assumption on
the physical data. For a fixed finite grid, one possible
equality with the critical value is still unresolved by the
comparison.

In particular this analysis carries a whole interval through a
change of far body when the stated crossing condition holds.
It gives no invariant covering of the ensuing intervals for
a specified rational launch. An individual orbit may visit
different passages from any of the chosen ones.

## 6. A conditional induction allowing handovers

Here is one sufficient condition involving the interior dynamics
only at **zero binding**. It yields an induction for infinitely
many trips with a controlled range of phases. This is a criterion,
not a verification of its hypotheses in a particular system.

Use finitely many of the section charts above, allowing different
choices of far body. Keep S fixed, sufficiently large for all of
them. Write w here for (E,Z), so w and β agree exactly between
the outgoing and incoming charts. In each choose a compact box
K of w values in its domain, with room for a small closed collar
about β = 0 and the entire circle of phases. Restrict trajectories
to a fixed closed condition on conserved quantities if desired,
for example fixed E,L. This restriction is useful since retaining
an energy at the edge of a box will never take it into that box's
interior.

Assume that the exterior legs on these collars are uniformly
safe at the chosen cutoff d. For example one can choose d
small enough by the spin and radius bounds of note 38. Impose
the following **passage condition**.

For every w in K attained on the outgoing face β = 0 by a state
obeying the conserved condition, there is an incoming phase u
at (0,w) for which

* a compact segment of the future motion, strictly clear of d,
  reaches a transverse outgoing section in one of the charts,
  with new binding zero and new w in the interior of its K,
* varying u alone, the derivative of the new binding is nonzero.

Use the actual positive-time trajectory between sections.
A selected crossing suffices. To count the very next crossing,
also require exclusion of earlier ones on this segment, stably
under perturbations. The passage may go from one pair to another.
The incoming family at β = 0 is used only for this local test.

At each successful w choose a short phase interval whose
endpoints give opposite signs, with slope separated from zero,
and on which the new w stays strictly inside. These conditions
hold on an open neighbourhood of w and for sufficiently small
incoming β by the implicit function theorem, continuous dependence
and section 2. The incoming and outgoing coordinates on the section
are C¹ even at zero binding. The tested sets of w are compact as
projections of closed subsets of compact faces. Take a finite
cover with smaller neighbourhoods whose closures still satisfy
the tests. All strict margins, maximum passage times and first
derivative bounds can thus be chosen uniformly. For sufficiently
small β the smaller neighbourhoods also cover the admissible
outgoing w, by compactness. The incoming phase need not be
tested for an independent conserved condition. Any matched
return automatically has the original constants.

Start with any C¹ outgoing arc across 0 ≤ β ≤ b, lying over K,
satisfying the conserved condition and having bounded derivatives
of w,θ with respect to β. The following assertion holds for
all sufficiently small b, provided the arc is available down to
zero. If necessary restrict an existing arc by shortening b.
For **any** sequence of integers j ≥ 0 one per trip, there is
a point on the original arc making all the indicated trips with

    b 4^(−j)/2 ≤ β ≤ b 4^(−j).

All distances stay above d when the initial exterior clearance
is strict and uniform. Bounded sequences give bounded motion.
Unbounded sequences give unbounded returns without escape.

To prove this, choose a slope bound D larger than the initial
one and larger than twice the maximum absolute ratio of each
output coordinate's phase derivative to the binding derivative
on the chosen passage windows. Take D at least 1. On a current
arc satisfying this slope bound restrict to the indicated shell,
writing δ = b 4^(−j)/2. The variation of w is at most Dδ in
maximum norm. One of the finitely many enlarged neighbourhoods
therefore covers the whole shell, by the room left around the
smaller ones. By (2) the absolute incoming phase derivative is
between c₁ δ^(−5/2) and c₂ δ^(−5/2), with c₁ > 0. This holds
uniformly for all these arcs by making b small after fixing D.
Thus the lift covers many whole periods, even for j = 0.

Choose a copy of the required phase window in one full period.
Parametrized by ψ, the derivatives of β,w there are bounded
by (1+D) δ^(5/2)/c₁. Consequently the full passage derivatives
differ from its partial phase derivatives by a uniformly vanishing
error. The binding derivative stays separated from zero, the
ratios stay below D and the endpoint values bracket [0,b].
Invert on this interval. The resulting arc has exactly the
required properties in the target chart, with the conserved
condition inherited from the motion. Each inverse back to
the parent parameter has derivative bounded by C δ^(5/2).
Take b small enough that this is below 1/2.

Iterate and intersect the nested compact parameter intervals
on the first arc. Each prescribed flight takes positive time
bounded below uniformly by note 38, so there is no accumulation
in finite time. The diameter on interior passages is bounded
by compactness of the finite choices. The extrema satisfy
M comparable to 1/β, and the states return repeatedly to
bounded sections. This proves the assertions. Choosing a
different whole period gives another construction, with no
need to change the prescribed shell sequence.

For a given rational start, the selection of periods is the
obstruction. The argument retains a subinterval at each step.
The single point left by a particular chain of selections need
not be a rational parameter. Even if the rational points of
the initial arc are dense, that fact alone meets only the
finite chains. Proving the passage condition for an actual
family and locating a specified rational start on an infinite
chain are separate problems.
