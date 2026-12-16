# 33. An invariant polynomial boundary has exceptional energy and spin

Here is a proposed obstruction to Leaf B in **two and three
dimensions**, for arbitrary fixed positive masses. Work in the
centre frame, away from collisions. Suppose a smooth hypersurface
patch lies in the zero set of a nonzero polynomial in the
relative positions and velocities. Suppose the Newtonian field
is tangent on the patch. Then on the patch

    H(E,L) = 0

for some nonzero polynomial H. Here E is energy and L comprises
all components of angular momentum. Finite products allow one
H for every such patch of a fixed algebraic boundary.
[Note 34](34-b-no-polynomial-region.md) uses this to exclude
a compact invariant semialgebraic region with interior.

The distinction from the assertion about first integrals matters.
If F vanishes on a moving boundary it may satisfy DF = kF with
k nonzero. It need not be kept on neighbouring motions. Section 5
handles this factor.

I read the abstract of [Julliard-Tosel, Bruns' Theorem: The Proof
and Some Generalizations](https://doi.org/10.1023/A:1008346516349),
not its proof. That theorem concerns algebraic first integrals.
Below I give a direct argument for the special first integrals
needed here. No claim of priority is intended. This is a hand
proof for review. The algebra of function fields and polynomials,
the mechanics and the reasoning on patches are by hand.
[b_free_flight](../b_free_flight.totum.py) checks scalar identities
in the argument. It does not check divisibility or the classification.

## 1. Coordinates and the field of coefficients

In each spatial coordinate take the three numbers √m_i times
the positions relative to the centre. They lie in the plane
perpendicular to (√m₁,√m₂,√m₃). Choose an orthonormal basis
of this plane. Write X for the resulting d by 2 matrix with
columns X₁,X₂ and V for its velocity. Here d = 2 or 3.
For a pair ij the difference functional comes from the vector

    e_i/√m_i − e_j/√m_j.

It belongs to the same plane. Normalize it and denote its two
coordinates by a_l, using l to index the three pairs. Any two
such unit vectors are independent and have nonzero dot product,
by the common mass index. Put

    x_l = X a_l,    v_l = V a_l,    Q_l = x_l·x_l,    r_l = √Q_l.

The physical distance is a fixed positive multiple of r_l.
With suitable positive constants c_l the equations in these
orthonormal coordinates are

    E = |V|²/2 − Σ c_l/r_l,          L = Σ_(j=1,2) X_j ∧ V_j,
    D = D₀ − Σ c_l (x_l·∂_(v_l))/r_l³,      D₀ = V·∂_X.

Here ∂_(v_l) means differentiating V in directions w a_lᵀ,
so its contraction with w gives that directional derivative.
The same convention holds for X. These formulas follow from
the quadratic kinetic energy, the gradient of the potential
and the bilinearity of the angular momentum in the mass
coordinates. A wedge is a signed area in the plane and can be
identified with a cross product in space.

Use B = ℝ(X) and K = B(r₁,r₂,r₃). Work with polynomials in
the entries of V over K. Each Q_l is irreducible over ℝ in
the position variables. In coordinates including x_l this
is a sum of d squares, with d ≥ 2. They are pairwise
nonassociate. Thus their square classes are independent,
by the parity of exponents of these prime polynomials.
The eight products of distinct r_l, including 1, give a
basis over B. The square roots can be flipped independently.
For the elementary field fact used here, induct on the number
of roots. If a new radicand has a square root in the previous
field, this element is an eigenvector of every preceding
sign flip with eigenvalue ±1. Expansion in the product basis
then leaves only one term, contradicting independence of the
square classes. This also works after adjoining free variables.
The positive real roots embed K in the field of analytic
germs with quotients on any open position patch off collision.
In particular a nonzero element of K cannot vanish on an open
set of positions.

## 2. First integrals polynomial in V over K

We first prove

    F ∈ K[V],   DF = 0    implies    F ∈ ℝ[E,L].                    (1)

Let W be the highest velocity part of degree m. Then D₀W = 0.
The free motion is X ↦ X+tV. Write

    Q_l(t) = |x_l+t v_l|².

Over K(V) these three quadratics in t have simple, mutually
disjoint roots in an algebraic closure for generic variables.
For simplicity use the nonzero Gram determinant of x_l,v_l.
For disjointness use that two independent pair coordinates can
be varied independently, so the resultant is not identically
zero. Their square classes in K(V)(t) are therefore independent
by root multiplicities. Evaluating along a free line, choosing
each root as r_l at t = 0, is legitimate in power series.
The equality W(X+tV,V) = W(X,V) forces every nonempty radical
part of W to vanish by the product basis over K(V)(t).
Indeed the right side belongs to this base field. Every
nonempty sector on the left is a rational coefficient times
a distinct nonconstant basis element. Its coefficient must
vanish identically in t and hence at zero.
The coefficients without roots are rational in X. They have
no denominator. Indeed, if an irreducible position polynomial
h occurs as a pole of order n > 0, write W = h^(−n)U with U
regular and nonzero modulo h. Multiplying D₀W by h^(n+1)
and reducing modulo h gives −n U D₀h, nonzero since V is
free and some partial of h is nonzero of lower degree.
Thus W is a polynomial in X,V.

At degree m−1 the integral equation reads

    D₀ F_(m−2) = Σ c_l x_l·∂_(v_l)W / r_l³,                       (2)

with absent parts zero. The operator D₀ preserves each radical
sector since D₀r_l = (x_l·v_l)/r_l. Hence we can take (2)
separately for each l. Differentiation of the free-line
identity for W gives

    ∂_(v_l)W(X+tV,V) = ∂_(v_l)W(X,V) − t ∂_(x_l)W(X,V).

The right side of (2) for this l, along the line, has a
t⁻¹ coefficient at infinity equal up to a nonzero factor to
v_l·∂_(x_l)W. Indeed its numerator has degree at most two
in t and the denominator has leading term ±|v_l|³ t³.
The left side is the t derivative of a Laurent series with
integer powers, so has zero t⁻¹ coefficient. For clarity
one can extend the constant field to include a square root
of v_l·v_l, expand r_l(t) as t times a power series in 1/t
with nonzero constant, and differentiate formally. The
rational coefficients along the line have Laurent expansions
too. There is no limit involving a real collision.

Consequently W is invariant under translations

    X ↦ X + V S,             S any symmetric 2 by 2 matrix.          (3)

Indeed the three directions S = a_l a_lᵀ span that space.
A quadratic form on the plane vanishing on three distinct
lines is zero. For generic V with independent columns the
linear map X ↦ L is onto. In space its image includes the
planes perpendicular to both columns, whose sum is all
of space. The kernel has dimension three in both cases and
is exactly the space of shifts in (3). Taking a linear right
inverse for L by solving a nonsingular minor gives

    W(X,V) = I(V,L)

with I polynomial in L and rational in V. This identity is
over the function field. All subsequent identities obtained
there hold on clearing denominators.

## 3. Why a radial velocity must be a removable singularity

Fix l and abbreviate x_l,v_l,r_l to x,v,r. Put P equal to
the gradient of I in the v_l direction **holding L fixed**.
The change in L for a variation x a_lᵀ of V vanishes since
x∧x = 0. Therefore x·P = x·∂_(v_l)W is polynomial in X,V.
Along the free flow P is constant.

Write the component of F_(m−2) in the r_l sector as R/r,
where R is polynomial in V with coefficients rational in X.
Equation (2) gives

    |x|² D₀R − (x·v) R = c_l x·P.                                  (4)

In fact R is polynomial in X as well. At a pole h other than
|x|² the argument for W works after multiplication by |x|².
At a pole of order n > 0 at h = |x|², the leading coefficient
in (4), after multiplication by h^n, is
−(2n+1)(x·v) times the nonzero leading part of R modulo h.
It cannot vanish. The right side has no pole, excluding this
case too.

Set a = |x|², b = x·v, c = |v|², p = x·P and q = v·P.
Write Δ = ac−b². Then

    Δ R = c_l (bp − aq).                                          (5)

Indeed D₀(a,b,c,p,q) = (2b,c,0,q,0), so Δ is constant and
a D₀(bp−aq) − b(bp−aq) = pΔ. This supplies one solution
of (4) in the rational function field. The difference from
any other solution, divided by r, is free-invariant in the
single radical sector. The free-line argument of section 2
works for rational functions as well. A nonzero rational
numerator along the line divided by √Q_l(t) cannot be constant,
since Q_l(t) has simple roots and is therefore nonsquare.

Apply (3) with a shift sending x to x+s v+t w where w is
the velocity in the perpendicular mass-plane direction.
This is possible by prescribing the first column of S in
the basis starting at a_l and making S symmetric. P is
unchanged. Now Δ is independent of s and quadratic in t
with nonzero leading coefficient |v|²|w|²−(v·w)². The
coefficient of s on the right of (5), divided by c_l, is

    c p − b q + t [c (w·P) − (v·w) q].

On the left it is Δ times a polynomial in t. A nonzero
multiple of that quadratic cannot have degree at most one.
Hence both displayed coefficients vanish. The vector
c P − q v is perpendicular to x,w and also v. These span
the physical space for generic data when d = 2 or 3.
Thus P is parallel to v. This is the only point here that
needs the upper dimension bound.

## 4. Recovering the classical integrals

At fixed L let G be the d by 2 matrix of derivatives of I
in the entries of V. For every pair axis a_l we have proved
G a_l is parallel to V a_l. Since V has rank two, take two
axes as a basis. Their two proportionality constants must
agree by also testing the third, which has both coordinates
nonzero in that basis. Hence G is a scalar multiple of V.
The gradient of every coefficient of I in powers of L is
radial in V.

Here is why no denominator in |V| remains. Take a part W_j
homogeneous of degree j in X. It too is free-invariant, by
separating degrees in X. If j > m then for s ≠ 0,

    W_j(X,V+sX) = W_j(−V/s,V+sX) = O(|s|^(m−j))

as |s| grows. A polynomial in s tending to zero vanishes,
so j ≤ m for every nonzero part. The corresponding coefficients
of L-degree j in I are homogeneous of degree m−j in V by
scaling X and V separately. A radial rational function with
this homogeneity is locally a constant times |V|^(m−j),
by differentiating on spheres and along radii on a small open
patch. For odd m−j a nonzero such rational function is impossible
by squaring and comparing the multiplicity of the irreducible
polynomial |V|². For even m−j the identity on the open patch
extends as a polynomial identity after clearing denominators.

We have proved that W is polynomial in |V|² and L. Replace
|V|² by 2E in this polynomial. It is then a first integral
with the same top velocity part. Subtract and induct on m,
including a constant at degree zero. This proves (1).

## 5. Removing a cofactor

Let F ∈ K[V] be nonconstant in V and satisfy DF = k F with
k ∈ K[V]. Comparing degrees gives k = k₁ + k₀ with k₁
linear homogeneous in V and k₀ in K. For the leading part W,

    D₀ W = k₁ W.

We need the following fact about **real** polynomials.

**Free factors.** Suppose P ∈ ℝ[X,V] is irreducible, depends
on V and satisfies D₀P = 0. Then P remains irreducible in K[V].

To prove it, first handle the cases where P divides |v_l|²
or the Gram determinant Δ_l = |x_l|² |v_l|² − (x_l·v_l)²
for some l. View these as quadratic forms in v_l, with the
positions in the coefficient field. Over K the first is positive definite of
rank d. The second is positive semidefinite of rank d−1,
as follows also by writing it as a sum of squared minors.
The field is orderable, for example by using the signs on
germs along successive generic coordinate directions. Equivalently
a proposed factorization specializes at generic real X with the
positive real roots and the same degrees. A real nonnegative
quadratic form of rank at least two cannot factor into linear
forms. In the planar rank-one case Δ_l is already the square
of the linear determinant over B. This proves the assertion
in these exceptional cases, by primitivity over ℝ[X].

Otherwise work in the function field
T = Frac(ℝ[X,V]/(P)). The base B embeds in T. If the square
classes of Q₁,Q₂,Q₃ are independent in T, tensoring T with K
over B gives a field by section 1. Hence K[V]/(P) is a
domain, since it embeds there by extending the injection
B[V]/(P) ↪ T in a basis of K. This proves irreducibility.

Suppose, to the contrary, that some nonempty product of the
Q_l is a square in T. The translation X ↦ X+tV preserves P
and has an inverse over ℝ(t), so the corresponding product
of Q_l(t) is a square in T(t). All quadratics involved have
two distinct finite roots in an algebraic closure, by the
exclusions above. Take one of the indices i and denote its
roots by t₁,t₂. Each must also be a root of another selected
quadratic, since a square has even root multiplicities.
A single selected index is thus impossible.

Here is the dimension count for both remaining possibilities.
Take x_i,v_i as the first pair of vector coordinates, and
x_j,v_j from any other pair as the second. They are related
to X,V by an invertible linear change. The third pair has
both coefficients nonzero in these coordinates. The total
transcendence degree of T over ℝ is 4d−1, since P is a single
irreducible equation. One may omit a variable on which P
depends and solve algebraically for it. Over the field of the
first pair and t₁,t₂, the remaining coordinates therefore
have transcendence degree **at least 2d−1**.

For each root t_b choose a different index from i sharing
that root, say l_b. The two chosen indices can be the same.
The two vectors

    x_(l₁) + t₁ v_(l₁),       x_(l₂) + t₂ v_(l₂)

are an invertible affine change of x_j,v_j over that first
field. The two coefficients of the second pair are nonzero,
and the determinant also has the factor t₂−t₁. Each vector
has sum of squares zero. This imposes a nonzero polynomial
equation on each separate set of d entries, even over an
extension containing complex numbers. Their combined
transcendence degree is at most 2d−2, a contradiction. This
proves the free-factor assertion.

**Apply the fact to W.** Multiply the eight conjugates of W
under the independent sign flips. The product N lies in B[V].
Since the flips commute with D₀, the logarithmic derivative
D₀N/N is polynomial in V over B. Factor N over ℝ[X,V] with
a rational position factor pulled out. Every irreducible
factor P of positive velocity degree must divide D₀P.
Indeed in the logarithmic derivative only its own summand,
with nonzero multiplicity, could have a pole along P. This
divisibility holds in ℝ[X,V] since clearing a denominator
in X cannot supply a factor P. Now D₀ reduces degree in X,
so D₀P = 0.

The free factors remain irreducible over K and W divides N
there. Unique factorization in K[V] gives W = g I₀ with
g ∈ K nonzero and I₀ a product of free factors. Hence
k₁ = D₀g/g. For U = F/g we get DU = k₀ U, since g depends
only on the position variables. Reversal V ↦ −V anticommutes
with D, so D(U(X,−V)) = −k₀ U(X,−V). By (1),

    U(X,V) U(X,−V) = H(E,L)                                      (6)

for a real polynomial H. This polynomial is nonzero because
the product is nonzero. The identity holds in K[V].

## 6. From a moving patch to a polynomial in E,L

Take a nonzero polynomial h(X,V) vanishing on a smooth
hypersurface patch tangent to the Newtonian field. It suffices
first to work on parts where the patch can be written as a
graph in one velocity entry. These parts are dense. Otherwise
on an open subpatch the normal would have no velocity component.
Solving for one position entry there, its derivatives in all
velocities would vanish. The patch would contain an open range
of velocities at each of its positions, impossible since tangency
requires V to be tangent to a proper position hypersurface.

Factor h over K[V], ignoring multiplicities since only the
zero set matters. On a graph patch, the coordinates X and
the remaining velocity entries vary in an open set. We can
therefore avoid any finite set of nonzero coefficient denominators
and zeros depending only on X by restricting to a dense open
part. Some irreducible factor F vanishes on an open subpatch,
since finitely many relatively closed zero sets cover it. The
union of such open subpatches is dense by the same argument in
every open subset. Tangency implies DF = 0 there as well.

In fact F divides DF in K[V]. The factor F must involve the
solved velocity entry, since all other coordinates vary freely.
If there were no divisibility, the two polynomials in that one
entry would be coprime over the field of rational functions in
the remaining entries over K, by primitivity. A polynomial
Bézout identity would give 1 = 0 on the subpatch after avoiding
its denominators. Nonzero polynomials in the free entries over
K cannot vanish on an open set there by section 1.

Apply (6) for every factor with that divisibility and multiply
the resulting finitely many H. This gives one nonzero polynomial
in the classical integrals which vanishes on the dense subpatches,
hence by continuity on the whole patch. The same product works
for every such patch in h = 0. If no such factor exists, there
are no such patches and one may take H = 1.

This is a restriction on hypersurfaces. It says nothing by
itself about algebraic subvarieties of higher codimension or
about nonalgebraic boundaries.
