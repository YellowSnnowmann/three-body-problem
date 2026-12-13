# 145. Twist the two moving poles

This is a proposed proof of the continuation step of
[note 144](144-b-euler-phase-laws.md). Along **every algebraic
phase branch** there, the zero-amplitude separating slope is
transcendental in the eccentricity. The key point is that a
polynomial equation on the slope would force a very short list
of possible return multipliers after a twist. We exclude the list
at one regular parameter by complex disks with integer bounds.

I read [note 113](113-b-euler-phase.md) and the formal pairing
argument of [note 115](115-b-bounded-phase-count.md). No external
paper is used here. The continuation, homotopies, linear algebra,
error bounds and joins to [the enclosure](../b_euler_twist.py)
and [polynomial operations](../b_euler_words.py) are by hand.
[Tests](../../tests/test_b_euler_twist.py) repeat the enclosure.
[Further tests](../../tests/test_b_euler_words.py) check polynomial
examples. The dynamical and arithmetic uses are in note 144.

## 1. Two circles

Use (2) of note 144. The four poles for ordinary a are 0,a,1/a,∞.
All four meridians are unipotent by note 113 section 3. The skew
pairing on columns is constant, with matrix

    J = [ 2B₀    I ]
        [ −I     0 ].

This follows by differentiation, using symmetry of Hs. Hence
every loop matrix is symplectic. Its characteristic polynomial
is reciprocal with constant one. In particular its spectrum is
the same on columns and on the dual.

Start with small real 0 < a < 1. The germ of note 144 may be
continued here from negative a by a small half turn. The algebraic
base point z(a) stays near the original point of the unit circle.
Let M denote the physical circle about 0,a with a short connector
from z(a). We also use a circle D about a,1/a excluding 0,∞.

To compare the two, take an auxiliary base point between 0 and a.
Use simple positive meridians O and U to the left and right around
0 and a. Take D with the same base point at its left edge, enclosing
a and 1/a. U lies inside D, and O outside. These choices continue
along 0 < a < 1. The free loop of M is the product of O and U,
up to order, by joining the two adjacent disks. For a = 1/2
the three loops O,U,D can be the following squares, giving centre
and half-side respectively, with common base point 1/4.

    (0,1/4),     (1/2,1/4),     (5/4,1).

Shared parts of their vertical edges can be separated slightly.
Throughout, loops at different base points are compared by connectors.
Changing a connector conjugates a return and preserves its spectrum.

Move a once about 1 on a small positive circle, reached along
the real interval, and return. The two poles a and 1/a turn
once about each other with their labels restored. Indeed their
half-difference has a simple zero and their centre stays near 1.
In a disk about 1 rotate the inner part once, tapering to zero at
the rim. This represents the motion up to homotopy, by translating
the centre and scaling by the half-difference in the inner part.
The auxiliary point can stay outside. The stem to U gains one turn
about the pair while O and D are unchanged. Thus after k turns
the free return has spectrum that of

    O D^k U D^(−k),                                                (1)

up to changing k to −k, according to conventions for transport.
We check both signs. Cyclic interchange of factors does not
affect a characteristic polynomial.

## 2. The two independent eigenvalues of D

For generic a the eigenvalues of D are distinct and can be written

    d₁, d₁⁻¹, d₂, d₂⁻¹,

with d₁,d₂ multiplicatively independent even modulo roots of unity.
Here and below generic on a small real interval allows countably
many discrete exceptional sets. To see this continue D to a = 1
on a fixed outer contour. Its limit is the local monodromy of
the merged pole. In the local variable θ near z = 1 the equation is

    u″ + 2B₀ u′ = Hs u/(1−cos θ).

Use (u,θu′). The residue in θ is

    [ 0      I ]
    [ 2Hs    I ].

Thus the local exponents satisfy ρ(ρ−1) = 2 Hs_j on each axis.
The small-circle limit of note 113 gives eigenvalues exp(2πiρ).
The discriminants 1+8 Hs_j are 1212659/27675 and −232717/27675.
The positive one is not a rational square by the integer checks
in [the pole tests](../../tests/test_b_euler_pole.py). One reciprocal
pair therefore lies on the unit circle with irrational argument
in turns. The other pair has unequal moduli different from one.
This proves the assertion at the limit. The discriminant and
each fixed multiplicative relation on labeled simple roots
are analytic tests. Continue labels along the interval with small
detours around isolated collisions. A relation on an open piece
would reach the limit with reciprocal pairs still paired, which
is impossible. Taking the countable union proves the assertion.

## 3. Keeping track of a moving base point

Suppose the slope is algebraic. At a generic small a the projected
pair on every continued growing line satisfies a nonzero homogeneous
polynomial, as in note 144. We explain how the **based** matrices
of the continued physical loop depend on the number of twists.
All matrices in this section act on the dual.

Lift the path to near 1 along the chosen branch of z(a). Avoid
its finitely many branch points, poles and meetings with the four
punctures on the way by small detours. None of these meetings is
an identity by the starting phase. Only branch points of the
moving base point and extra coincidences need such detours here.
They cause no extra braid of the four punctures. Near 1, after
writing a−1 = v^q for a positive integer q, the base point is
meromorphic in v. Indeed finite permutation gives single valuedness
and the polynomial root bound gives at most a pole.

For n turns of v, with the approach path reversed afterwards, let
M_n be the resulting based return at the original parameter. Its
entries are evaluations of Laurent polynomials in X,Y and ordinary
polynomials in N at

    X = d₁ⁿ,      Y = d₂ⁿ,       N = n.                            (2)

In particular M_0 = M. Here is more detail on the possible connectors,
since (1) alone controls only the characteristic polynomial.

* With an auxiliary point outside the turning disk, generators
  outside are unchanged. Each generator inside takes a conjugation
  by D^(±qn). Thus every fixed word has the asserted form, by
  diagonalizing D. This also covers any fixed choice of paths
  to the disk and back, since two connectors differ by a loop.
* For the last path to the moving endpoint, first suppose its
  limit is outside the cluster at 1. Transport a short path in a
  regular disk if the limit is regular. At 0 or ∞ the path can
  acquire powers of a single meridian proportional to n, by the
  integer order in a local coordinate. A unipotent matrix to such
  a power is polynomial in n by the finite binomial expansion.
* Write c = (a+1/a)/2, r = (a−1/a)/2. If the endpoint tends to 1
  but (z−c)/r tends to infinity, it is in the annulus outside
  both poles. Choose a path from the rim descending to its radius
  and then around to its argument. The change after n turns is
  an integral multiple of n turns about both poles, given by the
  order of z−c in v. This contributes a power of D.
* Otherwise use the inner coordinate (z−c)/r with poles ±1.
  Choose the path first through the annulus to a fixed large
  radius in this coordinate. It gains q turns per circuit of v.
  Inside this coordinate the endpoint has a finite limit. Near a
  regular limit there is no further loop. At either pole the
  nonzero difference from that pole has an integer order and
  contributes powers of one unipotent meridian as before.

In these descriptions paths can be chosen first on a sufficiently
small parameter circle. The annulus counts follow by taking a
continuous argument of the endpoint while joining to a fixed
outer argument, with the radial coordinate interpolated. On the
inner part the coordinate change fixes both punctures exactly.
The return comparison includes inverses of these changes, which
have the same form. Bringing these words back along the fixed
approach path just transports their generators. This proves (2)
including when the moving endpoint itself approaches a pole.

Analytic continuation of the eigenline for each such path is
legitimate after avoiding isolated zeros of the return discriminant.
For clarity, the return with its loop transported by deformation
is locally holomorphic by the fixed-path argument of note 144.
Its discriminant starts nonzero and hence cannot vanish identically
on any continued sheet. For each integer n omit any endpoint zeros
on that sheet and detour around interior zeros. The detours do not
alter the transported path classes. This costs at most countably
many discrete exceptions in choosing the original a. No assumption
that eigenvectors come back after the twist is needed.

## 4. Why a projected line forces a Laurent monomial

Let R = ℂ[X,X⁻¹,Y,Y⁻¹,N]. Evaluation on (2) for all positive
integers detects polynomial identities in R. Indeed distinct
Laurent monomials in X,Y give distinct nonzero bases of exponential
sequences by section 2. A finite sum of these times polynomials
in n cannot vanish identically unless all polynomials vanish.
Apply powers of the shift minus each unwanted base, one more
than the degree of its polynomial. On the remaining base each
such operator preserves degree with nonzero leading coefficient.

Let A be the matrix over R representing M_n. Its determinant is
one by evaluation. Its characteristic polynomial is that of

    O Z^q U Z^(−q),                                                (3)

with Z diagonal in the D basis with entries X,X⁻¹,Y,Y⁻¹, or
with q replaced by −q. This follows from (1) and the same identity
test. In particular the polynomial is independent of N.

Each of the finitely many possible projected lines gives a
nonzero functional f on the dual, by taking its equation on the
last two entries. Form the matrix with four rows

    f,      f A,      f A²,      f A³.

At each evaluation at least one such matrix has a nonzero vector
in its kernel, the continued eigenvector. This also works if both
projected entries vanish. Thus the product of the determinants
is identically zero. Fix a factor identically zero, using that R
is a domain. At X = Y = 1, N = 0 its rank is exactly three.
Indeed in an eigenbasis of M this is a Vandermonde matrix with
columns scaled by f on the eigenvectors. At most one column can
vanish by the projected lines of note 144 section 1, and one must.

Over the fraction field the rank is therefore three as well.
The one-dimensional kernel is A-invariant by Cayley-Hamilton.
Consequently there is a root of the characteristic polynomial
in the fraction field. Such a root belongs to R by clearing
coprime denominators in a monic polynomial in this unique
factorization ring. Its inverse does too since the constant is
one. The units of R are exactly

    ν X^i Y^j,        ν a nonzero complex constant.

At X = Y = 1 the value ν is an eigenvalue of M. Replacing X by
any q-th root of unity times X leaves (3) unchanged. At X = Y = 1
this would multiply ν by that root raised to i. No ratio of
distinct eigenvalues of M is a root of unity at generic small a.
At zero this follows from the real exponents ±λ and irrational ω
(the quartic check in the pole tests), then use analytic dependence
as in section 2. Thus q divides i and likewise j.

Finally |i|+|j| ≤ 2q. Set X,Y independently equal to a large
positive number or its reciprocal according to the signs of i,j.
The matrix norm of (3) grows at most as that number to 2q.
The eigenvalue cannot grow faster. Therefore putting X^q = d₁,
Y^q = d₂ shows that one of the two single twists

    O D U D⁻¹,      O D⁻¹ U D

has an eigenvalue equal to an eigenvalue of M times **zero, one
or two factors** from the spectrum of D. Repetitions are allowed.

This condition is closed under analytic continuation as a polynomial
test. For each sign take the product of differences over all indicated
choices of eigenvalues, then multiply the two products. Symmetry in
each spectrum makes this polynomial in the characteristic coefficients.
It would vanish at generic small positive a, hence along the whole
interval to a = 1/2. We now exclude it there.

## 5. The integer calculation

Run from the repository root

    uv run python three_bodies/b_euler_twist.py

All 24 entries are True. Here is the error argument for the program.
Return to column matrices. In the z equation the residues at 0,1/2,2
are respectively

    −i [ 0    I  ],        −i [ 0       0 ],        −R₁,
       [ 0  −2B₀ ]            [ 5Hs/3   0 ]

where R₁ denotes the middle residue. Their maximum absolute row sums
total less than 20. These formulas follow by partial fractions in
note 144. The two diagonal entries in 5Hs/3 are
5·148123/83025 and −5·32549/83025.

On a step z + δw let b_p = δ/(z−p) for each pole p. Subdivide
until all |b_p| ≤ 1/4, checked with exact fractions. For the
fundamental solution Y from the identity, put S_p = b_p Y/(1+b_p w).
The series recurrence used by the program is

    S_{p,j} = b_p (Y_j − S_{p,j−1}),          S_{p,−1} = 0,
    (j+1) Y_{j+1} = Σ R_p S_{p,j}.

Write ε = 2^(−1024), m = 1056. On |w| ≤ 2 the coefficient matrix
has row norm at most 10. Integration on rays gives a bound exp(20)
on the solution. Cauchy's bound makes the tail after degree m at
w = 1 at most exp(20) 2^(−m) < ε per entry.

Each complex entry operation producing one S or Y coefficient
rounds down once per component, costing less than 2ε in modulus.
All numerators and denominators before that division are integers.
For a given computed Y sequence the S rounding errors alone cost
at most 2ε/(1−1/4) per entry. Thus the Y recursion differs from
the exact convolution on computed inputs by less than 100ε per
entry per order after division. To bound propagation, use the
maximum entry error for each Y coefficient. It is majorized
coefficientwise through order m by the scalar solution

    E′ = [5/(1−w/4)] E + 100ε Σ_(j=1 to m) j w^(j−1),     E(0)=0.

Indeed the exact convolution uses the residue row sums and
|b_p| ≤ 1/4. At w = 1 integration gives at most
100ε m exp(20/3) < 100ε m 2¹². Adding the tail gives the disk
radius in the code. The partial sums themselves are exact integer
additions.

Disk arithmetic uses the triangle inequality, bounding a centre's
modulus above by the sum of absolute components. Product rounding
adds less than 2ε, plus one unit to cover rounding down the radius.
Compose the steps in order and use J⁻¹ Dᵀ J for D⁻¹.

## 6. The spectral comparison

For the reciprocal quartics of M and D write

    X⁴ + bX³ + cX² + bX + 1 = (X² + sX + 1)(X² + tX + 1).

Thus s,t = (b ± √(b²−4c+8))/2. The discriminant disk has centre
x+iy with x > 0. A square root with nonnegative real part differs
from √x by at most (|y|+radius)/√x by factoring the difference of
squares. The code rounds √x down with integer square root, uses
this positive lower bound in the denominator and adds two units
to cover rounding of the root and the radius independently.
The final halving includes both component and radius rounding.

For each quadratic of M take the products with zero, one or two
quadratics of D, meaning the monic polynomial listing the pairwise
products of the roots with multiplicities. There are 1+2+3 choices
per quadratic of M per sign. For monic p,q this operation takes
the determinant of multiplication by X^deg(q) q(Z/X) modulo p(X).
Triangularizing multiplication by X over ℂ proves the formula,
also with repeated roots. Likewise the determinant of multiplication
by the candidate polynomial modulo the twisted quartic is their
resultant. The program computes these determinants by summing
permutations grouped by used columns. All the resulting disks
strictly exclude zero. This contradicts section 4 and proves the
proposed continuation step.

There is no numerical inference from a floating point orbit. The
remaining hand arguments include that these paths, equations and
resultants are the ones needed for the slope. This concerns the local
Euler launches only.
