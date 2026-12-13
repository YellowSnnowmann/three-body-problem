# 136. A restriction at every polynomial height near the triangle

Use the mass and binding band of [note 133](133-b-shape-lines.md).
Fix the rational masses, G and d. Take planar rational launches
in two fixed coordinates. Allow **all orientations, mass
equalities and frequency square classes** in that band.

Fix any positive integer B. Bound the height of each of the
eight raw relative coordinates by δ⁻ᴮ. Height is the maximum
of absolute numerator and positive denominator in lowest terms.
Here is a proposed result for sufficiently small positive δ.

* On **each choice of six** of the eight coordinates there is
  a fixed nonzero integer polynomial that vanishes on every
  survivor. These finitely many equations can be constructed
  from the fixed data and B. The bound on δ is uniform.
* On a common grid of step 1/D and 0 < δ ≤ D^(−a), for any
  fixed a > 0, at most O(D (1+D^(1−a))⁴) distinct relative
  states can survive. The constants may depend on a.

Survival means respecting the distance floor throughout the
future. Thus the exceptions have algebraic dimension at most
five in the eight raw coordinates. The graph of required
shape velocities alone would suggest dimension six. The
extra drop uses **elliptic** equilateral motions arbitrarily
near the circle, even when the given launch is not equilateral.

I read notes [80](80-b-triangle-spin.md),
[83](83-b-velocity-uniqueness.md), [86](86-b-planar-rate.md),
[72](72-b-growing-series.md), [73](73-b-two-equations.md),
[125](125-b-exterior-descent.md) and 133. For continuation of
linear systems I read the statements and explanation on slides
9–11 of [Bonk's Fuchsian Differential Equations](https://math.montana.edu/geyer/2020-workshop/Fuchs.pdf#page=9).
The monodromy calculation below includes the resonant case.
The reductions, graph estimates, continuation argument and
arithmetic are by hand. [Chemlean](../b_elliptic_shape.chem.py)
checks scalar identities in the change of variables.

## 1. Six coordinates

Work in the units of note 80 and reflect for positive spin.
Handle the two orientations of ξ separately. Write

    Q = r exp(iφ) (ξ+w),      ṙ = u,      h = r² φ̇,
    X = h²/r − 1,             Y = h u,     p = w′.

Here dots are physical derivatives in scaled time, primes
are derivatives in angle φ. The projection of Q on the
complex line of ξ is r exp(iφ) ξ. Use two fixed real
algebraic orthonormal axes for its complex orthogonal
complement, the shape plane containing w and p. Write
J for its positive quarter turn. By notes 80 and 86,
throughout a surviving future,

    |r−1| + |h−1| + |X| + |Y| + |w| + |p| = O(δ).

Indeed r w is the a of note 83 and the rotating shape
derivative there is O(δ). The angle rate is 1+O(δ), so
the angle runs to infinity.

Decompose the acceleration evaluated at ξ+w as
(D+iI)ξ + U in these two complex lines. D,I,U are
analytic in w with algebraic Taylor coefficients by the
inverse cubes. At zero D = −1, I = 0, U = 0. The first
derivatives of D,I vanish and the derivative of U is
−Id+3Bₛ by note 80. In these coordinates

    X′ = 2I − Y,
    Y′ = 1+X + D + Y I/(1+X),
    w′ = p,
    p′ = −2Jp + (U − D w − I Jw − I p)/(1+X).                    (1)

Indeed the common equations give ḣ = I/r and
u̇ = h²/r³ + D/r². Twice differentiating the shape part
and multiplying by r² exp(−iφ) gives

    U = D w + I Jw + I p + (1+X)(p′ + 2Jp).

This removes both the rotation angle and the length scale.
No total spin conservation in the common component is assumed.

## 2. The formal graph and its error to arbitrary order

There is a unique formal series

    p = g(X,Y,w) = T w + terms of degree at least two             (2)

tangent to (1), meaning the derivative of the graph equation
along (1) vanishes after substitution. T is the stable matrix
of note 83. In coordinates z = (X,Y,w), b = p−Tw the
linear part reads

    z′ = A z + C b,        b′ = V b,
    A = diag(J,T),         V = −2J−T,

with C inserting b into the last pair. The eigenvalues of A
have nonpositive real parts and those of V have real part
α > 0. After the linear term the unknown homogeneous term
P of degree j occurs as

    (dP) A z − V P.

This operator is invertible. In complex eigenbases the
multipliers are sums of j eigenvalues of A minus one of V.
This constructs (2) recursively over one fixed number field
by linear equations. Since w = p = 0 is invariant, at each
degree there is no pure X,Y term by the same uniqueness.

Let g[≤m] be the truncation through degree m ≥ 1. For every
survivor, at launch and for all future angles,

    p − g[≤m](X,Y,w) = Oₘ(δ^(m+1)).                                  (3)

Indeed the error bₘ on the left has equation

    bₘ′ = V bₘ + Oₘ(δ |bₘ| + δ^(m+1)).

On the graph this is the Taylor remainder by construction.
Off it, use the derivative in p along the segment back to
the graph, differing from V by Oₘ(δ). Integrate backwards
from infinity, using boundedness and the integrable kernel
exp(−tV) of note 83. The supremum term multiplied by Oₘ(δ)
can be absorbed for sufficiently small δ. No convergence
of (2) is needed.

## 3. The part linear in w

Put R(X,Y) = ∂w g(X,Y,0). Its formal graph is invariant
for the linear shape equation over the common motion

    X′ = −Y,        Y′ = X,
    w′ = p,         p′ = −2Jp + 3 Bₛ w/(1+X).                     (4)

This follows by keeping first degree in w in (1),(2).
In particular the equations for X,Y have no linear shape
correction. The formal solution for R with R(0,0) = T
is unique, by the same homogeneous recursion.

In fact R converges near zero. Start (4) at any small
X,Y. Its period matrix on shape over angle 2π depends
analytically on the initial X,Y. This follows by the
iterated integral expansion on that bounded interval,
uniformly convergent even for small complex X,Y. At zero
the two stable multipliers lie strictly inside the unit
circle and the two unstable ones strictly outside by
note 80. The projection onto the inside group varies
analytically. Integrate the resolvent (λ Id−M)⁻¹ of the
period matrix M around the unit circle and divide by 2πi.
In Jordan form the integral gives precisely this projection,
and on the contour the inverse varies analytically near
the base parameters. Its image has dimension two and is
a graph over w by continuity from T. The images transport
to each other along the common motion, since changing
the initial phase conjugates the period matrices by the
transport. Hence this analytic graph has Taylor series R
by uniqueness.

## 4. Why the graph cannot be algebraic

Suppose both entries of g are algebraic over the rational
function field in X,Y,w with complex coefficients. Then
all four entries of R are algebraic over ℂ(X,Y). To see
this, restrict w to t v for a generic constant two-vector
v in a nonzero polynomial relation for a component of g.
The relation stays nonzero for such v. Substitute t Z for
the dependent variable and divide out the largest common
power of t in the polynomial. At t = 0 a nonzero polynomial
then kills the corresponding component of R v since
g(X,Y,0) = 0. Use two independent generic v.

Take a sufficiently small positive eccentricity e and set

    X = e cos θ,      Y = e sin θ,      z = exp(iθ).

The entries of R become algebraic functions of z for
generic e. Indeed the substitution is rational in e,z
and a nonzero coefficient cannot vanish identically for
all e in an interval since these circles sweep out an
annulus. Avoid the finitely many exceptional e. Here θ
differs from φ by a constant. The linear equation (4)
becomes

    d/dz [w] = 1/(iz) [ 0                       Id  ] [w]
         [p]          [ 6z Bₛ/(e z²+2z+e)      −2J ] [p].          (5)

On the unit circle the graph of R is exactly the stable
two-plane transported by (5). If its germ were algebraic
it could take only finitely many values under continuation
around loops based at a generic point of the circle.
Indeed each algebraic entry has only finitely many branches
away from a finite exceptional set by its separable equation.
The transported plane agrees with this continuation by
analytic uniqueness, using graphs in local charts. Loops
can avoid the extra exceptional points by perturbation.
Transport itself is regular at ordinary points of (5).

Each small positive loop around any finite pole of (5),
taken back to the base point, has unipotent transport.
At either root of e z²+2z+e the residue has just the
lower left block and squares to zero. At z = 0 the
residue is block triangular with eigenvalues 0,0,2,−2.
For clarity, at any simple pole with residue A the
coefficient along a circle of radius r parametrized by
angle is i A + O(r). Thus the circuit matrix tends to
exp(2πi A) as r tends to zero. The characteristic
polynomial is unchanged as r shrinks, since transport
along the radial segment conjugates the circuits by
continuation around homotopic paths. This last property
also follows by subdividing the homotopy into small
rectangles with single-valued fundamental matrices.
All eigenvalues are therefore one, even at resonance.

For each of these based loops some positive power of
its transport fixes the initial plane, by the finite
orbit. A unipotent matrix is a polynomial in any positive
power of itself, by the finite binomial expansion of
the corresponding root around the identity. So each
transport itself preserves the plane, with determinant
one there. The unit circle encloses zero and exactly one
of the two other poles. Its circuit is a product of
the two based circuits by cutting the punctured disc
along paths to the poles. Its determinant on the plane
must therefore be one. But both multipliers there have
modulus less than one by section 3. This contradiction
shows that **at least one component of g is transcendental**.

## 5. A first equation that cuts the formal graph

On the prescribed rational inputs all six reduced coordinates
are algebraic of bounded total field degree. For any fixed
nonzero integer polynomial P of positive degree l in these
coordinates, for all sufficiently small δ we have

    P = 0       or       |P| ≥ δ^(C l)                             (6)

with a computable constant C independent of P and l.
Indeed only a fixed number of arithmetic operations and
square roots are used. Start with denominators and magnitudes
bounded by δ⁻ᴮ and the fixed algebraic constants. Maintain
bounds by powers of 1/δ on the common positive integer
clearing denominators to algebraic integers and on the
magnitudes under every embedding. For sums and products
multiply clearings and use triangle and product bounds.
For the square root use the same clearing as for its
radicand and double the degree bound. For an inverse
use the absolute field norm of the cleared nonzero entry
as clearing, and bound inverse magnitudes by the product
of the other conjugate bounds times the original clearing.
Fixed factors can be absorbed by increasing exponents.
Finally clear P with the lth power of the common clearing
and take its norm if nonzero. The sum of its absolute
coefficients is fixed and can also be absorbed for small δ.
This gives (6).

For each j = 1,2 choose an integer polynomial Pⱼ in the
four entries of z and the single variable pⱼ, of degree
at most l, nonzero, such that

    Pⱼ(z,gⱼ(z)) has no terms of degree < k,     k = ⌊C l⌋ + 1.

Here gⱼ denotes a component of the full series, not a
truncation. There are order l⁵ unknowns and only O(k⁴)
rational conditions, by expanding each coefficient on a
basis of the fixed number field of section 2. Thus for
large fixed l we can solve both systems. By (3) the
polynomials are O(δᵏ) on survivors, so they vanish
exactly by (6).

At least one of the two substituted series is nonzero
by section 4. Compute both in increasing degree until
a nonzero term appears. Write P for that polynomial and

    F(z) = P(z,g(z)),         order(F) = b < ∞.

Here we let P ignore the unused component of p. We
have b ≥ 1. On survivors the formal F evaluated by
truncation below **any** fixed order m is Oₘ(δᵐ).
This follows from P = 0 and (3) used at that order.

## 6. Six raw coordinates at a time

In the four variables z the space of series modulo F
and terms of degree ≥ m has dimension O(m³). Indeed
multiplication by F on polynomials of degree below m−b
is injective modulo terms of degree ≥ m, since orders
add. Subtract binom(m−b+3,4) from binom(m+3,4).
This also gives a finite linear computation using jets
through degree m−1. Any fixed series zero in this quotient
has its truncation Oₘ(δᵐ) on survivors by section 5,
since one can use a polynomial multiplier of F.

Recover launch positions and velocities in scaled units
with s = √r and λ = exp(iφ). In complex notation they are

    Q = s² λ (ξ+w),
    Q̇ = s⁻¹ λ [ Y (ξ+w)/√(1+X) + √(1+X) (J(ξ+w)+p) ].

Indeed r φ̇ = h/r = √(1+X)/s. Here J acts on the full
plane of each body. Take differences, undo any reflection
and restore the fixed units. Each real coordinate is a
Laurent polynomial in s,λ over algebraic power series in
X,Y,w,p, using λ⁻¹ for the conjugate and adjoining i to
the fixed field. Both s and its inverse stay bounded.

Choose **any** six raw coordinates. Take an unknown
integer polynomial of degree at most l in these, with
l chosen anew. Make the substitutions just given and
use p = g(z). The result is a Laurent polynomial with
O(l²) possible exponent pairs. Require each coefficient
to vanish in the quotient above with

    m = 6 B l + 1.

The resulting O(l² m³) rational linear conditions leave
a nonzero solution for large l since there are binom(l+6,6)
unknowns. At a surviving input, (3) and the quotient bound
put the value at O(δᵐ). Its rational denominator divides
the product of the six denominators each to power l,
at most δ^(−6 B l). Thus the value must be zero. Multiply
the answers for the finitely many orientation and reflection
choices. This construction uses no knowledge of how far
one must go along a surviving trajectory.

## 7. Counting and scope

On the common grid take B large enough that a B > 1.
The raw coordinates are bounded and their heights at
most a fixed multiple of D, so the preceding argument
applies for large D. Each state is within O(D^(−a))
of one of the fixed rotation circles by section 1.
Cover those circles by O(D) balls of radius 1/D.
Enlarging the balls to include the stated errors gives
boxes with O(1+D^(1−a)) grid values along each axis.

In any such box let N bound the number of grid values
per coordinate. On the surviving subset all functions
are represented by polynomials, by grid interpolation.
Reduce monomials using the leading monomials of the
six-coordinate equations in a fixed degree-first order.
Also use the univariate polynomials vanishing on each
axis grid. Reduction terminates by the monomial order.
Every remaining exponent is below N, and at most five
can reach the largest degree of the fixed equations.
Otherwise the monomial would be divisible by the leading
monomial for six such axes. Thus O(N⁵) monomials span
all functions and the number of points is O(N⁵).

For the sharper count stated at the start, when a < 1
use only O(Dᵃ) balls of radius D^(−a) for the circles,
with the same bound on grid values. Then Dᵃ N⁵ is
O(D (1+D^(1−a))⁴). For a ≥ 1 the first covering suffices.
The same monomial argument without grid equations gives
O(l⁵) independent polynomials through degree l on the
common zero set, or one can read off the dimension bound
from dependence of every six coordinates.

These are necessary equations. Passing all of them gives
no guarantee of survival. There is no bound here for
arbitrary height at fixed δ, or for masses and energies
outside the hypotheses. Even inside this range the possible
rational points on the exceptional set still matter for
Leaf B.
