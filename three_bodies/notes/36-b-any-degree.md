# 36. At any fixed degree, only an algebraic exception can have a trap

Here is a proposed theorem about **individual starts**, including
ones on which the energy and all angular momenta are specified
exactly. Fix any three positive masses and dimension d = 2 or 3.
Work in the centre frame. Fix any integer b ≥ 1.

There is a nonzero polynomial P_b in relative positions and
velocities such that the following implication holds.

* Suppose a start belongs to a forward invariant set J with
  compact collision-free closure. Suppose membership in J can
  be written using finitely many polynomial sign tests of degree
  at most b, combined by any Boolean formula.
* Then P_b vanishes at the start.

The coefficients, number of tests, compact bound and distance
floor can all depend on the start. The polynomial P_b is the
same for all these choices. No interior assumption is imposed
on J. It even suffices to describe J on the start's own level
of energy and spin. These equalities do not count toward b.

In fact, except for **finitely many values of E|L|²** at each
degree, every such J lies in a single set of codimension at least
two on its energy and spin level. Section 5 explains this sharper
form. Section 6 gives a finite procedure for algebraic masses.
We have not run it to compute the exceptional values.

Consequently almost every real start has **no** such semialgebraic
trap at any degree. For rational starts a different consequence
is valid. On a regular grid with N choices per coordinate, at
most O_b(N^(4d−1)) points can admit such a trap of degree ≤ b.
This applies also to a grid inside an open negative-energy box.
A countable union of algebraic exceptions could still contain
every rational point. The proof gives no upper bound on the
degree needed for an individual start.

This hand proof depends on [note 33](33-b-algebraic-boundaries.md)
and [note 34](34-b-no-polynomial-region.md).
[b_orbit_identities](../b_orbit_identities.totum.py) checks the
scalar scaling identity. The joins are by reading, including
the function field argument, regular level
volume and topology. For the two semialgebraic facts I read
the theorem statements in the indexed excerpts of Michel Coste's
[notes on real algebraic sets, Theorem 1.3](https://perso.univ-rennes1.fr/michel.coste/polyens/RASroot.pdf#page=6)
and [An Introduction to Semialgebraic Geometry, Theorem 4.8](https://perso.univ-rennes1.fr/michel.coste/polyens/SAG.pdf#page=67).
I also read the [excerpt on the decision algorithm](https://perso.univ-rennes1.fr/michel.coste/polyens/SAG.pdf#page=40)
in the latter. I use the statements without having checked their proofs.
The computation in [note 35](35-b-orbit-jets.md) is separate.
It tests named points directly in a smaller degree range.

## 1. The equations that hold on a trajectory

Write Ω for collision-free phase space, n = 4d for its dimension,
A = (E,L) and k = 1 + d(d−1)/2. A is smooth and semialgebraic
on Ω. It has open image locally at some points, by note 34
section 2. Thus a nonzero polynomial in A is a nonzero element
of the field K(V) of note 33. The zero set of any nonzero
element of K[V], away from coefficient poles, is contained in
a proper polynomial zero set by multiplying its radical conjugates
and clearing denominators. Exceptional denominators themselves
can be included by the same operation.

First observe that every **rational** first integral in K(V)
belongs to ℝ(E,L). In lowest terms write it as F/G in K[V],
with F and G nonzero. Then DF = cF and DG = cG for the same
polynomial c by coprimality. By section 5 of note 33 we can
choose g in K so U = G/g satisfies DU = c₀ U for c₀ in K.
For G independent of V just take g = G. The same relation
holds for W = F/g. Multiplying both U and W by U(X,−V)
gives polynomial first integrals in K[V], hence polynomials in
A by note 33. Their quotient gives the assertion.

List the monomials of degree ≤ b as a row M. Form the matrix

    M, DM, D²M, …

of successive rows over K(V). Let q be its rank. The first
q rows are independent, since as soon as a row belongs to the
span of its predecessors, that span is stable under D by the
product rule. Choose q pivot columns there. Multiply the first
q rows on the left by the inverse of their pivot block. The
resulting matrix B has an identity block in those columns.
Every row of DB lies in the same row space, yet vanishes in
the pivot columns. Thus DB = 0. By the rational first integral
result **every entry of B is a rational function of A**.

Discard levels at which a denominator in these functions vanishes.
At every point of a remaining level, all derivative rows are
linear combinations of B with coefficients their own pivot
entries. These are field identities with no pole on the level,
even where the original pivot block becomes singular.

For a state z let I_b(z) be the kernel of all the rows evaluated
at z. It consists exactly of the polynomials of degree ≤ b
vanishing on the trajectory through z. Indeed the equations
are analytic on Ω and the rows are successive time derivatives.
Analytic continuation along the trajectory gives the assertion
on its connected time interval. In particular this kernel is
constant along each trajectory.

At every point where the evaluated rank is q, the kernel equals
that of B(A). Every member then vanishes on the **entire level**
since even the order-zero row at each point belongs to the span
of that same B. This conclusion holds simultaneously for every
choice of real coefficients of the tested polynomials.

## 2. Where can rank drop?

Let Z be the set in Ω where the rank of all the rows is less
than q. It is invariant under the local flow in both directions.
It lies in a proper algebraic zero set h = 0 by the nonzero
pivot minor and the norm argument above. It is also semialgebraic.
Indeed the q-rowed minors, of all orders of differentiation,
are polynomials in X,V and the three inverse radii. This follows
by differentiation of 1/r_l. Their simultaneous vanishing is
given by finitely many of them by the Hilbert basis theorem in
these finitely many variables. Substituting the positive inverse
radii gives semialgebraic conditions, for example by clearing
denominators and successively testing signs before squaring.

Partition Z into finitely many smooth semialgebraic submanifolds
by the cell decomposition theorem cited above. None has dimension
n. Each part of dimension n−1 is tangent to the field everywhere.
At a transverse point, flowing a patch for short times in both
directions would give an open set in Z by the inverse function
theorem. By note 33 section 6 all these parts lie over the zeros
of a single nonzero polynomial in A.

Now discard those levels. Also discard the critical values of
A on Ω, of its restriction to each remaining part, and of its
restriction to the locus with rank X = 1. This last locus is
a smooth semialgebraic submanifold of codimension d−1. In a
chart with one nonzero column the other is a scalar multiple
of it. Rank zero is impossible in Ω. By the
semialgebraic Sard theorem cited above these critical values
form a semialgebraic set of dimension less than k. No properness
of the map is needed. For a part of dimension less than k the
whole image is critical. For one of dimension j ≥ k, each
nonempty regular fibre has dimension j−k, hence codimension
n−j in the ambient regular level.

Such a set of critical values
is contained in the zeros of a nonzero polynomial. Indeed in a
finite sign description, away from the zeros of all its nontrivial
tests membership would be open.

Thus all levels discarded so far lie in one proper polynomial
zero set in the space of A. On any remaining nonempty level
N the following hold.

* N is a smooth manifold of dimension n−k.
* Z intersects N in a finite union of smooth submanifolds of
  codimension at least two in N, by the regular level theorem.
* The locus with rank X = 1 has empty relative interior in N.
* At any z in N outside Z, all degree ≤ b equations along the
  trajectory are equations on N.

## 3. The boundary on a regular level

Suppose z is on one of these levels, is outside Z and belongs
to a safe forward invariant J as in the statement. All closures
and interiors in this section are relative to N. Let

    C = closure(interior(J ∩ N)).

At every y in (J ∩ N) outside Z, for sufficiently small positive
times the trajectory is in the interior of J ∩ N. In fact each
polynomial test with all trajectory derivatives zero at y,
including its value, belongs to I_b(y) and therefore vanishes
on N by section 1. Every other test has a first nonzero Taylor
coefficient and so is nonzero for all sufficiently small positive
times, even if it vanishes at y. There are only finitely many tests. At such a
time the signs are locally constant on N and forward invariance
gives membership. In particular z belongs to C.

C is compact by safety and continuity of A away from collision.
As in note 34 it is forward invariant. The flow on N preserves
a smooth strictly positive volume density. In submersion coordinates
(a,y) with a = A, write ambient volume as ρ(a,y) da dy. On N
use ρ(a,y) dy. This agrees on overlaps by the block triangular
Jacobian, since the a coordinates are unchanged. The same
Jacobian argument gives invariance from ambient volume preservation.
Compact subsets have finite volume. Hence the equal-volume
argument of note 34 gives Φ_t(C) = C and an invariant boundary.

That boundary must be contained in Z. Indeed from any point of
the boundary outside Z, follow the trajectory for a sufficiently
small positive time avoiding all isolated zeros of the finitely
many tests that do not vanish throughout N. The point stays on
the boundary. All tests at that time have locally constant signs
on N, by the same Taylor argument. A neighbourhood is then either contained in J ∩ N
or disjoint from it, both impossible on the boundary of C.

## 4. Reaching the contradiction

Since z belongs to C outside Z, it is interior to C. Choose
a nearby interior point outside Z with X of rank two, possible
by section 2. From it, note 34 section 3 gives a path on N to
a state outside C, by making a distance
smaller than the positive floor on C. This path can avoid Z
entirely, keeping its beginning and allowing a small change of
its endpoint in the open exterior.

For detail, in a convex coordinate ball of dimension m = n−k,
from any point outside Z the union of rays through the forbidden
pieces has measure zero. It is covered by countably many smooth
images of patches of dimension at most m−2 times one ray
parameter. On compact coordinate boxes these maps are Lipschitz,
and subdivision into cubes of side δ bounds the image volume
by O(δ) or less. So any two allowed points in the ball can
be joined by two segments via a point outside both unions of
rays. Cover the compact path by a finite chain of such balls,
choosing allowed points in consecutive overlaps and in the
open exterior at the end. This gives the required path.

It starts in C and misses the entire boundary of C, yet ends
outside. This contradiction proves the assertion. Take P_b
to be a product covering Z and the discarded levels pulled back
by A using the norm argument. All factors
are nonzero. For the grid estimate, a polynomial of total degree
r in n variables has at most r N^(n−1) zeros on the grid.
Induct on n by viewing it as a polynomial of degree j in the
last coordinate. The leading coefficient has degree at most
r−j and each nonexceptional line contributes at most j zeros.
For the real assertion, take the countable union over b of
the measure-zero polynomial zero sets.

## 5. Reduction to finitely many exceptional scalar values

Write H(E,L) for the nonzero polynomial covering the discarded
levels of section 2. Choose one fixed nonzero vector u (a scalar
in the plane) such that H(·,u) is a nonzero univariate polynomial.
This is possible by choosing u where one nonzero coefficient
does not vanish. Put

    F_b = {0} ∪ { e |u|² : H(e,u) = 0 }.

This is a finite set. Take a nonempty level with E|L|² outside
F_b. Apply an orthogonal transformation R and a scaling s > 0
as in note 34 section 4,

    (X,V) ↦ (s² R X, R V / s),    s = |u| / |L|.

In space take a rotation sending L to the direction of u.
In the plane use a reflection if the signs differ. This takes
the level diffeomorphically to the level (E|L|²/|u|², u), which
was not discarded. It preserves safety and forward invariance
and leaves the degree of polynomial tests unchanged. Moreover
it preserves the rank in section 1. Indeed it acts invertibly
on monomials through degree b and merely rescales the time
parameter by a positive constant.

It follows that the original level is smooth, that Z meets it
in codimension at least two, and that every safe invariant J
described on that level at degree b lies entirely in Z. In
particular **outside a countable set of scalar values**, no
safe semialgebraic invariant set at any degree has relative
interior on that level. Even the union over all degrees, all
coefficients and all formulas has zero volume there, since at
each degree it is covered by a fixed finite union of lower
dimensional submanifolds.

## 6. A finite calculation in principle

Suppose the masses are real algebraic. The following procedure
does not require finding the polynomial H of section 5 from the
proof of note 33. It may be very expensive. It uses the decision
and sample point algorithm for first-order real formulas cited
above. All the following tests are on finite expressions.

**Stop the derivative list.** Use the polynomial ring over the
real algebraic numbers in X,V and three extra variables w_l for
1/r_l. The derivative is polynomial since

    D w_l = −(x_l·v_l) w_l³.

Accumulate the successive rows in section 1 as generators of a
submodule of a free module over this polynomial ring. The chain
stabilizes by Noetherianity. For clarity, the latter follows
from the Hilbert basis theorem by projecting a submodule onto
its first coordinate, lifting generators of the resulting ideal,
and inducting on the rank for the kernel. The union of the chain
therefore has finitely many generators in some finite stage.

Search for a row which is a polynomial linear combination of
its predecessors. Search over both the index and the coefficient
degree bound in order of increasing sum. Each attempt is a finite
linear system on coefficients. Once found, the product rule shows
that all later rows lie in that same submodule. Substitution of
the actual inverse radii is now valid at **every** point of Ω.
The resulting finite matrix T gives the exact kernel of section 1.
Compute q as the maximum rank attained on Ω by testing minors
for nonvanishing there. This equals the field rank, since a
nonzero minor cannot vanish on an open set.

**Detect bad levels.** For a nonempty level N require all of
the following.

1. The differential of A has rank k everywhere on N.
2. The rank-one X locus has empty relative interior on N.
3. Z on N has dimension at most n−k−2.
4. For all z,y on N with rank T(z) = q, the monomial row M(y)
   lies in the span of the rows of T(z).

Each condition is first order. Relative interior uses balls,
and Z is given by minors. In condition 3 one can test that no
coordinate projection of Z on N onto n−k−1 axes contains an open
ball. Indeed on a smooth piece of dimension at least n−k−1
some such projection is a submersion at a point. Smaller pieces
have null images by the cube estimate of section 4. The finite
partition used here exists by cell decomposition.

The proof in sections 3 and 4 works whenever these conditions
hold. They hold on all nonempty levels outside the discarded
ones of section 2. All four are preserved by the transformations
in section 5, including condition 4 by the kernel description.
Thus the scalar values E|L|² of failing levels form a finite
set. To obtain a finite cover by real algebraic numbers, search
in increasing degree for a monic univariate polynomial vanishing
at every such value. This is a first-order question on its
coefficients, using a universal test over levels. Termination
follows from finiteness. Take a real algebraic sample solution
and isolate the real roots. One can discard extraneous roots by
testing for a failing level over each. This computes exceptions
to the four conditions. A failure of a condition does not prove
a safe set exists.

**Check a proposed set.** One can also decide, for given
algebraic data, whether a trap exists with fixed bounds on
*both* the number of tests and their degree. Quantify over all
their real coefficients, and enumerate Boolean functions of the
signs. Require initial membership, a finite common size bound,
a positive distance floor and a velocity bound on the set.
Use any required stricter floor such as 1/1000. Test membership
on the given level. To test forward invariance, at every state
on the level require

* if inside, the positive-time germ is inside,
* if outside, the negative-time germ is outside.

The sign in either germ follows from the first nonzero derivative
in T applied to the coefficient vector, with odd orders negated
for negative times. If all vanish the sign is zero. These
conditions are necessary by uniqueness of the flow. They suffice,
since if a trajectory from inside ever goes outside, at the
infimum of outside times an inside point contradicts the first
condition and an outside point contradicts the second. Safety
then gives all forward times by continuation. This covers open
and closed tests alike. The velocity bound loses nothing when
the energy is fixed and distances are bounded below.

This excludes a whole class of proofs, without resolving the
orbit question. Even a compact invariant torus through an exact
start need not be semialgebraic. A polynomial test used only at
turns does not give polynomial tests on the states swept out
between turns.
