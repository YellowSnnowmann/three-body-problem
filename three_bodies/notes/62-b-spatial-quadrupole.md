# 62. When the mean quadrupole can vanish in space

For a rational elliptic binary and a rational unit ray in space,
the mean quadrupole **cannot vanish if the binary distance is
rational**. This gives the explicit first-trip test of
[note 59](59-b-planar-threshold.md) in three dimensions in
that case. For irrational distance it can vanish, even with
integer binary position and velocity. Section 4 gives an example.

Whenever cancellation occurs, unequal binary masses suffice
for the next term in [note 60](60-b-spatial-sign.md) to decide
the distant first trip. With equal masses our example reaches
the third term, which gives escape throughout the velocity cone.

I read notes 59 and 60, the relevant parts of
[15](15-b-excursion.md) and [18](18-b-kepler-mean.md), and
[b_spatial_sign](../b_spatial_sign.py). No external paper is
used. The number theory, construction, moment calculations
and joins to the dynamical estimates and code are by hand.
The search for the example is unnecessary for its verification.

## 1. A conic over the rationals

Use G = 1. Take positive rational pair mass m, rational relative
position q and velocity u on a nonradial Kepler ellipse, and
rational unit ray d. Put

    h = q × u,      L = (d·h)²/|h|²,
    A = (|u|² q − (q·u)u)/m − q/|q|,
    E = |A|²,       y = d·A,
    F = 1 − 3L − (6−3L)E + 15y².

Here E is squared eccentricity. By note 60 section 4 the mean
quadrupole Q:M₂ is a² F/(4 S³) at distance S, with a the
semimajor axis.

Suppose |q| is rational. Then A is rational. An orthogonal
change with rational entries takes q/|q| to the first axis.
For distinct unit vectors reflect perpendicular to their
difference, using the identity otherwise. The binary plane
now has a basis (1,0,0), (0,U,V) with U,V coprime integers,
by clearing denominators in the transverse part of u. Write

    j = U²+V²,      A = (a₀,bU,bV),      d = (x,y₀,z)/w,
    s = Uy₀ + Vz,     t = Uz − Vy₀,     r = jw² − t² = jx² + s².

Take primitive integer ray coordinates with w positive.
Then w is odd, since three squares summing to a multiple
of four are all even. Here L = t²/(jw²). If r = 0 then
L = 1 and y = 0, giving F = −2 − 3E. For r > 0 put

    p = a₀ x + b s,         c = a₀ s − j b x.

We have wy = p and rE = jp²+c² by expanding the squares.
Multiply F = 0 by jw²r and insert these two identities.
After collecting terms the result is

    3j B p² − 3(2jw²−t²)c² = (3t²−jw²)(jw²−t²),                 (1)
    B = 3jw² − 4t².

Indeed the coefficient of p² is 15jr − 3j(2jw²−t²).
Divide t,w,p,c simultaneously by gcd(t,w), which preserves
(1) by homogeneity. We now use the reduced values. The new
w is still odd and t,w are coprime. The numbers p,c may
have denominators. We still have jw² > t². Also B > 0 since
otherwise the right side is strictly positive and the left
side nonpositive.

## 2. Odd primes and denominators

For every prime ℓ congruent to 3 modulo 4, j is a unit
modulo ℓ. Otherwise coprimality of U,V would give a square
root of −1, an element of order four in a group of order
ℓ−1. Write vℓ for the exponent of ℓ in a rational number,
allowing negative exponents and assigning infinity to zero.

If 3 divides t, then w is a unit at 3 and the coefficients
of p²,c² in (1) have valuations 2 and 1 respectively.
The two terms cannot cancel at their lowest order since
their finite valuations differ in parity. The right side
is a unit. Thus the first term is a unit and the second
vanishes modulo 3. But

    3jB/9 ≡ j²w² ≡ 1,      (3t²−jw²)(jw²−t²) ≡ −1    (mod 3).

This would make the square of the unit 3p congruent to −1.
Hence 3 does not divide t, and 3 does not divide B either.

Now suppose ℓ congruent to 3 modulo 4 divides B to odd
order. We have ℓ ≠ 3 and both t,w are units at ℓ, by
coprimality and the unit property of j. Modulo ℓ substitute
jw² ≡ 4t²/3. The coefficient of c² becomes −5t² and the
right side becomes 5t⁴/9. Both are units since ℓ ≠ 5.
The p² term has odd valuation if nonzero, and the c² term
has even valuation if nonzero. Again the smaller valuation
must be zero. Thus c is a unit and the **whole** p² term
vanishes modulo ℓ, even if p has a denominator divisible
by ℓ. This yields

    c² ≡ −t²/9    (mod ℓ),

which is impossible. Every prime congruent to 3 modulo 4
therefore occurs to even order in B. Since B is positive,
its odd part is 1 modulo 4.

## 3. The prime two

If j is odd then j ≡ 1 modulo 4 and B ≡ 3 modulo 4,
a contradiction. Otherwise U,V are both odd and j = 2j₀
with j₀ ≡ 1 modulo 4. For t even the odd part B/2 is
again 3 modulo 4. This leaves t odd.

Write (1) as 4P p² + C c² = W. Since t,w are odd and
j ≡ 2 modulo 8,

    P = 3j₀(3j₀w²−2t²) ≡ 3    (mod 4),
    C = −3(2jw²−t²) ≡ 7,       W = (3t²−jw²)(jw²−t²) ≡ 1    (mod 8).

Clear denominators to obtain 4P i² + C k² = W l² with
primitive integers i,k,l. Then k,l have the same parity.
If both were odd the left side would be 7 or 3 modulo 8
and the right side 1. Thus both are even and i is odd.
After division by four, reduction modulo four gives

    3 ≡ (k/2)² + (l/2)²    (mod 4),

which is impossible. This finishes the proof for rational
binary distance.

For the dynamical consequence use the assumptions and radius
of note 59 section 2 with the F above and η = |F|. The
threshold is a rational calculation. The only planar step
was to obtain the nonzero value and its lower bound. The
spin inequalities of note 15 use vector norms and a fixed
projection of the spin, and the tensor error of note 18
holds in space. Thus at |V_outer|² = 2K/S all outward
directions satisfying the spin bound of note 59 give safe
return for F > 0 and permanent escape for F < 0. The same
off-speed comparison of section 3 there works in space
because the squared velocity still has denominator dividing
the square of a common denominator. The planar program in
note 59 only takes two-dimensional inputs.

## 4. A spatial cancellation with integer vectors

Take

    q = (11,10,17),     u = (3,−10,1),     d = (1,0,0),
    m = 10200/7,        h = 20 (9,2,−7),    L = 81/134.

Here |q|² = 510, |u|² = 110 and q·u = −50. We have
110√510 < 2m and |h|² = 53600 > 2m/1000. Thus the binary
is elliptic and has spin slack at the floor 1/1000 for
every positive split of m. With R = √510 the eccentricity
vector is (14/15,7/17,112/85) − q/R. Consequently

    E  = 49118/13005 − 3752/(51 R),
    y² = 8479/7650 − 308/(15 R).

Substitution gives F = 0 in both the constant and 1/R
coefficients. The input to the full problem is rational for
any positive rational split, any positive rational third
mass and the launches Y = S d, V_outer = v/N, S = 2K N²
of note 60 with rational unit v and positive integer N.

Here is one way to find such an example. Work with d along
the first axis and a proposed normal H = (t,U,V). Use

    k = U²+V² > 0,      j = k+t²,      B = 3k−t²,     T = 2k+t²,
    f(x,c) = (x, (−Utx−Vc)/k, (−Vtx+Uc)/k).

These vectors are perpendicular to H and
k |f(x,c)|² = jx²+c². Take q = f(X,C) with D = |q|².
Seek A = b − q/√D with b = f(x,c). The equation F = 0
in these coordinates becomes

    3jB (x−X/√D)² − 3T (c−C/√D)² = (2t²−k)k.

Make the mixed term vanish by setting x = T C z and
c = j B X z. The remaining condition reduces to

    5[(2k−t²)X²−C²] = 3 B T D (j B X²−T C²) z².

Indeed multiply the preceding equation by D and use
kD = jX²+C² before cancelling j. This gives a rational
square test. For t = 9, U = 2, V = −7, X = 11, C = 104
it gives z = 7/145860. For q·b > 0 one can realize b
by taking u = H × b and m = j(q·b), since

    |u|² q − (q·u)u = j(q·b)b.

Rescaling u by 255/469 and m by its square gives the
integer velocity and pair mass above.

## 5. What decides after cancellation

First consider **any** rational launch of section 1 with
F = 0. Its binary distance is irrational by sections 1–3.
Then

    E = 1 + (|u|² − 2m/|q|)|h|²/m²

is irrational. In particular y² = [(6−3L)E+3L−1]/15 is
irrational and y is nonzero. The mean octupole of note 60
on this locus is

    O:M₃ = 5a³ y (1−3E+20y²)/(8 S⁴).

For verification use the projected centred ellipse p and
T from note 60 section 4 in units of a. The axial cube has
time mean −15yT/8 − 5y³/2 and the axial coordinate times
squared radius has mean −5y/2 − 15yE/8. These follow by
averaging (p−y)³(1−e cos η) and (p−y)(1−e cos η)³ in
eccentric anomaly η, with e² = E. Five times the first
mean less three times the second, divided by two, gives
the displayed coefficient using T = 2/3 + E − 4y².
The remaining factor

    1−3E+20y² = (5−4L)E + 4L − 1/3

cannot vanish since L is rational and 0 ≤ L ≤ 1.
Thus for unequal masses the second term of note 60 always
decides when the first vanishes. In the example y > 0
and the last factor is positive since L > 1/3. A larger
first mass gives return and a smaller first mass gives
escape for all sufficiently large N.

For **equal masses in the example**, the octupole is
multiplied by zero. Write v = (v₁,v₂,v₃) for the fixed
unit velocity direction in note 60. The next coefficient
S⁴ N Q′:N₂ is linear in v. In order, its three entries,
multiplied by 22208984782, are

    −437748597485311 − 19273939889197 R,
    −1333602906310920 − 59030378670340 R,
     142116890215818 + 6231171628486 R.

One can reproduce the entries with the zero-mean primitive
of note 60 section 2. In note 18 section 2 take κ = m,
a = mR/(2m−110R), c = aA and use the indicated X,Z,h,g
there, with h now a scalar. In

    √(a³/m) [P + (5/4)c(hZ−gX)]

replace each symmetric product of vectors l,w by

    (3/2)[v₁(l·w − 5l₁w₁) + l₁(v·w) + w₁(v·l)].

This is the derivative of Q with its positive scale factor
removed. Collect coefficients using R² = 510, as in
`_boundary` in b_spatial_sign. With 22 < R < 23 the first
entry after division is below −38000 and the other two
have absolute values below 122000 and 13000. In the cone
of note 60 each of |v₂|,|v₃| is at most √(3/61) v₁ < v₁/4.
Thus the coefficient is strictly negative and there is
positive-speed escape for every such fixed direction for
all sufficiently large N.

The example reaches order 9/2. It does not decide whether
order 5 is needed for other equal-mass launches. A return
in these tests still leaves the next encounter open.
