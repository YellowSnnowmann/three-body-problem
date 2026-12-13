# 161. Testing the velocity series at a rational launch

In the planar band of [note 158](158-b-triangle-refinement.md)
we can now enclose the two components of the velocity error
to arbitrary order. For example, in the three_bodies directory use

    from b_triangle_graph import classify, residual
    verdict = classify(rows, order, gravity, floor)

Use exact rational inputs and a positive integer order. A result
of `"hit"` proves some future distance is strictly below the floor,
including a possible violation at launch. A result of `None`
leaves the outcome open. After passing the initial screen of
note 158, `residual` gives two pairs of rational endpoints for
the error. Increasing the order eventually detects every nonzero
error. It does not decide exact equality.

I read notes [133](133-b-shape-lines.md),
[136](136-b-elliptic-shape.md), 158 and
[160](160-b-triangle-graph.md). No new outside source is used.
The projection, tail estimate, precision argument and dynamical
implication are by hand. The links below give the Python
calculation and tests. These do not check the hand argument.

## 1. From three bodies to four arguments

Use scaled units, the reflection to positive spin and the
orientation σ of note 133. Write the sides as complex differences
in order 10, 20, 21, always subtracting the lower index from
the higher. Their weights are bᵢⱼ = mᵢmⱼ/P where P is the sum
of the three pair products. Write ⟨e,q⟩ for the weighted sum of
conjugate(e) times q. This is the mass product of note 136 since
the weighted pair sum equals M/P times the centred mass sum,
where M is total mass.

Take ζ = (1+iσ√3)/2, ξ = (1,ζ,ζ−1). Project (0,1,1)
orthogonally off ξ and divide by its positive length to give η.
Both are unit vectors. The functional L of note 133 vanishes
on ξ and takes (0,1,1) to one. Hence L(η) is positive real
and the matrix B of that note applies unchanged on the η axis.
The two vectors span the complex plane of triples satisfying
the side addition law.

For positions and velocities use the four projections Z,W
and Ż,Ẇ onto these axes. [The coordinates](../b_triangle_coordinates.py)
are obtained from

    r = |Z|,          h = Im(conjugate(Z) Ż),
    X = h²/r−1,       Y = h Re(conjugate(Z) Ż)/r,
    w = W/Z,          p = (Ẇ−Ż w) r²/(Z h).

Indeed the angular rate is h/r². After the initial screen
of note 158 the true sides and their velocities are within
2 · 10⁴ H of a rotating unit triangle, where H < 2δ.
This follows from sections 1 and 2 there including the error
of the velocity rounding. Projection has norm one, so r and
h are positive, and |X|+|Y|+|w| < 10⁶ H. In particular the
chart check at 10⁻²⁰ has ample room. Positions are differenced
before scaling and each scaled velocity component is obtained
by a signed square root of its exact square. Thus even very
large translations or boosts do not cost accuracy here.

## 2. The projected force

For the acceleration at ξ+η w the component along e = ξ or η
is exactly

    −Σ bᵢⱼ conjugate(eᵢⱼ) f(ξᵢⱼ+ηᵢⱼ w),     f(z) = z |z|⁻³.

To see this take the centred mass sum against e, substitute
the body accelerations and combine the two contributions of
each unordered pair. The factor 1/M in the acceleration
cancels the M in the inner product. This also explains why
the formula works when the three masses differ.

For each side write v = ηᵢⱼ w and expand the inverse cube as

    (1 + 2 ξᵢⱼ·v + v·v)^(−3/2).

The dot denotes the real two-component bilinear product.
Use the exact unit constant, multiply by ξᵢⱼ+v and keep the
terms of degree at least two. Projection now gives exactly
D+1, I and U−(3B−Id)w of note 160 since its constant and
linear terms are known. The [polynomials](../b_triangle_polynomial.py)
use four variables in the order X,Y,Re(w),Im(w).

Write g = Tw+H, A = diag(J,T), V = −2J−T as in note 160.
At degree n ≥ 2 the [graph calculation](../b_triangle_graph.py)
solves for the homogeneous part Hₙ by

    dHₙ(z) A z − V Hₙ(z) = [F(z,H) − dH(z) (f(z),H(z))]ₙ,

where f and F now denote the nonlinear terms in section 2 of
note 160. The right side needs only earlier orders. In F the
coefficient of H is −I/(1+X), of order at least two. The
[linear system](../b_triangle_linear.py) splits by degree k in
the two shape arguments. The eigenvalues of the operator have
real part −(k+1)α by the spectra of J,T,V. Each block is
therefore invertible. A zero right side gives zero on that block.

## 3. An error bound that keeps a factor of shape

Let s = 10⁻¹⁵. On the complex ball max(|(X,Y)|,|w|) ≤ s,
use the fixed point of note 160 with function radius 10⁻¹⁴.
Its bound (1) against the zero function gives
|F(θ)| ≤ 10⁷ (10⁻¹⁴)² exp(−θ/8). Integrate the last equation
of its section 2 against the kernel of norm at most
2 exp(−θ/2). This gives |H| ≤ 3.2 · 10⁻²¹ < 4 · 10⁻²¹ at launch.
Each homogeneous term gⱼ with j ≥ 2 has
the same bound by Cauchy's estimate on the complex line scaling
all arguments. Each vanishes at w = 0 by the fixed point
with zero shape. With (X,Y) fixed, restrict w to a complex
line through zero, divide the result by the line parameter
and use the maximum modulus principle on the disc of radius s.
This gives the extra factor |w|/s, also for vector values by
applying unit linear functionals. Thus for

    max(|(X,Y)|,|w|) ≤ R < s,      |w| ≤ W,       q = R/s,

the tail after order n is bounded in norm by

    4 · 10⁻⁶ W qⁿ/(1−q).                                                (1)

First scale all arguments to radius s and then use the shape
factor on that ball. This proves (1) even when the shape is
much smaller than the common eccentricity.

The program takes sums of absolute component bounds for the
two norms. It encloses the truncated residual p−g by outward
dyadic operations, then inflates each component by (1).
It doubles the precision on a failed pivot or when the
rounding width exceeds (1). For each fixed order all exact
divisors in the coordinate and force calculation are nonzero.
In elimination the largest certified lower bound on absolute
pivot size is used. At each stage a nonsingular limiting matrix
has some nonzero pivot in the column, and a selected pivot
therefore stays away from zero at high precision. Formally
one can pass to a subsequence with a fixed sequence of row
swaps since there are finitely many. Induction then gives
convergence at each stage. The limiting tail bound is positive
since a nondegenerate rational planar triangle cannot be
equilateral by the area formula. Thus the precision loop
terminates. As the order grows, the uniform chart check gives
q ≤ 10⁻⁵ so both errors tend to zero. Necessity in note 160
proves the strict-hit conclusion upon exclusion of zero.

## 4. An independent quadratic check

For equal masses and σ = 1, η = i conjugate(ξ).
The three ratios z = ηᵢⱼ/ξᵢⱼ have z³ = −i and their first
and second powers average to zero. In the projected shape
force, average minus conjugate(z) times

    (15/2) Re(zw)² − (3/2)|w|² − 3 zw Re(zw).

Only the conjugate(z)³ term remains, giving
−(15i/8) conjugate(w)². With α = 1/√2 we have
T = −α−i and V = α−i in complex notation. The solution is

    H₂ = (α X − Y/2) w − (5/12)(1−iα) conjugate(w)².

Indeed on the mixed term the left side in section 2 acts
on its scalar coefficient by −Y ∂X + X ∂Y − 2α, giving
−3X/2. On the last term it multiplies by −3α+3i.

Use [the exact launch](../../tests/test_b_triangle_graph.py)
from note 158 with b = 0, c = 1/10 and h there equal to
10⁻⁴¹. The earlier classifier, seven steps and the linear
truncation all return undecided. At order two the real and
imaginary components of p−g, multiplied by 10⁸⁸, are in

    (−4167, −4166),       (109012, 109013).

These are rational enclosure comparisons. The cubic intervals
are inside the quadratic ones. A [relabeling test](../../tests/test_b_triangle_symmetry.py)
also compares squared residuals across the six orders of
a triangle with masses 1,2,3. The velocities for the new
asymmetric examples in [note 162](162-b-triangle-lifetime.md)
are chosen much closer to the graph.
