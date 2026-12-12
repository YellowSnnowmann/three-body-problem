# 73. Two equations for the remaining fractions

There is an arithmetic gain on the higher energy side too.
Fix the setting and relative coordinates Y of
[note 72](72-b-growing-series.md), in dimension n = 8 or 12.
Bound the numerator and denominator of each coordinate by
Q in absolute value. They need not share a denominator.
For **every** fixed α > 0 there is a finite polynomial
sign test deciding the outcome for

    |Y| ≤ Q^(−α)

apart from points on a fixed algebraic set of codimension
at least two, for Q sufficiently large. This set and the
test can depend on α but are independent of Q. The signs
use coefficients in the fourth degree field of note 65.
Rational α suffices, since one may decrease α.

* For the grid of step 1/Q in this shrinking box the number
  left is O((1+Q^(1−α))^(n−2)).
* On a generic two-dimensional plane through the origin
  the test eventually decides **every** such input.
  Here generic means that the two spanning vectors avoid
  the zeros of a fixed nonzero polynomial. In particular
  we may take rational planes, and the direction of the
  input within the plane may vary arbitrarily with Q.

The test has a fixed number of operations once α is fixed,
counting an exact sign in the fixed field as an operation.
Its degree can be very large. No small constants for
implementation follow from the proof. The test itself is
sound even below the threshold on Q, where there is no
coverage claim. At zero we include the Kepler test.

I read the tangent hypersurface result of
[note 33](33-b-algebraic-boundaries.md), the last section
of [note 68](68-b-stay-graph.md), the high order argument
of [note 69](69-b-critical-points.md) and note 72.
The proof here is by hand and depends on the proposed
hand proofs there. No external paper is used.

## 1. Even the formal series has no polynomial equation

Write the actual threshold as u = g(z) through zero with
the conventions of note 72. Its formal expansion ĝ is
defined to all orders, whether convergent or divergent.
We claim that for every nonzero **real** polynomial P,

    P(z,ĝ(z)) ≠ 0                   as a formal series.             (1)

A polynomial identity on the actual graph was excluded
in note 68. This alone would allow vanishing to all
orders. We first check a formal tangency identity.

Use the physical Newtonian field in inertial axes, expressed
in the fixed affine coordinates on launch data. In particular
the field need not vanish at the origin. It is real analytic
here since the three distances are positive. Its local flow
Φ(t,Y) preserves the actual threshold for short positive time
as long as it remains in the neighbourhood. This follows
from the STAY characterization and the time independence of
the equations. Write Φ as (Φ_z,Φ_u). Consequently

    Φ_u(t,z,ĝ(z)) = ĝ(Φ_z(t,z,ĝ(z)))

formally in t and z. To see this at each order m use the
actual equality with g and replace by the polynomial through
order m. The error is O((|t|+|z|)^(m+1)) by note 72 and
smoothness of the flow. A nonzero leading polynomial would
be detected along some ray with t positive. Differentiate
formally at t = 0 to obtain tangency to ĝ.

Suppose a relation P exists, taking one of least u degree.
Its u derivative along ĝ has a first nonzero term, of
degree r, by minimality. Choose a direction y where that
term is nonzero. Fix one nonzero component of y to be one
by scaling and let the other components vary near this
direction. Substitute

    z = t y,       u = ĝ_≤m(t y) + t^(m+1) w,       m > r+3.

After dividing P by t^(r+m+1) the result is a polynomial
in t,y,w with a simple linear equation for w at t = 0.
Indeed the coefficient of w there is the leading derivative
just chosen. The constant term before division vanishes
through degree r+m by expansion about ĝ, and the terms
with at least two w factors have higher order. The implicit
function theorem gives an analytic w(t,y) near t = 0.
Its expansion in t is exactly the omitted tail of ĝ divided
by t^(m+1), by recursive uniqueness.

For small t positive we have a smooth piece of P = 0
with P_u nonzero, on a wedge of base directions. The
derivative of P along the inertial field vanishes there.
Indeed substituting this analytic solution gives an analytic
function of t whose coefficients all vanish by formal
tangency and P(z,ĝ(z)) = 0. This argument does not
assert equality of the analytic solution to the true
threshold.

On a smaller wedge the first and second base derivatives
of this graph tend to the corresponding derivatives of
g at zero. Each differentiation of the analytic remainder
t^(m+1) w costs at most one power of t since the direction
coordinates are ratios with denominator t. The two graphs
thus have the same limiting two derivatives. Use the
spin and orientation coordinates of note 68 section 6,
solving for the horizontal shape velocity p in that chart.
The implicit derivative stays nonzero by continuity.
The second derivative of physical energy in the common
radial velocity at fixed spin on this wedge is strictly
positive, since at the limiting graph it is positive by
the Euler Kepler family. The change of variables and the
two differentiations use only the point and first two
derivatives of the graph. Therefore the image of the
wedge in energy and spin has interior. One can choose
a point with nonzero first radial derivative, and vary
the independent spin coordinates too.

But the wedge is an open smooth patch of a polynomial
hypersurface tangent to the Newtonian field. Note 33
forces a nonzero polynomial equation on its energy and
spin, a contradiction. This proves (1).

## 2. Two coprime polynomials with high orders of contact

Let o(P) denote the first nonzero total degree in (1).
It is finite and additive on products. Given any C > 0
we can construct a nonzero integer polynomial satisfying

    o(P) > C deg(P).

Indeed there are binom(d+n,n) monomials of degree at most
d. Vanishing below order k after substitution imposes
at most

    4 binom(k+n−2,n−1)

rational linear equations by note 72. Choose k = floor(C d)+1.
For d large there are more unknowns than equations.
Clear denominators of a nonzero solution. Constants cannot
satisfy the strict inequality.

Call the first polynomial P₁. Evaluate its substituted
series until the first nonzero degree w appears. Repeat
the construction with C+w in place of C. From the resulting
polynomial remove common factors with P₁ by repeated
rational polynomial gcd and division. The order lost
per degree removed is at most w, since each removed
factor divides P₁. Thus the remaining polynomial P₂
still satisfies the strict inequality and has positive
degree. Clear denominators again. All these computations
terminate by (1).

## 3. A test on the input

Choose C > n/α, put dᵢ = deg(Pᵢ) and take m greater
than both C dᵢ. Use the sign test of note 72 section 6
at this one fixed order m. At an undecided input of
sufficiently small size σ, equation (5) there gives

    |Pᵢ(Y)| = O(σ^min(m+1,o(Pᵢ))).

Indeed replace u by the truncated graph with the error
in (5), then use the vanishing coefficients. The bound
is o(Q^(−n dᵢ)) in our box. But the denominator of
Pᵢ(Y) divides the product of the n denominators each
raised to dᵢ. Consequently both P₁ and P₂ vanish exactly.

This argument uses the high order polynomials only for
the coverage assertion. It never declares an input safe
from the smallness of either value. In particular points
on their common zero set can still be decided by other
methods. At any fixed α the signs themselves take polynomial
time in the bit length of Q. The polynomials have fixed
degree and coefficients, and comparing a cubic at λ takes
polynomial time by the separation estimate in note 65.

## 4. Dimension, grid count and planes

Choose a rational direction v where both leading homogeneous
parts are nonzero. In coordinates (b,t) with last direction
v, the polynomials have nonzero constant leading coefficients
in t. Their resultant R(b) in t is a nonzero polynomial,
since they are coprime over the rationals and remain so
over the rational function field in b by clearing primitive
factors. Thus common zeros project into R = 0 with at most
d₁ choices of t per base. This also gives codimension at
least two over the complex numbers.

For the grid count take the linear map to (b,t) integral
by clearing a fixed denominator. After multiplication by
Q each transformed coordinate is integral of magnitude
O(Q^(1−α)). A nonzero polynomial of bounded degree in
n−1 variables has O((1+Q^(1−α))^(n−2)) zeros on such
a grid, including when the coefficients depend on Q by
the inverse scaling. Indeed write it in the last variable,
count roots outside the zero set of one nonzero coefficient
and use induction on that exceptional base. The bound on
fibres proves the count.

Finally choose a second direction w whose projection b₀
satisfies R(b₀) ≠ 0. This is possible over the rationals.
On the span of v,w a common zero at t v + s w requires
R(s b₀) = 0. This allows only finitely many s, and at
each only finitely many t. Hence the origin is isolated.
Equivalently impose that the resultant in t of
P₁(t v + w), P₂(t v + w) be nonzero as well as the two
leading coefficients. This is a nonempty polynomial
condition on the pair of directions, proving genericity.
The isolation radius may depend on the plane.

The conclusion leaves open rational inputs on special
planes and algebraic sets, even arbitrarily close to
this solution. It also leaves inputs approaching zero
more slowly than every inverse power of height.
