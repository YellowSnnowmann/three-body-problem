# 68. A local graph of exactly the starts that stay

Here is a proposed local characterization of **all** starts near
the rotating one of [note 65](65-b-euler-exit.md), including
the higher energy side left out of [note 67](67-b-euler-cone.md).
Fix the same masses, G and hit distance. Use the two position
vectors X,W and two velocity vectors V,U before spin normalization
as in note 67. They are rational linear coordinates after removing
the centre. We give results both in the plane and in space.
Use axis numbers 1,2,3 in the input frame of the reference orbit.

Take the first component u of U as distinguished coordinate.
Write z for all the others, in dimension n−1 where n = 8 or 12.
In a product neighbourhood of the reference point there is
a single twice continuously differentiable graph u = g(z).

* For u below the graph there is a strict hit. For u above
  the graph there is permanent positive-speed escape with
  no hit. At equality the three bodies stay bounded and
  separated **forever**.
* The graph is computable to arbitrary accuracy. In space,
  varying just the third component of W gives strictly
  negative second derivative throughout a smaller box.
* A finite algorithm on rational inputs with coordinates
  in (1/Q)ℤ in that smaller box decides all except at most
  O(Q^(n−4/3)) in either dimension. The undecided set includes
  the bounded answers unless one uses other tests too.

These are local results. As in [note 16](16-b-radial-graph.md),
computability of a threshold does not decide equality to it
at rational inputs. In the present problem the exceptional
equality gives safe bounded motion, and the neighbourhood
contains a known rational equality. We have no general
finite test for that equality.

I read notes 65, [66](66-b-euler-space.md), 67 and the
threshold discussion of note 16. No external paper is used.
[b_euler_graph](../b_euler_graph.totum.py) checks the component
equations and spin elimination. The rest is by hand, including
the dynamics, graph construction, differentiability, count
and joins to the interval certificates of note 66.

## 1. A comparison through the last part of the exit

Use the normalized rotating variables of note 67. We only
require .999 ≤ s² ≤ 1.001 and initial size ρ = R(0) ≤ 10⁻³⁹.
There is **no critical energy condition**. Equation (1)
of that note bounds 2|E+I/2|/J by 200ρ². While R ≤ 10⁻¹²
it gives

    R² ≤ 200ρ² + (1+2D)x² + 10⁻⁵ R²,
    R ≤ 15ρ + 2.4 |x|.

The formula for a+b in note 67 now shows

    R ≤ 100ρ + 32 m,        m = max(|a|,|b|).                     (1)

Indeed (3+D+λ²)|x| ≤ 12m+2R and 3+D+λ² > 7.5.
Until |a| reaches δ = 10⁻²⁴, also |b| < δ. To check this
start with both bounded by δ. Then R ≤ 33δ by continuity,
using (1) to exclude a first R = 10⁻¹². The stable equation
gives at all such times

    |b| ≤ 13ρ + 13·10⁵ (33δ)²/λ < 2·10⁻³⁸.

Here the last inequality uses ρ ≤ 10⁻³⁹ in the first term.
Thus a first failure of |b| < δ is impossible. As in
note 67 there are no other obstructions to continuation.
If |a| never reaches δ, this is already a proof of STAY.

At a first arrival |a| = δ consider the final interval
where |a| ≥ 10⁻³⁷. It begins at equality since |a(0)| ≤ 13ρ.
On this interval R ≤ 33 |a|, so (3) of note 67 gives
|a′−λ a| ≤ 2·10⁹ |a|². Hence |a| increases at rate at
least |a|. The integral of R² on this last interval is at
most 33²δ²/2. At arrival the nongrowing variables therefore
satisfy

    |B₀|, |S−a v₊| ≤ 100·33·10⁻³⁷ + 100·10⁵·33²δ²/2
                    < 4·10⁻³⁴.

This uses the same propagators as note 67. Returning to
body components costs less than a factor ten, including
the common j correction. Thus the spatial boxes of note 66
still apply. The same boxes also cover the planar case.
A positive arrival gives clear escape and a negative one
a hit. In particular unbounded returns and parabolic escape
are impossible anywhere in this neighbourhood.

## 2. Construction without a boundary condition at finite time

Use the full ten-component variable X₀ = (B₀,S) temporarily
and the maximum norm. Let A be the linear part of (3) in
note 67, P the growing projector extended by zero and
l the row with P X₀ = v₊ l X₀, extending v₊ by zero too.
Here and below the velocity coordinate t in note 67 is
distinct from the time variable. The smooth equations
extend to a ball in all ten coordinates using the formula
for j. The physical orbits satisfy the extra two spin
identities there. We require agreement only along them.

Replace the nonlinear term N outside R ≤ 10⁻¹⁸ by a smooth
cutoff. For clarity use the Euclidean squared norm divided
by 10⁻³⁴ as argument, with multiplier one up to 1, zero
from 2 onwards and derivative bounded by 4. For instance
use one minus the normalized integral of r³(1−r)³ from
0 to argument minus one on the intervening interval.
This is C³ with bounded derivatives. Call the resulting
term F. It has

    F(0) = DF(0) = 0,      sup |DF| ≤ 10⁻⁸.

Indeed on the support R ≤ 2·10⁻¹⁷, and note 67 bounds
|N| by 10⁵ R² and |DN| by 10⁶ R. The multiplier gradient
has norm at most 4·2·10·2·10⁻¹⁷ / 10⁻³⁴. This gives the
stated bound by the product rule. The next two derivatives
are bounded, with no smallness required.

Prescribe only the nongrowing initial coordinate c in the
kernel of P. On the half-line solve

    X₀(t) = exp(t A)c + K F(X₀)(t),
    K f(t) = ∫₀ᵗ exp((t−s)A)(Id−P) f(s) ds
             − ∫ₜ^∞ exp(λ(t−s)) P f(s) ds.                       (2)

Use the weighted norm sup exp(−γt)|X₀(t)| on continuous
paths with finite norm. For γ = .1,.2,.3 the K norm is
at most 100/γ + 13/(λ−γ) < 1100 by note 65. In each
space the map is a contraction with constant below .00002.
Iterating from zero gives a unique solution by summing the
geometrically decreasing differences in the complete space.
The three solutions agree by nesting. The solution difference
for two c values has norm ≤ 101 times the input difference.

Put G(c) = l X₀(0). From the second integral applied
directly to the growing row, G has Lipschitz constant
at most 13·10⁻⁸·101/(λ−.1) < .00001. The graph of G
is invariant for the cutoff equations. Differentiation of
(2) gives the differential equation. Conversely a solution
with finite .1 norm satisfies (2), by integrating the
growing coordinate backwards and using λ > .1. Every
forward translate of such a solution still has finite norm,
so all its points are on the graph.

Here are details of the C² assertion, to specify which
regularity the construction gives. Write X = X₀(c), D =
DF(X) acting pointwise. For an increment h the linear
response Yₕ solves

    Yₕ = exp(t A)h + K D Yₕ.

It has .1 norm at most 101|h|. The quadratic response
Zₕₖ solves

    Zₕₖ = K[D Zₕₖ + D²F(X)[Yₕ,Yₖ]].

Its .2 norm is O(|h| |k|). These equations are contractions
in the indicated norms. Products of estimates in two weights
give their sum weight. With ΔX = X₀(c+h)−X, Taylor's
formula and the .2 contraction give
‖ΔX−Yₕ‖_.2 = O(|h|²). Similarly the difference ΔYₖ
has .2 norm O(|h| |k|). Subtract the displayed equations
for ΔYₖ and Zₕₖ. Besides D times their difference, the
forcing is bounded by a constant times

    (|ΔX|²+|ΔX−Yₕ|)|Yₖ| + |ΔX| |ΔYₖ|

pointwise, by the bounded third derivative. Thus the
difference has .3 norm O(|h|² |k|). Finally taking a
difference of the Z equations gives continuity in .3 norm
by the same product estimates. Evaluation at zero loses
no weight. This proves G is C² and DG(0) = 0.

## 3. Reading the outcome

Set c = (Id−P)X₀ and A₀ = a−G(c). Along the cutoff
equations

    |A₀′−λ A₀| ≤ .001 |A₀|.                                     (3)

In fact subtract the derivative formula at the point
c+v₊ G(c), where A₀′ is zero by invariance. The linear
nongrowing part is identical. What remains besides λ A₀
is bounded by

    (|l|+|DG| |Id−P|) sup |DF| |v₊| |A₀|.

This proves (3). The actual motion agrees with this
comparison up to arrival at δ by section 1. If A₀ starts
at zero, a first arrival is impossible. At such an arrival

    |G(c)| ≤ .00001·14·33δ < δ/2.

Thus this motion stays bounded. Otherwise the sign of A₀
is constant and |A₀| grows at least exponentially at rate
one until arrival. Since |A₀| ≤ 2δ before arrival, arrival
is finite with sign given by A₀ at launch.

Return now to the physical input variables. The normalization
and choice of frame in note 67 are smooth near the rotating
start. At the reference start the derivative with respect
to u changes only p in the chart, at unit rate. Indeed
W = 0 there so the change in U has no effect on spin.
Therefore

    ∂ᵤ A₀ = (λ²+D−1)/(2λ(λ²+ω²)) > 0

there by (1) in note 65. This proves the claimed graph
description on a product box by the implicit function theorem.
Shrink the box so its two ends in u have opposite strict
signs throughout its base, and ∂ᵤ A₀ is bounded below by
a positive constant. This gives the orientation of the two
exits. It gives the same statements on the planar slice.

The graph is computable on each sufficiently small closed
rational box of this type. Given computable base data and
a rational trial u, each strict side can be recognized by
a finite interval integration until a strict crossing of
a = ±δ. These crossings are transverse by section 1.
The extension of the coordinates and clearance beyond
the crossing allow strict tests on a slightly longer interval.
One may instead wait for the strict hit or the escape box
test on the physical orbit. For any desired precision try
all pairs of rational endpoints closer than that precision
in parallel. A pair strictly straddling the graph will be
recognized. This uses no decision on equality.

## 4. Bending of the graph

In space vary just the third component of W by h at
the rotating start. Spin and the frame are unchanged
because U is zero. Thus the initial chart point has
only vertical shape displacement h. By section 2 the
first variation on the graph is the vertical oscillator
of frequency √D. The second order term in G is obtained
from the growing part of the second variation integral
at time zero. By section 1 of note 66 this is

    −(3/2) β l e₃ ∫₀^∞ exp(−λt) cos²(√D t) dt

times h², with e₃ here the third coordinate of S. Indeed
the Ω terms in the horizontal shape equation have a
horizontal shape factor. They contribute nothing to the
pure vertical term. Both β and l e₃ are positive. Thus
A₀ has positive second derivative and zero first derivative
in this direction. Implicit differentiation gives strictly
negative second derivative of g.

There is also nonzero curvature in the plane. Take a
straight variation in the input variables with X,V fixed
and

    W = h(1,b),      U = h(−λ−b, 1−λ b),
    b = 2λ/(λ²+D−1).

The spin magnitude changes only to second order, with
no change of axis or initial frame. Thus S = h v₋ + O(h³)
and the common variables are O(h²). This direction is
tangent to the graph since l v₋ = 0. Its first variation
on the graph is exp(−λt) v₋ in S. In the quadratic
horizontal force projected onto the shape, the two
components at position (1,b) are

    β(−3+3b²/2, 3b).

Indeed expanding the force at a horizontal pair displacement
gives these two coefficients times the same signed offset
weights as in the vertical square of note 66. For example
expand the vector −(1+τ,bτ) times
[(1+τ)²+b²τ²]^(−3/2) through τ². The Ω corrections again
make no contribution since the variation of Ω vanishes.
By note 65 (1), the ratio of the fourth and third entries
of l is b. Thus the coefficient of h² in A₀ is

    β (l e₃) (−3+9b²/2)/(3λ).

Here the integral has rate 3λ because the force contains
two decaying factors. This coefficient is positive. In
fact 2.59 < λ² < 2.61 and D < 2.18 by squaring, so
b² ≥ 4·2.59/(2.61+2.18−1)² > 2/3.

The base component of this tangent direction therefore
has strictly negative second derivative of g, by the same
implicit differentiation. By continuity some fixed rational
base direction has the same property. Multiply by a positive
integer for an integral direction. In either dimension
shrink to a closed product box so the chosen directional
second derivative lies between two fixed negative constants.
The choice of small box here is existential.

## 5. Counting actual grid points

For each base input enclose the threshold in an interval
of length Q⁻⁴ by section 3. Decide every grid point outside
the interval by its strict side. We count the remaining
points uniformly in the choices of enclosing intervals.

Choose a primitive integral direction of negative curvature
as above. Complete it to an integral basis of determinant ±1
by the Euclidean algorithm. Thus there are O(Q^(n−2))
parallel base lines meeting the grid box, and in each the
remaining coordinates (t,u) are on a grid of step 1/Q.
The parameter interval in t has bounded length. Write
f(t) for g along this line. Each remaining point satisfies

    |u−f(t)| ≤ Q⁻⁴,       −C ≤ f″ ≤ −c < 0

for fixed constants c,C. For Q large at most one point
remains at each t.

Partition this interval into pieces of length at most
a Q^(−2/3), with a fixed small positive a. Any three
remaining points on one piece have twice triangle area
bounded by

    2 a Q^(−2/3) (C a² Q^(−4/3) + 2 Q⁻⁴)

by subtracting the tangent line at the left endpoint.
For small a this is strictly less than Q⁻² for all
large Q. The area determinant is an integer multiple of
Q⁻², so the points are collinear. But if t₁ < t₂ < t₃,
the difference between f(t₂) and the linear interpolation
of the extreme values is at least

    c (t₂−t₁)(t₃−t₂)/2 ≥ c/(2Q²).

This follows by concavity after adding ct²/2. Perturbing
all three values by at most Q⁻⁴ cannot erase that difference.
So at most two points remain per piece. Multiplication by
the number of pieces and of parallel lines gives
O(Q^(n−4/3)) in **both** dimensions. Rational changes of
relative coordinates with fixed denominators allow the
same estimate after multiplying Q by a fixed integer.

There is no conclusion that any one unresolved fraction
must be decided by refinement. In particular a count of
order smaller than the number of base points still allows
many rational points on the graph.

## 6. No polynomial patch of this threshold

Here is a consequence using the proposed tangent hypersurface
theorem of [note 33](33-b-algebraic-boundaries.md), which
I read. It has the same hand dependencies as that note.
No nonzero polynomial in relative input coordinates vanishes
on any open patch of the graph in a sufficiently small box.

To see this, vary spin and energy along the graph. Use the
spin magnitude and orientation, the orientation of the
horizontal first axis and the normalized coordinates of
note 67. In space eliminate j as before and also

    Z = η(y k−z t)/j,      K = [Z P + η(z v−x k)]/r.

These are precisely the other two spin equations. Thus the
spin coordinates, orientation and the eight variables
d,P,x,y,z,p,q,k give a smooth local chart with smooth
inverse by reconstruction. In the plane use the spin and
one angle with d,P,x,y,p,q. In either case solve the graph
condition for p since its first derivative in that variable
is positive at the rotating start. On this graph varying
just P through the reference data gives exactly the Euler
Kepler motions. Indeed the solution with S = 0 and no
vertical shape stays bounded and separated, and the graph
answer is unique. In normalized units the energy along
that variation is −I/2 + I P²/2.

Consequently the second derivative of energy with respect
to P at fixed spin and remaining base coordinates is
strictly positive on the graph throughout a small box.
This follows by C² continuity, including the smooth positive
energy scaling. Every open graph patch therefore has an
open set in its image under (E,L). Take a point with nonzero
first derivative in P and use the spin variables too.

If a polynomial vanished on a patch, take one of smallest
degree vanishing on some subpatch. Some first derivative
is nonzero on a further subpatch by minimality. The graph
there is an open part of a smooth polynomial hypersurface.
The physical vector field is tangent, since a short forward
motion remaining inside the neighbourhood continues to be
safe and bounded. By note 33 some nonzero polynomial of
(E,L) would vanish on that patch, contradicting its open
image.

In particular even on **rational** data in this box, no
finite collection of polynomial signs in the inputs can
decide between a hit and a clear escape on the promise of
one of those outcomes. At each point of the graph every
neighbourhood contains rational inputs strictly on both
sides, by openness and density. Thus at least one of the
nontrivial tested polynomials must vanish there. Their
product contradicts the previous paragraph. This reasoning
uses no rationality hypothesis on the points of the graph.
It does not rule out algorithms with unbounded running time
or decide whether an asymmetric rational point stays.
