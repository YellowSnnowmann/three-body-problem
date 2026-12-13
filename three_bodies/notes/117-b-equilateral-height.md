# 117. A denominator barrier to survival near equilateral rotation

Take the planar binding range of [note 80](80-b-triangle-spin.md).
All masses, positions in two coordinates, velocities, G and the
positive floor d are rational. Put M = Σ mᵢ, P = Σ mᵢ mⱼ
summed over i < j, p = min mᵢ mⱼ/P and

    δ = 1 + 2 E d/(GP),       Ω = √(GM/d³),      k = denominator(Ω²).

Use centre energy E < 0. Assume p ≥ 1/10, P/M² ≥ 1/5 and
0 < δ ≤ 10⁻⁴⁰. Form the least common denominator D of the
components of the following four rational vectors, i = 1,2
with the first body indexed by zero,

    Xᵢ = (qᵢ−q₀)/d,           Zᵢ = (vᵢ−v₀)/(d k Ω²).

Here are necessary conditions for **every** separation to
remain at least d for all positive time, including launch.

* If Ω or Ω/√3 is rational, then (1000 δ)² ≥ (2D)⁻².
* Otherwise (1000 δ)² (10000 δ) 10 ≥ (2D)⁻⁴.

A strict violation forces a strict hit at some finite time.
The first bound has order D⁻¹ in δ and the second D^(−4/3).
Both use the initial grid alone, with no approximation to a
later state. Section 4 gives an additional restriction using
a different height which removes common factors from the
shape data.

I read the planar estimates in notes 80,
[83](83-b-velocity-uniqueness.md),
[85](85-b-shape-variance.md) and [86](86-b-planar-rate.md).
[The grid calculation](../b_equilateral_height.py) uses the
[radical comparison](../b_radical_sign.py) shared with
[b_high_binding](../b_high_binding.py).
[Chemlean](../b_equilateral_height.chem.py) checks scalar
products. The geometry, conjugations and dynamical estimates
are by hand. Section 4 uses the statement of Schmidt's
Subspace Theorem read for [note 116](116-b-reciprocal-eccentricity.md).
No other outside source is used.

## 1. Two shape components must be nonzero

Reflect the axes if necessary to make the spin positive,
as in note 86. This can be done by negating the second
coordinate, preserving rationality and the grid. Identify
planar vectors with complex numbers. Use the units of note
80 and its centre coordinates Q. The differences of Q are
Xᵢ and the differences of Q′ are Yᵢ = k Ω Zᵢ.

Suppose the floor is respected forever. Let ζ be
(1+i√3)/2 or (1−i√3)/2, choosing the sign for the
orientation of the triangle. On centred triples define

    L(W) = W₂−W₀ − ζ (W₁−W₀).

This complex linear map kills the common equilateral line
of note 80 and is injective on its orthogonal complement,
the complex shape line. Indeed its kernel is exactly the
centred configurations with second difference ζ times
the first. Its norm is at most √20 in the mass norm. Indeed the
square is at most twice the sum of the two squared
differences, each carrying weight at least 1/10. In the decomposition of note 83,

    Q = exp(iφ)(r ξ + a),
    Q′ = exp(iφ)((u+i v)ξ + c + i a).

Here a is nonzero. Otherwise the triangle would be exactly
equilateral, impossible since the ratio of two nonzero
differences of rational complex numbers cannot be ζ.
By note 86 section 2, |c−T a| ≤ 10¹⁶ δ |a|. Both T and
U = −2J−T are invertible, where J is multiplication by i.
Their determinants are α²+β² > 1 and their norms at most
4.25 by note 83 section 2 with the frequencies of note 80.
Thus each has least singular value above .2. It follows that

    L(Q′−iQ) = exp(iφ) L(c) ≠ 0,
    L(Q′+iQ) = exp(iφ) L(c+2i a) ≠ 0.

The second assertion uses c+2J a = −U a + c−T a.
It will be needed when the two square roots are dependent.

## 2. A product of small quantities

Write L* for the map with ζ replaced by its conjugate.
Use the four complex numbers

    A = L(Q′−iQ),           B = L(Q′+iQ),
    C = L*(Q′−iQ),          F = L*(Q′+iQ).

Then

    |A|, |C| ≤ 500 δ,         |B| ≤ 1500 δ,       |F| ≤ 10.

Indeed |Q′−JQ| ≤ 100δ by note 86 section 2 and both maps
have norm at most √20. Also |a| ≤ 100δ by the bound
√variance ≤ 50δ there and .7 |a| ≤ √variance from
note 85 section 3. Thus |B| ≤ |A| + 2√20 |a|. For F
use |C| and |L*(Q)| ≤ |X₁|+|X₂| ≤ 4 by note 80.

Put ν = k Ω so ν² is a positive integer. Work over
the Gaussian rationals ℚ(i). Multiplication of any of
A,B,C,F by 2D gives an algebraic integer, directly by
substitution of Xᵢ and Yᵢ = ν Zᵢ. Only the square roots
√3 and ν are needed. A product of conjugates fixed over
ℚ(i) is then a Gaussian integer after including these
multipliers. Its absolute value if nonzero is at least
one. For the last assertion, a rational complex algebraic
integer has twice its real and imaginary parts integral
by taking traces, including after multiplication by i.
The norm is integral, so the two doubled parts must both
be even by reduction of their squares modulo four.

## 3. Which conjugates to take

If Ω is rational, the √3 conjugation exchanges A and C.
Thus (2D)² |AC| ≥ 1 by nonvanishing of A. If Ω/√3 is
rational, the √3 conjugation also negates ν, taking B to
−C. Use (2D)² |BC| ≥ 1 instead. In both cases the product
before scaling is at most (1000 δ)², since 500·1500 < 1000².

If neither is rational, both sign changes are independent.
Indeed a real number in ℚ(i,√3) lies in ℚ(√3), and
squaring a+b√3 with rational a,b gives a rational number
only if a b = 0. The conjugates of A are A,C,−B,−F.
Hence (2D)⁴ |ABCF| ≥ 1. These are purely algebraic
operations on the initial data. No inequality is conjugated.

## 4. A constraint on the direction of the shape data

This version has no dependence on the square class of Ω².
Use the rational triples g,κ from note 86 section 2, with
their physical frequency taken from the initial spin and
moment of inertia. Keep the first two entries of each
triple, the third being fixed by the weight equation.
Clear common denominators and divide all four integers by
their common gcd. Write H for their maximum absolute value.
The following estimate is ineffective. For fixed rational
masses and every ε > 0, survival implies

    δ ≥ c H^(−2−ε),                   c > 0,

where c depends only on the masses and ε. In particular
a very fine grid arising solely from rescaling the four
coordinates cannot evade this test.

Indeed for the primitive integer vector X put

    R X = (3B+ρ Id)g + 4(α Id−J)κ,

using the two free entries and extending linearly. Here
the right side uses the rescaled entries, B the rational
operator in note 86 section 1, and J either quarter turn
in its rational metric. Treat the two signs of J separately.
All coefficients are algebraic. For one of the signs,
inequality (4) of that note gives |R X| ≤ C δ H by norm
equivalence. The two-dimensional kernel W of R is disjoint
from a field conjugate W′ except at zero, as follows.

* Each entry of J is a rational multiple of √3, by the
  metric determinant in note 86. In fact for metric matrix
  A a quarter turn is ±√det(A) times A⁻¹ times the ordinary
  skew matrix.
* If ρ is rational, use an automorphism fixing ρ and
  negating √3. It takes α to α or −α. If ρ is irrational,
  use an automorphism fixing ρ and negating α. This exists
  since α² = (ρ−1/2)/2 has negative image under the other
  embedding of the real quadratic field of ρ and cannot
  be a square there. Extend to include √3, which goes to
  one of its two signs. In both cases the changed matrix
  α Id−J differs from the first by an invertible matrix.
  Indeed the difference is a real combination of Id,J
  with at least one nonzero coefficient and J² = −Id.
* Subtracting the two kernel equations forces κ = 0 and
  then g = 0 since 3B+ρ Id is invertible by positivity.

For every rational linear subspace V of dimension n in
the four coordinates, the restriction of R has rank
r ≥ n/2. Indeed V meets W and W′ in the same dimension
after scalar extension, and their intersections are
disjoint except for zero. In particular no nonzero rational
vector is killed.

For H unbounded, suppose infinitely many X satisfy
|R X| ≤ C H^(−1−ε). Choose a rational V of least dimension
containing infinitely many of them. Use n free coordinate
entries on V, recovering the rest by fixed rational linear
forms. These free entries are integers, with norm comparable
to H. For n = 1 there is already a contradiction by
nonvanishing. Otherwise take r independent restrictions
of the two rows and complete to n independent algebraic
linear forms. Their product of absolute values is at most

    C' H^(n−r) H^(−(1+ε)r) ≤ C' H^(−ε r).

Schmidt's Subspace Theorem gives a finite collection of
proper rational subspaces containing these vectors,
contradicting minimality. For the remaining bounded heights
use nonvanishing on each primitive direction to get a
positive constant. This proves the claim. Only the explicit
grid tests of sections 1 to 3 are implemented. Neither
version decides all high-denominator inputs.
