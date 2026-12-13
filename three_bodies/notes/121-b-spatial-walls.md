# 121. Fixed levels in space with nonzero angular momentum

Here is a proposed extension of [note 120](120-b-planar-walls.md)
to three spatial coordinates. Use arbitrary positive masses,
nonzero energy E and nonzero angular momentum L. No invariant
algebraic hypersurface on the complex level with distances
adjoined can dominate positions. The real consequence on a
regular negative level is the same as there. In particular
the proposed largest closure of a trap interior in
[note 112](112-b-level-divisors.md) is empty.

Combined with the individual arc tests of
[notes 46](46-b-orbit-closure.md), [47](47-b-repulsive.md)
and [93](93-b-state-errors.md), the two wall arguments would
rule out a compact collision-free semialgebraic trap through
**each of the 195 original starts**, even with arbitrary real
coefficients and no degree bound. A trap here must be
forward invariant in continuous time and may be specified
on its own level. This does not test the fates themselves.

I read the scattering proof in note 46, the level and
complex offset arguments of [note 111](111-b-level-drift.md),
the boundary argument of note 112, the level checks in
note 93 and note 120. I read the sign choices and limiting
velocity checks in note 47 for the sample application. No new external
source is used. The two local algebra results cited in
note 120 are used there and here. The complex scattering
charts, analytic sets, projections, limits and joins are
by hand. [Chemlean](../b_spatial_walls.chem.py) checks the
scalar numerator and finite difference only.

## 1. A region an invariant hypersurface cannot meet

Use the mass coordinates and notation of note 120 with
three by two matrices and cross products for B. In this
section we exclude even a single point of an invariant
algebraic hypersurface Z admitting a complex time continuation
to a scattering tail of the following kind,

    X(s) = s w − F(w) log s + b + O((log s)/s),       s → +∞,
    w²/2 = E,                    B(b,w) = L.                       (1)

Require w of rank two, its column plane nondegenerate for
the bilinear metric, and (we)² ≠ 0 for each mass direction e.
Any choices of the three distance roots at infinity are
allowed. All paths used avoid vanishing squared distances.

Here and below we use the integral chart of note 46 section
2 with complex coordinates. For clarity, with positions
divided by λ and time s replaced by λs the acceleration
is multiplied by ε = 1/λ. The intercept in this chart is
c = ε(b − F(w) log λ). Its equation is

    y(s) = s w + c − ε F(w) log s
           + ε ∫_s^∞ (u−s) [F(y(u))−F(w)/u²] du.

On the tail the free direction w has nonzero squared
pair lengths, so F and its first derivative have the
same O(u⁻²), O(u⁻³) bounds on a complex neighbourhood
as in note 46, for any of the sign choices. Iteration
gives holomorphic dependence. At ε = 0 the finite-time
state map is (w,c) ↦ (S w+c,w), invertible. For fixed
unscaled offsets choose λ large and use that c is small.
This gives local charts on the level too, by conservation
of energy and spin. The spin equations in b are independent
since w has rank two.

Call an end (w,b) admissible if Z contains its tail. For
fixed root choices this is given locally by holomorphic
equations in w polynomial in b, exactly as in note 46.
Indeed evaluate the defining polynomials at a fixed large
scaled time S and expand in c,ε after clearing negative
powers. Substitute c as above. Each power of ε gives a
polynomial in log ε whose coefficients must vanish.
Conversely vanishing suffices by convergence. This works
also for the distance variables and any finite b. In
particular adding any multiple of F(w) to b is allowed.
The equations are equivalent to membership of a state
in Z in each finite-time chart, by flow invariance.
These charts have dimension eight, with five velocity
and three offset parameters. Hence the admissible set
where present is locally of pure dimension seven.

## 2. Admissibility must be independent of offset

At generic w in the kinetic quadric, admissibility of
one b implies admissibility of all offsets with the same
spin. Here are the genericity details for applying the
two-root loop of note 46 section 3. For the line

    s w + F(w)

each pair must have two simple roots, and some pair
must have both roots disjoint from the others. The three
coefficients of F(w) on the basis we eᵀ must be distinct
when expressed using the unnormalized physical pair
vectors of note 46. In that basis w has constant
coefficients. All these conditions hold on a dense open
set on every local sheet. They are algebraic open
conditions on the cover. For real scalene noncollinear
velocities of positive kinetic energy they hold for
**every** sign choice by the transverse wedge and
triangle argument of note 46. A common complex scaling
gives any prescribed nonzero E. Taking the common open
condition over the eight signs therefore works on the
irreducible kinetic quadric.

For such a w add (λ+log λ) F(w) to b. The scaled intercept
becomes F(w)+ε b. Loop in scaled time about both roots
of the isolated pair and return. Its first velocity
change vanishes and the scaled intercept changes by
−2πi ε Fₑ(w)+O(ε²) where Fₑ is that pair's term. This
is the circle integral of note 120 section 3, enclosing
only that pair and deforming its term separately. Use
the sheet coming from the free tail. Inverting the
chart gives the same variations since its derivative
at zero recovers the velocity and free intercept.
Subtract the allowed (λ+log λ) F at the new velocity.
The velocity changed by O(ε²), so the limit gives the
offset b−2πi Fₑ(w). Repetition and polynomial dependence
on b give its entire complex line. Time translation and
the logarithm give the other two directions w,F(w).
These three span the kernel of B(·,w) by distinctness.
This proves the assertion for generic w.

Projection of admissible ends to velocity cannot have
rank five anywhere on a smooth patch. Otherwise it gives
an open set of velocities, thus all offsets for a dense
open subset there. This contradicts dimension seven.
On the smooth locus the maximum rank on any open piece
is consequently four, since fibres have dimension at most
three. At rank four the local fibre is open in the offset
space, so the polynomial equations give the entire fibre.
By local closedness and continuous local sections of
B(·,w) this extends to every admissible end, including
singular points. Here the smooth points of maximal local
rank are dense by the analytic rank theorem applied on
each smooth piece.

It follows that the admissible velocities on each sheet
form a possibly empty analytic hypersurface locally.
Indeed membership can be tested with one analytic choice
of b, and the full admissible set is the product in local
coordinates. Take the union for the eight choices.
If nonempty, work at a smooth point of its reduced union
where it is given by one equation H(w) = 0 on the
kinetic quadric. Shrink to a patch supplied throughout
by one of the sheets. We may avoid velocity planes
normal to L, which have codimension two.

## 3. An isolated sign change varies both plane and shape

Let Π be the plane of w and n a unit normal. Choose a
generic a in the kernel of B(·,w), and a fixed b₀ with
B(b₀,w) = L. Prescribe scaled intercept a+ε b₀ using
section 2. The columns of a belong to Π since the normal
components must vanish in the spin equation. Write

    v = we,    r² = v²,    x = ae,    dₑ = x − v (x·v)/v².

For generic a the three dₑ have nonzero squares and all
six free roots are distinct. Use orthonormal coordinates
in Π and apply the null-coordinate check of note 120
section 4. Its exceptional mixed proportionalities have
codimension at least two even with the plane varying.
Here J denotes a quarter turn in Π.

From the distant end loop around one root of the selected
pair and read off a new end on the sheet with that sign
changed. This means continuing back from a large fixed S
around the root, then using the forward tail chart again.
The new limiting velocity w⁺ is admissible on that sheet.
Its expansion in the mass coordinates is

    w⁺ − w = ε 2cₑ dₑ eᵀ/(r dₑ²) + O(ε²),
    nᵀ(w⁺ − w) = ε² 2cₑ (n·b₀e) eᵀ/(r dₑ²) + O(ε³).              (2)

Here r is the signed root on the original tail. To verify
the first formula, integrate the force along the free path
from infinity back to infinity. The primitive of note 120
section 6 for the displacement divided by the cubed length
has limit dₑ/(r dₑ²). It changes sign, while the other
two primitives return unchanged. Include the force factor
−cₑ. For the second formula the normal part of the first
position variation is the constant nᵀ b₀ along the entire
free path, since the zeroth order force is planar. Thus
differentiate the numerator in the normal direction.
The primitive for the inverse cubed length is

    ((x+s v)·v) / (r(s) Δ),        Δ = v² dₑ²

with r(s) the continued distance. Its initial limit is
1/(r dₑ²) and it also changes sign. Both differentiations
under the integral are justified on the compact path by
analytic dependence, and on the two infinite rays by
the uniform integrable O(s⁻²) force bound on a complex
parameter disc and the Cauchy estimates.

Since H(w⁺) = 0, its differential kills the first vector
for each e. These span the three-dimensional tangent
space of velocities in Π at fixed kinetic energy, by
independence of e eᵀ. This holds throughout the smooth
patch. Thus the patch contains the local planar kinetic
quadric through each point. Indeed its projection to
planes has rank one, with the three-dimensional tangent
kernel just found, and the constant rank theorem gives
open fibres inside the planar quadric.

Project w⁺ to Π and rescale to the same energy. The
rescaling is 1+O(ε⁴) by (2) and E ≠ 0. This comparison
velocity also lies in H = 0. Subtract and divide by ε².
The differential must kill the normal variation in (2).
At least two n·b₀e are nonzero, since L is not normal
to Π and any two e are independent. They give two
independent normal vectors. Thus the differential vanishes
on the full kinetic tangent space, a contradiction.
This proves the exclusion in section 1.

## 4. Large positions force a scattering tail or a singular limit

Suppose Z dominates positions. Use the scaling (1) of
note 120, now with three spin constraints. Work where
y has rank two and nondegenerate column plane. The
ambient family is smooth at zero parameter for w ≠ 0.
Indeed B(y,·) has rank three. On its kernel, consisting
of w = y S with S symmetric, the kinetic form is
generically nondegenerate as a form in S. We restrict
to such y, which include all real rank two y. In fact
in an orthogonal column basis diagonalizing yᵀy the
three coefficients are its two eigenvalues and their
sum. By polynomial identity the determinant in symmetric
coordinates is det(yᵀy) times tr(yᵀy) even without
diagonalizability. Require y² ≠ 0.

The limiting support H₀ has dimension seven where present.
It meets this open chart by the generic position slice
in note 120 section 2, now using six entries each of
position and velocity. The velocity fibre on the original
level is again a quadric surface. In the unbounded case
b > 0 of that scaling, generic g again avoids the bad
directions on the null conic in the kernel. Indeed for
generic y the conic S ↦ (y S)² = 0 is smooth and is not
contained in det S = 0 or any (y S e)² = 0. The former
quadratic is not proportional to the kinetic form, as
is seen on rank one S, and each latter form has rank
at most two and is nonzero. Thus in that case we obtain
an invertible S with all pair squares nonzero.

Whenever H₀ has a point with w rank two and all pair
squares nonzero, its velocity plane equals the nondegenerate
position plane. Continue the free line from time zero
to a large S₀ along a path avoiding the finitely many
free roots. Here and below we may take the positive
real tail beyond S₀. The inverse chart in section 1
at scaled force ε applies to all nearby scaled states
for small t, with end velocity close to w. In particular
it applies to states on the scaled Z approaching the
chosen point. Undoing the scaling for positive t gives
a tail excluded by section 1. Points on the scaled Z
exist even for all small positive t by the transverse
disc argument of note 120. This rules out b > 0.

It remains to consider the bounded case b = 0, where the
free kinetic energy E is nonzero. On the rank two velocity
locus, H₀ can now only occur over (we₀)² = 0 for one of
the three pairs. For any component meeting that locus at
rank two, the generic point has exactly one such zero.
Indeed in a nondegenerate velocity plane the two-coordinate
dimension calculation of note 120 section 4 applies,
with two additional parameters for the plane. The position
fibre of the free level has dimension three. Consequently
a seven-dimensional component here fills the position
fibre over a general point of a four-dimensional velocity
wall. The distances again give one irreducible cover
there by the six linear forms in the velocity plane,
as in note 120. We check below that its open part in
our chart is nonempty even at the required radial test.

## 5. One isotropic pair

At a general velocity on this wall choose either other
direction e. Write v = we and let J rotate by a quarter
turn in the velocity plane. The derivative of (we₀)² in
direction Jv eᵀ is nonzero by independence and e·e₀ ≠ 0.
This is exactly condition (3) of note 120. Use the velocity
coordinates of that note with two extra coordinates, and
solve now for three position entries using the independent
spin equations B(·,w). At zero parameter positions lie in
the velocity plane. Thus we can apply the sign change and
mean-root argument of sections 5 and 6 there. The first
loop variation uses just the free planar force. In particular
the predicted difference of the coefficients of the means
has a pole as ye becomes a nonzero multiple of we.

For the regularity check take columns (l v,l₂ v₂) in the
mass basis starting with e, with v₂ the other velocity
column. For l nonzero and l₂ small and nonzero these
have rank two with nondegenerate plane, nonzero total
square and nonzero pair squares. Vary them within the
spin kernel in that plane as in note 120. No other
limiting component passes through the general velocity
under consideration except ones supported on this same
wall. Hence both means are regular there, a contradiction
as before. This excludes every component meeting rank
two velocities.

## 6. Collinear limiting velocities

Rank one velocities on the free kinetic quadric have
dimension three. Their position fibre has dimension
four because the spin map has rank two. Hence a remaining
component of dimension seven must allow general rank one
velocities and general such positions. More explicitly
write w = u pᵀ with p² = 1 and u² = 2E ≠ 0. These
parameters range over irreducible quadrics of dimensions
one and two, with just a simultaneous sign ambiguity.
The position fibres are linear four-spaces. Adjoining
distances is finite and does not increase dimension.

In the orthonormal mass basis with first vector p, write

    w = (u,0),        y = (l u,z),         e = (αₑ,βₑ).

Here spin zero gives the first column of y. Choose a
general point so every αₑ,βₑ is nonzero. The projection
z₀ of z orthogonal to u has nonzero square since the
plane is nondegenerate. Each free pair velocity has
nonzero square, and the three transverse vectors dₑ
of section 3 are βₑ z₀. The six roots are distinct
generically. They are −l plus the products of the
three distinct ratios βₑ/αₑ with the two roots of
(z+s u)². These latter roots are distinct, and their
common translation can vary freely by adding a multiple
of u to z. This avoids every unwanted coincidence.

Take a sequence of scaled states on Z tending to this
point. Continue along a path to the free tail as in
section 4. From there use four continuations, making
no loop, changing just the sign for pair e, changing
just the sign for a different pair f, or changing both
by the two successive loops. Let W, Wₑ, W_f, Wₑf be
the corresponding limiting velocities at infinity in
scaled units. All tend to w with nonzero pair squares.
Thus all four must satisfy

    D(W) = det(Wᵀ W) = 0

and likewise for the other three, by section 1. Otherwise
the scaled tail after undoing the scaling would give a
forbidden state on Z.

The first variation of section 3, which needs just
nonzero pair squares and simple isolated roots, gives

    Wₑ = W + ε Pₑ + O(ε²),       W_f = W + ε P_f + O(ε²),
    Wₑf = W + ε (Pₑ+P_f) + O(ε²).

Here Pₑ,P_f are evaluated on the nearby free lines
and have limits given by (2) at w,y. Indeed the finite
paths and the end charts are jointly holomorphic in the
initial state and ε. At zero force their velocity is
unchanged. The first force integral from infinity to
infinity adds the two independent primitive differences.
In particular the mixed difference of velocities is
O(ε²) uniformly. This does not require a rate of
convergence of the starting states to y,w.

The gradient of D vanishes at w. Consequently

    (D(Wₑf) − D(Wₑ) − D(W_f) + D(W))/ε²

tends to the mixed Hessian at w applied to the two
limiting variations. The unknown O(ε²) terms multiply
a gradient tending to zero. The quadratic term of D
at (u,0) on a variation with second column k is

    u² k² − (u·k)².

The second column of each limiting variation is a **nonzero**
multiple of z₀ by (2), since both β coefficients are
nonzero. Therefore the mixed Hessian is twice the product
of these multipliers times u² z₀², nonzero. The four
determinants were all zero. This contradiction finishes
the exclusion of Z.

## 7. Why a real wall must project to an open position set

It remains to justify the spatial version of the last
step in note 120. On a regular real level use the same
volume and boundary argument there, and the path of
note 34 section 3 in space. A proposed compact closure
of a nonempty trap interior gives a smooth invariant
boundary patch of dimension seven. Collinear positions
cannot fill it. Their dimension is four and their
velocity fibre has dimension at most three, but the
line must be perpendicular to the fixed nonzero L,
reducing the position dimension to three. At rank two
the minimum kinetic energy velocity is unique, also
giving dimension at most six.

Unless projection is open on some patch its maximum
rank is five, since the velocity spheres have dimension
two. The position hypersurface then has an open sphere
patch of velocities tangent at every point. Differences
span the zero spin kernel X S, S symmetric. These three
vector fields are tangent, so their brackets are too.
The commutators of symmetric two by two matrices span
the skew matrices. Thus **all** four directions X A
are tangent. They give precisely the changes of column
basis within a fixed plane. Locally the position
hypersurface therefore consists of open pieces of all
bases in a one-parameter family of planes, by projection
to the plane and the constant rank theorem.

Fix one plane in this family not normal to L, choose
orthonormal coordinates in it, and write n for its
unit normal. Let R be the invertible two by two matrix
of the columns of X in these coordinates. The normal
velocity column h = Vᵀ n satisfies

    R h = b

for a **fixed nonzero** planar b, by taking the planar
part of Σ Xⱼ × Vⱼ = L. In fact b is n × L in these
coordinates. The derivative of the unit normal in the
plane is then −R⁻ᵀ h = −(R Rᵀ)⁻¹ b, by differentiating
nᵀ X = 0. As R varies in an open set these vectors
fill an open set of the plane. Indeed the derivative of
R ↦ R Rᵀ covers all symmetric matrices and a symmetric
matrix applied to a fixed nonzero vector ranges over
the plane. The normal derivative cannot be confined
to a single tangent line of the one-parameter family.
Hence the patch projects openly somewhere.

The complex closure argument of note 120 now gives the
excluded dominant hypersurface. As in that note, these
are proposed hand obstructions to one kind of certificate.
There is no claim that a rational orbit with no such
certificate must leave the system.
