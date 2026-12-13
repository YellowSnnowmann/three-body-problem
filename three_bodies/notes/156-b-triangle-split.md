# 156. No algebraic stable direction along a family of ellipses

Take the mass band and reduced planar triangle of
[note 136](136-b-elliptic-shape.md). On the equilateral
motions the linear stable plane is a graph

    p = R(C,P) w.

Here C,P are the common variables called X,Y there. The
letter P below is a coordinate, not the sum of mass products.
On every nonconstant complex algebraic arc through C=P=0
there is **no nonzero algebraic vector in this graph**.
Algebraic means over the rational function field of the
arc parameter, with arbitrary complex constants. Finite root
changes and poles of the vector entries are allowed.

This proposed result strengthens section 4 of note 136.
Its proof uses two different turns in the parameter space
of the differential equation. One shows that a certain
multiplier has infinite order generically, without an
arithmetic condition on the masses. The other gives a
contradiction to an algebraic line.

I read [notes 80](80-b-triangle-spin.md),
[113](113-b-euler-phase.md), 136, [137](137-b-moving-amplitude.md),
[144](144-b-euler-phase-laws.md), [145](145-b-euler-twist.md),
[146](146-b-euler-full-table.md), [148](148-b-euler-split.md) and
[154](154-b-individual-directions.md).
No new outside source is needed. [Chemlean](../b_triangle_split.chem.py)
checks the four scalar identities after hand differentiation.
[The tests](../../tests/test_b_triangle_split.py) concern the
matrices. The linearization, splitting, analytic continuation
and joins to the stable graph are by hand.

## 1. A splitting for the triangle

Use oriented orthonormal principal axes of the shape block of
note 80. Write B for the quarter turn. The shape matrix and
its common motion are

    A = [ 0            I ],       C′ = −P,      P′ = C,
        [ H/(1+C)    −2B ]

    H = diag(h,k),     h+k = 3,       hk = 27 Σᵢ<ⱼ mᵢ mⱼ/(4 M²).

Here M is total mass. In this section d = h−k, independent of
the physical hit floor. Thus 0 ≤ d² ≤ 18/5. Write E = C²+P².
For d nonzero use

    b = 4d(1+C),      c = d² − 3(C²−P²),        a = 2d(1+3C),
    p = b+c,     s = b−c,      q = p′/2,        r = −s′/2.

Only in these matrix formulas p is a scalar. Form

    L = [ p q ],      K = [  aB     L  ],       J = [ 2B    I ].
        [ r s ]           [ −Lᵀ    bB  ]           [ −I    0 ]

The verification in note 148 section 1 works for arbitrary
diagonal H given the three scalar equations

    (1+C)a′ = q k − h r,
    (1+C)q′ = b h + (1+C)(a−2p),
    (1+C)r′ = −b k + (1+C)(−a+2s).

Indeed these and the definitions give K′+AᵀK+K A = 0 and
J is preserved as well. With T = J⁻¹K, the same block product
as there gives

    T² = Δ I,     Δ = ab−ps+qr = d⁴−8d²+2d²E+9E².

This is the fourth check. T has trace zero and moves by
conjugation under transport. Since Δ is nonzero at the origin,
the two projectors (I ± T/√Δ)/2 give complementary algebraic
two-planes near zero. At d = 0 use instead the two constant
eigenspaces of diag(B,B), which commutes with A since H is
scalar. This includes the equal mass case.

Fix small eccentricity e ≠ 0. Use C = e cos θ, P = e sin θ,
ζ = exp(iθ) and

    e = −2a/(1+a²),

now with a the pole parameter of note 144. The matrix in ζ is
A/(iζ), with simple poles 0,a,1/a,∞. The splitting is single
valued in ζ since E = e². All four meridians are unipotent
as in note 136 section 4, with the same residue argument at
infinity as at zero. Hence every loop preserves each plane
with determinant one. In particular on each plane the physical
return around 0,a has one multiplier of modulus below one
and one above one. At e = 0 there are no unit multipliers
by note 80 section 2 and this persists at small e. Determinant
one gives the assertion, without any need for the multipliers
on different planes to be distinct.

## 2. Infinite order from turning about zero

Work on either one of the two planes. Label positive based
meridians O,U,V,W at 0,a,1/a,∞ with

    O U V W = I,      M₀ = O U,       D = U V.

Use the order for the matrix product. Such paths can be taken
from a point between the middle two poles for small positive a,
with consecutive products enclosing consecutive pairs. For
example use disjoint stems in one half sphere to the four
points in order on the real circle, reversing the cyclic
ordering of stems if required by the transport convention.
Then M₀ is the physical loop up to conjugation and D encloses
the two moving poles. Write M₀ = diag(ρ,1/ρ) in an eigenbasis.
Here |ρ| ≠ 1. Both U and V have both off-diagonal entries nonzero.
Indeed tr(U) = tr(V) = 2 and

    tr(M₀ U⁻¹) = 2,       tr(M₀ V) = 2.

Thus the first diagonal entries are 2ρ/(1+ρ), 2/(1+ρ)
respectively. The product of the off-diagonal entries of each
matrix is −(ρ−1)²/(1+ρ)² by determinant one.

The trace of D is a nonconstant analytic germ in a. To see
this, take a around zero n times with the base point fixed
between two disjoint disks containing the pairs 0,a and 1/a,∞.
In the coordinates ζ in the first disk and 1/ζ in the second,
each moving pole is a. In each disk rotate a smaller disk with
the pole, tapering the rotation to zero at the boundary. The
stem to the moving pole acquires n turns around that pair.
Both coordinates preserve complex orientation, so the sign of
this operation is the same in both disks. The two boundary
matrices are M₀ and M₀⁻¹. The stems can be taken to enter
their disks together for each pair before separating, so the
conjugations are by these based products. Thus after continuation
the trace is

    tr(U M₀^(2n) V M₀^(−2n))

up to replacing n by −n. The plane labels return since the
projectors are regular in a near zero at the fixed base.
This expression has nonzero coefficients of both ρ^(4n)
and ρ^(−4n), so cannot be constant. The same argument works
after a short approach from any small complex parameter with
the continued choices of paths.

It follows that generically D has distinct eigenvalues t,1/t
with t of infinite order. Indeed each root of unity prescribes
one constant trace, excluding at most a discrete set on a
parameter disk. Take the countable union. In particular this
step uses no independence assumption between the two planes.

## 3. The moving algebraic phase

First take an arc with E not identically zero. Pass to finite
root parameters to put e² = E and ζ = (C+iP)/e at the base.
The base is algebraic over ℂ(a) since e is nonconstant. The
physical loop ζ exp(iφ), 0 ≤ φ ≤ 2π, separates 0,a from
1/a,∞ because e ζ and e/ζ both tend to zero. As in note 146
section 3 its return is analytic through the original origin in
C,P. The coefficient on the circle uses C cos φ − P sin φ
in place of C. The stable plane is exactly the analytic graph
of note 136 section 3, now also for small complex C,P. The two
projectors preserve the stable plane since they commute with
the return. Its intersections with the two planes are lines.

If an algebraic nonzero vector belongs to this graph, project
onto a plane where the projection is nonzero as a germ. The
result is an algebraic eigenline of the based physical loop.
Choose a generic small parameter so section 2 holds and this
line is defined. Connect the base to the auxiliary paths
in the separating annulus, as in note 146. If needed continue
first to near small positive a to choose the paths of section 2.

Turn now about a = 1, using an approach path and returning
on its reverse as in note 145 sections 1 and 3. Choose q > 0
such that q turns return the algebraic base, the plane label
and the projected line. This uses finite branching, avoiding
poles, zeros of Δ and collisions on the path. One can avoid
additional exceptional points by detours at ordinary parameters.
The eigenline identity continues as an identity on that algebraic
line. It only asserts proportionality, so eigenvalue collisions
do not require any choice of continued eigenvalue.

For clarity, after n repetitions the continued physical matrix
on the chosen plane has the following two properties.

* Its trace is that of O D^(qn) U D^(−qn), up to changing the
  sign of q. The two moving poles wind once about each other per
  turn. Rotating their disk adds that winding to the stem of U
  and leaves O outside. This computes the free loop, so the
  change in the path to the base does not affect this trace.
* Its entries at the original base are Laurent polynomials in
  X = tⁿ and polynomials in N = n. Indeed the path description
  of note 145 section 3 uses only fixed words, powers of D and
  powers of unipotent meridians with exponents linear in n.
  This includes an endpoint approaching the turning poles, by
  using their midpoint and half-difference as the inner coordinate
  origin and scale. All the fixed loop words preserve the splitting
  at the original parameter. Diagonalize D on this plane and
  expand the unipotent powers by the finite binomial formula.

In a basis diagonalizing D the trace in the first assertion is

    α + β X^(2q) + γ X^(−2q),       α β γ ≠ 0.

Indeed U⁻¹D and O D are unipotent by the four-meridian product.
The computation of note 148 section 2 gives α = 8t/(1+t)²
and both off-diagonal products nonzero. But in a basis beginning
with the algebraic eigenline the lower left entry vanishes
for every n and the determinant is one. Both are identities in
ℂ[X,X⁻¹,N] by note 145 section 4, since t has infinite order.
The diagonal entries are therefore units, a monomial and its
inverse with constant factors. Their sum cannot have three terms.
This proves the contradiction.

## 4. Null lines and independent common variables

For E identically zero use C = x, P = ±i x. The graph of
note 136 is transported on the line by its linear invariance
equation. The derivative along the common field is ∓i x d/dx.
At −1 and infinity the meridians are unipotent by the same
residue calculation as in note 154 section 2. At zero the
exponents in angle have nonzero real parts, so the return has
no eigenvalue one. The two planes from section 1 are defined
on the line. The stable graph meets each in a line, by continuity
from zero where the splitting commutes with A and separates
each stable exponent from its opposite within its own plane.
Indeed on each plane the trace of A at zero is zero when
d ≠ 0 by the nondegenerate skew pairing of note 148 section 1.
For d = 0 the eigenvalues within each plane solve
λ² ± 2i λ − 3/2 = 0 and have opposite real parts.

An algebraic vector in the graph gives an algebraic transported
line by nonzero projection to one plane. Each unipotent meridian
has a power preserving that line and hence fixes its vectors.
Their group contains the return about zero, impossible.

Finally even over an algebraic closure of the fraction field of
ℂ[[C,P]] there is no nonzero vector in the graph algebraic over
ℂ(C,P). For detail specialize to the line P = −i C by the
Puiseux argument of note 154 section 5, dividing the vector by
its least transverse power first. The resulting algebraic
nonzero vector would lie in the graph on that line. Algebraic
series on the line can be read as analytic germs after a root
change, by finite branching and the polynomial root bound as
in note 137 section 3.

This conclusion restricts linear variations at the equilateral
family. It does not by itself exclude an individual rational
launch off the equilateral family.
