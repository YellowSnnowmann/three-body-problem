# 155. Three restrictions within a prescribed family of shapes

Fix the three unequal masses, scaling and floor of
[note 153](153-b-spatial-dimension.md). Suppose for example
we vary just the two horizontal velocities and the vertical
displacement, besides C,P. On the shrinking grid with N choices
per coordinate the proposed bound here is **O(N²)** possible
exceptions among the N⁵ launches. This already counts the N²
common motions if zero is a grid value. It does not follow
from the dimension-five bound in the eight ambient coordinates.

Here the third variation can be any direction independent of
the first two. The family can curve and change with the height.
I read notes [138](138-b-euler-refinement.md),
[146](146-b-euler-full-table.md), [147](147-b-euler-planes.md),
[148](148-b-euler-split.md), [152](152-b-planar-dimension.md),
153 and [154](154-b-individual-directions.md). I use the formal
algebra results cited in note 152. There are no new outside
sources. [Python](../b_euler_frame.py) and the
[tests](../../tests/test_b_euler_frame.py) concern the linear
rank conditions at zero. [The generator](../b_euler_reduced.py)
takes the actual shape entries. All coverage arguments and joins
to the finite refinement are by hand.

## 1. Parameters

Use 3 ≤ m ≤ 6 rational shape parameters s and set

    (x,y,p,q,z,k) = Φ(C,P,s),      Φ(C,P,0) = 0.

Use rational functions of fixed bounded degree with rational
coefficients, each displayed denominator nonzero at zero.
Require the following two tests.

1. The shape derivative in s at C=P=0, s=0 projects onto
   the two-dimensional V₊ of note 148.
2. The derivative in s at s=0 has rank m over ℚ(C,P).

For the first test use just the horizontal entries of the columns.
The rows at the two real exponents ±λ span the dual of V₊,
extended by zero on its complement. Thus a pair of columns must
give a nonzero determinant under those rows. Equivalently the
ratio in note 147 must have a nonzero odd part for some pair,
since the rows are interchanged by λ ↦ −λ. This gives the
[frame test](../b_euler_frame.py) when checking both ranks at
the origin. For a nonlinear map the second test also allows
rank loss there. For example take

    Φ = (0,0,s₁,s₂,C s₃,P s₃).

The rank of its three columns is only two at the origin but
is three over the common function field.

Fix α > 0. Use heights at most Q and absolute values at most
Q^(−α) on C,P,s. Use [refine_rows](../b_euler_refine.py)
on the generated launch with the square of the bit length of Q
as precision.

For fixed Φ, on all sufficiently large Q, each m of the m+2
parameters satisfy a fixed nonzero integer polynomial in those
m entries at **every unresolved or STAY point**. Thus the bound
on dimension is m−1. There is also a uniform version. For some
δ > 0 and integer D, allow all the coefficients defining Φ to
have heights at most Q^δ. For each such map and Q we can use
polynomials of degrees at most D, simultaneously on the whole
set of parameters at that Q. The lower threshold on Q is
uniform. The grid bound is O(N^(m−1)) for each map, by note 152
section 6, even on separate lists of at most N choices per entry.

In particular for m = 3, outside a curve of bounded degree in
the common plane there are at most D³ possible shape parameter
triples for each C,P. Indeed take the three polynomials on C,P
and one shape parameter. Exclude the zeros of one nonzero
coefficient in C,P from each. Each remaining univariate equation
has at most D roots. The curve can depend on the map and Q in
the uniform version. No bound on D is evaluated here.

## 2. The dimension argument within one family

First take fixed Φ. Write n = m+2. Pull the graph equation W
of note 153 back to the n parameters. Permute the shapes to
use the first two columns for test 1, the first having nonzero
growing entry. Solve for s₁ formally. Note 152 section 1 works
with the other n−1 variables as the formal variables. Indeed
substitute the rational functions in the estimates of note 153.
All denominators are units and the size remains O(Q^(−α)).
The input polynomial lower bound now follows just by clearing
the n rational denominators. One may pass from the estimate
on W to that on s₁ minus its implicit series by multiplying
by a formal unit and truncating to the same order.

Take one relation on all n variables. It stays nonzero on the
formal graph. The first homogeneous shape part argument of
note 152 section 2 applies verbatim, since test 1 ensures
an independent projected pair, giving a transcendental ratio
of the linear row by note 148. Obtain relations on each n−1
variables by the order count there. Every field solution has
transcendence degree at most n−2 = m over the coefficient field.

Suppose there is a common irreducible formal factor f after
graph substitution. Put

    s₁ = u,      s₂ = w,       s_(i+2) = aᵢ u + bᵢ w + tᵢ,
    1 ≤ i ≤ m−2.

Choose the 2(m−2) constants algebraically independent over the
algebraic numbers. The projected determinant and growing entry
stay nonzero at zero, since setting the constants to zero works.
At t = 0 solve for u = w L(C,P,w). The two shape derivatives of
the map on this plane at zero shape depend rationally on C,P.
After changing to the coordinates of note 154 the two projections
remain independent along every algebraic arc through zero by the
determinant at zero. Thus L(C,P,0) is transcendental on each
nonconstant such arc by note 148.

It follows that f at t = 0 is w to a positive power times a unit.
Indeed otherwise reduce by a factor other than w, taking C for
the factor if the restriction is zero. Adjoining the m−2 values
aᵢ recovers all bᵢ from the parameters since w is nonzero in the
resulting fraction field. The remaining transcendence degree is
at most

    m + (m−2) − 2(m−2) = 2.

Thus C,P,w,u/w have transcendence degree at most two over ℂ.
The contradiction in note 152 section 3 applies. Its two
polynomial relations would have finite colength modulo w,
yet both would be divisible by the same nonunit modulo w.

Now use preparation and the substitution t = h ξ from
note 152 section 4. Indeed C,P,t are m independent variables
modulo f and u,w must be algebraic over their function field
over ℂ. Choose **one** nonzero constant vector ξ avoiding
identically zero specialization of their two polynomial
equations. The resulting Puiseux solution has s tending to zero,
with all coefficients algebraic over ℂ(C,P). It is nonzero
since t = h ξ. By test 2 its leading vector maps to a nonzero
shape vector, even if the derivative at the origin alone would
kill it. The change to note 154 coordinates is also invertible
over this field. This gives a nonzero shape arc of the kind
excluded by note 154 section 5.

Thus we have two coprime series as in note 152 section 5.
The resultant now gives quotient dimension O(j^(n−3)) modulo
order j. The finite linear argument gives relations in each
n−2 entries, as required.

## 3. Uniformity for moving coefficients

Suppose the uniform degree assertion fails. For δ = 1/i and
D = i choose failures with Q tending to infinity. All coefficient
heights are Q^o(1). This guarantees the launches are eventually
defined and pass the geometry tests. A nonzero rational constant
term of a denominator has magnitude at least Q^(−o(1)) while
all the other terms together cost O(Q^(−α+o(1))). The actual
normalized states have size O(Q^(−α+o(1))).

Form the field k of rational functions of these coefficient
sequences up to eventual equality. First take a subsequence
on which each polynomial over the algebraic numbers either
vanishes eventually or is eventually nonzero, by a countable
diagonal choice as in note 146. Thus k is a field and every
nonzero element has height Q^o(1) on evaluation. A fixed
algebraic number basis over ℚ remains independent over k
since its putative relation evaluates with rational coefficients.
In particular adjoining λ gives degree four. Every fixed
element of k(λ) has size at most Q^o(1) on evaluation, including
inverses of nonzero elements. The two rank tests hold over
these fields since they involve only finitely many coefficient
identities and nonvanishings.

Run section 2 with k in place of ℚ. To use complex series,
embed k in ℂ compatibly with the algebraic constants. Choose
independent complex values for a transcendence basis and
extend over the finite algebraic part, fixing the algebraic
numbers in the compositum. The extra plane constants can still
be chosen independent over this countable field. The same
transcendence degree subtraction works over k. Every finite
matrix rank determining a quotient dimension is unchanged
under this embedding and extension to ℂ.

Here is why each new polynomial relation found over k holds on
the **entire** set at the corresponding Q. Use degree l and
jet order j with α j > n l in note 152 section 1. All
coefficients in the finite formal identities have size Q^o(1).
For an unresolved or STAY launch, the truncation of W below
order j in the physical chart costs O(Q^(−α j+o(1))) by
note 153 and the precision choice. Substitution of Φ to this
order has the same error. For instance the geometric series
remainder of an inverse denominator uses a ratio bounded by
O(Q^(−α+o(1))). Multiplication by the truncated inverse unit
relating W to the implicit equation preserves this bound.
The same holds when evaluating the finite identities modulo
the previous relations, already exactly zero by induction.

The new polynomial thus has size O(Q^(−α j+o(1))). If nonzero,
its magnitude is at least Q^(−n l−o(1)) by clearing the rational
parameter denominators and finitely many coefficient denominators.
All estimates are uniform over the parameter choices at that
index. Thus it vanishes on the whole required set for all late
indices. At least one coefficient remains nonzero, and clearing
its and the other denominators gives an integer equation.
The finitely many final degrees are fixed along the subsequence,
contradicting failure for D = i.

This argument gives no list of particular late exceptions.
In particular it does not rule out further rational STAY points
among them, even with three shape parameters.
