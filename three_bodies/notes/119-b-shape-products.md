# 119. A stronger grid bound from the velocity of the triangle

Keep the rational planar input, D, Ω, δ and binding hypotheses
of [note 117](117-b-equilateral-height.md). Fix the masses,
G and d. Suppose neither Ω nor Ω/√3 is rational. Write

    ρ² = 27P/(4M²),      α² = (2ρ−1)/4,      ρ,α positive.

Here is a proposed improvement of the exponent 4/3 in that
note. For every ε > 0 there is a constant c > 0 such that
every survivor satisfies

    δ ≥ c D^(−6/5−ε).                                             (1)

If α is outside ℚ(√3,Ω,ρ), one has the stronger estimate

    δ ≥ c D^(−8/7−ε).                                             (2)

The latter condition holds whenever ρ is irrational, for
example for masses 1,2,3. Indeed the field is then generated
by real square roots and the embedding negating ρ extends
to it with real image. It sends α² to a negative number.

Here survival means all pair distances remain at least d
throughout the future. Thus for any b > 6/5, all sufficiently
large D and 0 < δ ≤ D^(−b), a strict hit is inevitable.
One may replace 6/5 by 8/7 under the extra hypothesis.
These bounds are ineffective. The other two square classes
already have an explicit exponent 1 in note 117.

I read the shape calculations in notes [80](80-b-triangle-spin.md),
[83](83-b-velocity-uniqueness.md), [86](86-b-planar-rate.md)
and 117, and the statement and remark for Schmidt's
Subspace Theorem in [Evertse's notes, Theorem 7.1, p. 138](https://pub.math.leidenuniv.nl/~evertsejh/dio19-7.pdf#page=2).
I have not checked a proof of that theorem.
[Chemlean](../b_shape_products.chem.py) checks complex product
identities. The estimates, changes of variables, independence,
field and dimension arguments, and application of the theorem
are by hand. No change to the finite classifier follows.

## 1. Products that remove the rotation angle

As in note 117 reflect the axes for positive spin, and use
the scaled centred coordinates Q and their derivatives Q′.
Choose the unit equilateral configuration ξ by centring
(0,1,ζ) with ζ = (1±i√3)/2 of the appropriate orientation.
In this section J is multiplication by i. Put

    L(W) = W₂−W₀−ζ(W₁−W₀)

and let L* use the opposite orientation. On the complex
shape line orthogonal to ξ the map L is invertible. Set

    A = L(Q′−iQ),       B = L(Q′+iQ),
    C = L*(Q′−iQ),      F = L*(Q′+iQ).

We use the following consequences of the cited notes at launch,
with a,c₁ the rotating shape position and velocity (c in note 83),

    Q = exp(iφ)(r ξ + a),
    Q′ = exp(iφ)((u+i v)ξ + c₁ + J a),
    |r−1| + |u| + |v−1| = O(δ),      0 < |a| = O(δ),
    c₁ = T a + O(δ |a|),     2(α Id−J)T = −(3Bₛ+ρ Id).           (3)

Here Bₛ is the positive symmetric shape operator of note 80.
The two maps T and T+2J are invertible by note 83. The shape
cannot vanish for rational planar positions. Note 117 also
gives A,B nonzero. All implied constants may depend on the
fixed physical parameters. We need only sufficiently small δ.

It follows that

    A = exp(iφ) L(c₁),        B = exp(iφ) L(c₁+2Ja),
    C = O(δ),                 F = exp(iφ) f₀ + O(δ),
    f₀ = 2i L*(ξ) = ±2√3.

Take real and imaginary parts of the following four products,
in the displayed order. A bar denotes ordinary complex conjugation.

    F Ā,       F B̄,       C Ā,       C B̄.                          (4)

All eight entries are O(|a|). Their vector differs by
O(δ |a|) from a fixed two-dimensional linear space W.
Indeed the last two products are already that small, and
the first two are within that error of

    f₀ overline(L(T a)),      f₀ overline(L((T+2J) a)).            (5)

Let a range over the real shape plane to define W by (5)
and two trailing zeros. Projection of W onto either of
its two complex entries is an isomorphism over the reals.
Its coefficients are algebraic. Centring, the shape plane,
Bₛ and L all use only ℚ(√3) in real coordinates. This
follows from the weighted metric and the quadratic formula
for B₀ in note 80, with restriction to shape.

## 2. Rational coordinates and four conjugate spaces

Treat the eight real components of X₁,X₂,Z₁,Z₂ from note
117 as indeterminates. Differences of Q are Xᵢ and those
of Q′ are νZᵢ, where ν = denominator(Ω²) Ω. The eight
entries (4) are quadratic forms over K = ℚ(√3,ν).
They are linearly independent even over the algebraic numbers.
In fact the change of eight real variables to A,B,C,F
is invertible. Sums and differences recover L and L*
on both position and velocity, and ζ differs from its
conjugate. In these variables the products on distinct
pairs use disjoint sets of monomials, with the real and
imaginary parts independent on each pair.

View the four pairs in (4) as edges of a square with
opposite vertices F,C and A,B. Each edge carries two
real coordinates. The automorphism negating √3 swaps A,C
and B,F. Negating ν sends A,B,C,F to −B,−A,−F,−C.
Thus the conjugations act transitively on the vertices
and permute the edges, with a possible sign change on
an imaginary part when reversing an edge. These statements
use real polynomial components throughout.

Consequently the eight forms have a rational basis in
their span. In detail, expand each form on 1,√3,ν,√3ν
and take its four rational coefficient forms. Each is
a K-linear combination of the conjugate forms by adding
the four sign choices with the appropriate signs and
dividing by four times the corresponding basis element.
Conversely these rational forms span the original eight.
[Exact tests](../../tests/test_b_shape_products.py) check the
rank and denominators using just the first two complex products
for ν² = 2,5 and both signs of ζ. Choose eight independent
forms and clear fixed denominators.
Write Y for their values and R for the invertible matrix
taking Y to (4). Then

    X = D² Y

is a nonzero integer vector, since all raw denominators
divide D and the first product is nonzero for small δ.

Write W₀ = R⁻¹ W in the rational coordinate system. Its
conjugates over ℚ, expressed back in the edge coordinates
by the **same** R, include a two-plane at each vertex,
supported on its two incident edges and projecting
injectively on each. Indeed for an automorphism σ the
matrix σ(R) is the signed edge permutation times R.
Thus R σ(W₀) is σ(W) acted on by the inverse permutation.
The two nonzero determinants stay nonzero. One may work
over the algebraic closure for all these dimensions.

## 3. The dimension estimate survives every rational restriction

Let V be any rational subspace in the Y coordinates, of
dimension n, and m the dimension of V intersected with W₀.
Since V is rational its intersection with every conjugate
has the same dimension m. In edge coordinates take these
intersections at any three of the four vertices. Their
sum is direct. Along the resulting path of three vertices,
each end has an edge to the omitted vertex. On this edge
only its own summand can contribute. In a zero sum the
injective projection forces that summand to vanish. This
kills both ends and then the middle. Hence

    n ≥ 3m.                                                       (6)

If α lies outside K(ρ), there is also a conjugation
fixing K and ρ and negating α. It produces a second
plane at F disjoint from the first except for zero.
Indeed from (5) one recovers a by differencing its two
entries and inverting the real map a ↦ f₀ overline(L(2Ja)).
Thus a common vector has the same a and c₁ = T a for
both signs of α. Subtracting the two equations for T
in (3) gives 4α c₁ = 0 and then a = 0 by invertibility.
Transport both planes to C by a conjugation. The two
vertices F,C use disjoint edges, so the four intersections
sum directly and

    n ≥ 4m.                                                       (7)

In particular no exceptional rational line is contained in
W₀. The restrictions here matter because an application of
the Subspace Theorem just in dimension eight would leave
uncontrolled rational subspaces.

## 4. Integer vectors near W₀

Write θ = 2/3 in general and 3/4 when (7) applies.
We claim the stronger shape estimate, for any η > 0,

    |a| δ^θ ≥ cη D^(−2−η)                                        (8)

for survivors with sufficiently small δ. Suppose there
were a sequence with D tending to infinity violating (8)
even with cη = 1. Pass to fixed choices of reflection
and ζ. We may take δ tending to zero for the proof of
(1) and (2). For (8) alone the estimates of section 1
hold uniformly below a fixed small threshold.

Choose a rational V of least dimension containing X for
infinitely many sequence indices. Use n independent
coordinate entries on V as integer coordinates x, with
the others given by fixed rational linear forms. The
annihilator of W₀ restricts to rank l = n−m ≥ θ n on V.
Take l independent such forms and complete to a basis
of n linear forms with algebraic coefficients. By section
1 the l forms on x are O(D² δ |a|) and the others are
O(D² |a|). Hence the product of their absolute values is

    O((D² |a|)ⁿ δˡ) = O(D^(−η n)).

If n = 1 this is impossible for a nonzero integer and a
fixed nonzero form. Otherwise ‖x‖ = O(D²) gives the bound
O(‖x‖^(−η n/2)). The cited Subspace Theorem puts these x in
finitely many proper rational subspaces. One of their
images in V contradicts minimality. This proves (8) for
large D. For bounded D only finitely many scaled differences
can occur since they are bounded, and |a|,δ are positive.

Finally |a| = O(δ) in (8) gives the claimed exponents
2/(1+θ) with any positive ε by choosing η small enough.
A fixed lower bound on δ is harmless in (1) and (2).
This argument leaves the regime of arbitrarily large D
at fixed δ open. It does not certify any of the 195
original starts, which lie outside the binding range.
