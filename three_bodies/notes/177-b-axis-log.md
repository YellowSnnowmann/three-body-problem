# 177. The missing direction for unequal masses

Here is a proposed extension of [note 126](126-b-four-derivatives.md).
Delete the projection condition in its section 4. Thus in the
plane **or in space**, only

    |m₁−m₂| ≥ R^(−α),         (r−A)²+D² ≥ R^(−α)

are needed in (6). Keep the other assumptions, including
compactness, positive floor, spin slack, outward velocity box
and polynomial height. The conclusion is still a uniform finite
order test for a safe return or permanent fast escape at large
radius. The order, exponent and threshold are ineffective.

In particular the third body may head straight up the normal
to the plane of the ellipse. The first four derivative tests
then see nothing. One order later an angular correction can
cancel a whole sum of interactions. We go one order further.
Differentiating a power of the radius **before** cancelling a
prime gives the derivative of a logarithm. Its dependence on
time cannot come from either of the preceding orders.

I read the clock and prime arguments of [notes 122](122-b-eccentric-clock.md),
[124](124-b-prime-clock.md), [125](125-b-exterior-descent.md),
126, [127](127-b-even-residue.md) and [128](128-b-transverse-launches.md).
No outside source is used. The denominator count, symmetry,
formal series argument and joins to the descent are by hand.
[Chemlean](../b_axis_log.chem.py) checks scalar identities and
determinants. The [response test](../../tests/test_b_axis_response.py)
checks finite Kepler derivatives with exact fractions. Neither
checks the general normal form calculation.

## 1. Work on an algebraic arc

Use the units and variables of note 125 with variable masses
as in note 126. Suppose there is a formal tie J = 0 on an
algebraic arc with algebraic number coefficients, s = t^b,
b a positive integer. Write w = e·z. At t = 0 require

    A = m,       w(K+w²) h₊h₋ (m₁−m₂) det Gram(q,u) ≠ 0,

and nonzero masses, m and K. Use the physical polynomial
identities including e² = 1. In particular r is a unit
on the arcs we use, by the distance floor with its reciprocal
adjoined. All squares and products are bilinear.

Use infinitely many reductions to the prime field as in
note 124 section 4, retaining all the indicated units and i.
Fix one sufficiently large such prime p. In what follows
O(s^k) on a series means divisibility by t^(bk), even if
intermediate powers of t occur. The leading energy gives

    z² = 2K + O(s²),

since J starts with s²(z²/2−K) and has no cubic term.
Use the two signs σ and write

    h_σ = (r−A−σ i D)/2,       g_σ = (q−C−σ i P)/2,     P = r u.

Take j from 1 to 6 and put L_j = 2p+1+3j. Work with
p^j J through order L_j+2 in s before substituting the arc.
Note 126 section 1 applies for any of these fixed j. The
coefficients below L_j are integral and vanish modulo p.
At L_j the residue, omitting the common factor −(−A)^j/(fm), is

    Σ_σ (σ i)^(−j) c M_(p−2) σ i h_σ^(p−1) g_σ·v_j,              (1)

where v_j = B₀^j V at Y = e, V = z and

    B₀ = V·∂_Y − K Y/R³·∂_V,      B = V²/2−K/R.

All terms through L_j+2 are integral after the multiplication,
as detailed below. Thus (1) must vanish modulo O(s). The
moment M_(p−2) is a unit by the split reduction in note 124.

In the odd rows j = 1,3 the same vector combination of
h_σ^(p−1) g_σ occurs up to sign. In the even rows j = 2,4
the difference occurs up to a unit. By the four rows of
note 126 section 2, each combination has zero product with
both e and z modulo O(s). Indeed the two matrices of
coefficients on e,z are invertible by w(K+w²) ≠ 0 and
z² = 2K at zero. Hence

    g_σ·e = O(s),       g_σ·z = O(s),        d = z−w e = O(s).      (2)

For the last assertion g₊,g₋ span the inner plane, since
q−C = (A/r)q−D u. The Gram determinant there is a unit.
The plane case is impossible already. In space g₊,g₋,e
give a basis at zero and d is orthogonal to e. In particular

    w² = 2K + O(s²).

This argument imposes no bound on outer angular momentum
in the original real family.

## 2. Which terms can reach the next two orders?

Use G₀+Z+H after the preliminary change and normalization
strictly below 2p, as in note 126. Write H_a^σ for the
frequency σ p of order a, including the radial power. Use
a cutoff 2p+21 and p sufficiently large. All factorials
are integral units and only frequencies ±p can cause a
bad division. Use the high order linear recurrence of
note 126, followed by the lower inverse transformations.
Each bracket is paired with a division by σ i p.
The outer bracket with Z₂ acts by −A B₀ and costs three.

For clarity, an inner bracket with Z₂ or Z₄ costs two or
four and cancels a division. Indeed these terms are constant
multiples of A B and A B² with mass dependent coefficients.
The outer Z₄ bracket costs five and has a factor B. There
are no orders three or five in Z. Other brackets cost at
least six. Starting at a ≥ 2p+1 we therefore need at least
j uncancelled brackets, of total cost at least 3j. Only
at a = 2p+1 can we afford an extra two. These two pay for
one inner Z₂ bracket, replacement by an outer Z₄ bracket,
or the order two part of the inverse preliminary dilation.
All have a factor B, preserved by B₀, so contribute zero
at the constant point. Only that point is used at L_j+2.
All later inverse steps start at cost six and the inverse
outer shift starts at three.

At a = 2p put W = H_(2p)^σ. By note 124,

    W ≡ −c M_(p−1) h_σ^p R^(−p)  mod p.

A first inner Z₂ bracket uses up two orders and cancels
one division. After cancellation B₀ kills B W modulo p,
and no extra two orders remain. A first inner Z₄ already
costs too much. Any first uncancelled bracket differentiates
pth powers and loses one further p. Thus we need j+1 such
brackets and all must be outer Z₂. This also proves the
integrality claimed above. For this last contribution
one must compute B₀^(j+1) W **divided by p**. At a radial
constant point, W on the radial flow equals W(e,z) R^(−p)
exactly by homogeneity, since the direction stays fixed.
Consequently the division is legitimate before reduction,
and the answer modulo p is

    c m h_σ^p (d/dT)^(j+1) log R(T) at T = 0,                    (3)

using M_(p−1) ≡ m. Here and below only finite derivatives
are meant. For example differentiate R^(−p) once to get
−p R^(−p) R′/R. This identity also works at a radial point
specified only modulo p, by lifting z = w e and e² = 1
before differentiation, or by restricting the integral
divided polynomial to the radial locus. No lift of the
whole arc is needed.

Thus besides (1), after removing the same common factor,
we have for each sign, with weight (σ i)^(−j),

* at L_j+1 the term B₀^j H_(2p+2)^σ,
* at L_j+2 the term B₀^j H_(2p+3)^σ plus (3) times
  −A/(σ i).

Evaluate after differentiation at unit radius as in (1).

## 3. Reflection at the pole

We need two facts about these H terms. Here are details
to include odd multipoles and avoid evaluating the sums
of two tides in note 127.

Expand each term into tides of indices l, pure point
terms proportional to A B^k, inner and outer brackets,
splittings and frequency operations. Bracketing with
G₀ means a frequency operation. Count d₀ outer flow
derivatives in the preliminary shifts, I inner brackets,
O outer brackets, and a total of h extra powers of B
from the preliminary coefficients and from k−1 in each
pure point term. With N leaves (tides and pure point
terms), N = 1+I+O. The degree bound and excess of note
124 are

    degree ≤ D₀ = Σ l + N + d₀ − I,
    order − 2D₀ = d₀ + 2h + 2I + O.

These follow by multiplying the leaf factors and using
the linear inner bracket table. The frequency magnitude
is at most D₀. Under (q,u) ↦ (−q,−u) the sign is
(−1)^(Σ l), preserved by splitting and both brackets.
In particular Σ l = D₀−1−O−d₀. A simultaneous orthogonal
change of the two sets of variables leaves every scalar
unchanged. At the pole rotation by π around e negates
q,u and fixes the radial outer motion.

At order 2p+3, D₀ = p gives odd Σ l. These terms vanish
on the entire radial flow at the pole. For D₀ = p+1 the
excess is one. A single shifted tide has l = p−1. Its
unshifted polynomial reduces to a multiple of R^(−p)
independent of direction by P_(p−1) ≡ 1. The shift
derivative therefore vanishes modulo p. The other choice
is one outer bracket and no other brackets. A static
tide, including after frequency operations, is independent
of V. Hence the outer bracket of two such terms is zero.
The only pure point leaf allowed here is Z₂, since h = 0.
It has no primitive part and as target would require a
generator of order 2p, absent from the lower steps. Thus

    B₀^j H_(2p+3)^σ = 0 at the constant point modulo p.            (4)

At order 2p+2, D₀ = p gives even Σ l. Hence at the pole
the derivative with respect to transverse velocity of
B₀^j applied to these terms is zero by the same rotation.
For D₀ = p+1 only the static tide l = p occurs. Its
angular polynomial reduces to (e·q)^p, by P_p(x) ≡ x^p
from the Legendre generating function. Its radial factor
is R^(−p−1). The angular factor is killed by differentiation
and vanishes at the pole also after frequency projection,
since the fast motion stays in the plane. Thus its transverse
derivative after B₀^j is zero there too.

The same calculation works in the truncated ring modulo
t^b. Indeed (2) makes the inner plane exactly perpendicular
to e in this ring. The orthogonal map 2eeᵀ−1 does the
required rotation there. So this last transverse derivative
at z = w e is O(s), even for b > 1.

## 4. Three different powers of the radius

Let W₀² = 2K on the arc, choosing the branch with
W₀ = w + O(s²). Take T as outer time, starting at unit
radius. Put

    R(T) = (1+3W₀ T/2)^(2/3),       x(T) = R(T)^(−1/2).

On the radial parabola V = W₀ x e. The first variation
of position with respect to an initial transverse velocity
d is y d, where

    y = 2(R−√R)/W₀,      y′ = 2x−x²,       y″ = −K y/R³.

Indeed y starts at zero with derivative one and solves the
linearized equation. These statements use finite jets at
zero, so denominators avoid sufficiently large p.

Write [F]_j for the jth derivative at zero. Through the
orders needed in (1),

    g_σ·v_j = W₀ (g_σ·e) [x]_j + (g_σ·d) [2x−x²]_j + O(s³).

To see the error order, B₀^j V has coefficients on e,z
depending only on w,z²,K at unit radius, by differentiation.
These scalars differ from their radial values by O(s²)
and both dot products in (2) are O(s). In the next term
the transverse derivative bound of section 3 and d = O(s)
give

    B₀^j H_(2p+2)^σ = U_σ [x²]_j + O(s²),
    U_σ = H_(2p+2)^σ at Y=e, V=W₀ e.

Indeed along this parabola the order gives exactly the
factor R^(−p−1) by weighted homogeneity, and positive
derivatives of R^(−p) vanish modulo p. No knowledge of
U_σ is needed. Finally (3) uses (log R)′ = W₀ x³.

Divide the zero series p^j J by s^L_j and the common
factor of (1), working **after** reduction. Modulo t^(2b+1)
we have proved

    0 = Σ_σ (σ i)^(−j) (a_σ [x]_j + b_σ [x²]_j + c_σ [x³]_j),

where all three coefficients are independent of j. Explicitly,
with D_σ = c M_(p−2) σ i h_σ^(p−1), they are

    a_σ = D_σ (W₀ g_σ·e + 2 g_σ·d),
    b_σ = −D_σ g_σ·d + s U_σ,
    c_σ = −s² A c m h_σ^p W₀/(σ i).

The last coefficient is s² times a unit for **each** sign.
Divide each row by (W₀/2)^j i^(−j). The three entries
are now

    (−1)^j ∏_(l=0)^(j−1) (k+3l),          k = 1,2,3.

For rows 1,3,5 the determinant is −44640. For rows
2,4,6 it is 14549760. Thus both the difference and sum
of the two signs' coefficient triples vanish in the
truncated ring. This forces both c_σ to vanish there,
a contradiction.

## 5. Return to real data

In section 4 of note 126 replace the directional reciprocal
by the reciprocals needed in section 1 here. The Gram
determinant is the squared spin per unit reduced mass,
uniformly positive by hypothesis. All new reciprocals
apart from those for eccentricity and mass difference are
bounded on the real data. The same subpower argument and
height bounds therefore apply. This proves the stated
extension subject to the hand arguments above and in
those notes.

The result concerns a single outward leg. It gives no
height bound at later crossings. Neither a circular
limiting binary nor equal inner masses are disposed of
by the first four rows in section 1.

## Appendix. A check on the intervening sum

This is optional. It explains the [finite check](../b_axis_weights.py)
and [tests](../../tests/test_b_axis_weights.py). Put a = m₁,
b = m₂ in the prime field, A₁ = −b/m, A₂ = a/m,
ρ = A₁/A₂ and M_j = a A₁^j + b A₂^j for integer j.
Let E_j be (5) of note 127 at zero, with E₀ = E_(p−1) = −1.
Put F = Σ_(j=0)^(p−1) ρ^j E_j. The three sums from the
calculation of note 127 section 4 at a radial pole, with
the moment weights retained and h_σ^p removed, give

    −c K M_(−2)/2
    + c²/(2n) Σ_(l=2)^(p−3) M_l M_(p−1−l) E_l
    + c²/(2f) Σ_(l=2)^(p−5) M_l M_(p−3−l) E_(l+1)
    = −c m² (m²/(ab) + F).

Here is the sum identity independent of its interpretation.
By note 127 section 5 we have E_j = E_(p−1−j), Σ E_j = 0
and E₁ = 1/2. Extend the first sum to 0 through p−1.
The constant part of the product drops out and the two
cross terms give 2ab F. Removing the endpoints adds 2m²,
and M₁ = 0. In the second sum set j = l+1 and extend over
the same range. The cross terms now give −2m² F, since
ab/(A₁ A₂) = −m². The endpoints and adjacent terms require
adding 2M_(−1)²−m M_(−2). The next terms vanish by M₁ = 0.
Substitute and use M_(−2)−M_(−1)²/m = m³/(ab) to obtain
the formula. This calculation does not show nonvanishing
of the intervening sum and section 4 does not require it.
