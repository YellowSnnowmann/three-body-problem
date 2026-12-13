# 135. A launch equation can improve the grid exponent

Keep the rational planar problem in two fixed coordinates,
D and the high binding band of [note 117](117-b-equilateral-height.md).
Fix the masses, G and d, and assume K = ℚ(√3,Ω) has degree
four. Here are proposed necessary bounds for every survivor.
For each ε > 0 there is a c > 0 such that

    δ ≥ c D^(−b−ε).

* For **equal masses** one can take b = 1 without any
  restriction on the launch direction.
* For **any masses in the band**, impose just one fixed
  nonzero homogeneous rational linear equation on the
  eight relative coordinates. Then b = 1 works. When
  α lies outside K(ρ), one can take b = 7/8.
* More generally, impose a fixed polynomial equation with
  real algebraic coefficients on those coordinates. Suppose
  it has only simple zeros on each limiting rotation circle,
  as defined below. Then b = 1 works. When α lies outside
  K(ρ), one can take b = 8/9.

The coefficients and ε may affect c. These estimates
improve the applicable exponents 6/5 and 8/7 in
[note 119](119-b-shape-products.md). They are ineffective.
The quadratic K case already has an explicit b = 1
bound in note 117.

I read notes 117, 119 and [133](133-b-shape-lines.md)
and the statement and remark of Schmidt's Subspace Theorem
in [Evertse's notes, Theorem 7.1, p. 138](https://pub.math.leidenuniv.nl/~evertsejh/dio19-7.pdf#page=2).
I did not check a proof of the theorem. The dynamical
joins, selection of the linear forms, rank arguments
and application of that theorem are by hand.

## 1. Fixing the direction of the large coordinate

Use the notation of note 133. Work separately for both
choices of reflection for positive spin and both signs
in ζ. In the order F,A,B₁,C the transformed raw relative
coordinates of a survivor satisfy

    F = f₀ exp(iφ) + O(δ),     A,B₁,C = O(δ),     f₀ = ±2√3,
    F̄ B₁ − N(F̄ A) = O(δ²).                                     (1)

The first line with all errors zero, mapped back to raw
coordinates, defines a limiting rotation circle. It has
a parametrization linear in cos φ and sin φ. For the
polynomial hypothesis, restrict the equation to this
circle. Require that the restriction is not identically
zero and that at each zero its derivative in φ is nonzero.

By (1) the restricted polynomial at φ has magnitude O(δ),
since its derivative in the raw coordinates is bounded
near the compact circle. Its zero set on the circle is
finite, with algebraic sine and cosine by substitution
of the rational parametrization of the unit circle.
If there are no zeros, δ is bounded below. Otherwise
the derivative condition and compactness put F within
O(δ) of one of finitely many nonzero algebraic vectors f.
For each such choice we have three algebraic linear forms

    det(f,F) = O(δ),       f̄ B₁ − N(f̄ A) = O(δ²),                 (2)

counting the last pair as two real forms. In particular
the quadratic comparison in (1) now gives two linear
comparisons of the same order.

For example let (x,y) be the first position difference.
The equation d x = y² has a rational parametrization
and does not force a fixed line. On the limiting circle
cos φ = sin² φ. The derivative of the difference is
−sin φ (1+2 cos φ), nonzero at the roots. In particular
this equation gives the exponent 8/9 for masses 1,2,3
and G = d = 1.

## 2. What happens on smaller rational spaces

Let V be a rational linear subspace of the raw coordinates
of dimension n, and W its image in F,A,B₁,C. Consider a
sequence of survivors in V with δ tending to zero. Let
m be the dimension of the intersection of W with the F
coordinate plane. By (1) and compactness m ≥ 1. Each of
the four coordinate planes has the same intersection
dimension with W by the sign changes over K in note 133.
Thus n ≥ 4m. If m = 2 then n = 8.

For m = 1 choose a K-vector f spanning the intersection.
On W, det(f,F) is a linear combination of coordinates
of A,B₁,C, since it vanishes on the kernel of this
projection. Hence F = t f + O(δ) with real |t| bounded
away from zero. Substitution in (1) proves (2) even
without any polynomial hypothesis.

The two strong forms in (2), of order δ², have rank at
least one on W by evaluation on the pure B₁ line there.
When α is outside K(ρ), they have rank two. In fact take
K-vectors a,b₁ on the pure A and pure B₁ lines. The
vectors N(f̄ a) and f̄ b₁ are independent by the determinant
argument in note 133 section 5. That argument uses just
these three lines, regardless of the dimension of W.

Take r independent strong forms with r = 1 or 2 as just
guaranteed. Complete to n−1 independent forms with entries
of A,B₁,C, whose joint rank is n−1. Add one further
independent form from F. The product of absolute values
is bounded by

    O(δ^(n−1+r)).                                                 (3)

This also proves why a fixed rational homogeneous linear
relation suffices. It forces n ≤ 7, so m = 1, regardless
of the direction selected by the relation.

## 3. The full space

For n = 8 and a polynomial as in section 1 use (2).
The two strong forms have rank two since the B₁
coefficient is invertible. Complete them to six with
A,B₁,C, add det(f,F), and one independent F coordinate.
The product is O(δ⁹).

For equal masses, even without the polynomial, the
shape matrix B in note 133 is Id/2. Thus N commutes
with every complex scalar multiplication. Dividing
(1) by F̄ gives two independent real algebraic forms

    B₁ − N(A) = O(δ²).

Complete as above but use both F coordinates with
only their O(1) bounds. The product is O(δ⁸).

## 4. Applying the Subspace Theorem

If a claimed bound fails there is a sequence with
δ D^(b+ε) tending to zero. Take D tending to infinity,
since bounded D gives only finitely many bounded relative
states on the grid. Pass to fixed sign choices and,
when needed, a fixed root in section 1. Choose V of
least dimension containing infinitely many of the
sequence and keep those terms. Under the linear
hypothesis one may choose within its hyperplane.

The product bounds above are O(δˢ) with s ≥ n/b.
Indeed (3) has s ≥ n, and with the extra field
condition s = n+1 with n ≤ 7. The full space gives
s = 8 or 9 as required. The raw components are fixed
rational multiples of the grid components of note 117.
Multiply them by D and a fixed common integer to get
integer vectors in V. Choose n free coordinate entries
as an integer vector X and recover the rest by rational
linear forms. We have ‖X‖ comparable to D by (1) and
invertibility, and n independent real algebraic forms
with product of absolute values

    O(Dⁿ δˢ) = O(D^(−ε s)).

For large D this is smaller than ‖X‖^(−ε s/2).
Since n ≥ 4, the cited theorem puts the vectors into
finitely many proper rational subspaces. One of their
images contradicts minimality of V.

The fixed equation cannot be chosen anew for each
start. For arbitrary unequal masses, a sequence whose
orientations vary freely can still require n = 8.
In that case (1) retains its dependence on F, and the
two strong linear forms have not been obtained here.
