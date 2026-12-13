# 168. A nonzero rational obstruction for tilted equilateral launches

Use the mass and binding band of [note 80](80-b-triangle-spin.md)
and rational spatial data. Suppose the initial triangle is
equilateral and its normal velocity in the centre frame is
nonzero. There is a rational test using just two directions.
Write g for the triple of squared normal velocity differences
with weighted mean removed, and k for the three displacement
and velocity dot products, also with weighted mean removed.
Use physical units. The weights are the normalized pair
products of the masses.

For survival k must be nonzero. For any such k, the rational
number F below satisfies

    F ≠ 0,           survival implies |F| ≤ 10²⁸ δ.               (1)

Each triple can be multiplied independently by a nonzero
factor without changing F. Thus for **every fixed pair of
rational directions** there is a positive explicit cutoff
on δ below which every start hits, with no restriction on
any input denominator. The test also covers varying
directions of bounded complexity as described in section 4.

I read notes [84](84-b-equilateral-tilt.md),
[86](86-b-planar-rate.md), [118](118-b-rate-planes.md),
[159](159-b-triangle-margin.md) and [167](167-b-signed-tilt.md).
No external paper is used. The operators, arithmetic and
dynamical estimates are joined by hand. [Chemlean](../b_tilt_angle.chem.py)
checks the cubic coefficients and a determinant identity.
[Python](../b_tilt_angle.py) evaluates the rational number.
[The classifier](../b_high_binding.py) tests (1) by the sign
of the radical sum, without rounding δ.

## 1. The cubic in the rate plane

Use the shape-to-gap isometry L, gap operator B = L Lᵀ and
rational metric [ , ] of note 86 section 1. In this metric
B is self-adjoint with trace one and determinant ρ²/9, where

    M = Σ mᵢ,     P₀ = Σᵢ<ⱼ mᵢ mⱼ,     ρ² = 27 P₀/(4 M²),
    α² = (ρ−1/2)/2,          β² = (ρ+1/2)/2.

Take J to be the transported positive quarter turn. Its
matrix entries are in ℚ(√3) by the metric determinant in
note 86. The tilt vector D(z) of note 84 maps under L to
3/2 times B applied to the centred squared normal differences
in scaled units. Thus its direction is that of

    d = B g.

Indeed normal velocity contributes nothing to the first
derivatives of the squared gaps, and D uses its squares.
The centred triple g is nonzero since three real heights
cannot have all pair differences equal in magnitude except
when constant. The vector k is a multiple of L c. It must
be nonzero for a survivor by note 84.

Transport the matrix U of note 167 to the same plane. Put

    S = (3B−1.5 Id)/(1.5+ρ).

Then U = α Id + N, where N = α S + J(S−Id), by the
formula for T in note 159 and U = −2J−T. We have
N² = −β² Id from the characteristic polynomial. Cubing gives

    U³+4U = α(3−ρ) Id + (3+ρ) N,
    (1.5+ρ)(U³+4U) = α P + J Q,
    P = (9+3ρ)B − ρ² Id,       Q = P − (9+6ρ) Id.                (2)

The operators P,Q commute and are self-adjoint. Moreover
P is positive definite and Q is negative definite. Indeed
S has eigenvalues ±√((1.5−ρ)/(1.5+ρ)), of modulus below one.
Use Q = (1.5+ρ)(3+ρ)(S−Id). For P the eigenvalues divided
by 1.5+ρ are 3−ρ plus or minus (3+ρ) times that square root.
Positivity follows from

    (3−ρ)²(1.5+ρ) − (3+ρ)²(1.5−ρ) = 2ρ³ > 0.

## 2. An algebraic angle cannot vanish

For det(x,y) = [Jx,y] use

    f = (α² det(Pk,d)² − [Qk,d]²) / ([k,k] [d,d]).             (3)

The determinant square equals [Pk,Pk][d,d]−[Pk,d]².
Thus f belongs to ℚ(ρ). Set F = f if ρ is rational and
F = f times its conjugate under ρ ↦ −ρ otherwise.

If f = 0, either α belongs to ℚ(ρ,√3) or both det(Pk,d)
and [Qk,d] vanish. The first possibility is excluded by
note 118 section 1 for every rational mass triple. The
second would make d parallel to Pk and perpendicular to
Qk. This is impossible since [Pk,Qk] < 0 by simultaneous
diagonalization and the signs in section 1. Hence F is
nonzero. Squaring the determinant in (3) avoids any choice
of orientation in the arithmetic.

## 3. Bounding the rational number

For the estimate we may rescale k to L c(0)/h² and d to
L D(z/h) by the separate homogeneity. Note 84 gives
|k| ≥ 10⁻⁴. By (1) of note 167 and (2) above,

    |(α P + J Q) k + 2 (1.5+ρ) d| ≤ 3 · 10¹⁸ δ.

Indeed ‖U‖ ≤ 4.25, so ‖U³+4U‖ < 100. Taking the
determinant with d bounds one factor of the numerator of
(3) by 3 · 10¹⁸ δ |d|. The other factor has norm at most
52 |k| |d|, since ‖P‖ ≤ 16, ‖Q‖ ≤ 36 and α < 1.
We obtain |f| < 2 · 10²⁴ δ. The same operator bounds hold
after replacing ρ by −ρ in P,Q since ‖B‖ ≤ 1 and ρ ≤ 1.5.
Also the conjugate of α² has absolute value at most one.
Therefore |f conjugate| ≤ 16²+36² < 1600, proving (1).

## 4. Arithmetic consequences

In particular the denominator of F is at least 10⁻²⁸/δ.
For fixed masses let H₁,H₂ be the largest absolute entries
of primitive integer representatives of the two directions
g,k. With e = [ℚ(ρ):ℚ] equal to one or two,

    H₁ H₂ ≥ c δ^(−1/(2e))

for a positive effective constant depending on the masses.
Indeed, on the primitive triples the numerator before
division in (3) has coefficients in a fixed number field.
A fixed positive integer clears these coefficients in an
integral basis, or directly in the basis 1,√n for a
squarefree positive integer n. Its nonzero product over
embeddings then has absolute value bounded below by that
integer to power −e. The denominator product is at most
a fixed constant times (H₁ H₂)^(2e) by the metric formula.
For e = 1 the same argument uses just integer clearing.

For the direction of g one may start with a primitive
integer triple of normal velocity differences of height H.
Squaring and centring costs at most a fixed factor times H².
The normal itself need not be a rational unit vector. The
cross product of two rational sides supplies a rational
representative, and normalization multiplies the three
squares by the same factor. This proves a corresponding
necessary lower bound on H² H₂.

## 5. A family beyond the fixed angular tolerance

[The tests](../../tests/test_b_tilt_angle.py) check the
arithmetic on equal and unequal masses, including all
permutations. In the equal mass case for perpendicular
directions the answer is 81/8 and for parallel directions
it is −729/4.

For another test take the positions and masses of note 166,
A = 10^(−n) and N = 10^(n+10) in its gravity and floor
formulas. Change the common dilation coefficient from A/5
to A/2. Keep the tilt coefficient A/100 and add the
shape direction of note 167 with t = 1 and the new h².
Both directions are independent of n. The exact comparison
gives

    624721 < 10⁴⁰ F < 624722.

The signed test alone leaves the examples at n = 72 and
90 undecided. Condition (1) excludes both. More generally
**every** rational equilateral start with these directions
and masses in the band has a strict hit if δ ≤ 10⁻⁶³.
The test at n = 41 leaves that launch undecided. The
obstruction does not settle arbitrary rapidly varying
directions.
