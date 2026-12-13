# 130. Every fixed power beyond inverse distance

Keep the unequal masses, tilted outer motion, spin and
height hypotheses in [note 129](129-b-circular-transverse.md).
For each fixed ε > 0 its proposed first-leg conclusion holds
with the initial inner errors bounded by

    |q−(1,0,0)| + |u−(0,1,0)| ≤ C R^(−1−ε).                       (1)

In particular the ceiling on initial eccentricity can be
much larger than R^(−3/2). Section 5 gives an invariant
form with a moving binary plane and phase. The constants
remain ineffective. There is no control of what happens
after a return.

I read [notes 74](74-b-prime-frequencies.md),
[125](125-b-exterior-descent.md), [128](128-b-transverse-launches.md)
and 129. No additional external source is used. This is a
hand argument, including the frequency projections,
singularity comparison, height bounds and joins to the
first-trip test. The finite enumerations in note 129
do not check the range of exponents here.

## 1. Counting with a fractional order

Choose rational 0 < λ ≤ min(1,2ε). Replace s⁵ by s^(2+λ)
in note 129, so Q,U are still bounded. Count orders in s
with a common denominator d of 2+λ. Use the physical time
series throughout. For each fixed j ≥ 1 and all sufficiently
large p keep terms through N = 2p+6+3j.

All the preliminary arguments of note 129 section 7 work
with this count. Indeed 6n+(2+λ)a ≤ N now gives n+a < p
with a gap growing linearly in p, for the needed Taylor
factorials. The frequency at order d₀ before final Taylor
expansion is bounded by

    d₀/2 + (N−d₀)/(2+λ).

It is strictly below p through 7p/6 for large p and
below 2p throughout. The analogue of (6) in note 129 is

    2r+b+λ a+2(L−p+b+a)+3 loss+d₁ ≤ 6,                            (2)

where d₁ counts outer brackets between two terms containing
tides. The estimate first holds with no loss. In particular
a is bounded independently of p for fixed λ. Thus whenever
L < p the degree drop used for a single tide still works.
The loss with r = 1 and L = p is unchanged.

At a = 0 keep (3) and (4) of note 129. At a > 0 the
following is the complete list after vanishing terms
are removed. Here orders are shown **minus 2p+3j**,
meaning the difference from 2p+3j.

    r   b    k     L       J₀     loss     difference
    1   0    a    p−a      j+1      1        5+λ a
    2   0    a    p−a       j       0        4+λ a.

Indeed for r = 1 and L > p the left side of (2) is at
least 4+3b+(2+λ)a > 6. Otherwise r = 1 pays the loss.
For r = 2 only b = 0,1 are possible. In all remaining
cases L = p−b−a, k = b+a and J₀+b = j+loss. All f B
brackets follow exceptional divisions. For b = 1 the
single additional tide must again be the mean quadrupole.
As in note 129 the frequency component vanishes to order
at least a+1 in eccentricity at every inclination. Its
bracket with the mean preserves that power of the ideal,
so nothing remains. Finally an outer bracket within
the initial two tides would be a bracket of static terms,
hence zero. No worse denominator than pʲ can occur.

## 2. The form of every extra term

At degree a the saturated weight argument in note 129
section 7 gives an additional restriction. Let E be the
linear variation of the two components of inner eccentricity
in the chart of note 74 under the perturbations Q,U and write

    E_σ = E₁−σ i E₂,          G_σ = Y·g_σ,
    g_σ = (1,−σ i,0)/2.

The entire inner perturbation factor is a constant times
E_σ^a. Indeed below degree a in eccentricity there is no
such frequency at any inclination, semimajor axis or
longitude shift. At degree a no Taylor degree is left for
varying those other entries. Under rotation by angle φ the
frequency σ p exponential gains exp(σ i p φ), while the
tides have total weight at most p−a. Thus all a linear
eccentricity entries must supply weight −σ, giving just
the claimed monomial. The outer angular factor is
(G_σ/R)^(p−a) as in note 129. Only the linear part of the
chart change can contribute.

After clearing pʲ and extracting the same common factors
as in (4) of note 129, the two rows of section 1 therefore
supply time derivatives of

    B_a = B₀ (R^(2a−1) / G_σ^a),       A_a = R^(2a−2) / G_σ^a,

respectively. Here B₀ denotes the Kepler derivative operator
of note 126, also when a = 1. The scalar coefficients are
multiples of (e·g_σ)^p E_σ^a independent of j. This follows
by taking the static radial factor R^(−L−r), extracting
G_σ^p R^(−2p) before differentiating, and retaining one
extra derivative in the first row. We absorb the extra
constant divisor into its scalar.

**The first row for a = 1 has nonzero multiplier.** The
multipole is p−1 with moment M_(p−1) ≡ 1. Its top Legendre
coefficient binom(2p−2,p−1)/2^(p−1) is divisible by p just
once. Only this angular degree can contribute. On the unit
circle the position at mean longitude θ has components
g_σ at frequency σ. Its first eccentricity variation at
frequency 2σ is g_σ E_σ/2. Indeed by the formulas in note 74
section 2 the change from eccentric to mean longitude adds

    J r(θ) (J E·r(θ))

to the position variation, with J the quarter turn and
r(θ) the unit circle. The translation term is constant.
Taking the indicated frequency gives the coefficient above.
Thus in the top angular power the multiplier is (p−1)/2
after extracting E_σ, a unit. This proves the assertion
after cancelling the single p from the Legendre coefficient.

## 3. Distinguishing the lower orders on an arc

Use the arcs and nonvanishing conditions of note 129
section 5 with s = t^l, l a multiple of d. Define v_σ
as the order of E_σ in t divided by l, allowing infinity.
Set δ_σ = λ+v_σ > 0. For each sign the first possible
order of an A_a scalar after substitution, measured from
2p+3j, is 4+a δ_σ. For B_a it is 5+a δ_σ. In either
case at a given prime the coefficient is either identically
zero on the arc modulo p, or its first order is exactly
the stated one. Indeed the scalar is the product from
section 2 times a constant in that field. Retain the
nonzero leading coefficients of E_σ and e·g_σ under
reduction. The unperturbed contribution (3) of note 129
starts at difference 5 if present and has time function
B₀(1/R). The unperturbed terms in (4) start at 6.

We give the independence argument for any potential
**first** order strictly below 6. At that order at most
one A_a per sign can first appear. Of the B_a only B₁
can appear, since for finite v_σ its scalar has nonzero
multiplier for all sufficiently large chosen primes, and
it starts earlier than any higher B_a for that sign.
For each sign there can also be B₀(1/R). These functions
for both signs, evaluated at signed time as in note 129,
are linearly independent modulo constants.

To see this take a critical time unique to one branch of
the chart in note 128. The other branch is meromorphic
in time there and contributes only even powers of the
square root of the time difference. On the selected
branch B₀(1/R) has a cubic pole in the square root and
B₁ a simple pole with nonzero leading coefficient, since
R has a simple zero in that coordinate and G_σ is nonzero.
The A_a term is regular but has a nonzero odd coefficient.
In detail write u for the parameter in (6) of note 128,
u₀ = ±i at the critical time T₀, and x = u−u₀. Up to
nonzero constants,

    R = x (1+x/(2u₀)),      T−T₀ = x² (1+x/(3u₀)).

Also G_σ′/G_σ = −u₀ at u₀, prime now denoting the u
derivative. The logarithmic derivative in x at zero of
the nonvanishing analytic factor A_a/(T−T₀)^(a−1) is

    (a−1)/u₀ − (a−1)/(3u₀) + a u₀ = (a+2) u₀/3.

Thus the coefficient at square-root degree 2a−1 is
nonzero. Comparing odd powers kills the three coefficients
in succession. Repeat on the other branch. This proves
independence.

There are only finitely many subsets of functions to check.
As in note 129 section 7, finitely many positive derivative
rows suffice for full column rank on each such subset and
this persists at all sufficiently large selected primes.
At any first order below 6, vanishing of the arc would
give exactly the corresponding linear equations on its
nonzero leading scalars. Here the index used in row j is
l times the sum of 2p+3j and that first difference. All
functions in the matrix are evaluated at the constant
outer data, since no lower nonzero scalar is present.
This contradicts full rank.

## 4. The final pole

Thus all contributions before difference 6 disappear
identically modulo p, including their higher arc terms,
by the scalar description. In particular both δ_σ are
at least one or infinite, by the B₁ multiplier. At
difference 6 the only possible extra functions are A_a
with a δ_σ = 2 and B₁ with δ_σ = 1. None has more than
a simple pole in the square root on the branch at its
unique critical time. The same linear lifting as in
note 129 section 5 and its pole of order five give the
contradiction.

To apply the descent simply use s^(1/d) as small parameter,
including it as a coordinate. The degrees still grow at
most linearly in this new order. The fixed additional root
does not affect the height argument. Indeed for a root
of X^d−s with an integer denominator clearing s to an
algebraic integer, multiplying the root by that denominator
also gives an algebraic integer, with the same type of
conjugate bound. Fixed truncations have the required
asymptotic accuracy by the same Taylor estimates. One can
take truncations through integer orders in s when making
the diagonal selection, since the gaps are bounded by d
in the new order. This proves (1).

## 5. A rotating binary at launch

More intrinsically, take the initial binary radius r in
a fixed compact interval strictly above twice the floor.
Allow arbitrary phase, orientation and a Kepler eccentricity
at most C (R/r)^(−1−ε). Normalize lengths by r, velocities
by multiplying by √r and use the orthonormal frame with
first direction along q and second along the transverse
velocity. Impose the outer conditions of note 129 in that
frame at radius R/r. Rational data before this change of
height at most a fixed power of R/r suffice. Indeed the
frame is obtained by finitely many algebraic operations
and square roots, so the descent still applies. If the new
velocity is (v₁,v₂,0), v₂ > 0, the two eccentricity
components are v₂²−1 and −v₁v₂. Their bound gives (1)
with a changed constant. The rescaled floor stays in a
compact subset of (0,1/2), giving uniform spin slack.
The result does not include the full transition range
between (1) and the eccentricity bound of note 128.
