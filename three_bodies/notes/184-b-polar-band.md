# 184. Can a safe orbit cross an interval of outer energies?

This is branch H of the [proof tree](../../LEAF_B.md).
Here is a proposed route to an all-time diameter bound.
The main issue is whether a barrier **on a surface** can
control paths that need only stay near it for a finite
but arbitrarily long time. Section 5 gives a comparison
for that step. This argument needs independent review,
especially the scale estimates in sections 2 to 4.

Use the units, mass parameters and p of
[note 183](183-b-polar-torque.md), with **unequal** inner
masses. Fix b₀ > 0. The proposed bound is that there
exist η > 0, p₀ > 0 and C₀ such that if initially

    pair 12 closest,        all gaps ≥ 1,           0 < p < p₀,
    |E+1/2| ≤ η p²,         −ρ B ≥ b₀ p²,

then the diameter is at most C₀/p² throughout every safe
prefix. In particular neither an escape nor unbounded
returns are possible under NOHIT in this range. This
does not establish NOHIT, nor give an effective p₀.
The intended improvement over [note 101](101-b-cubic-clearance.md)
is to allow positive energy clearance of order p² in space.

I read [notes 52](52-b-averaging.md), [89](89-b-binary-clock.md),
[95](95-b-forced-pair.md), [100](100-b-polar-alignment.md),
101 and 183. I read the statement of Herman's invariant
curve theorem in [Lazzarini, Marco and Sauzin, section 3.6](https://arxiv.org/pdf/1507.02050#page=68).
I did not check its proof or read the original Herman
reference. The estimates and joins to that theorem and
to the averaged physical motion are by hand.
[Scalar checks](../b_polar_shadow.totum.py) cover
the row inequality and the error induction in section 5.
No finite computation here checks the all-time claim.

## 1. H1 and H31. Force a traverse of a compact band

The weak floor bounds all speeds and energy bounds the
nearest gap. Hence the angular momentum forces diameter
at least a constant times 1/p. Two closest pairs cannot
tie for small p. Consequently r and |s| stay bounded,
H = √K/p + O(1), and pair 12 remains closest.

Argue by contradiction. If no triple of constants works,
there are safe prefixes with p tending to zero, E+1/2
equal to o(p²), and points with R p² tending to infinity.
There −ρB/p² ≤ ρK/(R p²) tends to zero or below. Thus
for **each fixed sufficiently small** d > 0 the continuous
variable −ρB/p² traverses [d,6d] from above. Stop at
the first lower endpoint and start at the last upper
endpoint before it. Take 6d < b₀ and 12d < ρ K.

In this band the outer ellipse is compact in scaled
coordinates. The physical inner energy is −1/2 + O(d p²)
since the tide is O(p⁶). Here and in limits below first
take p small for fixed d. Equation (3) of note 89 gives

    |b| ≤ C d p²

with a constant independent of small d. The orbit has at
least seven inner time units to use in one direction
at every interior point of a long traverse. Indeed the
change of scaled binding per unit physical time is
O(p⁷) from the outer perturbation O(p⁸) and speed O(p).
The estimate can use time reversal. The scaled positions
and speeds give all other requirements in that test.

Use the change of note 183 on a slightly wider band.
The new action coordinate t = (I−1)/p² satisfies

    −ρB_physical/p² = t−(E+1/2)/p² + O_d(p²).

This follows directly from energy and the O_d(p⁶)
change in the inner entries. Thus t traverses [2d,5d].
All its changes come from the remainder in (1) there.
For any prescribed finite N they are O_d(p^N) per
revolution or part of one by taking a sufficiently high
order in that construction. We use the same order for
the entire traverse, however long it takes.

## 2. H32 and H33. Locate every possible crossing

We need the following uniform consequence on the central
portion 2d ≤ t ≤ 5d. Given a sufficiently small fixed
neighborhood of either of the two points

    u₁ = u₂ = v = 0,    φ = 0 or π,                                (1)

a sufficiently small fixed d and then sufficiently small
p force the traverse to stay inside the union of these
neighborhoods. We require this for the hypothetical
sequence of section 1. Work with a further diagonal
sequence d → 0 if this fails. For each d take p as small
as needed for all the fixed-band errors below, including
their ratios to fixed powers of p when the estimates
provide a spare power. More explicitly, first freeze
d at each term of the diagonal sequence. For each of
the finitely many errors C(d) p^r that must vanish
after division, with r > 0, require C(d) p^r < d.
The remaining leading coefficients have bounds uniform
in d by the angular integrals below. There is an angular
buffer on both sides longer than any of the polynomial windows used here,
by the bound on the change of t and the outer period
on each fixed band. One can discard the endpoints of
the wider traverse before making this comparison.

We have b/p² → 0 and |A| → 1. The argument of note 100
sections 3 and 4 applies to an arbitrary starting circuit
in this portion. On bounded secular time intervals the
limiting k rotates about m at speed −c and A is constant.
Vanishing of the scaled b requires

    k × [(1−5c²)A/4 + (5/2)(k·A)(k−cm)] = 0

throughout the interval. For 0 < |c| < 1 the two
components in the outer plane have multipliers
(1−5c²)/4 and (11−15c²)/4 on rotating axes. They cannot
both vanish throughout such a rotation. For |c| = 1
the first multiplier suffices. Thus c → 0 and k approaches
the line of A. This is uniform by choosing the tested
circuit arbitrarily. The choice of sign is constant on
a connected portion for small p.

We also have c = O(p). Indeed the circuit rates of
note 100 (3) give D₀ c = O(p³) and precession of k
at rate −c(1+O(p)) up to O(p³). These estimates require
only |b| = O(p²), |a−1| = O(p²) and bounded |A|.
The orbit may use the physical χ clock here. If |c|/p
diverges at a tested circuit, on secular time 1/|c| the
relative change of c tends to zero, A moves by o(1)
and k turns by one radian in the limit. This contradicts
alignment. The coordinate change in note 183 alters
these directions by O_d(p⁶) or less.

Now use the section θ = 0 of note 183. With c = O(p)
the same calculation gives

    D₀ C = O(p⁴),          D₀ φ = C−σ p + O(p³).                    (2)

For the first estimate only the vanishing frozen mean
in (3) there is needed. The varying factors change by
O(p⁴) and |Ω| = O(p⁴). No bounded v is used. In the
second estimate retain c in the frame rate. The leading
coefficients are bounded as d decreases since they are
circle averages of polynomials with |A| near one, and
|A| stays away from zero when taking the angular rate.
Higher fixed-band errors can be made negligible by the
diagonal choice. These rates persist with the remainder
of (1) in note 183 to the indicated precision.

Use time p² τ over an interval of length one. The slopes
of v at section times are bounded by (2). The slopes of
φ are v + O(p). Uniform convergence of φ to a fixed
alignment implies v → 0. Otherwise there is a subinterval
of fixed positive length on which the slopes keep one
sign and stay away from zero. This proves (1). The argument
only uses finite windows around each point of a traverse.

## 3. H24 and H41. An invariant surface for the exact map

Here are details of the proposed local construction. Use
the section, fixed E,L and quotient by rotations around L.
For example hold g fixed in space perpendicular to L.
Then k,m are determined from their mutual angle and the
two spin lengths by the spin triangle. Coordinates on
the section are

    λ (inner mean longitude in turns), t, z = (u₁,u₂,φ,v).

Use a regular longitude measured from g in the inner
plane. At the circle it is ordinary phase. The change
is smooth there, for example by taking the eccentric
longitude and subtracting the linear eccentricity term
in Kepler's equation. The inverse is smooth by its
positive derivative near the circle. H is obtained
from C with derivative dC/dH bounded away from zero.
Use energy to recover |A|. After division by p² the
derivative of ρ B with respect to |A| tends to ρK|A|,
so this is a regular chart. At fixed t the limiting
eccentricity length is

    e(t) = √(1−2t/(ρK)).

Here we use the limit (E+1/2)/p² → 0. On the map with
the remainder dropped, the section return is

    (λ,t,z) ↦ (λ+ω(t,z), t, Z(t,z)).

For each fixed band the exact map differs by O_d(p^N)
in C⁸ for any preassigned N, taking a high enough fixed
order in note 183. To justify the derivative count,
first use slow time p³ times physical time on a bounded
interval and unscaled inner elements. Apart from the
remainder the slow equations are independent of λ and
have bounded derivatives. The λ equation has derivatives
O_d(p⁻³) and is independent of λ. Scaling its lift by
p³ makes the unperturbed system uniformly Lipschitz.
Through any fixed number of derivatives the oscillatory
remainder loses at most three powers per λ derivative
and a fixed additional power for time scaling. Variation
of constants and successive differentiation thus preserve
any requested finite accuracy by starting high enough.
The return time is a transverse root. Returning to the
displayed section coordinates costs only fixed further
powers. Also p³ω tends in C⁸ to the outer Kepler period
in slow time divided by the inner period,

    Ω₀(t) = K (ρ/(2t))^(3/2).

Indeed the outer semimajor axis times p² tends to
ρK/(2t) and I tends to one. Its derivative in t never
vanishes in the band.

Subtract z from Z and divide the first two rows by Δ
and the last two by Δ p². The resulting equations have
a regular zero near each point (1), by note 183 (2)
and (5) and the implicit function theorem. Denote it
by z_*(t). It tends to (1) with bounded derivatives.
At this zero the fast and slow eigenvalues of the
normal map are respectively

    1 ± Δ(√6 + o(1)),          1 ± Δ p² (√Λ e(t) + o(1)).

For clarity, in the limiting fast row first subtract
the derivative of the fast equilibrium in the slow
directions by changing the fast coordinates. This
makes the upper right block zero to leading order.
The lower right block is the derivative of (5).
Diagonalize these two blocks separately. The remaining
lower left block in the divided rows is bounded and
can be made small by giving the fast coordinates a
large fixed weight. The row errors can then be made
small on a fixed neighborhood by continuity. The
required radius and weights may be chosen uniformly
as d decreases since the limiting divided rows near
(1) depend smoothly on e up to e = 1 and the two
gaps stay positive. This is the neighborhood needed
in section 2. For the exact linearization one can
also use smooth eigenvectors with bounded inverses
and t derivatives on the fixed band. For the slow
eigenvalues eliminate the fast coordinates first,
and for the fast ones divide by Δ only. Both limiting
pairs are simple.

We give more detail on the regularity needed for the
invariant surface, since a continuous graph would not
suffice. Use the exact eigenbasis at z_* and put

    T = t/p¹²,        y = (normal displacement in this basis)/p¹²,
    x = (λ,T).

On |y| ≤ 1 the map has the form

    x₊ = F(x,y),    y₊ = D(T)y + r(x,y)

with D diagonal. Stable entries and reciprocals of
unstable entries have norm ≤ 1−κp⁵ for some κ > 0.
The lift F minus the identity has derivatives of orders
one through seven O_d(p⁹) by the frequency estimate.
D has positive-order derivatives O_d(p¹²) or smaller.
The nonlinear remainder r has C⁷ norm O_d(p¹²), and
r(x,0) has C⁷ norm O_d(p^N) for arbitrarily large fixed
N, allowing for the coordinate changes. This follows
by Taylor expansion at the fixed point of the angle-free
normal map. Only the exact error changes t.
Extend outside a slightly wider band by replacing t in
the coefficients and increments with a smooth function
equal to t on the working band and constant at either end
inside the wider band. Use the same scale T, leaving
the base identity unchanged. This extension need not
preserve area. All later area arguments are local.

For a small graph h write f_h(x) = F(x,h(x)). This
is an invertible cylinder map since its lift differs
from the identity by a bounded function with derivative
norm less than one. Use the simultaneous iteration

    h_new,s = (D_s h_s + r_s(·,h)) ∘ f_h⁻¹,
    h_new,u = D_u⁻¹ (h_u ∘ f_h − r_u(·,h)).

Here s,u indicate the stable and unstable pairs. On
graphs of C⁶ norm at most p^M, for any sufficiently
large fixed M, the new graph has C⁶ norm at most

    (1−κp⁵ + O_d(p⁹)) p^M + O_d(p^N).

Use maximum component and derivative norms. In each
composition the first derivative of the base map or
inverse is identity plus O_d(p⁹) and all derivatives
of order two through six are O_d(p⁹), by differentiating
the inverse identity. The undifferentiated diagonal
matrix supplies the leading factor, while every other
term contains a small derivative or a derivative of
r. Split r(x,h) at h = 0 using its seventh derivatives.
This proves the stated norm estimate. The same leading
factor bounds the Lipschitz constant in the uniform
norm since changing the base argument costs at most
O_d(p⁹) times the graph difference. Take N > M+6.
Iteration from zero converges uniformly and compactness
on bounded sets gives a C⁵ limit with the same bounds.
The fixed point equations give the invariant graph.
In original coordinates its difference from z_* can
therefore be made O_d(p^J) in C⁵ for any required fixed
J by choosing M and the averaging order first. Only
one sufficiently large finite J is needed below.

## 4. H42 and H43. The circle on the graph

The local graph map is exact for the restriction of
the section one-form. In the averaged canonical variables
take the ordinary primitive u·dq+ρ V·dY. A variable-time
Hamiltonian flow on a fixed energy level changes its
integral around a loop by zero, by differentiating the
flow pullback or integrating the action with the endpoint
energy term. Rotating each returned point back to the
chosen g adds |L| times the differential of the rotation
angle. This angle has a single small lift because the
normals change little in one circuit. Thus this term
also integrates to zero.

The restricted two-form has nonzero density. On the
angle-free approximate graph z_*(t) the outer entries
are independent of λ. The pairing on ∂t,∂λ of the
exterior derivative of the inner primitive is exactly
p² times 2π since ∂λ is the inner Kepler field times
2π I³ and the inner energy derivative is I⁻³ p².
The graph error costs o(p²) by taking J large. All
coordinate costs in the primitive are at worst fixed
powers of p⁻¹. Thus every simple essential curve of
a smaller band must meet its image. For smooth disjoint
curves the annulus between them would have strictly
positive area but zero integral by Stokes. For a
disjoint continuous Jordan curve one may use a smooth
essential loop in a sufficiently small neighborhood
disjoint from its image. For example approximate the
parametrization by a polygon in general position, split
at crossings and keep an essential simple component
using the nonzero total winding, then round its corners.

On the exact graph choose a lift and the new radial
coordinate

    r = λ₊−λ−n−γ₀,

where γ₀ is the golden ratio modulo one and n is an
integer placing r = 0 close to the middle of the band.
The derivative of the angular increment with respect
to t is of order p⁻³ and has fixed sign by Ω₀′. Thus
a fixed strip |r| ≤ 2 fits inside the band. The graph
map there takes the form

    (λ,r) ↦ (λ+γ₀+r mod 1, r+ϕ(λ,r)).

The C⁴ norm of ϕ tends to zero. Indeed before the
change the graph map differs in C⁵ by O_d(p^J) from
a shear with t fixed, taking the orders large enough.
The change and inverse cost fixed powers only by the
derivative bound. The map is an embedding by the
graph construction, and the intersection property is
unchanged. The number γ₀ has a positive lower bound
for q|qγ₀−a| over positive integers q and integers a
by its quadratic minimum polynomial. Apply the theorem
cited above on |r| ≤ 1. It gives an invariant essential
graph inside this strip. This blocks passage on the
surface between the two sides of the band, since the
extended base map preserves the two ends.

## 5. H44 and H5. A finite traverse also cannot pass

Here the length may exceed every fixed power of p⁻¹.
Use first the fixed neighborhood and weighted coordinates
of section 3, centered on z_*(t). In the divided rows
the coupling and nonlinear errors can be made smaller
than a fixed fraction of the diagonal gaps. Thus a
maximum absolute component of size above p^M in those
coordinates increases by a factor at least 1+κ₁p⁵
on the next step if unstable, or on the previous step
if stable. To see the backward assertion write the inverse
increment using the current vector in the linear part.
The difference between consecutive vectors is bounded
by O_d(p³) times their maximum plus the arbitrarily small
exact error. Substitution in each row costs that row's
step size times this error, absorbed by its diagonal
gap. Changes of basis from t to t₊ cost only the
arbitrarily small t increment. Take the remainder small
compared with p^(M+5). Growth cannot reverse at the
next node since this would require a return to a larger
value at the preceding smaller node. Hence on deleting
O_d(p⁻⁵ log(1/p)) nodes at both ends the orbit is in
the p^M tube. The loss in t is negligible.

Use the small scaled coordinates there. Subtract the
invariant graph value at the actual base point, writing
the difference as w. Its map is D(T)w plus an error
bounded by O_d(p⁹)|w| since the constant term cancels.
The same maximum argument now has **zero threshold**.
On a segment indexed 0 to n this gives

    |w_j| ≤ C exp(−κ₂ p⁵ min(j,n−j)).

The actual base map differs from the graph map at node j
by at most O_d(p⁹)|w_j|. Start an exact graph orbit with
the same base at the middle node and follow it forwards
and backwards. In both directions the Lipschitz bound
is 1+O_d(p⁹). The accumulated base error is bounded by

    O_d(p⁹) Σ_(l≥0) exp(−κ₂ p⁵ l) (1+O_d(p⁹))^(l+1)
       = O_d(p⁴).

Indeed each error is propagated at most its distance
to the nearer endpoint when moving away from the middle.
One extra step covers odd segment lengths.
Equivalently, divide each base error by the geometric
envelope at that node. With normal growth 1+a and
base Lipschitz bound 1+b, the normalized error satisfies
e_next ≤ (1+b)e/(1+a) + b after absorbing a fixed
constant in the envelope and enlarging b if necessary.
The normalized error starts at zero. The induction
in the scalar checks preserves (1−(1+b)/(1+a))e ≤ b
for every length. This works
on the extended cylinder, so it assumes no prior
confinement of the comparison orbit. In t the error
is smaller still. The actual segment has endpoints
near 5d and 2d by the small per-circuit increments,
so the graph orbit would cross the invariant circle.
This is the contradiction.

Thus the proposed argument gives the bound of this
note by excluding even a single traverse in a sequence
of arbitrary safe prefixes. It is important here that
each fixed d gives a compact outer ellipse range.
No uniform averaging at a parabolic orbit has been used.

## Review boundary

The derivative estimates in the scaled section, persistence
of the graph for the exact return, and the symplectic
restriction have no machine verification. They require
review along with the torque in note 183. The interval
may lie outside the data of a given rational start.
No claim here certifies no hit or supplies a general
decision rule for arbitrarily many encounters.
