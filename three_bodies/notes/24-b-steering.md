# 24. Infinitely many returns on a rational curve of starts

Here is a proposed hand proof with interval checks. The idea is to
use the phase accumulated during a long trip to choose between two
different close passages. These passages push the eccentricity in
opposite directions. Once the initial condition is chosen there is
no control force. All the choices are made by restricting an interval
of initial conditions.

**Claim.** There are rational masses, positions, negative energy and
angular momentum, and a rational parametrization of velocities on
that level, with the following properties in the planar Newtonian
problem.

* A Cantor set of parameters gives bounded motions for all positive
  time. All distances stay above 1/1000. The Hausdorff dimension
  of this set can be made arbitrarily close to one by the choice of
  masses. All three masses are different.
* Every point of the set is approached on that same curve by **rational**
  parameters giving permanent escape with positive speed after
  arbitrarily many complete returns. They too avoid hits forever.
* There also exist computable parameters giving bounded motions. We have
  **no proof that any bounded parameter is rational**. Density of
  fractions in an interval says nothing of their intersection with
  the nested limit. The exact rational decision problem remains open.

The constructed Cantor set has no interior on the curve of initial data,
with no conclusion on the interior of the full bounded set. The
thresholds on the masses are not quantified. The examples in the
unit tests certify only the initial data and scalar estimates.

I read [note 12](12-leaf-b-without-symmetry.md) on the rationality
obstacle and the relevant parts of notes [19](19-b-phase.md) and
[21](21-b-circuit.md). The exterior argument is in
[note 23](23-b-long-flight.md). No external paper is used. The
mechanics, limit estimates, matching, dimension argument and joins
with the code are by hand and need independent review. No claim of
priority is made.

## 1. The initial line of data

Use the notation of note 23 with G = 1 and masses 1, ε, λε.
Choose a large integer m. In Jacobi coordinates put

    H = 8/5,        S = (m² + H²)/2,        v₀ = m/S,
    q = (1,0),      u = (P,1),      Y = (S,0),     V = (v,H/S),
    ρ = f/n,        P = 2ρt v₀/(1+ρt²),     v = (1−ρt²) v₀/(1+ρt²).

Use 0 ≤ t < 1/√ρ as parameter. Since P² + ρv² = ρv₀²,
energy is fixed and L = n + f H. At t = 0 the outer energy is
−(1+λ)ε/S by v₀² + H²/S² = 2/S. Thus E/n = −1/2 + O(ε)
by note 23, including the small tidal potential. Positions on the line
give rational distances. For positive rational ε,λ,t all the data are
rational, including the Cartesian velocities after removing the centre
motion. [b_launch](../b_launch.py) computes them in fractions.

Use as coordinate on a closed subinterval the increasing function

    b = (1+λ)/S + (v₀²−v²)/(2ε),       β ≤ b ≤ 2β.

Here and below first choose small β > 0, then S large, then λ small,
then ε small. All choices may be rational. At fixed S,λ this subinterval
exists for all small ε. Both t and P are O(√ε) in C¹ as functions of b
since b stays away from (1+λ)/S. This is a smooth change of coordinate
with nonzero derivative for each fixed ε. In the (b,z,φ) coordinates
of note 23 the initial z and its derivative tend to zero, and φ has
derivative tending to zero. Indeed c tends to 0, the transverse
speed and h are fixed, and the outward radial speed tends to v₀ > 0.

There is no preserved collinearity. The rates of rotation of q and Y
initially are 1 and H/S². Unequal masses exclude the mirror reduction
and the changing angle excludes a fixed shape.

## 2. Two passages in the small mass limit

Consider one passage from R = S inbound through periapsis to R = S
outbound, with b bounded and |z| ≤ 8. Work in the initial outer
apsis frame. For fixed S let ε tend to zero and then λ tend to zero.
The unperturbed limiting path is a unit inner circle and an outer
parabola of momentum H. With physical time s zero at periapsis,

    R = H²(1+u²)/2,       s = H³(u+u³/3)/2,       ds/du = H R,
    Y = (H²−R,H²u),       V = (−Hu/R,H/R),
    q = (cos(s+ψ),sin(s+ψ)),      q' = Jq.

Here u in this display is a scalar anomaly only. The limiting phase at
periapsis is ψ = φ_in + T_S where T_S is the unperturbed time from
periapsis to S. R ≥ 32/25 and |Y−q| ≥ 7/25.
For fixed S the two crossings are transverse and the passage is over
a bounded time interval. Dependence on section data is smooth, including
the time of exit by the implicit function theorem. The small perturbations
below can therefore be taken uniformly in C¹ on the stated compact
sets. In particular all distances during a passage exceed 1/10
for small enough parameters. There is only one minimum of R on it,
by the signs of the limiting radial speed off the minimum and the
positive acceleration there.

Write F(X) = X/|X|³. By expanding the exact forces in note 23,
the two limiting perturbations W/ε and T/(λε) are respectively

    W₁ = F(Y) − DF(Y)q − F(Y−q),       T₁ = F(Y−q) − F(Y).

Use the following integrals over −∞ < s < ∞ on the limiting path.

    M(ψ) = ∫ V·W₁ ds,
    C(ψ) = ∫ [−H JW₁ − (Y × W₁) JV]_y ds,
    D(ψ) = ∫ [−JT₁ − (q × T₁) Jq'] ds.                             (1)

D is a vector. M is the first change of outer energy, C the first
rotation of its apsis and D the first change of the inner eccentricity
after dividing by λ. At ψ = 0,π reflection in the x axis combined
with reversing time gives M = 0 and D_x = 0.

Here is the precise approximation used below. Given any tolerance,
take S sufficiently large, then λ sufficiently small depending on S,
then ε sufficiently small depending on both. The following differences
can be made smaller than the tolerance in C¹ in (b,z,φ_in),

    b_out − b_in          ≈ −M(ψ),
    (z_out − z_in)/ε      ≈ D(ψ) − C(ψ) J z_in,
    φ_out − φ_in          ≈ 2 T_S.                                  (2)

Use a continuous lift for the last line. For the first two, integrate
B', A', c' in note 23 over the finite passage. The derivative of
arg A is A × A'/|A|². Differentiating the rotating frame contributes
the minus sign in front of C. At fixed λ, division by ε in these
formulas is harmless because the forces have the indicated factors.
The inner initial eccentricity in inertial coordinates is λz and
the limiting h differs from H by O(λ) in C¹. Thus the limits in
the indicated order give the integrals truncated at ±T_S.
The unscaled mean longitude runs at unit rate in the final limit.
The truncated integrals converge in C¹ as S increases by the tail
estimates below. There is no claim of uniform small-mass convergence
over unbounded time in (2).

## 3. Checking transversality and signs

The bounds used are

| ψ | M' | C | D_y |
| --- | --- | --- | --- |
| 0 | (1,100) | (20,30) | (−23,−15) |
| π | (1/2,2) | (1,3) | (1/2,2) |

[b_flyby](../b_flyby.py) checks these by enclosing the integrals.
The derivative in M' varies the initial binary phase at fixed s.
In particular V is independent of ψ. The formula is

    ∂ψ W₁ = [DF(Y−q) − DF(Y)] Jq.

All three integrands in the table are even in u at the stated phases.
For u ≥ 6, R ≥ u², ds/du ≤ 2R, |V| ≤ 2/√R. Use
‖DF‖ ≤ 2/|Y|³ and ‖D²F‖ ≤ 24/|Y|⁴ at Y. The latter follows by
differentiating the first derivative, bounding three contractions
of coefficient 3 and one of coefficient 15. Taylor expansion on
the segment of length one from Y to Y−q gives

    |W₁|, |∂ψ W₁| ≤ 32/R⁴,         |T₁| ≤ 3/R³.

Here R ≥ 36. The resulting absolute bounds including ds/du are
128/u⁷, 192/u⁵ and 12/u⁴ for M', C and D_y. The same powers
with larger constants work for one phase derivative of C,D because
‖∂ψ T₁‖ ≤ 3/R³. For M use the bound for W₁ directly.
This also proves the differentiability and tail claims of section 2.

On [0,6] use 6000 equal cells. Interval endpoints are integers
in units of 2⁻⁶⁴. Evaluate sine and cosine with chemlean bounds at
the midpoint of the **time** interval, adding half its length for
variation. At phase π negate both. Multiply the interval range of
each integrand by the cell length and sum, double and add both tails.
The bounds, rounded out to thousandths, are

    0    [59.968,64.481]   [23.196,24.960]    [−19.189,−18.038]
    π    [1.118,1.183]     [1.607,2.001]      [1.259,1.389].

These are bounds for the limiting integrals, not observed finite-mass
changes along a numerical orbit.

## 4. A rule for choosing the phase

At each of the two phases the leading change of z divided by ε is

    F_i(z) = −C_i Jz + d_i (0,1),       d_i = D_y(i),     i = 0,π.

Write z = r(cos θ,sin θ). Use i = 0 when sin θ ≥ 0, and π
otherwise. Near zero either choice works. In 5 ≤ r ≤ 7 use

    L₀(z) = r + sin(2θ)/1000.

In each leading field,

    dr/ds = d_i sin θ,       dθ/ds = −C_i + d_i cos θ/r.

The radial term is nonpositive. If |sin θ| ≤ 1/2, then
cos(2θ) ≥ 1/2 and the angular rate is ≤ −3/5. Otherwise the
radial rate is at most −1/4 and the angular correction costs at most
35/500. Thus the directional derivative of L₀ is at most −0.0006
in the selected field. [b_steering](../b_steering.chem.py) checks
scalar inequalities in this argument.

Let the allowed region be r ≤ 5 together with 5 ≤ r ≤ 7,
L₀ ≤ 6. By compactness and smoothness on the annulus, we may tolerate
a fixed small error in the field. We may also choose the field using
a nearby point. More precisely at any reference point of the region
with r ≥ 5.5 the chosen field satisfies a strict uniform negative
bound on a fixed neighbourhood, even when the neighbourhood straddles
the switching line. A reference point with r < 5.5 has room for either
bounded step of size O(ε) on a small neighbourhood. It follows by
Taylor's formula that a step

    z_new = z + ε (F_i(z) + error)

keeps the region, with strict slack at the outer boundary, for all
small ε and sufficiently small error and neighbourhood radius.
This is the reason for the angular term. The radial derivative alone
vanishes on the horizontal axis.

Choose disjoint phase windows [i−δ,i+δ] small enough that replacing i
by any ψ in that window in (2) uses less than a quarter of the field
tolerance on |z| ≤ 7. Require M' ≥ 1/4 throughout. Choose β positive
so small that the endpoint values of M are below −10β and above 10β
respectively on both windows. We further take β small enough that a
curve of slope at most 100 in z over [β,2β] fits within the steering
neighbourhood of any one of its points.

## 5. From any outgoing graph to many incoming arcs

A graph at R = S outgoing is parametrized by b in [β,2β], with z
in the allowed region, |dz/db| ≤ 100 and |dφ/db| ≤ 100. The
initial line gives such a graph by section 1. All slopes refer to
ordinary C¹ derivatives, with phases lifted locally. We choose a
single branch i for the entire graph by section 4 at its midpoint.

Follow note 23 to the maximum. Its binding a increases with b with
derivative between 1/2 and 2 by (1) there. Its range includes

    I₀ = [5β/4,7β/4].

Write Z(a) and α_out(a) for the endpoint eccentricity coordinate and
phase. Z has bounded slope. Now fix any desired incoming phase
φ = ψ − T_S in the chosen window. By the inverse in note 23,
there is a unique nearby incoming section point with this φ and
maximum coordinates a,Z(a), tracing time backwards. Write its phase
at maximum as α_in(a,Z(a),φ). All these maps are defined on I₀
with room since the initial chart allows β/2 ≤ b ≤ 3β and |z| ≤ 8.

The trajectories join precisely when

    Q(a,ψ) = ε^(3/2) [α_out(a) − α_in(a,Z(a),ψ−T_S)]
           = 2π k ε^(3/2),                k an integer.             (3)

Equality of the other coordinates with E,L fixed gives the same
state up to rotation. The equations are rotation invariant. Use one
bounded lift at the start of each flight, shifting the incoming
window by a fixed whole turn count if needed. Note 23 gives, uniformly
over these graphs,

    Q = 2P(a) + o(1),    Q_a = 2P'(a) + o(1),
    c ε^(3/2) ≤ |Q_ψ| ≤ C ε^(3/2).

Here P is the half-period function of note 23, unrelated to the
initial radial velocity in section 1. Take a fixed closed subinterval
of positive length in the interior of 2P(I₀). Every integer whose
right side in (3) lies there gives a unique solution a_k(ψ) across
the window. It has derivative of constant sign between c ε^(3/2)
and C ε^(3/2) in absolute value. There are at least c ε^(−3/2)
integers. Keep every j-th one for a sufficiently large **fixed** j.
At the window centre the separation for retained integers is at least
2πj ε^(3/2)/sup|Q_a|. This exceeds twice the full variation bound
across one window by choice of j. We obtain disjoint closed subintervals
in the original b with gaps ≥ c ε^(3/2), still numbering at least
c ε^(−3/2). Positive constants c,C here and below may change, and
are independent of the graph, its history and ε.

On each such incoming arc denote the section coordinates by b₁,z₁,φ.
Differentiating the inverse from note 23 at fixed target a,Z and
including their O(ε^(3/2)) derivatives gives

    |db₁/dψ| ≤ C/S² + o(1),        |dz₁/dψ| = O(ε).
    |b₁−a| ≤ C/S³,                |z₁−z| ≤ C ε/S^(3/2).

For the last inequality z refers to the outgoing point that produced
this maximum. The value estimate adds the two half-flight errors.
The small b₁ derivative comes from the inverse of the near-identity
slow block and the small φ derivatives of that block. In particular
it is not necessary to bound an unscaled forward phase derivative by
a constant.

## 6. Closing the induction

Apply the close passage (2) separately on every incoming arc.
Choose S large enough for all exterior errors, including the slow
steering tolerance and |db₁/dψ| < 1/32. Then choose λ and ε as
in section 2. At the next outgoing section we have

    b₂ = b₁ − M(ψ) + small error,
    z₂ = z + ε (F_i(z) + small error).

For the second estimate we used |z₁−z| ≤ C ε/S^(3/2). All these
errors fit the tolerances in section 4. Thus z₂ is in the allowed
region. For the first estimate the error can be taken below β/4
in C¹ in ψ by (2) and the preceding slope estimates. At the left
end b₂ > 2β. At the right end b₂ < −β. Throughout,

    −C ≤ db₂/dψ ≤ −1/8,      |dφ₂/dψ| ≤ 2,      |dz₂/dψ| = O(ε).

The last estimate follows from (2) in C¹ with z₁' = O(ε).
Restrict to the unique closed subinterval with β ≤ b₂ ≤ 2β.
The slope requirements for a new graph hold with slack. Another
open subinterval gives fast escape forever by note 23 section 6,
with strict margins and no hit. The latter subinterval is part
of the original arc before restricting to the returning child.

Finally on each child the coordinate change back from b₂ to b
has absolute derivative between c ε^(3/2) and C ε^(3/2) by (3),
the bounds on da/db and the b₂ derivative. Take ε small enough that
the upper bound is below 1/2. All constants are uniform through
every application. The choice of phase may differ from one parent
graph to the next.

## 7. Infinite paths and rational neighbours

Keep exactly N ≥ c ε^(−3/2) children of each graph, with N an
integer chosen uniformly and at least two. Every infinite sequence
now specifies one parameter by nested closed intervals of diameters
tending to zero. Its trajectory follows every chosen graph. There
is no finite accumulation of passages, since each exterior flight
goes from S to a maximum comparable to 1/ε and back at bounded speed.
All distances stay bounded by a common constant times 1/ε and above
1/1000 by the exterior and passage estimates. This gives a Cantor
set on the initial parameter interval. At every depth an open escape
interval also pulls back to the initial parameter by scalar maps
with nonzero derivative. Pick a rational t in it. As depth increases
these points approach the chosen bounded parameter, with more and
more complete trips before escape.

This also gives a bit length bound for the escaping starts. Use a
fixed short interval at the right end of each phase window where
M > 5β. Its image at the parent has length at least c ε^(3/2)
by (3), and every point escapes on the next outgoing leg. After
k−1 inverse changes of coordinate the corresponding interval on
the launch curve has length at least c₂ (c₃ ε^(3/2))^k in t,
using also the positive minimum of dt/db on the initial band.
The constants are fixed once the system is fixed. It contains
a dyadic rational with O(k) bits. The formulas in section 1 use
only a fixed number of rational operations. Thus for **one fixed
rational choice of masses, positions, E and L** there are rational
velocities of O(k) bits giving k complete distant flights, each
through a maximum back to S, then escape with speed to spare.
The bit bound is existential. It does not locate a bounded fraction.

For the dimension estimate take 0 < d = c₁ ε^(3/2) so small that
the lower derivative and gap estimates in each generation are at
least d in the b coordinate. Reduce c₁ if necessary. Distinct
level-k intervals have gaps at least d^k by composing the inverse
maps. Assign each mass N^(−k) by independent uniform branch choices.
An interval of length between d^(k+1) and d^k meets at most two
level-k intervals, hence has mass ≤ 2N times its length to the power

    log N / log(1/d).

Any countable cover by short intervals therefore has sum of these
powers bounded below. This gives the stated Hausdorff dimension lower
bound, tending to one as ε decreases. The smooth parameter change of
section 1 has derivative bounded above and away from zero for each
fixed ε, preserving the dimension.

## 8. What a finite search can recover

For fixed rational parameters in the proved regime one may construct
a computable path. Take rational β and a rational interval inside
the launch domain that brackets its graph at both ends. At each step
one can enumerate compact subintervals with rational endpoints in
the original parameter. Look for a next graph covering the full
b band with strict overshoot at both ends, nonvanishing b derivative,
strict slope bounds and z strictly inside the allowed region.
Require the trajectories up to that section to stay safely away
from hits, the section to be crossed outwards, and the whole interval
to have length below a prescribed shrinking bound. Require the next
flight and passage to lie within the common strict distance bounds,
say between 1/1000 and a sufficiently large rational multiple of 1/ε.
One can require a fixed positive lower bound on the duration too.

These are open finite-time checks. To spell out the effectiveness,
cover each proposed compact parameter interval by rational boxes.
Use interval bounds for the smooth Newton field and its first two
derivatives away from collisions. Enclose the solution and its first
variation on small time steps by a box whose starting set plus step
times the field lies strictly inside it. Taylor stepping with a
second derivative remainder on that box converges on a fixed compact
time interval by the Lipschitz bound and the geometric sum of local
errors. Refine the initial boxes as well. Bracket transverse events
between two times with strict opposite signs and a derivative of
one sign. Their parameter derivatives follow by implicit differentiation.
Refine these brackets to enclose the section maps and their slopes.
The coordinates in note 23 are smooth computable functions there,
using local angle charts. Strict tests with slack eventually succeed
by compactness. Dovetail all proposed intervals and refinements.

For example take the allowed graph test as the open union r < 5.5
or (5 < r < 7 and L₀ < 6). At the launch use a parameter
interval bracketing the band, with b monotone and strict slope
and region tests throughout. At every later stage check monotonicity
of the last outgoing b in the original parameter on the entire
proposed interval. Require that the new crossing occur after the
previous certified crossing for every point of the interval. Use
the first subsequent outward crossing. Away from transverse event
windows, certify the strict side of the section by compact subdivision.
The construction gives slack throughout each child and extends slightly past it. The next search takes
place within the selected interval. To guarantee shrinking for any
such parent one may first rescale the initial launch interval or
request a child shorter than a fixed fraction of the parent. Indeed
there are multiple disjoint children so at least one occupies at
most half its length, allowing a factor 3/4 with overshoot. This
search uses only the proved existence of the graph transition.
The limiting parameter is computable. Finding finite rational
approximations to it cannot certify that the approximations stay.

To reproduce the computational parts run

    uv run python three_bodies/b_flyby.py
    uv run pytest tests/test_b_flyby.py tests/test_b_launch.py

In particular there is no numerical test here that reports a rational
bounded start without symmetry. The interval quadrature controls the
limiting passage. The infinite construction and the choice of the
small parameters remain arguments on paper.
