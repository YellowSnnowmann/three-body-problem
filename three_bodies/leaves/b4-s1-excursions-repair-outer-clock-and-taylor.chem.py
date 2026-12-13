"""Leaf b4-s1-excursions-repair-outer-clock-and-taylor (node S1, group s1-excursions).

Inventory residuals covered: s1-excursions-r8 (the tidal Taylor remainder) and
s1-excursions-r21 (the Beta integral / outer clock).  Companion hand proof:
b4-s1-excursions-repair-outer-clock-and-taylor.md.

Part (a).  The tidal Taylor remainder for F(z) = z/|z|^3 along the segment
Y + s q, from the norms ||D^2F|| <= 6/rho^4 and ||D^3F|| <= 24/rho^5, with
explicit constants at theta = 1/2: C1 = 16 m3, C2 <= 48 m3, C2' <= 128 m3,
C3 <= 12 m_tot.

Part (b).  The outer clock for any excursion beyond R = S with v0 >= 0 and any
outer energy, with m_tot CARRIED EXPLICITLY.  Writing Lambda_g = m_tot (1 + lambda),
|lambda| <= 26/S, for the radial coefficient in R'' = -Lambda_g/R^2 and y = S^{-1/2}:
the speed drop W = v0 - v(t) satisfies W^2 <= (3y/2)^2 m_tot (no turn) and
(v0+vr)^2 <= (16/5)^2 m_tot y^2 (a turn), hence W <= (16/5) sqrt(m_tot) y; the clock
gives I2^2 m_tot <= (33/10)^2 y^2, so I2 <= (33/10) y/sqrt(m_tot); and
I_k^2 m_tot <= (33/10)^2 y^(4k-2) for k = 3, 4, 5, so I_k <= (33/10) y^(2k-1)/sqrt(m_tot);
total variation TV(R^-3) <= 2 S^-3; and the Beta bound
int_{x0}^1 x^(-5/2) (1-x)^(-1/2) dx <= 9 x0^(-3/2) for 0 < x0 <= 1.

The previous write-up of part (b) dropped the factor m_tot in R'' = -Lambda/R^2 and
so stated the constants 3.2, 3.3 as free of m_tot; here the factor is kept, and the
squared forms below are the exact general-mass statements.  At m_tot = 1 they reduce
to W <= 3.2 S^{-1/2}, I_k <= 3.3 S^{-(2k-1)/2}.

chemlean has no integrals, vectors or calculus, so this program checks only the SCALAR
content of the hand proof: the derivative-norm polynomials and their slack identities,
the Taylor remainder coefficient bookkeeping (1/2 * 6 = 3, 1/6 * 24 = 4), the
theta = 1/2 constants, the mass-fraction facts, the outer-clock case splits and
constant closures (with m_tot explicit), the interface |Lambda - 1| <= Hp^2/S +
4 C3 a_hi^2/S^2, and the Beta-bound rational cruxes.  The analysis (Taylor with
integral remainder, FTC, the monotone integral, the vector-integral norm inequality,
and the integration of d(v^2/2) = Lambda_g d(1/R)) is the hand proof, whose read-only
joins J1-J6 are listed in the .md.  This program has no `sorry`.
"""

from chemlean import *

c = unknown("c")
l1 = unknown("l1")
l2 = unknown("l2")


# ===========================================================================
# Part (a).  Norms of D^2F and D^3F, and the Taylor remainder on the segment.
# ===========================================================================


@theorem
def second_derivative_norm_squared_bounded():
    """With |z| = rho, |h| = 1, z.h = c: |D^2F(z)[h,h]|^2 = 45c^4 - 18c^2 + 9 <= 36 on
    |c| <= 1, i.e. ||D^2F|| <= 6/rho^4."""
    with given(c * c <= 1, c * c >= 0):
        return show(45 * c**4 - 18 * c**2 + 9 <= 36)


@theorem
def second_derivative_norm_identity():
    """36 - (45c^4 - 18c^2 + 9) = 9(1-c^2)(5c^2 + 3) >= 0 on |c| <= 1, equality iff
    h parallel to z."""
    with given(c * c <= 1):
        return show(36 - (45 * c**4 - 18 * c**2 + 9) == 9 * (1 - c**2) * (5 * c**2 + 3))


@theorem
def third_derivative_norm_squared_bounded():
    """With C2 = (15c^2-3)/2, C3 = (15c-35c^3)/2 the t^2, t^3 Gegenbauer coefficients:
    |D^3F(z)[h,h,h]/6|^2 = C3^2 + 2c C3 C2 + C2^2 <= 16 on |c| <= 1, i.e.
    ||D^3F|| <= 24/rho^5."""
    c2 = (15 * c**2 - 3) / 2
    c3 = (15 * c - 35 * c**3) / 2
    with given(c * c <= 1, c * c >= 0):
        return show(c3**2 + 2 * c * c3 * c2 + c2**2 <= 16)


@theorem
def third_derivative_norm_identity():
    """16 - (C3^2 + 2c C3 C2 + C2^2) = (5/4)(1-c^2)(35c^4 + 2c^2 + 11) >= 0."""
    c2 = (15 * c**2 - 3) / 2
    c3 = (15 * c - 35 * c**3) / 2
    with given(c * c <= 1):
        return show(
            16 - (c3**2 + 2 * c * c3 * c2 + c2**2)
            == exact("5/4") * (1 - c**2) * (35 * c**4 + 2 * c**2 + 11)
        )


@theorem
def taylor_remainder_coefficients():
    """Taylor with integral remainder: int_0^1 (1-u) du = 1/2 and int_0^1 (1-u)^2/2 du = 1/6.
    With ||D^2F|| <= 6/rho^4 the linear-term remainder is <= (1/2)*6 = 3 in |h|^2/(sR)^4; with
    ||D^3F|| <= 24/rho^5 the next remainder is <= (1/6)*24 = 4 in |h|^3/(sR)^5."""
    return (exact("1/2") * 6 == 3) and (exact("1/6") * 24 == 4)


@theorem
def mass_fraction_facts():
    """l1, l2 > 0, l1 + l2 = 1: l1 l2 <= 1/4, l1^2 + l2^2 <= 1, l1^3 + l2^3 <= 1."""
    with given(l1 > 0, l2 > 0, l1 + l2 == 1):
        a = show(l1 * l2 <= exact("1/4"))
        b = show(l1**2 + l2**2 <= 1)
        d = show(l1**3 + l2**3 <= 1)
    return a and b and d


@theorem
def octupole_second_order_coefficient():
    """(1/2)(l2^2 - l1^2) = delta/2 with delta = l2 - l1, since l1 + l2 = 1."""
    with given(l1 > 0, l2 > 0, l1 + l2 == 1):
        return show(exact("1/2") * (l2**2 - l1**2) == (l2 - l1) / 2) and show(
            l2**2 - l1**2 == (l2 - l1) * (l1 + l2)
        )


@theorem
def tidal_constants_theta_half():
    """At theta = 1/2, so (1-theta)^{-k} = 2^k: C1 = 2*2^3 = 16, C2 = 3*2^4 = 48,
    C2' = 4*2^5 = 128, C3 <= (3/4)*2^4 = 12 (multiplying m3 or m_tot)."""
    th = exact("1/2")
    return (
        2 / (1 - th) ** 3 == 16
        and 3 / (1 - th) ** 4 == 48
        and 4 / (1 - th) ** 5 == 128
        and exact("3/4") / (1 - th) ** 4 == 12
    )


# ===========================================================================
# Part (b).  The outer clock, with m_tot explicit.  y = S^{-1/2}, Lambda_g = R^2|R''|,
# and the speed is normalised so the scalar cruxes carry m_tot.
# ===========================================================================

y = unknown("y", above=0)
big_s = unknown("S", above=0)
mt = unknown("mt", above=0)
drop = unknown("W", above=0)
v0 = unknown("v0", above=0)
vr = unknown("vr", above=0)
i2 = unknown("I2", above=0)
i3 = unknown("I3", above=0)
i4 = unknown("I4", above=0)
i5 = unknown("I5", above=0)
bmax = unknown("B", above=0)


@theorem
def escape_leg_speed_drop():
    """No turn (v >= 0 throughout, R -> infinity allowed, every v0 >= 0): the exact identity
    d(v^2/2) = Lambda_g d(1/R), Lambda_g = m_tot (1 + lambda), |lambda| <= 26/S, gives
    W v0 <= m_tot (2/S + 52/S^2) = m_tot (2 y^2 + 52 y^4) on the outward leg; with W >= 0 and
    W <= v0 this gives W^2 <= m_tot (2 y^2 + 52 y^4) <= (3 y/2)^2 m_tot (no m_tot = 1 assumed)."""
    with given(
        mt > 0,
        y > 0,
        y <= exact("1e-6"),
        drop <= v0,
        drop * v0 <= mt * (2 * y**2 + 52 * y**4),
        example=[y == exact("1e-7"), mt == 1, drop == exact("1e-9"), v0 == exact("1e-8")],
    ):
        sq = drop**2 <= drop * v0  # W >= 0 and W <= v0
        small = 52 * y**2 <= exact("1/4")  # y^2 <= 10^-12
        return show(drop**2 <= (3 * y / 2) ** 2 * mt, using=[sq, small])


@theorem
def turn_launch_speed():
    """A turn occurs (v = 0 somewhere), so the same identity at the turn gives
    v0^2 <= m_tot (2/S + 52/S^2); hence v0^2 <= (3 y/2)^2 m_tot."""
    with given(
        mt > 0,
        y > 0,
        y <= exact("1e-6"),
        v0**2 <= mt * (2 * y**2 + 52 * y**4),
        example=[y == exact("1e-7"), mt == 1, v0 == exact("1e-7")],
    ):
        small = 52 * y**2 <= exact("1/4")
        return show(v0**2 <= (3 * y / 2) ** 2 * mt, using=[small])


@theorem
def return_speed_drop():
    """Turn, then return to R = S: v0^2 <= (3 y/2)^2 m_tot and vr^2 <= v0^2 + 104 m_tot y^4.
    Since 2 a b <= a^2 + b^2 for a, b >= 0, (v0+vr)^2 <= 2(v0^2 + vr^2) <= 9 m_tot y^2 +
    208 m_tot y^4 <= (16/5)^2 m_tot y^2 (no m_tot = 1 assumed)."""
    with given(
        mt > 0,
        y > 0,
        y <= exact("1e-6"),
        v0**2 <= (3 * y / 2) ** 2 * mt,
        vr**2 <= v0**2 + 104 * mt * y**4,
        example=[y == exact("1e-7"), mt == 1, v0 == exact("1e-7"), vr == exact("1e-7")],
    ):
        sq = (v0 + vr) ** 2 <= 2 * (v0**2 + vr**2)  # 0 <= (v0 - vr)^2
        small = 208 * y**2 <= exact("31/25")  # 9 + 208 y^2 <= 256/25
        return show((v0 + vr) ** 2 <= exact("16/5") ** 2 * mt * y**2, using=[sq, small])


@theorem
def clock_bound_from_speed_drop():
    """dt/R^2 = dw/Lambda_g with Lambda_g = m_tot (1 + lambda), |lambda| <= 26/S, so
    I2 m_tot (1 - 26/S) <= W and W^2 <= (16/5)^2 m_tot y^2 give I2^2 m_tot <= (33/10)^2 y^2,
    i.e. I2 <= (33/10) y/sqrt(m_tot).  (The previous write-up dropped the m_tot in Lambda_g.)"""
    with given(
        mt > 0,
        y > 0,
        y <= exact("1e-6"),
        (i2 * mt * (1 - 26 * y**2)) ** 2 <= exact("16/5") ** 2 * mt * y**2,
        example=[y == exact("1e-7"), mt == 1, i2 == exact("1e-7")],
    ):
        return show(i2**2 * mt <= exact("33/10") ** 2 * y**2)


@theorem
def power_clock_bounds():
    """R >= S gives I3 <= S^{-1} I2, I4 <= S^{-2} I2, I5 <= S^{-3} I2; with S = 1/y^2 and
    I2^2 m_tot <= (33/10)^2 y^2 this gives I_k^2 m_tot <= (33/10)^2 y^(4k-2), i.e.
    I_k <= (33/10) y^(2k-1)/sqrt(m_tot)."""
    with given(
        mt > 0,
        y > 0,
        big_s * y**2 == 1,
        i3 * big_s <= i2,
        i4 * big_s**2 <= i2,
        i5 * big_s**3 <= i2,
        i2**2 * mt <= exact("33/10") ** 2 * y**2,
        example=[
            y == exact("1e-7"),
            mt == 1,
            big_s == exact("1e14"),
            i2 == exact("3.3e-7"),
            i3 == exact("1e-30"),
            i4 == exact("1e-40"),
            i5 == exact("1e-60"),
        ],
    ):
        return (
            show(i3**2 * mt <= exact("33/10") ** 2 * y**6)
            and show(i4**2 * mt <= exact("33/10") ** 2 * y**10)
            and show(i5**2 * mt <= exact("33/10") ** 2 * y**14)
        )


@theorem
def total_variation_bound():
    """R^{-3} is monotone on each leg.  A full excursion out to B >= S and back has
    TV(R^{-3}) = 2(S^{-3} - B^{-3}) <= 2 S^{-3}; a monotone final leg gives <= S^{-3}."""
    with given(
        bmax >= big_s,
        big_s > 0,
        example=[bmax == exact("1e14"), big_s == exact("1e13")],
    ):
        return show(2 * (big_s**-3 - bmax**-3) <= 2 * big_s**-3) and show(
            big_s**-3 - bmax**-3 <= 2 * big_s**-3
        )


# ===========================================================================
# The linkage: part (a)'s C3 feeds part (b)'s Lambda_g.
# ===========================================================================

a_hi = unknown("a_hi", above=0)
big_c3 = unknown("C3", above=0)
big_r = unknown("R", above=0)
r = unknown("r", above=0)
hp2 = unknown("Hp2", above=0)
h2 = unknown("h2", above=0)
r2nu = unknown("R2NU", above=0)


@theorem
def outer_remainder_feeds_lambda():
    """|h|^2 = h2 <= Hp2, R^2 |N.U| = R2NU with R2NU R^2 <= C3 r^2, r <= 2 a_hi, R >= S > 0
    give |Lambda - 1| <= h2/R + R2NU <= Hp2/S + 4 C3 a_hi^2/S^2.  (Here |U| <= C3 r^2/R^4 is
    part (a)'s C3 bound, so R^2|U| <= C3 r^2/R^2.)"""
    with given(
        big_s > 0,
        big_r >= big_s,
        r >= 0,
        r <= 2 * a_hi,
        a_hi > 0,
        big_c3 > 0,
        h2 <= hp2,
        r2nu * big_r**2 <= big_c3 * r**2,
        example=[
            big_r == exact("1e13"),
            big_s == exact("1e12"),
            r == 2,
            a_hi == 1,
            big_c3 == 12,
            h2 == 25,
            hp2 == 25,
            r2nu == exact("1e-25"),
        ],
    ):
        return show(h2 / big_r + r2nu <= hp2 / big_s + 4 * big_c3 * a_hi**2 / big_s**2)


@theorem
def lambda_note87_box():
    """In the note-87 box (Hp^2 <= 25, 4 C3 a_hi^2 <= 192, S >= 192) the outer remainder gives
    |Lambda - 1| <= 25/S + 192/S^2 <= 26/S, since 192 <= S."""
    with given(big_s >= exact("192"), example=[big_s == exact("200")]):
        return show(25 / big_s + 192 / big_s**2 <= 26 / big_s)


# ===========================================================================
# The Beta bound of the one-excursion leg integral.
# ===========================================================================


def _sqrt2():
    """The exact square root of two, as an amplitude: turn(1/8) + turn(-1/8) = sqrt2."""
    return turn(1 / 8) + turn(-1 / 8)


@theorem
def sqrt2_is_exact():
    """(turn(1/8) + turn(-1/8))^2 = 2, so the object below is exactly the square root of two."""
    r = _sqrt2()
    return r * r == 2


@theorem
def two_sqrt2_le_three():
    """2 sqrt2 <= 3, since both sides are positive and (2 sqrt2)^2 = 8 <= 9."""
    r = _sqrt2()
    return 2 * r <= 3 and 8 <= 9


@theorem
def sixteen_over_three_le_eight():
    """16/3 <= 8, since 16 <= 24."""
    return exact("16/3") <= 8 and 16 <= 24


x0 = unknown("x0", above=0)
z = unknown("z", above=0)
cc = unknown("cc", above=0)
dd = unknown("dd", above=0)


@theorem
def beta_z_is_at_least_one():
    """z = x0^(-3) >= 1 for 0 < x0 <= 1 (z = x0^(-3/2) squared, both positive)."""
    with given(x0 > 0, x0 <= 1, z == x0 ** (-3)):
        return show(z >= 1)


@theorem
def beta_case_hi_closure():
    """Case x0 <= 1/2: F <= cc z + 16/3 with cc = (2 sqrt2)/3 <= 1 and z >= 1 gives F <= 9 z."""
    with given(cc <= 1, cc > 0, z >= 1):
        return show(cc * z + exact("16/3") <= 9 * z)


@theorem
def beta_case_lo_closure():
    """Case x0 > 1/2: F <= dd z with dd = 2 sqrt2 <= 3 and z >= 0 gives F <= 9 z."""
    with given(dd <= 3, dd > 0, z >= 0):
        return show(dd * z <= 9 * z)


@theorem
def two_legs_constant():
    """Each leg gives 9 S^(-3/2)/sqrt(mt); a full excursion (two legs) gives c3 S^(-3/2)
    with c3 = 18/sqrt(mt)."""
    mm = unknown("mm", above=0)
    with given(mm > 0):
        return show(9 / sqrt(mm) + 9 / sqrt(mm) == 18 / sqrt(mm)) and show(2 * 9 == 18)


# Prints:
#
#     scalar content of b4-s1-excursions-repair-outer-clock-and-taylor checked, m_tot carried
#
@main
def show_it():
    print("scalar content of b4-s1-excursions-repair-outer-clock-and-taylor checked, m_tot carried")
