# 120. Can a polynomial wall exist on a single planar level?

Here is a proposed proof that the answer is no for nonzero
energy. It concerns the plane, arbitrary positive masses, and
**both energy and angular momentum fixed**, including zero
angular momentum. It would remove the possible exceptional
walls of [note 112](112-b-level-divisors.md) in the plane.

More precisely, on the complex level with the three distances
adjoined there is no invariant algebraic hypersurface projecting
dominantly to positions. In particular on a regular real planar
level with E < 0 there is no forward invariant semialgebraic
set with relative interior and compact collision-free closure.
For an orbit satisfying the density conclusion of
[note 46](46-b-orbit-closure.md), even relative interior need
not be assumed. This restricts possible proofs of STAY. It
does not imply departure or a hit.

I read [notes 33](33-b-algebraic-boundaries.md),
[34](34-b-no-polynomial-region.md), 46,
[111](111-b-level-drift.md) and 112. I use the statement of
[Stacks, Lemma 15.123.2](https://stacks.math.columbia.edu/tag/0FJH)
on regular local rings, and the statement of
[Lebl, Weierstrass Preparation Theorem](https://math.libretexts.org/Bookshelves/Analysis/Tasty_Bits_of_Several_Complex_Variables_%28Lebl%29/06%3A_Complex_Analytic_Varieties/6.02%3A_Weierstrass_Preparation_and_Division_Theorems).
I read the statements without checking their proofs. The
algebraic geometry, limits, dimension counts, complex loops
and the joins to the dynamics are by hand. Scalar identities
are checked in [b_free_flight](../b_free_flight.totum.py) and
[b_level_walls](../b_level_walls.totum.py).

## 1. A degeneration with positions large

Use the orthonormal mass coordinates of note 33. Thus X,V
are two by two matrices. Squares and dot products are
bilinear. Write B(X,V) for the sum of the wedges of matching
columns. The three unit mass directions e have any two
independent and nonorthogonal. With positive constants cₑ,

    rₑ² = (Xe)²,      U(X) = Σ cₑ/rₑ,      F(X) = −Σ cₑ Xe eᵀ/rₑ³,
    V²/2 = E + U(X),                     B(X,V) = L.

Require all distances nonzero. Let Z be a putative irreducible
invariant hypersurface dominating positions. It has dimension
five since over general positions the velocity fibre of the
level is a quadric surface. Use a parameter t and integers
a > 0, b ≥ 0 to be chosen. Put

    X = t^(−a) y,    V = t^(−b) w,     ε = t^(a+2b).

Use distances scaled as positions. With physical time equal
to t^(b−a) times the new time the equations become

    y′ = w,        w′ = ε F(y),
    w²/2 = t^(2b) E + ε U(y),          B(y,w) = t^(a+b) L.          (1)

Take the algebraic closure of the scaled family of Z for
t ≠ 0 in (1). We mean Zariski closure, retaining the distance
coordinates. At t = 0 work with w ≠ 0, nonzero distances and
for now y² ≠ 0. The ambient family is smooth here since
the two constraints have independent differentials in y,w.
The family of Z is locally a single reduced equation by the
regular local ring result cited above. It has codimension
one because away from zero the scaling is invertible. Its
equation is not divisible by t. Thus wherever the limit is
present its support is a hypersurface in the free level

    w²/2 = E₀,      B(y,w) = 0,       E₀ = E if b = 0, else 0.       (2)

Multiplicity in this limit is allowed. Denote its support by H.
All its points are local limits from t ≠ 0, as one sees by
restricting the equation to a transverse disc and following
its zeros.

## 2. Ensuring the limit is present

We can choose a,b so H is nonempty. In the case b > 0
we can arrange a point there with w of rank two and every
(we)² nonzero. Here are details to handle the possibility
that all solutions on a typical large-position fibre have
unbounded complex velocity.

Take y generic and set X = y/u for a variable u, choosing
the distance sheet on the position base of Z. Work over
a countable algebraically closed field of definition for
all the fixed data, and choose generic complex constants
algebraically independent over this field. The four entries
of X are still algebraically independent. The position cover
is irreducible by the independent distance square classes
in note 111. Over this generic position the velocity on Z
has transcendence degree one. Impose one generic linear
equation

    g(V) = z

with constant coefficients of g and constant z generic
also over y. Indeed a generic linear combination of the
velocity entries is transcendental over the position field
with the coefficients adjoined. This follows by varying the
independent coefficients, or by differentiating in a curve
parameter in characteristic zero. One can therefore identify
this value with z, and the four entries are algebraic over
the field with z adjoined. Extending the position field to
include u and y before the slice is harmless since u is
a new independent variable over X.

These entries are algebraic functions of u. On a punctured
disc remove all other zeros of leading coefficients and
discriminants of their minimal polynomials. One common
substitution u = tᵃ kills the finite permutation of their
branches. Take a compatible branch, for example by using
a primitive element and expressing all entries in it.
The roots grow at most as an inverse power by the polynomial
root bound, hence are meromorphic at zero. Choose b the
maximum pole order or zero, whichever is larger. Then w has
a nonzero limit by (1) if bounded and by construction otherwise.

If b > 0, the limiting w has w² = 0, B(y,w) = 0 and g(w) = 0.
In the projective plane B(y,w) = 0 the null equation cuts
a smooth conic for generic y. Indeed the normal Jy has
nonzero square, where J rotates each column by a quarter turn.
The bad directions det w = 0 or (we)² = 0 on it are finite.
To check properness, on the full projective null quadric
each of these equations cuts at most a curve. For example
columns (1,0),(0,i) have nonzero determinant, and one can
make the first column correspond to any specified e by a
mass basis change. A generic hyperplane B(y,w) = 0 contains
none of the finitely many curve components. The independent
g avoids the resulting finite set. This proves the assertion.

## 3. Any limiting wall depends only on velocity

For **every** choice of a,b, no component of H dominates
the velocity quadric in (2). For generic w, the positions
before adjoining distances range over the three-space
B(y,w) = 0. A dominating component would have a surface
in this space, with a finite choice of distance sheets.

Consider at such a point the free line y+s w and its
three squared distances Qₑ(s) = ((y+s w)e)². For now
w is generic, so has rank two and each (we)² is nonzero.
On a general point of that surface the three square classes
of Qₑ(s) in ℂ(s) are **distinct**, allowing one trivial class.

Here is the verification. Two repeated-root quadratics
would give ye parallel to we for the two corresponding
mass directions. Express positions and velocities using
these two directions as the columns. The mass metric now
has matrix with entries A,D on the diagonal and C ≠ 0
off diagonal, by nonorthogonality. The spin equation forces
the two proportionality factors equal by rank two. This
gives only a line of positions.

Two simple-root quadratics in the same class must have
the same unordered pair of roots. Use null coordinates
(x₁+i x₂,x₁−i x₂) in physical space, so the square is
the product. Let the two velocity columns be (z,w₁),(h,k).
The corresponding positions are either

    (s z,t₁ w₁), (s h,t₁ k)      or      (s z,t₁ w₁), (t₁ h,s k).

In the first case spin zero gives (s−t₁) w² = 0.
If w² = 0 then y² = s t₁ w² = 0, excluded in our chart.
In the second case it gives

    (s−t₁)(A z w₁−D h k) = 0.

The second factor is generically nonzero on either velocity
quadric. The quadratic is not proportional to the kinetic
form, which has the nonzero mixed coefficient C. Again only
the line y proportional to w remains. This proves the claim.

Now continue the scaled flow from that general point around
a large circle in complex time enclosing all roots, using
a path out to the circle and back. The path can avoid the
roots. At t = 0 the circle returns all distance sheets.
For t near zero the time loop is a holomorphic map locally,
by analytic dependence along a compact path. The first
changes in w and in y are respectively

    ε ∮ F(y+s w) ds,        −ε ∮ s F(y+s w) ds

up to O(ε²), by integrating w and the intercept y(s)−s w(s).
The stem cancels. The first integral is zero and the second,
apart from a nonzero common factor, is the sum of the three
vectors

    cₑ we eᵀ / ((we)²)^(3/2)

with signs determined by the continued roots. This follows
by expanding at infinity. One may precede the stem by any
loop about the finite roots and retrace it after the circle.
The three sign functions on this finite group of sheet
changes are distinct characters by the square class check.
They are linearly independent by summing products of signs
over the group. Thus the displacements span all three
directions we eᵀ, a basis of the kernel of B(·,w) since
the three symmetric e eᵀ are independent and w is invertible.

Each displacement is tangent to the reduced limiting wall
at a smooth point away from its other components. To see
this even for a multiple limit, iterate the loop map with
small positive t, starting on the scaled wall near the point.
It preserves the wall by invariance and analytic continuation.
The map is identity plus ε times the displayed vector field
plus O(ε²) uniformly locally. Iterating floor(l/ε) times for
small positive l converges to its flow for time l. Indeed
the single step error is O(ε²) and the Lipschitz factor at
most 1+O(ε). The limit stays on H by closedness. All three
vertical tangents are therefore available at a general point,
contradicting fibre dimension two. Here one may choose the
point where projection has full rank by generic smoothness,
or take independent local velocity coordinates at a point
of maximum rank on the dominating component.

## 4. Selecting a pair that crosses a velocity wall

Thus each component projects to a velocity hypersurface,
with a full three-dimensional position fibre, since the
velocity quadric has dimension three and H dimension five.
Work at a general velocity w of one such image, taking
its algebraic closure. Choose the component through the
point of section 2 when b > 0. Write h = 0 for a smooth
local velocity equation within the kinetic quadric, extending
h to a function of velocity alone near that quadric.
Discard intersections with other distinct image closures.

There exists a pair e such that v = we has nonzero square and

    dh(Jv eᵀ) ≠ 0.                                                (3)

If w has rank two and all three squares are nonzero, the
three vectors are independent and tangent to the kinetic
quadric. This covers b > 0. For b = 0 the exceptional
hypersurfaces on the nonzero kinetic quadric are as follows.

* If w has rank one, generically w = u pᵀ with u²,p²
  nonzero. Choose e neither perpendicular nor parallel
  to p. Such a pair exists since the three directions
  are pairwise independent and nonorthogonal. Then
  Jv eᵀ changes the determinant to first order, proving
  (3) for this wall.
* If (we₀)² = 0, generically we₀ is nonzero isotropic,
  w has rank two, and the other two squares are nonzero.
  In the orthonormal mass basis starting at e₀ the other
  velocity column has square 2E and varies on that conic.
  This proves the generic assertions on each of the two
  null lines of the first column. For either other e the
  derivative of (we₀)² is 2(e·e₀) we₀·Jwe, nonzero by
  independence. The squared length is a local defining
  equation there.

At this w we need the whole position fibre, with all the
root choices. Here is why it is available. In null coordinates
let w have rows z,p and y rows Z,P, each row of length two.
The spin condition is Z·p−P·z = 0. Both rows of w are
nonzero. The six forms Ze,Pe for the three pairs are nonzero
and pairwise nonproportional on this three-space. A mixed
proportionality would require p parallel to one prescribed
mass direction and z parallel to another. This is a set of
dimension at most one after the kinetic constraint, since
the two mass directions have nonzero dot product. We are
at a general point of a velocity surface of dimension two.
The other proportionalities are impossible since both rows
are nonzero.

The three products (Ze)(Pe) therefore have independent
square classes in the position function field. Equivalently
one can change any single distance sign by a loop about
one of its linear factors, avoiding all other factors.
This cover is irreducible, including on removal of y² = 0.
The full-dimensional fibre thus covers every point of this
open chart. More explicitly at a general velocity the fibre
is algebraically closed relative to the chart, and a proper
closed subset of the irreducible three-dimensional fibre
has smaller dimension. Locally the reduced limit is just
h = 0, since the scaled ambient family at t = 0 projects
submersively to the velocity quadric and all components
there project into this wall.

## 5. One sign change and the mean of the nearby roots

Fix the pair from (3). Start with a general y in this fibre.
In complex time the two simple zeros of ((y+s w)e)²
are distinct from the other roots. Indeed the finite roots
are ratios −Ze/(ze), −Pe/(pe) with the corresponding
nonzero denominators, and their numerators are pairwise
nonproportional by section 4. Continue around just one of
the two roots and back. At zero parameter this changes the
one distance sign and leaves y,w unchanged.

Use local coordinates on (1) consisting of t, h, two more
functions of w and three entries of y. To obtain them, first
take h, those two functions and w²/2 as velocity coordinates.
Then solve (1) for the kinetic coordinate and one position
entry using B(·,w) nonzero. Write u for the five coordinates
other than t,h. Use the same choices at both distance sheets.
The loop in these coordinates takes the form

    (u,h) ↦ (u,h) + ε (G(u,h,t), K(u,h,t)),

with holomorphic G,K, since for initial values in the ambient
space the unforced loop fixes y,w and the force has factor ε.
At the chosen limiting point

    K(u,0,0) = dh(∮ F(y+s w) ds).                                 (4)

Continuation maps the germ of the scaled hypersurface to
the one on the other sheet. Indeed the ideal of the original
invariant variety is preserved by Newtonian differentiation,
so local flow preserves its zeros, including singular points.
Continue along the fixed loop for small t ≠ 0 and use closure.
The reverse loop gives the inverse.

The limit h = 0 may have multiplicity m. At either sheet
take the monic Weierstrass polynomial in h of the local
reduced equation of the **total** hypersurface. At t = 0 it
is hᵐ since the support there is exactly the smooth wall.
The loop gives the same m on both sheets. Write M₊, M₋ for
the mean of its m roots before and after changing the sign,
each as a holomorphic function of u,t. Then

    [t^(a+2b)] (M₋ − M₊) = K(u,0,0).                              (5)

Here brackets extract a Taylor coefficient. To check this,
pull back the target polynomial by the loop. Modulo t^(a+2b+1)
it is the target polynomial plus

    ε m h^(m−1) K(u,h,0),

since the u derivatives of hᵐ vanish. The pullback equals
the source polynomial times a holomorphic unit by local
equivalence and reducedness. Indeed the algebraic equation
is simple on the dense smooth locus, so no local analytic
factor is repeated. The unit is 1 modulo ε.
Indeed through lower orders compare coefficients successively,
using monicity and that the difference of the polynomials
has h degree below m. At order a+2b the change of the unit
multiplies hᵐ and cannot affect h^(m−1). Comparing that
coefficient proves (5). This use of the mean requires no
analytic choice of an individual root.

## 6. The change has an impossible pole

The right side of (4) is explicit. For any pair let x,v
be its initial free displacement and velocity in the mass
coordinates. Write P for the constant vector representing
the linear form z ↦ dh(z eᵀ) for that pair. Set

    A = x²,   B₁ = x·v,   C₁ = v²,   p = x·P,   q = v·P,
    Δ = A C₁ − B₁².

Along the free line replace x by x+s v and continue the
chosen root r of A. By note 33 section 3,

    d/ds ((B₁ p − A q)/(Δ r)) = p/r³.

For generic y all three Δ are nonzero even if a velocity
is isotropic, by section 4. Thus the unchanged sheets
contribute zero. On the selected pair the value of the
primitive is negated, so (4) equals

    2 cₑ (B₁ p − A q)/(Δ r).

Write x = l v + j Jv. Then Δ = C₁² j² and

    B₁ p − A q = C₁ j (l Jv·P − j q).

By (3) this has a genuine simple pole after division by
Δ r as j tends to zero with l nonzero. This limit can be
taken *inside* our position chart. In the orthonormal mass
basis starting at e write w = (v,v₂). Take y = (l v,l₂ v₂)
with l nonzero and generic l₂. It has zero spin, nonzero
total square and nonzero pair squares. For the last two
assertions one can take l₂ close to zero since each other
mass direction has nonzero first coordinate. Nearby vary
the first column by j Jv, compensating the spin in the
second column, possible since v₂ ≠ 0 at a general w.
Approach by generic y so no root coincidences are required
along the sequence.

But the left side of (5) is bounded near that position.
Choose one pair of coordinate charts there, one for each
distance sign of the selected pair. Both means are holomorphic
on these charts through j = 0 by section 4 and preparation.
For each nearby generic starting point one may use its
own loop, with its own small parameter neighbourhood, to
obtain (5) for these same means. The right side is independent
of loop size. The pole gives a contradiction. This excludes
the original dominant invariant hypersurface.

## 7. From a real boundary to such a hypersurface

Now use a regular planar level, with positive physical
distances. For a proposed semialgebraic trap as in the
introduction take the closure of its relative interior.
This compact set is invariant in both directions by the
volume argument of note 112. Its interior is nonempty.
The level component through an interior point cannot be
contained in the set. Indeed the path in note 34 section 3
at fixed E,L reaches arbitrarily small gaps. One can start
at an interior point of rank two with positive kinetic
energy available after the minimum spin cost, since those
conditions hold on a dense open set.

Consequently there is a smooth semialgebraic boundary patch
of dimension five. For detail, in a small algebraic implicit
coordinate chart about a boundary point, both interior and
exterior occur. Membership is semialgebraic there and the
boundary lies in the zeros of a finite product of nontrivial
polynomials in the six chart coordinates. The simple segment
argument of note 34 section 2 gives a smooth separating
patch. The field is tangent by invariance.

The patch has a subpatch projecting openly to positions.
At zero available kinetic energy there is at most one
velocity for each position, giving dimension at most four.
Otherwise the velocity fibre is a sphere of dimension two
in the affine spin plane. If projection has maximum rank
below four it must have rank three on a subpatch. There
the position image is a smooth hypersurface and for each
position an open part of the sphere is present. Tangency
requires every such velocity to be tangent to the position
hypersurface. Differences span the orthogonal complement
of JX, so this must be its tangent plane. For L ≠ 0
the velocities themselves do not lie in that plane.
For L = 0 the one-form B(X,dX) would vanish on this
hypersurface. Its exterior derivative is twice the sum
of the two planar area forms, nondegenerate on four-space.
It cannot vanish on any three-plane since a three-plane
has symplectic orthogonal of dimension one.

Finally take the complex Zariski closure of a connected
real analytic piece of the dominant patch, adjoining its
positive distances. It is irreducible by the analytic
identity principle. It has dimension five. Five coordinate
functions can be chosen independent by rank, and a further
nontrivial equation on the six-dimensional level follows
from the semialgebraic boundary tests, using the open
patch identity of note 111. Differentiating every vanishing
polynomial along the tangent flow preserves vanishing,
after clearing nonzero distances. This is precisely the
invariant hypersurface just excluded.

For the density assertion at the start of this note,
a semialgebraic set containing such an orbit arc has
interior by note 46. This completes the proposed obstruction.
It concerns walls in continuous phase space. A barrier for
a return map can sweep out a nonalgebraic set. Neither
that case nor a general decision method for rational
starts is settled here.
