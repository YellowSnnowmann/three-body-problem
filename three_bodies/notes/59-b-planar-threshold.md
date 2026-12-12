# 59. The mean tide cannot vanish at a planar rational launch

Fix **any** positive rational masses, G = 1, a planar rational
elliptic binary with enough spin for the chosen floor, and a
rational unit direction D in that plane. Put the third body
at S D relative to the pair centre. For every sufficiently
large S and every outward velocity satisfying

    |V|² = 2K/S,      |S D × V|² ≤ 3KS/32

with K the total mass, there is a finite decision between
safe return to S and permanent positive-speed escape without
a hit. The threshold on S is explicit and the decision is
the same for every such S and V. In particular **zero-speed
escape on that ascent is impossible**. For instance take
S = 2K N², V = D/N with integer N large enough. Section 3
also treats velocities off the specified energy with a
denominator bound.

The proof uses a restriction over the rationals which does
not hold over the reals. It applies to rational Cartesian
coordinates in two dimensions. A spatial start lying in an
irrationally oriented plane might not have these coordinates.
The inner distance can be irrational.

I read the exterior estimates of [notes 15](15-b-excursion.md),
[18](18-b-kepler-mean.md) and the planar tensor identity of
[19](19-b-phase.md). No external paper is used.
[b_planar_threshold](../b_planar_threshold.py) computes bounds
in fractions. [The chemlean file](../b_planar_threshold.chem.py)
checks scalar algebra. The modular argument, estimates and
joins to the orbital comparisons are by hand. The tests
cross-check sample decisions against [the general exterior
test](../b_excursion_map.py).

## 1. The restriction at the prime three

Let q,u be the pair displacement and relative velocity.
Write r = |q|, m the pair mass and a its Kepler semimajor
axis. In an orthonormal basis starting with D, write the
Kepler eccentricity vector as (x,y). The second vector of
the basis is a quarter turn of D, so both basis vectors
have rational entries. The mean tensor M of note 19 gives

    3 D·M D − tr M = a² F/2,     F = 1 + 9x² − 6y².

We claim F is nonzero. With real data cancellation is
possible, for example x = 0 and y² = 1/6.

If r is rational then x,y are rational. In 1+(3x)² = 6y²
the left side has even valuation at 3. Indeed a sum of two
squares has even valuation by removing the common power of
3 and using that −1 is not a square modulo 3. The right
side has odd valuation, or is zero. This is impossible.

Now let r be irrational. Write q = (a₁,a₂) in the ray basis
and put d = r² = a₁²+a₂². The eccentricity components are

    x = X − a₁/r,       y = Y − a₂/r,

where X,Y are the rational components of
(|u|²q−(q·u)u)/m. If F vanishes, both coefficients in
the basis 1,1/r vanish. The irrational part gives
3a₁ X = 2a₂ Y. Hence X = 2a₂ z and Y = 3a₁ z for some
rational z, since q is nonzero. The rational part gives

    5(2a₁²−a₂²) = 2(a₁²+a₂²)(3a₁²−2a₂²)(3z)².              (1)

Rescale a₁,a₂ to coprime integers, absorbing the inverse
scaling in z. If 3 divides a₂, then a₁ is a unit and
3a₁²−2a₂² has valuation exactly one. Again the two
valuations differ in parity. If 3 does not divide a₂,
the two coefficients on the sides of (1) are units with
product 2 modulo 3. Indeed a₂² is 1 and a₁² is 0 or 1.
Their quotient cannot be the square of a rational unit.
This proves the claim for every allowed binary.

For computation write F = A+B√d. When d is not a rational
square, its sign is the sign of A if A²>dB² and of B
otherwise. A positive lower bound is

    η = |A²−dB²|/(|A|+|B|(1+d)).

This uses the upper bound on the conjugate and the nonzero
norm. For rational r take η = |F| directly.

## 2. A sufficient radius

Here are the constants used in the program. Write c for the
third mass, P for the product of pair masses, K = m+c,
n = P/m, f = mc/K, ν = n/m. Require

    t = |u|²/(2m),     d t² < 1,     d > 0,
    s = n |q × u|,     Δ = s² − 2nP l > 0,

where l > 0 is the hit floor. Set

    W = P (1−dt²)/(4(1+d)),    A = P/W,     b = 2A,
    H = (s + 1 + nP²/W)/f,     U = n c b²/min(1,K).

The radius threshold is the maximum of

    1,      b+2mc/W,     b+l+1,    32H²/(3K),
    80 U s/Δ,    100000 A,    K A/m,    2·57400·16 A³/(d η).

Take any outward velocity with |V|² ≤ 4K/S and the spin
bound at the top. The initial inner binding is
P(1/r−t) ≥ 2W by multiplying by 1+rt and using r ≤ 1+d.
Thus E ≤ −W since the outer kinetic term is ≤ 2mc/S.
Also r < b. In note 15's spin estimate the upper bound on
the outer specific spin throughout the trip is at most

    |S D × V| + H ≤ 2√(3KS/32).

Here use the triangle inequality for the total spin and
√(nP²/W) ≤ 1+nP²/W. The size test in that note now holds.
The spin loss on the trip is at most

    (14/3) (2+2) U/S < 20 U/S ≤ Δ/(4s),

since √(KS) ≥ min(1,K). The initial slack over the spin
floor is at least Δ/(2s) by rationalizing the difference.
Hence note 15 gives safety until re-entry or forever on
an escape. The same torque estimate continues after the
fast threshold because the outward radial speed stays
positive. The semimajor axis on the exterior leg is ≤ A.

Apply note 18 with A/S ≤ 1/100000 and
√(K/m)(A/S)^(3/2) ≤ A/S. In units Kν/S³ its error in
the corrected outer energy is at most 57400 A³/S.
At the point-mass escape speed the initial corrected
energy in these units is

    −a² F/4.

Since a ≥ r/2, its magnitude is at least d η/16. The error
is at most half that by construction. Thus F > 0 implies
a safe return and F < 0 a permanent escape. The latter
settles all future time. The former says nothing about the
next close passage.

## 3. Rational velocities off the escape speed

Let S be rational with denominator v, K have numerator p,
both reduced, and let Q be a common denominator of the
components of V. Then

    S |V|²/(2K) − 1

is zero or has magnitude at least 1/(2pvQ²). By note 18
the correction and error together in these units cost
less than 4ν A²/S². Thus if

    8pvQ² ν A² < S²

the two-body sign decides every nonzero case. The zero
case is decided by section 2. This is a uniform decision
for all velocities in the stated radius, speed, spin and
denominator ranges. The code also accepts individual
velocities with a sufficient exact gap regardless of Q.

For example take masses 1,3,2, q = (1,1), u = (0,2),
l = 1/1000, S = 12·10¹⁰ and V = D/10⁵. Here the pair
distance is √2. The program gives escape for D = (1,0)
and return for D = (0,1). It also works with either V
rotated by the rational rotation with first column
(60/61,11/61), leaving the initial positions unchanged.

~~~sh
uv run pytest tests/test_b_planar_threshold.py
uv run chemlean --evidence three_bodies/b_planar_threshold.chem.py
~~~

This excludes a tie at one type of rational start. Later
outward crossings generally have real coordinates with no
such denominator control. Nor does the direction-dependent
threshold give a single bound for all rational rays.
