# 173. A quadratic test in space without a moving frame

For the mass and binding band of [note 80](80-b-triangle-spin.md),
ten dot products suffice for a second-order test of
survival. The error is cubic in their deviation from the
circular equilateral values. This applies to tilted
launches and unequal sides together. The test checks a
matrix polynomial on the given masses before using it.

I read notes [79](79-b-high-binding.md),
[82](82-b-quarter-turn.md), [167](167-b-signed-tilt.md),
[170](170-b-rational-tilt.md) and [172](172-b-local-tilt.md).
No external sources are used. The mechanics, spectral
argument, remainder estimates and joins to the code are
by hand. [The comparison](../b_gram_graph.py) uses
[complex interval arithmetic](../b_gram_complex.py).
All upper and lower bound comparisons use rational numbers.

## 1. The reduced equations

As in note 172 use unit f d with f = (1+I₀)/2. Here I₀
is initial inertia in original units. If a survivor is
possible then 1 ≤ f ≤ 1+3δ by note 79. Use the four
three-vectors

    u = q₁−q₀,    v = q₂−q₀,    p = u′,    w = v′

in the new units, with the time unit of note 172. The
[initial data](../b_gram_start.py) use the body order
making the spin along u × v positive. This sign is
nonzero under survival by note 82. Apply note 82 at
every time to see the sign cannot change.

Let G be their symmetric Gram matrix in this order. For
the three inverse cubes a,b,c of |u|,|v|,|v−u| and mass
fractions m₀,m₁,m₂ the matrix of the four-vector evolution is

    L = [ 0  Id ]
        [ D   0 ],

    D = [ −(m₀+m₁)a−m₂c       m₂(c−b)       ]
        [     m₁(c−a)     −(m₀+m₂)b−m₁c     ].

These rows are differences of Newton accelerations. Thus

    G′ = L G + G Lᵀ.

Write x for the ten entries on and above the diagonal
of G minus the corresponding entries of

    G* = [ 1   1/2    0   −k ]
         [ 1/2  1     k    0 ]
         [ 0    k     1   1/2]
         [−k    0    1/2   1 ],    k = √3/2.

At this matrix D = −Id and G′ = 0. Use the largest
absolute entry as norm, including for complex vectors.

Under survival |x| ≤ 10⁶ δ for all future time. Indeed
each squared length differs from one by at most 60δ and
each squared pair speed by at most 300δ by notes 79
and 82 after rescaling. Each pair position dotted with
its velocity has absolute value at most 300δ. Subtraction
controls u·v, p·w and the sum u·w+v·p. To bound u·w
itself, use the two axes in the instantaneous plane along
v and perpendicular to v. The first contribution is
(u·v)(v·w)/|v|². The square of the second is

    (|u|²−(u·v)²/|v|²) (|w|²−(v·w)²/|v|²−wₙ²),

where wₙ is the component normal to the plane. Its square
is ≤ 4 · 10⁴ δ by the launch bound h² ≤ 3000δ in note
167 applied at this time and the minimum pair weight .1.
The two factors differ from 3/4 and one by at most
10³ δ and 5 · 10⁴ δ respectively. This gives the desired
accuracy in magnitude. For the sign, relative to the
unit normal n along u × v, each in-plane pair velocity
has the form λ n × q + γ q on its pair vector q,
with |γ| ≤ 400δ and ||λ|−1| ≤ 10⁵ δ by these same bounds.
The three λ have the same sign since the velocity
on v−u is w−p and the basis u,v has inverse norm below
three. Their weighted angular momentum is positive, so
all three are positive. Thus u·w is negative and v·p
positive, as required.

## 2. A check on each mass triple

[Expand the field](../b_gram_field.py) as

    x′ = A x + Q(x) + R(x)

using 1−3e/2+15e²/8 for each inverse cube, with e
the corresponding squared length minus one. Keep the
linear term A and homogeneous quadratic term Q. For
|x| below 10⁻³ the omitted remainder has norm at most
10⁴ |x|³. The symmetric bilinear form of Q has norm
at most 10³. Indeed |e| ≤ 4|x|, the scalar cubic error
is at most 4|e|³ by the third derivative, and the row
sum bound for D is at most three times the largest
coefficient. Thus the linear, quadratic and remaining
parts of L have row sums bounded by 18|x|, 90|x|²
and 768|x|³. Multiply by G* and the perturbation on
both sides to obtain the bounds, using the same product
bounds with two arguments for the bilinear part.

Set ρ² = 27(m₀m₁+m₀m₂+m₁m₂)/4. Check exactly

    m(A) = 0,   m(z) = z (z²+1)(z²+4)(z⁴+z²+ρ²).

There is no assumption here about untested masses. The
program computes A as a rational matrix plus √3 times
a rational matrix, since the derivative depends affinely
on G*. It multiplies powers up to nine in this field
and tests both coefficients of every entry.

The roots of m are distinct. They are 0, ±i, ±2i and
±α ± iβ for α² = (2ρ−1)/4 and β² = (2ρ+1)/4. In the
given mass range α > 1/2. At each root λ use the matrix

    Pλ = (m(z)/(z−λ))(A) / m′(λ).

Interpolation modulo m gives a decomposition of the
identity into projections with A Pλ = λ Pλ. The code
checks that the sum of their induced maximum row sum
norms is at most 1000 by interval bounds. Failure of
either matrix check gives no conclusion.

## 3. A quadratic approximation to the backward integral

Let X = |x(0)| and use [x]ₐ = sup exp(−a t)|x(t)| over
nonnegative time. Write N = Q+R. The linear approximation
retaining only modes without forward growth is

    y(t) = Σ_{Re μ ≤ 0} exp(μ t) Pμ x(0).

Variation of constants gives x−y by integrating Pμ N(x)
forward from zero for these modes and backwards from
infinity for the other two. The latter formula uses
boundedness under survival. With weights a = 1/8, 1/4
or 3/8 every such integral has cost at most eight times
the projection norm. Thus

    [x]_{1/8} ≤ 1000 X + 8000 · 2000 · 10⁻³⁴ [x]_{1/8} ≤ 2000 X,

Here |x| ≤ 10⁻³⁴
comes from section 1, and |N(x)| ≤ 2000 |x|². A second
use of the integral, now with weight 1/4, gives

    [x−y] at weight 1/4 ≤ 8000 · 2000 (2000 X)² ≤ 10¹⁴ X².

Since |y| ≤ 1000 X, the product bound with weight 3/8
yields

    [N(x)−Q(y)] at weight 3/8
        ≤ 10⁴ (2000 X)³ + 1000 (3000 X) 10¹⁴ X²
        ≤ 4 · 10²⁰ X³.

Apply the backward integral at zero to λ = α+iβ.
Consequently a necessary condition for survival is

    |Pλ (x(0) + ∫₀^∞ exp(−λ t) Q(y(t)) dt)| ≤ 4 · 10²⁴ X³.     (1)

This is a finite calculation. For each unordered pair
of retained modes μ,ν with coefficients a,b, use the term

    (Q(a+b)−Q(a)−Q(b))/(λ−μ−ν)

when they are different, and Q(a)/(λ−2μ) on the diagonal.
The real parts of the denominators are positive. Interval
division that cannot establish a nonzero denominator gives
no verdict. A strict violation compares a lower bound on
the left against an upper bound on the right.

## 4. The polynomial identity for all masses

The check of m(A) can also be made uniformly.
For mass fractions (a,b,1−a−b), A is affine in a,b
and ρ² is quadratic. Every entry of m(A) is a polynomial
in a,b of total degree at most nine. The
[exact grid test](../../tests/test_b_gram_family.py) checks
both rational components on all 55 triples proportional to

    (i+1, j+1, 10−i−j),     0 ≤ i,j,     i+j ≤ 9.

The sum is twelve. On the line i = 0 a polynomial vanishing
on the grid has ten distinct zeros, so it vanishes there
and is divisible by the linear factor for that line.
On i = 1 the quotient has nine zeros and degree at most
eight. Continuing through i = 9 proves the identity.

Thus for every fixed mass triple in the band, (1) holds
with some finite constant in place of 4 · 10²⁴ even
without a numerical bound on the projection norms. To
see this directly for arbitrarily small δ, replace 1000
in the integral costs by the actual finite sum, and
10⁻³⁴ in the absorption by 10⁶ δ. This suffices for
the asymptotics of [note 174](174-b-gram-directions.md).
The numerical test always requires its explicit norm bound.

## 5. Example

For the last example of note 172, masses 1,2,3,
ε = 10⁻⁴³, t = 10⁻²³ and heights 1,0, the quadratic
test proves a strict hit at 512 bits. The
[tests](../../tests/test_b_gram_graph.py) check all
six orders of the bodies and include a Kepler survivor
as a control. This test is separate from the first-order
classifier. It may return no decision even on a hit,
for instance if precision is insufficient.
