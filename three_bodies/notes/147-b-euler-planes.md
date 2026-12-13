# 147. Moving the positions as well as the velocities

The proposed result of [note 146](146-b-euler-full-table.md) extends
to noncollinear positions. Choose two rational vectors a,b of length
four. We will vary the planar shape state in their span. There is
one exact test on the plane. It allows the entire position plane,
the entire velocity plane and many mixtures. The plane may even
change with the launch.

I read the projector of [note 65](65-b-euler-exit.md), the coordinates
of [67](67-b-euler-cone.md), the graph estimates of
[68](68-b-stay-graph.md), the two complex lines in
[115](115-b-bounded-phase-count.md), the arithmetic argument of
[137](137-b-moving-amplitude.md) and [138](138-b-euler-refinement.md).
As for [note 146](146-b-euler-full-table.md), I read the statement
and remark of Schmidt's Subspace Theorem in
[Evertse, Theorem 7.1, p. 138](https://pub.math.leidenuniv.nl/~evertsejh/dio19-7.pdf#page=2),
without checking its proof. The extension below, including the
specialization of the series and use of the earlier hand arguments,
is by hand. [Python](../b_euler_plane.py) checks the plane, constructs
the launch and runs the finite refinement.
[Tests](../../tests/test_b_euler_plane.py) cover exact examples.

## 1. The inputs

Use the masses, scales and floor of note 146. With η = J/I and
rational x,y,u,w put

    (r,s,p,q) = u a + w b,      v = p−s,      t = q+r,
    j = (1−η(r t−s v))(1+x).

Use common and shape positions (1/(1+x),0), (r,s), and common and
shape velocities (y,j), (v,t). The normalized spin is one by
substitution in note 67. Thus p,q are exactly the rotating shape
velocities there. With small data and small actual shape these
starts have negative energy by continuity.

Let l be the growing row of note 65. Require

    l(a) ≠ 0,       σ = −l(b)/l(a) has degree four over ℚ.           (1)

This is independent of rational basis by the fractional linear
change of ratio. The test in Python checks for a nonzero odd part
in the basis 1,λ,λ²,λ³. Indeed ℚ(λ²) is quadratic. Two distinct
quadratic subfields would generate the whole quartic field, and
all embeddings of their compositum would be real because both
are real quadratic fields. But λ has a nonreal conjugate.
Thus the only elements of smaller degree belong to ℚ(λ²).

For instance on the position plane a,b are the first two coordinate
vectors. The ratio is 2(D−1)/(λ³+(3+D)λ), nonzero and changing sign
under λ ↦ −λ, hence of degree four. With w ≠ 0 the three positions
form a triangle, since the common and shape columns are independent
both as body columns and as planar vectors. On the plane of the
first and fourth coordinates the ratio is −2/(λ²+3+D), of degree
two. That plane is outside the result.

Fix 1/2 < γ ≤ 1, C ≥ 1 and integer B ≥ 1. Take the scaling and
height bounds of note 146 section 1,

    height(τ) = H,      0 < τ ≤ H^(−γ),
    max(|x|,|y|,|u|,|w|) ≤ C τ,       heights of x,y,u,w ≤ Hᴮ.

Use either scale allowed there, with the formula for the second
scale now simply defining a parameter size, without an energy
interpretation. There are δ > 0, a positive integer K and H₀ such
that whenever H ≥ H₀, (1) holds and all entries of a,b have height
≤ H^δ, the following statements hold.

* At u = w = 0 the three stay.
* Otherwise |A₀| > H^(−K). The launch gives a strict hit or permanent
  safe escape. The test of note 138 with the square of the maximum
  bit length of the input fractions decides which in polynomial time.

Here A₀ denotes the graph difference in normalized coordinates.
Decrease δ below γ/2 so that all these launches tend uniformly to
the reference motion. As before H₀ is ineffective. Neither the
algorithm nor its finite error bound needs the constants.

## 2. The analytic input for one plane

First hold a,b fixed satisfying (1). Replace the argument of the
formal graph in note 146 by

    (1/(1+x)−1, y, u a + w b).

Substitute u = w Z, divide by w and solve formally for Z. The
constant equation in x,y,w is l(a)(Z−σ). Denote the resulting
series by L(x,y,w). All coefficients lie in ℚ(λ) and depend
rationally on the plane entries with denominators powers of l(a)
up to fixed nonzero constants. This follows recursively by dividing
by l(a) at each order.

The result of note 146 section 3 holds for this L as well. Namely
L₀ = L(x,y,0) is transcendental along every nonconstant convergent
complex algebraic arc through zero in x,y. To see this, on a common
orbit use the analytic change of variables from the variational
pair (U,U′) to rotating shape coordinates in note 115 section 2,

    (R U,  y U + (U′+B₀ U)/R − B₀ R U),       R = 1/(1+x),

where B₀ is the quarter turn. Pull the vectors a,b back through
this invertible change. Evaluate a continued row on those two
vectors for its projected pair. The divided graph equation at
w = 0 again gives minus the ratio of the second entry to the first.
The projected vectors depend algebraically on the arc. At the
origin the change is the identity and the four eigenrows give
the four distinct conjugates of σ, with nonzero denominators.
This uses the formula of note 65 evaluated at the four roots.

For x²+y² not identically zero, [note 145](145-b-euler-twist.md)
therefore applies with this projection. When taking the parameter
loops, include the finite branching of the projection vectors in
the power q of section 3 there so that the original projection
is restored. The rank-three assertion in section 4 uses only
distinctness of the four projected lines at a small starting
parameter. The spectral comparison is unchanged. On the two null
lines x²+y² = 0, use note 115 section 2. The projection vectors
are single valued rational functions of the line parameter.
At a small base point the rows with reciprocal real multipliers
still have independent projected pairs. Thus the same unipotent
generators and determinant argument force a contradiction.
This proves the asserted transcendence, and in particular L is
transcendental over ℂ(x,y,w) by specializing at w = 0.

## 3. Slowly changing planes

Suppose the conclusion fails, taking δ = 1/j, K = j and H
tending to infinity. The zero shape launches stay eventually
by note 68. Take nonzero shape launches with |A₀| ≤ H^(−j).
As in note 137 section 1 pass to the sequence field, including
all entries of a,b. Let k be the field they generate over ℚ.
All nonzero elements of k with fixed algebraic numbers adjoined
have magnitude between H^(−o(1)) and H^o(1) eventually, as there.
The degree of λ over k is four, by specializing any lower degree
relation at late rational entries. The same argument gives degree
four for σ over k, by (1).

Write M = max(|u|,|w|). The state has size O(τ H^o(1)), and
M ≥ H^(−B). The common plane has zero graph, so the C² estimate
of note 146 gives

    A₀ = l(a)(u−σ w) + O(τ M H^o(1)).

Consequently |w| ≥ M H^(−o(1)) eventually and for Z = u/w we have

    Z−σ = O(τ H^o(1)),            height(Z) ≤ H^(2B).

As in note 146 section 2, for every fixed m

    Z = L_<m(x,y,w) + Oₘ(τᵐ H^o(1)).                               (2)

Indeed at every fixed truncation the state factors, all series
coefficients and division by the derivative l(a) add at most
H^o(1) to the multiplicative bounds. The derivative of the
truncated divided equation is l(a) + O(τ H^o(1)) throughout the
segment from the truncated solution to Z. The cost of division
by w is ≤ H^(B+o(1)), absorbed by starting at higher fixed order.

The scale τ and Z are algebraically independent over k. Here are
the details needed to apply note 137 section 4 with moving σ.
The scale is transcendental by first-term dominance. In a minimal
equation R(τ,Z) = 0 over k, after removing common powers of the
first variable, R(0,σ) would vanish by the lower bound on nonzero
elements. The multiplicity of σ is at most one quarter of the
Z degree by (1). Center the jets at this σ. Their entries remain
in k(λ), and after clearing denominators are polynomials of fixed
degree in the plane tuple with fixed algebraic coefficients. An
order j combination still has size ≤ H^o(1) τʲ up to a fixed
factor, by the displayed approximation for Z−σ. The basis of
monomials in the tuple, the nested spaces of constant algebraic
forms and the denominator estimate of note 137 therefore apply
with 2B as the height exponent. Their strict inequality uses only
2γ > 1. The same Subspace Theorem contradiction gives independence.

## 4. Passing the dimension bounds through specialization

Work over k and extend coefficients to k(λ) in the series. The
transcendence degree d of x,y,w,Z over k is at least two by
section 3 and the scale formula. The dimension obstruction of
note 146 section 4 still holds. To see this, use monomials of
d independent coordinates and impose the jet conditions over k.
Each rank over k(λ) costs at most four conditions over k. If
there is a nonzero combination over k, its coefficients are
rational sequences of height H^o(1). Thus the cost of clearing
their denominators is H^o(1) for fixed degrees. The upper bound
from (2) likewise gains at most H^o(1), and the strict exponent
comparison survives.

For clarity, the ranks used to get the opposite dimension bounds
can be checked after specializing at one sufficiently late rational
plane. Here is the justification for **all orders at once**.
In the polynomial ring in the eight plane entries over ℚ(λ)
take the ideal of polynomials vanishing eventually. This ideal
is finitely generated. One elementary proof orders monomials by
total degree then lexicographically. The leading exponent vectors
have finitely many minimal members in the coordinatewise order.
Indeed any infinite sequence of nonnegative integer vectors has
an infinite coordinatewise nondecreasing subsequence, by taking
one coordinate at a time. Pick a polynomial for each minimal
member. Cancelling successive leading terms by their multiples
terminates and generates the ideal. Thus at every sufficiently
late specialization **all** the vanishing polynomials vanish.

For d = 3 a nonzero relation cannot vanish identically after
substituting L. Otherwise clear denominators coefficientwise.
Choose a late plane as above, avoiding zeros of the finitely many
denominators in the relation itself and preserving a nonzero
coefficient. The recursion adds only powers of l(a) in denominators.
This gives an impossible polynomial identity in section 2. Thus
d = 3 and d = 4 are excluded as in note 146.

For d = 2 choose the two relations of note 146 section 5 over k.
The coordinate change in x,y may still be rational since there
are infinitely many rational directions. Choose a late specialization
as above preserving nonzero coefficients required for the two
specialized equations at w = 0 and the leading coefficient in
the monic change. Apply the determinant argument there at this
one rational plane. The resulting jet quotient dimensions are
O(m) for all orders m. Indeed the argument needs just the nonzero
polynomials at w = 0 and section 2, without requiring a sequence
on the specialized equations. At each order the rank of the
matrix of multiples of the relations truncated below degree m
can only decrease on this specialization. Every minor zero in
the field stays zero by the ideal argument. Hence the original
quotient dimensions are also O(m), contradicting the obstruction.
This proves the proposed result.

This extension still requires a plane of small coefficient height
and the degree condition. An arbitrary rational shape vector may
need large coefficients to describe a plane through it. There is
no uniform decision here for all shape positions and velocities.
