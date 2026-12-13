# 151. The second order change of shape cannot be algebraic

[Note 148](148-b-euler-split.md) found a two-dimensional plane of
algebraic shape variations killed by the growing row at each common
orbit. Here is a proposed obstruction to continuing that plane to
second order. It is local at the rotating orbit. It will allow all
four shape coordinates to vary in [note 152](152-b-planar-dimension.md).

I read [notes 65](65-b-euler-exit.md), [67](67-b-euler-cone.md),
[113](113-b-euler-phase.md), [114](114-b-phase-reversal.md),
[115](115-b-bounded-phase-count.md) and 148. No external paper is
needed here. The variational equations, the formal graph identity,
the pole analysis and the lift from modular arithmetic are by hand.
[Python](../b_euler_bending.py) uses [quadratic coefficient matrices](../b_euler_tensor.py).
[The operator tests](../../tests/test_b_euler_tensor.py) evaluate
polynomials directly. [The obstruction tests](../../tests/test_b_euler_bending_obstruction.py)
include a second prime. The programs do not establish the dynamical
interpretation of the matrices.

## 1. The statement

Use the normalized planar chart of note 67, with common coordinates
C = 1/r−1 and P the radial speed. Write B for the quarter turn.
For the shape use the variables Y = (U,V) of note 113. More precisely
define these by taking the shape position and inertial velocity in
the moving axes to be

    r U,          P U + (V+B U)/r.

This is an invertible rational change near zero. At first order in
shape, V is the derivative of U in the common angle. Write W for
the formal invariant graph expression in note 115 section 1 in
these coordinates. Expand in **shape** degree with coefficients
formal in C,P,

    W = l Y + W₂(Y) + terms of shape degree ≥ 3.

There is no constant term. By note 144 section 1 and note 146
section 3, l is the growing eigenrow up to multiplication by a
formal unit. Its entries need not be algebraic. Use the projections
Π₊, Π₋ onto the planes V₊, V₋ of note 148, with the square root
positive at zero. In particular l Π₋ = 0.

Let F be the fraction field of ℂ[[C,P]] and work in an algebraic
closure of F. Call a coefficient algebraic here if it is algebraic
over ℂ(C,P). The claim is that there is **no algebraic homogeneous
quadratic map** H from V₋ into V₊ satisfying

    l H(Z) + W₂(Z) = 0       for all Z in V₋.                      (1)

This is a statement about second order contact with the graph.
There is no invariance requirement on H.

One fact we will use is that l kills no nonzero algebraic vector
in V₊, even over this larger field. In an algebraic basis of V₊
the ratio of its components is transcendental over ℂ(C,P).
Indeed choose the basis by projecting two constant vectors
independent after projection at zero. A polynomial relation after
clearing denominators would restrict to one on a generic line
P = b C, since we can keep a nonzero coefficient nonzero there.
This contradicts note 148 section 3. The assertion is unchanged
by extending the algebraic coefficient field.

## 2. Why contact would force invariance to this order

Use the independent variable with derivative in physical time
equal to 1/r². On the common plane it is the true angle. Up to
terms of shape degree at least two, differentiation on the common
coordinates is

    ∂ = −P ∂_C + C ∂_P.

The shape equation through degree two is

    Y′ = A Y + G(Y) + O(shape³),
    A = [ 0            I ],        Hs = diag(1+2D,1−D),
        [ Hs/(1+C)   −2B ]
    G(Y) = (3β/2)/(1+C) (0,0,−2U₁²+U₂²,2U₁U₂),

where D = 60224/27675 and β = 10133399396/2613876075 is the
nonzero coefficient of note 114.

To check the orders here, spin elimination in note 67 changes
the common angular speed from 1/r² by terms quadratic in shape.
The common force has no linear shape part by the decoupling
of note 113 at every radius. Replacing the common motion by its
Kepler equations in differentiating the linear change of shape
variables therefore costs only shape degree three. Use note 113
section 2 for the linear part. At radius r with shape displacement
r U the shape acceleration is 1/r² times its expression at radius
one with displacement U by homogeneity. The quadratic position
force at radius one is the one in note 114 section 1. Conversion
to the angle equation multiplies acceleration by r³, leaving
the factor r. These computations use the actual instantaneous
C,P. No assumption of a fixed Kepler orbit for perturbed data
is made.

Write H also for the extension H(Π₋Y). For a matrix A put

    L_A H(Y) = A H(Y) − DH(Y)[A Y],

where D in DH differentiates just the quadratic argument.
The projections obey ∂Π = AΠ−ΠA by note 148. Hence the expression

    T = ∂H − L_A H − Π₊ G(Π₋Y)                                    (2)

takes values in V₊ and depends only on Π₋Y. For example along
a linear solution Z in V₋ the derivative of H(Z) minus A H(Z)
lies in V₊ by differentiating Π₊ H(Z) = H(Z). The projections
also intertwine the input linear transport.

The derivative ∂ extends uniquely to algebraic elements by
implicit differentiation of their separable equations. Suppose
(1) holds. On the formal parametrization Y = Z+H(Z), Z in V₋,
W vanishes through degree two. Differentiate along the common
field and

    Z′ = A Z + Π₋ G(Z).

This preserves the moving plane and cannot lower the order of
the vanishing. For the actual field the derivative of W also
vanishes through degree two since that derivative is a scalar
multiple of W by note 115. The two shape derivatives differ in
degree two by T(Z). The difference of common fields contributes
only in degree at least three since W has no constant shape term.
Subtracting gives l T(Z) = 0. All coefficients of T are algebraic,
so section 1 implies T = 0. This proves that the second order
contact alone would force the stated invariance equation.

## 3. Reducing to one complex variable

Divide H by 3β/2 from now on, and write Q(Y) for
(0,0,−2U₁²+U₂²,2U₁U₂). Equation (2) gives

    ∂H = L_A H + Π₊ Q(Π₋Y)/(1+C).                                 (3)

This is linear in the forty ordinary coefficients of H. Its data
are in K = ℂ(C,P,√Δ), with Δ from note 148. If it has an
algebraic solution it has one in K. Average over the conjugates
in a finite normal extension containing the coefficients.
Differentiation commutes with those conjugations by uniqueness
of the extended derivation. The right side has fixed forcing.

Use x = (C+iP)/2 and y = (C−iP)/2, so C=x+y, P=(x−y)/i,
∂ = i x ∂_x − i y ∂_y. Expand K in Laurent series in y with
coefficients rational in x. This uses C²+P² = 4xy and the
square root with nonzero positive constant in (1) of note 148.
The expansion is a field embedding by the formal square root
expansion at the origin. A and the forcing are regular in y
over ℂ(x).

There can be no negative lowest y order k in a solution of (3).
Its coefficient H_k(x) would satisfy

    i x dH_k/dx − i k H_k = L_(A(x,0)) H_k.

At its first Laurent power xʲ at zero, i(j−k) must be an
eigenvalue of L_(A(0,0)). These eigenvalues are differences of
one exponent and a sum of two exponents from ±λ, ±iω. None is
an integer multiple of i. Indeed cancellation of all real parts
leaves an odd number of imaginary terms, and ω is irrational
by note 145. Thus the constant term in y gives a rational
solution of

    i x H′ = L_(A(x)) H + F(x)/(1+x),                             (4)
    A(x) = A at C=x, P=−ix,     F(x) = Π₊ Q(Π₋Y) there.

The entries of each projector on this line are polynomials
of degree at most two by note 148. Thus F has degree at most six.

## 4. A very small polynomial bound

A rational solution of (4) cannot have a pole at an ordinary
point by comparing the leading derivative with the right side.
At zero the same exponent test as above forbids a pole.
At −1 the residue of A is square zero, so the residue operator
on quadratic maps is nilpotent. For instance triangularize the
residue and use the same differences of diagonal entries as in
section 3. A pole of order j > 0 would require a nonzero
eigenvalue i j of that operator. The forcing has at most
a simple pole there.

Consequently the solution is polynomial. At infinity A tends to

    A₁ = [ 0    I  ]
         [ 0   −2B ].

The exponents of A₁ are 0,0,2i,−2i. The forcing grows at most
as x⁵. A polynomial of degree j > 6 would require i j among
the differences for A₁, all of magnitude at most six.
Hence degree six suffices to test every possible solution.

## 5. An inconsistent last equation

Write A₀ = A(0), so (1+x)A = A₀+x A₁. For 0 ≤ j ≤ 6 solve

    (i j I − L_A₀) H_j = F_j − (i (j−1) I − L_A₁) H_(j−1),         (5)

starting with H_(−1) = 0. The required last equation is

    (6i I − L_A₁) H₆ = 0.                                          (6)

Every square matrix on the left of (5) is invertible in
characteristic zero by section 3. The unique coefficients therefore
belong to ℚ(i,√(9D²−8D)). The second generator is real irrational
and the field has degree four. Reduction at 181 is defined on
the initial constants by

    D ↦ 53,       i ↦ 19,       √(9D²−8D) ↦ 28.

Both quadratic equations hold and all denominators in the
projectors are invertible, including 3D+1 and the radical.
The calculation checks full rank modulo 181 at **every** step,
so the recursive solutions reduce as well. Equivalently use
Cramer's rule and adjoin inverses only of elements reducing
to nonzero residues. A singular reduction would not suffice.

Run from the root

    uv run python three_bodies/b_euler_bending.py

The first coefficient on the left of (6), output one and input
monomial U₁², is **27 modulo 181**. In particular (6) fails.
The code forms F by evaluating the two projections and Q at seven
distinct x values and interpolating, valid by the degree bound.
For L_A it acts on each output basis vector times each of the ten
quadratic monomials, including both derivative contributions for
a square. Elimination is over the prime field. The second test at
193 gives 138 in the same entry. Either computation excludes the
algebraic solution. This proves the proposed obstruction.

It rules out continuing the whole plane with algebraic quadratic
coefficients over the common variables. It does not rule out a
single exceptional initial state or a smaller algebraic family.
