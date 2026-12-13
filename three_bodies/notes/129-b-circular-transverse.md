# 129. Variable directions for a circular or almost circular binary

Here is a proposed extension of [note 74](74-b-prime-frequencies.md)
to general inclined transverse launches with a circular binary.
It allows a small initial departure from circularity. Both outer
vectors may vary with distance. No irrationality of a limiting
speed, special choice of phase or relation between the directions
of the two velocities is assumed.

Set G = 1, fix positive rational masses α,γ,c with α+γ = 1,
α ≠ γ, write K = 1+c, and fix a positive rational floor less
than 1/2. Use the physical units of note 74, with q,u the
inner relative position and velocity and Y,V those of body
three relative to the binary centre. Write

    R = |Y|,   s = R^(−1/2),   e = Y/R,   z = V/s,   w = e·z.

Use the third coordinate axis as normal to the reference circle.
Fix C > 0 and take rational inputs of height at most R^C with

    q = (1,0,0) + s⁵ Q,         u = (0,1,0) + s⁵ U,
    |Q|+|U| ≤ C,       √K ≤ w ≤ √(3K),      |e × z|² ≤ 3K/32.

For some β > 0 and all sufficiently large R, assume also

    |e × z|² ≥ R^(−β),      e₁²+e₂² ≥ R^(−β),
    |e × z|² − (e × z)₃² ≥ R^(−β).                                (1)

Then every such launch turns and returns safely or escapes
permanently with positive speed and no hit. The last condition
keeps a tilt between the planes. Fixed positive lower bounds
in (1) suffice. A common finite truncation separates the two
outcomes with a power margin. Neither the order nor the size
threshold is estimated here. Waiting for a strict turn or fast
escape with rigorous integration needs neither number.

I read notes [19](19-b-phase.md), [59](59-b-planar-threshold.md),
74, [75](75-b-fixed-spin.md), [125](125-b-exterior-descent.md),
[126](126-b-four-derivatives.md) and [128](128-b-transverse-launches.md).
No new external source is used. The series, frequency counts,
algebraic arcs and joins to the dynamics and height argument
are by hand. [Chemlean](../b_circular_derivatives.chem.py)
checks scalar differentiations. [Finite order checks](../../tests/test_b_circular_orders.py)
enumerate possible counts for selected primes on the circle.

## 1. Use the physical energy series

Use the physical time averaging of note 74, with f = c/K,

    H = Hᵢ + f B + tides,       B = V²/2−K/R,
    P H = Hᵢ + f B + Z,         J = P⁻¹(f B + Z)/f.

The inner Kepler energy is Hᵢ. The frequency on the reference
circle is one. The bounds of note 59 section 2 apply uniformly
for large R. Indeed the inner spin tends to αγ, giving strict
floor slack and the inner binding tends to αγ/2. Only the
bounds up to the safe return or fast escape test are needed.
For each fixed truncation at order k the drift on the unresolved
ascent is O_k(s^(k−2)) by note 74 section 1. Its terminal signs
apply unchanged. At launch expand each coefficient about the
reference binary, counting a Taylor term of degree a in Q,U
at an additional cost of 5a in order. This incurs an additional
O_k(s^(k+1)) in the initial comparison by smoothness. Write
J also for this launch series, which starts with s²(z²/2−K).

The coefficients of the launch series are rational polynomials
in Q,U,e,z of degree O(k+1) at order k. For the inner entries
use the Taylor expansion in the circular chart of note 74
section 2. At the reference point the inverse chart coefficients
are rational by the local inverse recursion, using sine and
cosine at zero. Averaging and taking a primitive keep rational
coefficients in real trigonometric polynomials. The outer
polynomial degree bound follows from the scaled gradients
in note 122 section 2. Indeed a multipole l has degree l
in e, inner brackets add outer degrees at most, outer brackets
do the same since one gradient increases degree by at most one
and the velocity derivative lowers it by one. The initial
point energy has degree two.

## 2. A bound for each power of p

Fix j ≥ 1. We work through

    N = 2p+6+3j

for primes p sufficiently large compared with j. Use complex
Fourier terms in the inner mean longitude. Call a division in
a primitive exceptional if the frequency is divisible by p.
The counts below concern individual terms, keeping all the
factors of any cancellation together when using a divisibility
of the original multipole polynomial.

With n tides and final Taylor degree a, only jets of degree
at most n+a in eccentricity and inclination are needed. Each
inner bracket differentiates a given input at most once and
requires a further tide, as in note 74. Brackets with Hᵢ
are first replaced by the homological equation. Here
6n+5a ≤ N, so n+a ≤ 2p/5+O_j(1). The factorial and chart
denominator argument in note 74 therefore still applies,
including the inverse chart since its linear part is fixed.
The only possible losses of integrality come from exceptional
divisions.

Normalize up to orders strictly below 7p/6. There are no such
divisions yet in the required jets. In fact the frequency
bound of note 74 on a jet of degree k with multipole sum L
is L+k. Here L < 7p/12 and k ≤ 2p/5+O_j(1). Throughout
the entire calculation L+k < 2p. Only frequencies ±p matter.

Write the partly normalized result as Hᵢ + Z₀ + H₁ with
Z₀ the positive orders below the cutoff including f B. As
twice the cutoff exceeds N, the remaining generators act
linearly. As in note 126, their sum χ is determined by

    χ = δ⁻¹ [(1−M)H₁ + {Z₀,χ}],

where M takes the mean and δ is the inner Kepler derivative.
The bracket with Z₀ preserves frequency since the Poisson
matrix is independent of mean longitude and Z₀ has frequency
zero. Before undoing the low generators the expression for
f J is

    Z₀ + M H₁ − {Z₀,χ}.

Thus every contribution with exceptional divisions starts
with frequency σ p in H₁ and passes through one bracket
with Z₀ per division, including the last bracket. Each
division costs at most one factor p.

Suppose this initial term uses r tides of multipole sum L.
Let b be the number of remaining tides and k the small
variable degree used in that initial term. As above,

    k ≤ b+a,        L ≥ p−k,        L ≡ p mod 2 if k = 0.

Let J₀ count brackets with f B in the whole expression
and d outer brackets between terms both containing tides.
Then 0 ≤ d ≤ r+b−1, and d = 0 if J₀ = 0 by absence of
outer velocities in the static tides. If an extra factor p
divides the initial component, write loss = 1, otherwise
use zero. A contribution surviving multiplication by pʲ
and reduction, or with still worse denominators, requires

    J₀+b ≥ j+loss,
    2L+2r+6b+3J₀+d+5a ≤ 2p+6+3j.

Consequently

    2r+b+3a+2(L−p+b+a)+3 loss+d ≤ 6.                              (2)

Here L−p+b+a ≥ 0. In particular only bounded jets in
the initial component remain at issue.

## 3. Divisibility and elimination

Use loss = 1 for r = 1, L ≤ p. At L = p the mass moment

    M_l = α (−γ)ˡ + γ αˡ

is divisible by p by Fermat. For L < p, (2) puts L within
a fixed distance of p. As in note 127 the Legendre polynomial
reduces to P_(p−1−L). Thus the angular degree of this
multipole in the inner direction drops to p−1−L. Radial
powers are rotation invariant. The frequency bound with
this smaller degree plus k now precludes frequency p.
This is divisibility of the input before its first
exceptional division.

Also use loss = 1 for r = 2, L = p, k = 0. One multipole
has degree strictly above (p−1)/2 and below p. Its angular
degree drops by the same symmetry. The total angular degree
is then below p, so rotation equivariance in note 74
precludes this frequency on the circle. Inner derivatives
inside H₁ do not invalidate this argument, since the full
bracket intertwines rotations.

Now a ≥ 1 would force r = 1 and a = 1 by (2), with L ≤ p−1
by the original order inequality and J₀+b ≥ j. The loss
then makes (2) impossible. Thus a = 0.

If b > 0, (2) leaves only the following possibilities.

* r = 1, b = 1, L = p−1, k = 1 with loss one.
* r = 2, b = 1, L = p−1, k = 1.
* r = 2, b = 2, L = p−2, k = 2.

Indeed r = 1, L > p would already cost at least 2+3b+2
in (2). In each listed case J₀+b = j+loss, since one
extra bracket with f B would cost three more orders.
Every outside tide must therefore occur singly as a
mean term of Z₀ in one of the brackets following a
division. All must be quadrupoles, since there is at
most one order to spare. The mean quadrupole preserves
the ideal of functions vanishing at zero eccentricity
under Poisson bracket. This follows from inner inversion
as in note 74 section 4. It shifts longitude by π,
negates eccentricity and fixes the other slow entries.
The mean is even in eccentricity and the Poisson entries
coupling eccentricity to the other entries vanish on the
circle. The f B brackets and primitives also preserve
this ideal. The initial frequency component belongs to
it since L < p at **every** choice of plane for a circular
binary. Indeed one may rotate the axes to that plane in
the bound of note 74, leaving the outer data arbitrary.
Thus all three cases vanish on evaluation.

## 4. The two orders that remain

With b = 0 we have k = 0. From (2), parity and the losses,
the only possibilities are

    r     L       J₀     order
    1     p       j+1    N−1
    1     p+2     j      N
    3     p       j      N.

In particular d = 0. All f B brackets follow exceptional
divisions, since every one is needed. Each acts by −B₀
in the notation of note 126 and each division is by
σ i p at the circle. The overall inverse step gives
−1/f. There are **no** worse denominators. Thus pʲ J
is integral through order N and vanishes modulo p below
N−1. In the following formulas suppress the common −1/f.

Set g_σ = (1,−σ i,0)/2 and G_σ = Y·g_σ. Then the circular
position at longitude θ is Σ_σ g_σ exp(σ i θ). The two
single tides use

    P_p(X) ≡ X^p,           P_(p+2)(X) ≡ X^p P₂(X),

by the generating function computation in note 74 section 5.
For the second expression only the mean of P₂ is needed
in frequency σ p. That mean at X = Y·q/R is

    3 G₊ G₋ / R² − 1/2 = 1/4 − 3 Y₃²/(4R²).

For the three tides with L = p the same rotation argument
as in note 74 section 4 allows just a multiple of

    G_σ^p R^(−2p−3)

at frequency σ p. Indeed the angular polynomial has degree
at most p and weight of absolute value p. There are no
outer derivatives within this component. Its coefficient
is integral at p and independent of j, since the input H₁
is fixed before any of the j divisions. No value for this
coefficient is needed.

The factors G_σ^p R^(−2p) are killed by B₀ modulo p.
Therefore at order N−1 the residue after the common
factor is removed equals

    −c (M_p/p) Σ_σ (−1/(σ i))^(j+1) (e·g_σ)^p
                                 (B₀^(j+1) R⁻¹)(e,z).            (3)

At order N the corresponding result is

    Σ_σ (−1/(σ i))^j (e·g_σ)^p
          [B₀ʲ (C_σ/R³ + D Y₃²/R⁵)](e,z),                         (4)

where C_σ can depend on p and D = 3 c M_(p+2)/4. In the
prime field D reduces to the fixed nonzero number
3c αγ(α²−γ²)/4 for all large p. The differentiation
here precedes evaluation at Y = e, V = z, R = 1.

## 5. No algebraic arcs

Consider algebraic power series e,z,Q,U over algebraic
numbers with s = t^l for a positive integer l and e² = 1.
Suppose J vanishes. Then z² = 2K at the constant point.
Require there that the three left sides of (1) and

    w (3w²−K)(2K−3w²)(3K−w²)

are nonzero. Squares use the bilinear convention. Reduce
to the prime field as in note 124, including i and all
required reciprocals. At degree l(N−1) only (3) at
the constant point matters. On the parabolic flow the
second and third time derivatives of 1/R there are

    3w²−K,          5w(2K−3w²).

Indeed with u = 1/R and h = Y·V their rates are
−h u³ and K u. Thus j = 1,2 in (3) force M_p/p ≡ 0
at all sufficiently large selected primes. Otherwise both
the sum and the difference of e·g₊ and e·g₋ would vanish
there, impossible since their product is (e₁²+e₂²)/4.
This uses (3) only as a necessary condition, without
assuming anything about how often M_p is divisible by p².

So at degree lN we can discard even the full order N−1,
including all variations of the arc, since (3) is now
identically zero modulo p. Use (4) at the constant point.
Divide out the common power of i, use (e·g_σ)^p = e·g_σ
and replace D by its fixed reduction. As in note 128
section 2, every finite list of these equations for j ≥ 1
is a linear system in the same two unknowns C₊,C₋ solvable
at infinitely many primes. Therefore all the equations hold
over the complex numbers with some common choice of C₊,C₋.
In the parabolic chart of note 128 section 3 this says

    Σ_σ (e·g_σ) [C_σ/R³ + D Y₃²/R⁵](σ T) = constant.               (5)

Here D is now 3c αγ(α²−γ²)/4 in characteristic zero.
The two branches have different critical value sets because
w(3K−w²) ≠ 0. On the plus branch use a critical value
absent on the minus branch as in note 128 section 5.
At its parameter U = ±i in that chart, Y is a nonzero
multiple of (1,±i) in the orthonormal basis of the outer
plane. Its third component cannot vanish. Indeed the sum
of the squares of the projections of the third axis on
the two basis vectors equals

    1 − (e × z)₃² / (e × z)²,

nonzero by hypothesis. Thus the projections cannot combine
to zero with ratio ±i. Consequently the fifth order pole
at the simple zero of R cannot be cancelled by the third
order pole or by the other branch, which is regular.
This contradicts (5).

## 6. Height descent

Adjoin the reciprocal of the product of the factors
in the nonvanishing conditions of section 5, counting
the expression involving w as one more factor after
the three in (1). Along a sequence of failures with β
tending to zero the velocity box and the leading relation
z² = 2K+o(1) keep the w factors away from zero. The other
three reciprocals have subpower size. The coordinates
s,e,z,Q,U and all these reciprocals are obtained by fixed
arithmetic operations and square roots on the input.
Their polynomial height bounds follow as in note 125.
The identity e² = 1 is imposed in the coordinate ring.
The degree bounds of section 1 and the absence of formal
ties in section 5 now permit exactly the descent of
notes 125 and 126. In detail one may use a failure
condition that the absolute truncated launch value is
at most s^(k−3) at arbitrarily large R for arbitrarily
large k. The diagonal choice gives the same fixed-order
estimates as in note 125 section 1 and leads to the
contradiction. A strict margin above s^(k−3) suffices
by the drift estimate in section 1 here.

This does not cover equal masses on a circular binary,
coplanar launches, or unconstrained later crossings.
A return by this test is not a proof of bounded motion.

## 7. A wider band around the circle

In fact the same conclusion holds replacing s⁵ by **s³**
in both launch perturbations. Here is the additional argument.
It keeps track of coefficients one order before the final
obstruction, which can now depend on the perturbation.

In section 2 we now have 6n+3a ≤ N and n+a ≤ 2p/3+O_j(1).
For a primitive at order d₀ before adding the final Taylor cost,
its required jet has degree at most (N−d₀)/3 since a further
tide costs six. Thus its frequency is bounded by

    d₀/2 + (N−d₀)/3.

This is below p if d₀ < 7p/6 for fixed j and sufficiently
large p. It remains below 2p everywhere. The chart argument
still uses factorial indices below p. Replace 5a by 3a in
the order bound, so (2) becomes

    2r+b+a+2(L−p+b+a)+3 loss+d ≤ 6.                               (6)

The a = 0 analysis is unchanged. For a > 0 the only rows,
before any vanishing from the mean quadrupole, are

    r   b   a   k   L−p    J₀−j    loss    minimum order
    1   0   1   1   −1       1       1          N
    2   0   1   1   −1       0       0          N−1
    2   0   2   2   −2       0       0          N
    2   1   1   2   −2      −1       0          N.

Indeed r ≥ 3 is impossible. For r = 1 and L > p the
cost in (6) is at least 4+3(b+a), already too high.
Otherwise r = 1 pays the loss. For r = 2 one has
b+a ≤ 2 with no room for L > p−b−a. This proves the
list. In every row all f B brackets are needed after
exceptional divisions. Even in the second row d = 1
cannot contribute since the two static tides cannot
have a nonzero outer bracket before any f B bracket.
The last row needs a mean quadrupole. The initial component
vanishes through first degree in eccentricity for every
inclination, by the frequency bound in axes aligned with
that plane, since L = p−2. The mean quadrupole preserves
the square of this ideal by the product rule, so this row
vanishes even after one Taylor derivative.

In the other rows the initial angular weight is saturated,
L+k = p. Hence its outer angular polynomial at frequency σ p
is proportional to (G_σ/R)^L. To see this, rotate the inner
data about the third axis. At jet degree k the mean longitude
factor contributes σ p and the small entries contribute at
most k in absolute weight. Thus the angular weight has the
same sign and must reach L. Simultaneous rotation invariance
then gives precisely the stated monomial in the outer
direction, since each of its L factors must supply one unit
of weight. The semimajor axis is rotation invariant and
cannot contribute here. Lower degree jets vanish, so
evaluation in the physical perturbations uses just the
linear chart change in these top jets.

Before the J₀ brackets the radial multiplier of this
angular monomial is R^(−L−r). Extract G_σ^p R^(−2p) as
in section 4. The remaining factors for rows one, two
and three respectively are

    R/G_σ,              1/G_σ,              R²/G_σ².

In row one divide the angular coefficient by p first,
permitted by section 3. The other factors in each row
are scalar polynomials in Q,U over the residue field.
They may depend on p but are independent of j. The
primitive frequency correction from varying the semimajor
axis does not enter since the entire Taylor degree is
already used. Every remaining bracket is −B₀. Thus we
can use the same factors (−1/(σ i))^j as in (4), absorbing
the extra constant divisor and extra −B₀ from the first
row into its coefficient and a single B₀ derivative.
All these expressions are regular at the initial outer
point since e·g_σ ≠ 0.

We detail how to discard the earlier order N−1, as its
new term cannot simply be evaluated at constant entries
when treating order N. Write T for the time in (5), on
the same two branches. At order N−1, for j ≥ 1, the
vanishing equations have the form of the positive time
derivatives of

    Σ_σ [A_σ B₀(R⁻¹) + E_σ/G_σ](σ T),                              (7)

where A_σ includes M_p/p and a nonzero multiple of
(e·g_σ)^p, and E_σ is the scalar for row two including
the latter power. At the constant point this linear map
from four coefficients to all positive derivatives is
injective over the number field. Indeed if (7) is
constant, use a critical value unique to the plus branch.
The minus branch is meromorphic there, even if its G
vanishes, and its Laurent expansion in a square root of
the time difference has only even powers. In the chart
of note 128, B₀(R⁻¹) has a pole of order three in that
square root. The function 1/G₊ is regular there since
G₊G₋ = (R²−Y₃²)/4 and Y₃ ≠ 0 on this branch at the
critical point. Its first derivative in the square root
is nonzero. In fact each linear functional G of Y in
the chart satisfies dG/dU = −U G at U = ±i. Also U
minus its critical value has a simple zero in the square
root coordinate by the cubic formula. Comparing odd
powers first forces A₊ = 0 and then E₊ = 0. Use the
other unique critical value to obtain A₋ = E₋ = 0.

Consequently some finite list of derivative rows has
a nonzero determinant, invertible in all sufficiently
large selected reductions. Apply the same rows along
the arc. In degrees l(N−1) through lN−1 of t, the
order N−1 expression must vanish, using for each row
its own N = 2p+6+3j. The matrix entries are evaluations
of the corresponding Kepler derivatives in e(t),z(t)
with both signs of time, computed off the parabolic
surface before substitution. Its determinant is still
a unit modulo t^l. It follows that all four scalar
series A_σ,E_σ vanish modulo t^l over the prime field.
Here the factors (e·g_σ)^p are included in the scalars,
as B₀ kills their unspecialized counterparts modulo p.

At degree lN the only contributions from N−1 are thus
the same matrix at the constant point times four unknown
coefficients of t^l. Together with (4) and rows one and
three these again form a linear system of fixed width,
consistent in characteristic zero by the same reasoning
as in section 5. It gives (5) up to extra constant
multiples on each branch of

    B₀(R⁻¹),        1/G_σ,        B₀(R/G_σ),        R²/G_σ².

At the critical value unique to the plus branch, on
that branch the four terms have pole orders at most
three, zero, one and zero in the square root coordinate.
On the other branch they are meromorphic in time itself.
None can cancel the odd pole of order five in (5).
This proves the wider exclusion. Section 6 applies with
the new scaling unchanged in all other respects.
