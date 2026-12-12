# 60. Two tidal means cannot both vanish on a rational ray

The first decision at two-body escape speed extends from
[note 59](59-b-planar-threshold.md) to **space**. The direction
of the outer velocity is now fixed as well as the direction
of the initial position. At most four coefficients are
needed. The last tie is excluded by an obstruction modulo
eight or by the second root of a quadratic. The argument
includes equal inner masses.

This argument is by hand. I read the exterior bounds and
averaging calculations in [notes 15](15-b-excursion.md),
[18](18-b-kepler-mean.md), [19](19-b-phase.md),
[49](49-b-trip-clock.md) and 59. No external paper is used.
[b_moment_obstruction](../b_moment_obstruction.chem.py) checks
algebraic steps. [b_spatial_sign](../b_spatial_sign.py)
evaluates the signs at fixed data. The averages, valuation
argument, changes of Hamiltonian and connection to physical
time are by reading. This note only needs the finite-order
argument of note 19. [Note 61](61-b-work-tail.md) gives an
explicit threshold in N. [Note 62](62-b-spatial-quadrupole.md)
excludes the first cancellation for rational binary distance.

## 1. The claims

Take G = 1, fixed positive rational masses, inner Kepler
mass m, total mass K, and fixed rational Jacobi data q,u
for a nonradial elliptic pair. Use the spin slack of note 59
for a chosen positive hit floor. Fix rational unit vectors
d,v in space with d·v > 0 and 64 |d × v|² ≤ 3. Launch
the third relative to the pair centre at

    S = 2K N²,      Y = S d,      V = v/N.

This gives fractions for all positive integers N. The
outer specific Kepler energy B = |V|²/2 − K/S is exactly
zero. For all sufficiently large N the total energy is
negative, and the sign procedure below gives the **same**
answer for every such N. The alternatives are safe return
to radius S or permanent positive-speed escape with all
distances above the floor. A first parabolic escape is
excluded. The argument does not follow another close
encounter after return.

In the proof of the sign procedure, v can in fact be any
fixed real unit vector with the angular conditions, using
exact signs if available. The rationality of d matters.
In particular a rational launch at exact Kepler speed has
rational S = 2K/|V|² and hence rational d whenever Y is
rational.

## 2. Four coefficients

Use α,γ for the mass fractions in index order of the inner
pair with q pointing towards the second, ν = αγ, λ = α−γ.
For the outer inverse distance F put

    Q = D²F/2,     O = −D³F/6,     T₄ = D⁴F/24.

Here D means the spatial derivative. Let Mⱼ be the mean of
the symmetric tensor q^j on the initial Kepler ellipse with
uniform mean anomaly. Let N₂ be the zero-mean primitive of
q²−M₂ in binary Kepler time, evaluated at launch as in
note 49. In order, consider the four terms

    Q:M₂,      λ O:M₃,      Q′:N₂,      (1−3ν) T₄:M₄.         (1)

The prime differentiates through Y in direction V. Their
powers of S are −3, −4, −9/2 and −5 respectively. The
other factors are fixed, since V = √(2K/S) v. Use the
first nonzero term. A **positive** term gives return and a
**negative** term gives escape. The factor 1−3ν is positive.

For clarity about the primitive, the polynomial P of note
18 has the right derivative, but it can have a nonzero
mean. In that note's variables use

    N₂ = √(a³/m) [P + (5/4)c(hZ−gX)].

Indeed let x,z be the semiaxis vectors, e the eccentricity,
U = cos η and W = sin η at eccentric anomaly η. Then

    X = U x + W z,      Z = −W x + U z,      c = e x,
    h = e U,            g = −e W,           hZ−gX = e z.

In P the diagonal coefficients have odd sine powers.
For the xz coefficient use the density 1−eU. The terms
−XZ/2, (cc−M)g and −c(Xg+Zh)/2 average to zero. The
term 2cZ contributes −e² and the last cubic in X,Z,h,g
contributes −e²/4 by ⟨U⁴⟩ = 3/8, ⟨U²W²⟩ = 1/8 under
uniform η. The correction subtracts precisely this mean.
It is constant under the frozen Kepler motion. The formula
extends to circles. Each factor √a in the primitive can
be paired with another after substituting X,Z,h,g, since
the terms in brackets have odd total degree in Z,g.
Thus the signs need only the quadratic field of |q|.

## 3. Why the list suffices dynamically

Use the orders of note 19 with s = R^(−1/2), and work up
to first turn or the fast threshold R′² = 4K/R. The estimates
of notes 15 and 59 for size and spin apply without a planar
restriction. In fact the initial specific outer spin squared
is at most 3KS/32. The remaining spin allowance is fixed.
Thus the binary remains in a compact nonradial elliptic
family for the whole unresolved leg, even as N varies,
and |V|/s is bounded. The spin slack gives a strict floor.
The argument extends on a fast escape by note 15.

With f the outer reduced mass, the Hamiltonian is
Hᵢ + f B + U, with

    U = −f Kν [Q:q² + λ O:q³ + (1−3ν) T₄:q⁴] + O(s¹²).

This is the Taylor expansion at the two offsets γq and
−αq. Use note 19's algebra modulo order 11. For the first
generator χ with {χ,Hᵢ} = U−⟨U⟩ choose the zero-mean
primitive. Its first term is −f Kν Q:N₂ of order 6.
The first pulled back Hamiltonian through order 10 is

    Hᵢ + f B + ⟨U⟩ + {f B,χ}.

Brackets of two terms of order at least 6 have order at
least 12. The last term through order 10 is f Kν Q′:N₂
of order 9, by differentiating the outer position. Its
mean vanishes. Remove it by a second generator of order 9,
whose bracket with f B has order at least 12. Thus with
P the composite pullback, {Hᵢ,P H} vanishes modulo order
11. The corrected energy (H−P⁻¹ Hᵢ)/f has expansion

    B − Kν [Q:M₂ + λ O:M₃ + Q′:N₂ + (1−3ν) T₄:M₄] + O(s¹¹).

Indeed in the inverse transformation only the first bracket
with f B contributes through order 10, with a minus sign.

One needs a little care with the accumulated error. Carry
the **same** construction further, through order 13 as
in note 19. All further changes preserve the coefficients
through order 10. The derivative now has order at least 14.
Its integral is O(S^(−11/2)), using R⁻⁷ ≤ S⁻⁵ R⁻² and
the integral bound of note 18. Dropping the terms of orders
11 through 13 costs only O(S^(−11/2)) at each endpoint.
Thus even the last term of (1), if the earlier terms vanish,
dominates the error for large S. At a turn the corrected
energy is negative of order 1/R, since the transverse
kinetic term is at most 3K/(16R). At the fast threshold
it is positive. On a forever unresolved ascent it tends
to zero. This proves the sign rule once the nonvanishing
claim below is shown.

## 4. Reduce the two cancellations to a quadratic

Let A be the eccentricity vector, E = |A|², y = d·A,
z = y² and L = (d·h)²/|h|² where h = q × u. Divide all
binary lengths by the semimajor axis a. In the semiaxis
frame write p = x cos η + w sin η for the **projection**
on d of the centred scaled ellipse. Set T = x²+w².
The actual projection is p−y and the radius is 1−e cos η.
The area weight is also 1−e cos η. Projecting on the two
axes and the normal gives

    T = (1−E)(1−L) + z.

In fact the centred ellipse has squared semiaxes 1,1−E,
and the squared projection onto the eccentricity vector
gives the extra z. This works for circles too.

The mean axial square is T/2+2z and the mean squared radius
is 1+3E/2. If Q:M₂ vanishes we get

    T = 2/3 + E − 4z,      z = [(6−3L)E + 3L−1]/15.           (2)

The mean axial cube is −5y³/2−15yT/8 and the mean axial
coordinate times squared radius is −y(5/2+15E/8).
Expand (p−y)³(1−e cos η) and (p−y)(1−e cos η)³. Taking
five times the first mean minus three times the second,
then using (2), gives

    O:M₃ = a³ (5y/8) (1−3E+20z)/S⁴.

For the fourth term let A₄,B₄,C₄ be the time means of axial
fourth power, axial square times squared radius and radius
to the fourth power in the scaled coordinates. Then

    A₄ = 3T²/8 + 9zT/2 + 3z²,
    B₄ = T/2 + z + 3z + 3(ET+2z)/8 + 3Ez/2 + 3Ez/4,
    C₄ = 1 + 5E + 15E²/8.

To check them, expand (p−y)⁴(1−e cos η),
(p−y)²(1−e cos η)³ and (1−e cos η)⁵ and take uniform
η means. Odd total degrees vanish. For degree four use
the two fourth moments in section 2 and e x = y.

Taylor expansion of F gives T₄:M₄ equal to
a⁴(35A₄−30B₄+3C₄)/(8S⁵). Substituting (2) reduces this to
a⁴ P(E,z)/(48S⁵), where

    P(E,z) = 45 E² + 180 E z + 60 E − 1890 z² − 285 z − 7.

## 5. This quadratic cannot vanish

If |q| is rational, E and y are rational. Completing the
square in E shows P(E,y²) = 0 would imply

    [(90E+180y²+60)/18]² = 5(230 y⁴ + 45 y² + 3).

Put y = p/q₀ in lowest terms and multiply by q₀⁴.
The right side becomes an integer. If it is a rational
square, it is an integer square by coprimality. Modulo 8
it equals 2 or 6 when q₀ is even, 6 when both are odd, and
7 or 3 when only p is even. None is a square modulo 8.

If |q| is irrational, L is still rational and

    E = 1 + (|u|² − 2m/|q|) |h|²/m²

is irrational with conjugate E′ > 1. Use (2) to substitute
z = a₁ E + b₁ in P, where a₁ = (2−L)/5 and b₁ = (3L−1)/15.
The resulting rational polynomial has value −147 at 1.
If it vanishes at E it must vanish at E′ too. Since
0 < E < 1 < E′, it must be quadratic with positive
leading and constant coefficients. But if L ≤ 1/3 then
a₁ ≥ 1/3, and the leading coefficient

    45 + 180 a₁ − 1890 a₁²

is strictly negative. If L > 1/3 then b₁ > 0 and the
constant coefficient −1890 b₁²−285 b₁−7 is negative.
This contradiction completes the proof.

~~~sh
uv run pytest tests/test_b_moment_obstruction.py tests/test_b_spatial_sign.py
uv run chemlean --evidence three_bodies/b_moment_obstruction.chem.py
~~~

This is a result about rays of rational **initial** data.
A later section need not be rational. No estimate above
iterates the first decision through all later passages.
