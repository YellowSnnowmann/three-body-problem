# 72. A polynomial test on both sides of the critical energy

Near the rotating solution of [note 65](65-b-euler-exit.md)
we can compute the graph of [note 68](68-b-stay-graph.md)
to **every finite order** at that solution. No convergence
of the resulting series is assumed. The error bounds give
finite sign tests on both sides of the critical energy,
in the plane and in space. Here is a practical order two
version, with an example where the linear sign is wrong.

I read notes 65, [66](66-b-euler-space.md),
[67](67-b-euler-cone.md) and 68. I use no external paper.
[b_euler_jet](../b_euler_jet.py) calculates order two with
[b_euler_quadratic](../b_euler_quadratic.py) and the field
operations of [note 70](70-b-critical-series.md).
[The scalar checks](../b_euler_jet.totum.py) split the two
forces and factor the frequency products, taking the square
of the vertical frequency as D. The dynamics, estimates,
projection, differential identities
and joins to the interval exits are by hand.

## 1. How big can a motion that stays become?

Use calculation units as in note 65. Use a frame turning
at **constant unit speed** about the original third axis.
Let Y have the horizontal common and shape coordinates
U,V of note 65 and in space also the four vertical
coordinates of note 66. They include rotating derivatives.
Thus the rotating solution is zero, and Y is a rational
affine coordinate system on relative inputs. Use maximum
norm and write σ = |Y(0)|. We take σ ≤ 10⁻⁴⁸.

Write A for the full linearization, l for the row giving
the growing amplitude and v for its eigenvector with
unit first shape component. Extend these by zeros on
the other modes. Set Π = Id−v l. Thus

    Y′ = A Y + N(Y),     a = l Y,     c = Π Y,
    |l| ≤ 13,      |v| ≤ 2,       |Π| ≤ 14,
    |exp(t A) Π| ≤ 100(1+t)                 (t ≥ 0).

All these bounds follow from notes 65–66. In particular
the common horizontal block can have linear growth.

For a start that stays we claim

    |Y(t)| ≤ 10¹⁰ σ (1+t)                     (t ≥ 0).            (1)

Here are details to account for the difference between
the two moving frames. At launch each inertial common or
shape vector differs by at most 4σ in Euclidean norm from
its reference value. Thus the spin divided by I differs
from the third unit vector by at most 20σ by the two cross
products of note 67. Its length s differs from one by at
most 20σ and its direction by at most 50σ. Projection of
the common position onto the normal plane of the spin
changes it by at most 60σ. Normalizing this projection
costs at most another 70σ. Forming the other unit axis by
a cross product gives error below 200σ. Scaling by s or
1/s² and taking components therefore gives initial size
ρ ≤ 1000σ in the chart of note 67, including p and q.

We may use note 68. In particular on a STAY motion in
the normalized chart, M = sup R ≤ 33·10⁻²⁴. Integrating
the growing equation from infinity and the decaying one
from zero gives

    sup |a_normalized| ≤ 10⁶ M²,
    sup |b_normalized| ≤ 13ρ + 10⁶ M².

Hence M ≤ 516ρ + 32·10⁶ M² by (1) of note 68, so
M ≤ 520ρ. In original calculation time the chart frame
turns at Ω/s³. By note 67 its difference from unit speed
is at most 4M/s³ + 100σ. The difference of the two frame
matrices in Euclidean operator norm is consequently below
10⁷ σ (1+t). Indeed integrate the difference of their
skew generators, using norm one for both rotations and
including the initial error and the axis tilt. Undoing
the scale and reconstructing the four vectors now gives
(1). The reconstructed j differs from one by at most 3M,
and conversion to rotating derivatives only adds a
position component. The argument works also for real
inputs in the given ball.

## 2. An explicit quadratic error

Let N₂ be the quadratic part of N. Put

    Q(c) = ∫₀^∞ exp(−λt) l N₂(exp(t A)c) dt,       l c = 0.
    H(Y) = a + Q(c).

For STAY we have

    |H(Y(0))| ≤ 10⁶⁰ σ³,       |a(0)| ≤ 10³⁴ σ².                  (2)

To verify this, on the whole STAY path use

    |N(Y)| ≤ 10¹⁰ |Y|²,       |N(Y)−N₂(Y)| ≤ 10¹³ |Y|³.

For |Y| < .001 the first bound follows from note 66.
For the second, on each complex line through zero in
a unit real direction, take the disc of radius .01.
Each pair displacement changes by at most .025 per
component. The change of its bilinear square from b²
is at most .05 b + 3·.025² < b²/4 for .5 ≤ b ≤ 1.5.
The projected forces have modulus below 1000 by the
distance formula and projection cost below three.
Summing the Cauchy tail gives the second bound. Outside
this small real ball the STAY estimates above give
|Y| ≤ 10, gaps above .48 and |N| ≤ 1000 by substitution.
For N₂ we can use |N₂(Y)| ≤ 10⁵ |Y|² everywhere by
note 66 at zero and homogeneity. These prove both bounds.

Integrate a backwards using boundedness of Y, then c
forwards with Π. From (1) we obtain

    |a(t)| ≤ 10³³ σ² (1+t)²,
    |Y(t)−exp(t A)c(0)| ≤ 10³⁵ σ² (1+t)⁴.

Indeed the first integral costs at most
13·10³⁰ ∫₀^∞ exp(−u)(1+u)² du = 65·10³⁰.
The second costs at most 100·10³⁰ t(1+t)³ besides
the growing vector contribution. For the quadratic
difference use

    |N₂(Y)−N₂(Z)| ≤ 2·10⁵ (|Y|+|Z|) |Y−Z|

by polarization of unit vectors. Take Z = exp(t A)c(0)
of norm at most 100σ(1+t). The integral of
exp(−λt) l [N(Y(t))−N₂(Z)] therefore costs at most

    13 (10⁴³ + 4·10⁵⁰) σ³ ∫₀^∞ exp(−t)(1+t)⁵ dt < 10⁶⁰ σ³.

Its negative equals H at launch, proving (2).

## 3. Sign and orientation

For |Y| = σ ≤ 10⁻⁹⁰ the following tests are sufficient.

* H(Y) > 10⁸⁰ σ³ implies permanent escape with no hit.
* H(Y) < −10⁸⁰ σ³ implies a strict hit.

To prove the first, vary a upwards at fixed c until
a = 20σ. Throughout, |Y| ≤ 54σ and H increases at
unit rate. By (2) there is no STAY point. The two strict
outcomes are open here by note 68, so the outcome cannot
change. Now move along the straight ray from this endpoint
towards zero, excluding zero. By the second bound of (2)
there is again no STAY point. At sufficiently small
positive multiples the outcome is escape, since the
linearization of the signed function in note 68 is l.
Indeed the normalization acts to first order as the
identity on shape coordinates at zero shape. Repeat with
decreasing a and endpoint −20σ for the other sign.

For clarity, openness and the trichotomy here use sections
1–3 of note 68 through inequality (3), valid on the whole
stated normalized ball. We need no explicit radius from
the subsequent implicit function theorem. At zero shape,
meaning all shape components including the vertical ones
vanish, the Kepler test applies as in note 65, also in
space by rotating the orbital plane.

## 4. Doing the integral exactly

Write X,Y₁ for the two common horizontal displacements,
x,y for the shape displacements and T,Z for the heights.
The only required components of N₂ are the two horizontal
shape accelerations. With D,β from note 66 these are

    D(−6 X x + 3 Y₁ y + 3 T Z) + β(−3 x² + 3(y²+Z²)/2),
    3 D(X y + Y₁ x) + 3 β x y.

Expand each pair force to degree two as in section 4 of
note 68. The pure common term projects to zero, the mixed
one uses the shape eigenvalue D and the shape square uses
the same signed offset sum β as in note 66.

Let f(t) = l N₂(exp(t A)c). The polynomial M below kills
f when evaluated at differentiation in t. Multiply all
the displayed factors in the variable r.

    (r+λ)² (r²+ω²)²
    ((r+λ)²+1) ((r²+ω²+1)²−4ω²)
    (r+2λ) ((r+λ)²+ω²) r (r²+4ω²)
    ((r²+D+1)²−4D) (r²+4D).

Indeed common horizontal motion has a linear polynomial
and frequency one. Horizontal shape has only the decaying
exponential and frequency ω. Their products give the first
two lines. Shape squares give the third. Vertical products
have frequencies √D±1, 2√D and zero, already included
using the last line and the factor r. There is no product
of two common modes.

The code applies the polynomial

    [M(λ)−M(r)] / [(λ−r) M(λ)]

in differentiation to f at zero. M(λ) is nonzero. The
result is Q since applying λ minus differentiation gives
f, and all terms have at most polynomial growth. Integrate
with the exponential weight to see this directly. Derivatives
of f at zero use powers of A and the product rule, evaluating
mixed terms by polarization. All entries belong to ℚ(λ).

## 5. Four starts where the linear sign gives the wrong exit

Put h = 10⁻¹¹⁰, B = 10²²⁰ and choose e = ±1. Define

    b = (floor(B √(9D²−8D)) + e) / B,
    p₀ = 4(D−1)/(3D−4+b),
    U = (0,10 e h,0,0),        V = (0,h,p₀ h,0).

Use either zero heights or (T,T′,Z,Z′) = (0,0,h²,0).
All coordinates are rational. The square root is irrational,
so b is strictly on the side e of the root. Thus the linear
amplitude has sign −e by (1) of note 65.

[The tests](../../tests/test_b_euler_bending.py) check
that all four are above the critical level, still with
negative energy by proximity. The previous tests in
notes 65–67 leave them open. The new test gives **escape
for e = 1 and a hit for e = −1**, in both dimensions.
A sign of the *linear part* alone would therefore be
unsafe. The sufficient linear test in note 65 already
had an error check.

~~~sh
uv run pytest tests/test_b_euler_bending.py tests/test_b_euler_quadratic.py tests/test_b_euler_jet.py
~~~

## 6. Higher orders without a regularity assumption on the graph

Here is an algorithm for every fixed m ≥ 1. The implementation
above only needs m = 2. Construct a polynomial G through
degree m in c on the kernel of l, beginning at degree two.
Use A on this kernel and solve, through degree m,

    DG(c) [A c + Π N(c+v G(c))] = λ G(c) + l N(c+v G(c)).       (3)

All operations take place over ℚ(λ). At degree j the new
linear operator is λ times identity minus differentiation
along A c. Its eigenvalues over the complex numbers are
λ minus sums of j nongrowing eigenvalues. Indeed triangularize
A and order the monomials lexicographically. None is zero.
This gives compatible polynomials at every order by solving
linear systems. Use a basis of the kernel over the same
field, for example by eliminating the p coordinate in V.

Here is a direct error bound showing that these are the
coefficients of the actual threshold. For W = a−G(c)
differentiate along the equations, keeping all terms.
For some computable r in (0,.001) and C ≥ 1, when |Y| ≤ r,

    W′ = k(Y) W + E(c),       k(Y) ≥ 1,     |E(c)| ≤ C |Y|^(m+1),
    |W| ≤ 1.

In fact E is the derivative at a = G(c), of order at
least m+1 by (3). The derivative with respect to a of
the expression for W′ is λ at zero. Average it on the
segment from G(c) to a. To find constants, halve r until
interval substitution certifies the two strict bounds
k > 1 and |W| < 1 and all denominators and distance
squares are positive throughout the boxes involved.
Use c = Π Y also in E and bound its partial derivatives
of order m+1 by the same arithmetic. The sum of bounds
divided by the respective multi-index factorials suffices
for C by Taylor's formula. This terminates by continuity
and strictness at zero, using the positive square roots.

For STAY let σ ≤ r/(2·10¹⁰), with σ positive. Apply (1)
up to time T = r/(2·10¹⁰ σ). Integrate W back to launch.
With j = m+1 this gives

    |W(0)| ≤ exp(−T) + C (10¹⁰ σ)ʲ ∫₀^∞ exp(−t)(1+t)ʲ dt
           ≤ [j! (2·10¹⁰/r)ʲ + 3 C (10¹⁰)ʲ j!] σʲ.             (4)

The bracket can be rounded up to an integer. This argument
uses no convergence in m. It works for arbitrarily large
fixed m even if the radii shrink to zero.

For the sign test multiply this integer by 54ʲ, and require
54σ ≤ min(10⁻⁴⁸, r/(2·10¹⁰)). Compare W with the two
opposite bounds at this σ as in section 3. The same paths
prove that strict signs beyond the bounds give the same
outcomes. The ray argument still uses just (2). Only a
finite list of polynomial signs is needed for each order,
since the maximum absolute coordinate is piecewise linear.

Finally use z for all coordinates except p of V, now
writing u = p. This choice differs from the one in note 68
by adding the known y coordinate. The derivative of W
with respect to u at zero is l applied to the p basis
vector, strictly positive. Formal implicit solution gives
a series u = ĝ(z) over ℚ(λ), compatible for all m. Its
degree m truncation differs from the true STAY graph by
O(|z|^(m+1)). Indeed that graph is C² through zero, so
|Y| = O(|z|) on it. Use (4) and the mean value theorem
in u, since the polynomial W at the truncation also
vanishes through degree m. Conversely every input left
over by the sign comparison satisfies

    |u−ĝ_≤m(z)| = O(σ^(m+1))                                    (5)

as σ tends to zero at this fixed order. The constants in
(5) need not be used in making the sign test.
