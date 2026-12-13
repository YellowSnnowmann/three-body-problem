# 123. Two equations for exceptional distant launches

Here is a proposed consequence of the fixed-level wall
arguments and the eccentric clock. Work in the plane or in
space, with **any positive rational masses**, G = 1. Use
the normalized exterior coordinates of
[note 122](122-b-eccentric-clock.md). Fix a height exponent
B > 0 and a compact family as described below.

For all sufficiently large initial distances a single finite
order of that test separates safe return from permanent
positive-speed escape for every rational input of height
at most Rᴮ, **outside the common zeros of two coprime
polynomials** in the independent launch coordinates.
This includes all eccentricities in the compact family.
The polynomials can be chosen independently of distance.
In particular the exceptional set has codimension at
least two, counting the distance as one variable. The
same conclusion holds **within** the regular charts below
at prescribed energy and angular momentum.

For a generic fixed choice of the other coordinates the
test therefore decides **every** allowed distance and speed
once the distance is large enough. Here generic excludes
the zero set of a fixed nonzero polynomial depending on B.
There is also a version in which those other coordinates
vary, in section 5. This differs from the special families
of notes 74 and 75, which do not require a genericity
condition on their fixed data.

I read [note 73](73-b-two-equations.md), the arithmetic
argument of [74](74-b-prime-frequencies.md), and
[120](120-b-planar-walls.md), [121](121-b-spatial-walls.md)
and 122. I use the proposed hand proofs there. No additional
external source is used. All joins, including the uniform
series argument, transcendence on a level, heights and
coverage, are by hand. Only the finite sign test of note
122 is implemented. There is no claim to have computed the
two polynomials or a useful threshold.

## 1. What can vary

Let D = 2 or 3 be the spatial dimension. Continue to write
d for the normalized hit floor. Recall the scaled variables

    H = −n/2,   s = 1/√R,   q = r Q,   Y = e/s²,   V = s z,
    |Q| = |e| = 1,          z = w e + b,            b·e = 0.

Vary the following independent entries in one chart,

    s,    x = (Q,u,e,b),    w.                                     (1)

Use D−1 rational stereographic coordinates for each of Q,e
and D−1 components in a rational orthonormal frame of the
tangent space at e for b. For example reflect an axis to e
by the Householder matrix with normal their difference.
Avoid its zero denominator by choosing the axis. Both maps
and their inverses are rational on the chart. The energy
determines r by

    m/r = (1+u²)/2 + W/n,                                         (2)

where W is the outer kinetic plus outer potential of note
122. It is analytic at s = 0 with order at least two.
At zero r = r₀ = 2m/(1+u²) and the equation is simple.
Thus r is analytic and algebraic, uniquely specified near
r₀, even with all other coordinates varying. The number
of independent coordinates in (1) is N = 4D−1.

Use any compact subset of the chart interior, with

    b² ≤ K/8,          √K ≤ w ≤ √(3K),
    n |r₀ Q ∧ u| ≥ √(2 n² m d) + η

for some fixed η > 0 and d in a compact positive interval.
The box is taken in a connected open chart extending
to s = 0. We use finitely many such charts if necessary.
It suffices to impose the spin slack at the limiting
data, or on a compact neighbourhood with a smaller η.
The speed interval is chosen to contain the entire
transition. Off it, with the same b bound, the leading
energy already has one strict sign for w in the outward
range below √K or above √(3K). For large R the safety
conditions of note 122 hold uniformly in the stated box.
In particular its H₀ is at most |b|/s+O(1), so the
spin restriction on S = s⁻² holds with room to spare.

The original rational data for the height assertion are
the unscaled Jacobi positions and velocities, with height
the maximum of their absolute reduced numerators and
positive denominators. Require height ≤ Rᴮ, using the
**normalized** R, and use the scaling of note 122 to
form (1). One may start instead with rational body
positions and velocities since forming the Jacobi data
increases B by at most a fixed factor and additive constant.
The assertion does not require the normalized data to be
rational. The original floor may be fixed, or supplied
as a rational of the same height bound.

### Fixing the spin too

One can work with a fixed algebraic value L of normalized
spin. Require L ≠ 0 in space. In the plane replace b by

    b = s (L−n q ∧ u) J e / f,

where J turns e through a positive right angle. In space
write T = L−n q × u. Take

    b = s (T × e)/f,              T·e = 0.

Thus the spin is exactly L. In space remove one coordinate
from Q,u,e by solving the scalar equation at s = 0
with r = r₀. Require its derivative in that coordinate
nonzero. This always works locally if T at zero is nonzero,
by varying e. It can also work when T vanishes. Together
with (2) this gives an analytic algebraic chart by the
implicit function theorem. Keep compact subsets away
from vanishing Jacobians. Now x denotes the remaining
independent coordinates and N is six in the plane and
eight in space. There is no generic choice of energy or
spin required for the argument about these charts.

## 2. The formal speed and its coefficients

Substitute the chart into the formal J of note 122,
divide by s² and solve for w. The leading expression is

    (w² + b₀²)/2 − K,

where b₀ is b at s = 0, since A at zero equals m.
The positive root w₀ is simple. This defines a unique
formal series

    w = F(s,x) = w₀(x) + Σ_(j≥1) Fⱼ(x) sʲ.

There is no assertion of convergence. For any fixed k
one can use order p ≥ k+4 in note 122. Its error is
O(s^(p−2)) before division. The normalized truncated
polynomial divided by s² has derivative in w bounded
below on the box for small s, by the leading expression.
At the series through order k−1 its value is O(sᵏ).
Consequently overlap with the drift bound implies

    |w − F_<k(s,x)| = O(sᵏ).                                      (3)

All constants are uniform on the compact chart. The same
is true if the width of the enclosure of J_p is O(s^(p−2))
and the computed drift bound has that size. Interval
refinement achieves this. For example double the precision
until the strict domain tests pass and the interval width
is at most an upper bound for the drift converging to (4)
of note 122. These operations terminate for all sufficiently
large R under the slack above. The error is strictly
positive at fixed s. One may check a factor-two enclosure
of s and d as well to ensure the uniform error estimate.

We need the following linear degree bound. In one finite
algebraic extension of ℚ(x), the coefficient Fⱼ is a
linear combination of a fixed field basis with rational
function coefficients. Their numerators have degree O(j+1)
and denominators divide g(x)^(C(j+1)) for one nonzero
integer polynomial g and fixed integer C. The same bound
holds at order j for any product of l copies of the series,
with j+l replacing j+1. These are bounds in the function
field. Evaluations of the analytic coefficients in (3)
need no division by g at points where it vanishes.

Here is a justification that controls losses under repeated
implicit substitutions. Include in a single system the
unknown r,w, any eliminated angle coordinate, the three
types of rational chart operations needed (sums, products
and reciprocals), and the two inverse square roots for the
outer distances after removing s². Use polynomial equations
for their auxiliary variables with nonzero implicit
derivatives. Include J/s² = 0 with coefficients from note
122. At order j each equation has degree at most C₁(j+1)
in x and all unknowns together, by the degree bound there.
All coefficients are in one number field. At zero the
system is simple by the successive solutions just given.
The leading values are algebraic over ℚ(x), as are the
entries of the inverse Jacobian at those values.

Expand about these leading values and multiply once by
the inverse Jacobian. In the recurrence for deviations
of positive order the remaining terms sⁱ times l deviations
have i ≥ 1 or l ≥ 2. Their coefficients are polynomials
of degree O(i+1) in a fixed finite list of field elements
including the initial values, x and inverse Jacobian.
In a term contributing to order j, expand the recurrence
as a rooted tree. The sum of i is j, so at most j nodes
have positive i. Every zero-i node has two or more children
and there are at most j−1 such nodes by counting edges.
The total degree in the list is O(j). Expanding products
in a field basis costs one fixed multiplication table
per factor. Clearing one common polynomial denominator
of the list and table gives the asserted bounds.
The root values at order zero account for the extra l
in a product. All this applies on a connected analytic
chart, choosing the field of its analytic germs.

## 3. No polynomial identity

We claim that substitution of F in any nonzero polynomial
in s,x,w over ℂ gives a nonzero formal series. Indeed
the graph is formally tangent to the physical field.
The clock bracket vanishes formally and the physical
and clock fields on the level differ by the nonzero r.
In the chart s′ = −s⁴ w/2 in physical time. All other
coordinate rates are analytic at s = 0, as follows
from differentiating e = Y/R, z = V/s and the inner
variables. The same is true of the retained coordinates
on the spin chart. Division by s² therefore preserves
tangency at the formal zero set. Equivalently, with
U = J/s², the derivative of U is −2(s′/s)U. Its w
derivative on the graph is a unit.

Suppose F were algebraic. Take a polynomial relation P
of least w degree and let j be the order of P_w on F.
It is finite by characteristic zero and minimality.
Work near a point of x where the leading coefficient
is nonzero. For k > j+1 substitute

    w = F_<k + sᵏ v

in P and divide by s^(k+j). The resulting polynomial in v
is analytic in s,x at zero and there is linear in v with
nonzero slope. Indeed the constant term before division
vanishes through order k+j−1 by the formal relation and
all powers of v above one have order at least 2k.
The analytic implicit solution has exactly the formal
tail of F by uniqueness. Thus on a smaller open set at
small positive s we have an actual analytic graph, real
because its coefficients are real. Formal tangency gives
actual tangency by the convergent series for the graph
and the analytic coordinate rates. No convergence of J
is used here.

This graph at s > 0 is an algebraic hypersurface patch
on the physical level. Indeed the chart is algebraic
in both directions, and P_w is nonzero there after
shrinking. If complex coefficients are used take the
real or imaginary part with nonzero derivative. Local
analytic branches give the same dimension on returning
to physical coordinates with distances adjoined.

For a fixed spin this contradicts notes 120 and 121.
Precisely, the local projection argument at the end of
each note applies to **any** smooth tangent hypersurface
patch at a regular point. It projects onto an open
position set somewhere, and its complex algebraic closure
is an invariant hypersurface dominating positions. The
real graph is in a smooth part of the level by the
coordinate construction. No compact trap is needed for
this local argument.

For (1) with free spin, restrict the analytic graph to
a fixed spin after first shrinking at a point where b ≠ 0.
The spin on the graph is

    f e ∧ b / s + O(1)

with the same estimate on the derivatives of the remainder
in x. The map e,b ↦ e ∧ b is a submersion there. In space
the two variations of b give e-perpendicular variations
and varying e adds the remaining direction by differentiating
orthogonality. Thus on a small positive section spin has
full rank on the graph, with nonzero value. Its restriction
to such a level is again a smooth algebraic hypersurface
patch, tangent by conservation of spin. This gives the
same contradiction. This proves the claim.

## 4. Two high-order relations

For a polynomial P with rational coefficients write o(P)
for the order of P(s,x,F(s,x)). It is finite for P ≠ 0
by section 3, and additive on products. For each C > 0
there is a nonzero integer polynomial with

    o(P) > C deg P.

Take all monomials of total degree at most l in the N
variables s,x,w. Demand zero coefficients up to order
floor(C l). By section 2, clearing one denominator at
each order leaves only O_C(l) degree in the N−2 variables
x, in a fixed finite basis. This gives O_C(l^(N−1))
rational linear conditions, fewer than the order lᴺ
unknown coefficients for large l. Solve and clear integer
denominators. Taking a second polynomial with C increased
by o(P) and removing all factors in common with the first,
with repetitions, gives two coprime polynomials P₁,P₂
with the same strict inequality. Each removal loses at
most o(P) in order per degree removed. This is the
factor argument of note 73.

Here is the height comparison including all coordinate
changes. At a rational input as above each of s,x,w is
obtained by a fixed number of arithmetic operations and
positive square roots starting with rational data of
height ≤ Rᴮ and fixed algebraic constants. In particular
the independent coordinates of the fixed-spin chart are
read off the state, without solving its implicit system.
All coordinates at one input lie in a number field of
bounded degree. They have a common positive integer
denominator ≤ R^A making them algebraic integers, and
each conjugate is bounded by R^A for some fixed A and
large R. For sums and products multiply denominators
and use the triangle inequality. For a root of a value
with denominator D₀ the same denominator works, by
squaring after multiplication by D₀. For an inverse
use the nonzero integer norm of the cleared algebraic
integer to bound its reciprocal and clear denominators,
using the remaining conjugates. These operations cost
only fixed factors in the exponent.

Hence a fixed integer polynomial P of degree l ≥ 1
has value either zero or of magnitude at least R^(−A₁ l)
for all sufficiently large R. Take the norm after clearing
the common denominator to power l and bound all the other
factors as above. A₁ is independent of P, though the start
of the bound may depend on P.

Take C > 2A₁, and k greater than C times both degrees.
If (3) holds then each polynomial at the launch is

    O(s^min(k,o(Pᵢ))) = o(R^(−A₁ deg Pᵢ)).

Indeed its value at the truncated series has the vanishing
Taylor coefficients, and its derivatives are bounded on
a compact neighbourhood. Functions that vanish identically
as germs vanish on the connected chart. It follows that
both polynomial values are **exactly zero** for large R.
Conversely the argument makes no prediction on these
zeros. The order p of section 2 is fixed after the
polynomials are chosen. No outcome is inferred solely
from membership in an exceptional set.

In particular this is a polynomial bit cost statement
for the first leg on the indicated promise, once p is fixed.
For large R all exact quantities at the finitely many
operations of note 122 have size at most R^C₃ and every
nonzero divisor has magnitude at least R^(−C₃), for a
fixed C₃, by the same height argument. For an enclosure
error h, each arithmetic operation costs at most a fixed
power of R in error amplification once the enclosure
separates denominators from zero by half their magnitude.
A square root may replace h by O(√h). Thus a sufficiently
large constant times log R bits suffices for each fixed
inverse-power accuracy, by induction with the dyadic
rounding errors included. The domain tests have uniform
slack after dividing each size inequality by R where
appropriate, and the drift bound is comparable to s^(p−2).
For example the size comparison involving H₀ has limiting
left side 8 b₀²/(3K) ≤ 1/3 when written as a ratio.
Doubling precision from a fixed value therefore terminates
with O(log R) bits. The rational input length also bounds
log R up to a fixed factor and additive constant since R
itself is built by the fixed algebraic operations.
The constants depend on the chart and p, with no small
practical bound asserted. This estimates the cost of
computing the verdict, not the physical travel time.

## 5. Eliminating even a tuned speed

Eliminate w by the resultant of P₁,P₂ if both depend on
w, otherwise use the one independent of w. This gives
a nonzero polynomial in s,x by coprimality. Discard any
factor s and write it as

    A₀(x) + s A₁(x) + ... ,       A₀ ≠ 0.

Consequently if x is fixed and A₀(x) ≠ 0, no sufficiently
small positive s can be exceptional, for **any** admissible
w of the stated height. The conclusion is uniform for
varying x on a compact set separated from the zero set
of A₀. More generally any exception has |A₀(x)| ≤ C₂ s
by boundedness. If the entries of x are rational of height
at most R^β with β sufficiently small, this implies
A₀(x) = 0 exactly for all large R by clearing denominators.
Here β depends on the resulting polynomial, whereas the
original B was arbitrary.

This is an asymptotic result about distant launches. It
leaves the common zero sets and unbounded input heights
at a given distance open. Even an exact rational start
does not give the needed height bound at later crossings.
The argument neither rules out oscillatory returns nor
decides the eventual fate after a certified safe return.
