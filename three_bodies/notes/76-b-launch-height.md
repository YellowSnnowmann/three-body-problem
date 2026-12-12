# 76. A speed test with growing order

There is a quantitative consequence of the prime calculation
in [note 74](74-b-prime-frequencies.md) and
[note 75](75-b-fixed-spin.md). In either family take **all**
rational w of height at most

    exp((log N)^(1+1/110)).

Here height means the larger of the absolute numerator and
positive denominator in lowest terms. Keep the other data
fixed as in the corresponding note. For sufficiently large
N the first outward trip is decided by one algorithm in
polynomially many bit operations in the length of N.
Again we give no numerical threshold for sufficiently
large. The comparison is to a polynomial whose degree
now **increases** with N. We still cannot allow arbitrary
height at one fixed distance, or conclude what happens
after a safe return.

This is a hand argument. I read notes 74 and 75 and the
analytic tubes in [note 52](52-b-averaging.md). The
estimates below, including all computational costs and
the connection to the exterior leg, are by hand and
depend on the proofs of those notes. No external paper
is used. The large exponents are chosen to simplify
the estimates. The algorithm is not implemented here.

## 1. Bounds for finite calculations

Write W for the formal scaled speed of either note and
W_m for its degree m truncation. The following crude
bounds suffice, with constants allowed to depend on the
fixed data.

1. The energy series through order m+2 at launch and
   W_m can be computed with polynomially many bit operations
   in m. Coefficients of powers W_m^i for i ≤ m have common
   denominator, and absolute numerators in the field basis,
   bounded by exp(O(m⁵)). This includes the coefficients
   beyond degree m of these finite powers.
2. For the energy J truncated through degree m in the
   exterior variables, its drift on the unresolved ascent
   is bounded by exp(O(m⁵)) s^(m−2) for s = 1/N sufficiently
   small, uniformly in m ≥ 6. Coefficient functions of
   order l on the scaled exterior domain are bounded by
   exp(O(l⁵)). The leading term is B.

Here are justifications of the bounds. Treat Y = s⁻² X,
V = s v with s a formal dilation and X,v of order one.
For estimating a coefficient at a physical state take
s = R^(−1/2) after differentiation, so |X| = 1 and
|v| ≤ 3√K. The outer bracket carries one power of s.
The inner bracket is unchanged. Use the order-by-order
procedure of section 1 in note 74 throughout.

**Number of operations in an expanded term.** For bounds
one may expand transformations as trees with leaves the
original tides or f B. Remove brackets with Hᵢ by the
oscillation substitution of note 74. Each bracket joins
two subexpressions, orders add with a possible extra one,
and each leaf has order at least two. Thus at order l
there are O(l) leaves and brackets. The other operations
are averages, removal of a mean, primitives and rational
multipliers. There are O(l) of these as well. Indeed a
particular degree is processed just once, and to use a
transformed term at a later degree requires another
bracket. In expanding the inverse on f B and Z the same
count applies. Passing an unchanged term to the next
degree adds no operation. A nested exponential term of
length j carries one factor 1/j! and uses j brackets
before any removal of an initial bracket with Hᵢ. That
removal costs at most one extra label per oscillation.
In particular there are at most exp(O(l log(2+l)))
labelled trees. Record their ordered traversals, marking
degree, operation, forward or inverse stage and exponential
length at the vertices. Grouping consecutive brackets
in an exponential is recorded by its length.

**Real bounds.** On a fixed small complex neighbourhood
of the scaled exterior domain and compact inner Kepler
orbits each tide of degree l has norm at most C^(l+1).
This follows by expanding the two offset potentials on
one fixed small complex disc in the displacement scale.
Use inner tubes invariant under real mean-angle shifts
as in note 52. Equivalently bound the maximum distance of
the entire shifted orbit to the real compact family,
using the circle action. Its uniformly bounded derivative
on the tubes gives a complex ball of radius c δ in the
larger tube upon increasing the allowed distance by δ.
The average and zero-mean primitive have bounded operator
norm there by integration over a period and the bounded
inverse frequency. Spend a fixed total width in O(l)
equal parts on a tree, allowing also one extra derivative
at its root. Each bracket then costs at most C(1+l)² by
Cauchy's estimate. This proves even exp(O(l log(2+l)))
for the coefficient and its first derivatives.

For the drift, bracket the truncated series with the
actual Hamiltonian. All powers through m cancel by
construction. Its high order remainder is bounded by
exp(O(m⁵)) R^(-(m+1)/2) pointwise. Indeed for each retained
coefficient the exact Hamiltonian and its derivatives
have geometric tails on the scaled domain, by the same
disc bound. The dilation is fixed in this differentiation.
Integrate as in note 74. This proves the second assertion.

**Exact computation.** Use the inner coordinates of note 74.
Keep Taylor coefficients in the four small variables,
Laurent monomials in a₀, Fourier powers in θ, and monomials
in X,v and 1/|X|. The last symbol can be differentiated
using ∂ᵢ(1/|X|) = −Xᵢ/|X|³. For a computation to order
l retain small degree up to l−j at exterior order j,
including degree zero at the final order. This suffices
for every bracket, since a differentiated argument loses
at most one small degree and the other contributes order
at least two. Averages and primitives preserve small
degree. For initial coordinate Jacobians allow one extra
small degree before differentiation.

All indices have polynomial ranges in l. For instance the
original coordinates through small degree l use frequencies
O(l+1) by iterating the implicit equation for F in note 74.
Each extra occurrence of F−θ in a substitution costs a
positive small degree. The powers in a₀ of the original
coordinates are fixed. The Poisson matrix is independent
of θ and through small degree l has Laurent exponents
O(l+1) by the inverse Jacobian with monomial leading
determinant. Each tide has O(l) position factors and
each tree O(l) vertices, so even adding these ranges
at every vertex and allowing for differentiation gives
polynomial bounds. Thus fixed-dimensional coefficient
arrays, convolutions, differentiation, averages and
primitives implement the transformation through l in
polynomially many arithmetic operations. Work in arrays
at each successive degree, without enumerating trees.

For detail on bit lengths, the original coordinate
series and Poisson matrix through small degree l have
common denominators dividing

    (B!)^(C(l+1)),          B = C(l+1)

for a sufficiently large fixed integer C. Their coefficient
magnitudes are at most exp(O((l+1)²)). Indeed expand the
implicit equation for F by substitution. Each vertex uses
a factor of eccentricity and one sine or cosine coefficient
with denominator dividing 2 l! through degree l. The
other coordinate expressions and the inverse Jacobian use
fixedly many products, differentiation, square roots at
one and reciprocals with monomial leading terms. For a
reciprocal use the geometric series in the positive-degree
part. More explicitly at degree i the initial implicit
expansion uses O(i+1) factors, and the product of positive
degrees summing in degree to i still uses O(i+1) factors.
The fixed shifts from differentiation and the fixed
number of such operations change the constant only.
The same count bounds the number of summands by recording
their trees and indices. Fixed powers of rational constants
are absorbed by increasing C.

For an energy coefficient, across a tree there are O(l)
original position factors in the tides, O(l) Poisson
matrices and O(l) further scalar operations per summand.
The divisors from Fourier primitives are at most C(l+1)
by (2) of note 74, and the factorial divisors also fit
in B!. Thus a common denominator through order l divides
(B!)^(C₁(l+1)²) after enlarging constants. The log of
the magnitude of any numerator is O((l+1)³ log(2+l)),
also for partial sums. This follows from the tree count
above with polynomially many choices for each convolution
index. Evaluation at the fixed data uses only polynomial
powers of fixed numbers, in fact O((l+1)²) by the same
factor count.

Finally expand the formal root equation around its
nonzero simple root. After linear isolation of W−W(0)
each vertex either uses a positive s degree or has at
least two children. Constant leaves in this recursion
have positive s degree. Thus through degree m there are
O(m) vertices, using the known energy coefficients and
division by the fixed derivative. The same bound holds
for a product of i such series when the **total** degree
is ≤ m, with i ≤ m. For the full finite powers one can
use the common denominator for W_m raised to m, but we
detail a slightly sharper count to keep the exponent
five. In an individual root tree of degree ≤ m, a vertex
using energy degree j+2 has a denominator dividing

    (B!)^(C₂(j+1)²),            B = C(m+3),

by the energy estimate just proved. The sum of the j
over that tree is at most m. Thus the sum of (j+1)²
is O((m+1)²), including the zero-order vertices.
For up to m such trees it is O((m+1)³). The same bounds
on log magnitudes with an additional factor O(m log(2+m))
cover products, sums and the fixed field arithmetic.
This proves the asserted exp(O(m⁵)) bound. The usual
coefficient recursion uses polynomially many operations
with reduced fractions.

## 2. Quantitative contact with the speed series

For every sufficiently large integer d there is an integer
polynomial P of degree D between 1 and d such that

    d D/5 ≤ j = ord P(s,W(s)) ≤ d¹⁷,
    log max |coeff(P)| = O(d¹⁴).                                  (1)

To prove this take the auxiliary polynomial of note 74
with k = floor((binom(d+2,2)−1)/2). We may take its
logarithmic coefficient bound O(d¹²). Indeed the rational
linear system has O(d²) rows and columns, with a common
denominator and numerators of log size O(d¹⁰) by section 1
applied through k. Clear denominators and use minors of
a maximal independent subsystem, expanding determinants
by permutations for the bound.

Take a primitive irreducible factor P over the rationals
with at least the same ratio of order to degree. Orders
add and are finite by notes 74–75. Use integer factors
by the primitive product property. To bound the coefficients
substitute s = t, w = t^(d+1). All monomials stay distinct
within each factor and the product has degree at most
d(d+2). All roots of the product have magnitude at most
one plus the maximum absolute coefficient by geometric
summation. The leading coefficient of an integer factor
is bounded by the original one in magnitude. Expanding
the product of linear factors bounds the log coefficient
size of P by O(d¹⁴), as claimed.

It remains to bound j from above. Suppose j > d¹⁷.
Then P depends on w, since otherwise j ≤ d. Its derivative
in w is coprime to P. Their resultant in w is nonzero
and of degree at most 2d² in s. Moreover it is a polynomial
combination of the two by the adjugate of the Sylvester
matrix. Thus

    r = ord P_w(s,W(s)) ≤ 2d².

The leading coefficient here is a nonzero element a of
the field in note 74 or 75 with numerators and denominators
of log size O(d¹⁴) by section 1 and the coefficient bound
on P. The same holds for 1/a by the quadratic norm
formula, or ordinary division when the field is rational.

Choose a prime p between d³ and d¹⁶ outside the denominator
primes of 1/a and the fixed exceptions of the family.
There is such a prime for large d. Indeed the product of
the prime powers up to x, using the largest power of each
prime, is at least binom(2n,n) for n = floor(x/2).
The factorial valuation formula gives at most one
contribution per power in this binomial coefficient.
Since it is at least 4ⁿ/(2n+1), there are at least a
constant times x/log x primes up to x. Only O(d¹⁴)
primes had to be avoided besides those below d³.

The coefficients of W through r are integral at p by
the frequency and factorial bounds of note 74, since
all these orders are well below p. Substitute

    w = W_r(s) + s^(r+1) v

in P and divide by s^(2r+1). This gives a polynomial
integral at p with a linear equation at zero of slope
a. Indeed expand around W, using the orders j and r.
The true tail in v solves the resulting equation through
degree j−2r−2. The coefficient recursion, dividing by a,
therefore forces W to be integral at p through degree
j−r−1. This exceeds 2p+8, contradicting note 74 section 6
or note 75 section 3. This proves (1).

## 3. The comparison

Let L be the bit length of N. Use

    d = floor(L^(1/100)),        m = d¹⁷ + 12.

The algorithm compares w with W_m(1/N) using exact field
arithmetic. Return below, escape above. The following
assertion of correctness is for all sufficiently large N.
The polynomial P of (1) need never be calculated in the
algorithm.

Write s = 1/N. Since m⁵ = o(log N), every bound
exp(O(m⁵)) below is N^o(1). In particular P(s,W_m(s))
has a first nonzero coefficient at degree j of magnitude
at least N^(−o(1)). This uses section 1 and (1), including
the quadratic norm lower bound when necessary. All its
other coefficients are at most N^o(1), so geometric
summation gives

    |P(s,W_m(s))| = N^(−j+o(1)).

If |w−W_m(s)| ≤ N^(−j−1), the same two-sided estimate
holds for |P(s,w)| by the derivative bound N^o(1) on the
fixed compact speed interval, enlarged to contain W_m.
But a nonzero value has magnitude at least

    exp(−D [log N + (log N)^(1+1/110)]).

This contradicts j ≥ d D/5 since 1/100 > 1/110.
In particular the comparison never ties on the promised
inputs for large N.

At launch take the truncated energy of order m and divide
by s². At W_m its value is at most N^(−m+1+o(1)), since
all powers through m−2 vanish. For this bound on polynomial
substitution one may use section 1 for powers through
m, since the number of V factors is bounded by the order,
and all coefficients are N^o(1). The difference from that
value at w is

    (w−W_m) [(w+W_m)/2 + O(N^(−4+o(1)))].

The extra transverse kinetic term of note 75 is independent
of w. The bracket is uniformly positive. Hence the initial
energy J is separated from zero by at least a fixed
positive multiple of N^(−j−3). Its drift is at most
N^(−m+2+o(1)) by section 1. All higher corrections remain
o(1/R) uniformly along the unresolved ascent by the same
bounds and R ≥ N². Thus the endpoint signs and exclusion
of an endless unresolved ascent in note 74 apply.

Section 1 gives the bit cost, since m is polynomially
bounded in L and the rational w has polynomially many
bits. All calculations are at the initial state. In
particular this time bound is for the comparison. It
does not bound the number of step enclosures needed
to see the same outcome by following the motion.
