"""Leaf b4-s1-excursions-b4-drift-taylor-remainder: the scalar algebra of the single-excursion
drift Taylor remainder (residual s1-excursions-r8, the named sorry
`taylor_remainder_and_segment_steps` of s1-tidal-force-and-potential-bounds-general).

This program checks only SCALAR algebra: the two norm polynomials of D^2F and D^3F, the segment
floor |Y + t q| >= (1-theta) R, |t| < 1 on the segment, the Taylor-remainder coefficients 3 and 4,
the mass-fraction facts, the combination coefficient 3 l2 l1^2 + 3 l1 l2^2 = 3 l1 l2 of the outer
remainder, the l-factor reductions, the rho -> R reciprocal reductions, and the constants at
theta = 1/2 (C1 = 16 m3, C2 = 48 m3, C2' = 128 m3, C3 <= 12 m_tot). No `sorry`.

The analysis itself -- differentiating F(z) = z/|z|^3 three times, Taylor's theorem with integral
remainder on the segment Y + t q, and the triangle inequality on the segment -- is a hand proof in
the .md beside this file. The unshown steps are named there (J1 calculus, J2 segment, J3 derivative
norms, J4 homogeneity, J5 mass fractions); section 7 of the .md records why J1-J3 cannot be
machine-certified here. Nothing rests on a note-87 or note-18 constant.

Notation. F(z) = z/|z|^3, rho = |z|, c = z.h/(rho |h|). Inner pair (1,2): M1 = m1 + m2,
m_tot = M1 + m3, l1 = m2/M1, l2 = m1/M1, l1 + l2 = 1, delta = l2 - l1. Positions q = x2 - x1,
r = |q|, Y = x3 - ctr, R = |Y|, N = Y/R. theta in (0,1), s = 1 - theta. Field force
T = m3 [ F(Y - l2 q) - F(Y + l1 q) ], T0 = m3 (3 N N^T - Id) q / R^3 = -m3 DF(Y) q.
"""

from chemlean import *

c = unknown("c")
l1 = unknown("l1")
l2 = unknown("l2")
th = unknown("th")
R = unknown("R", above=0)
r = unknown("r", above=0)
rho = unknown("rho")
m3 = unknown("m3", above=0)
m_tot = unknown("m_tot", above=0)


# ---------------------------------------------------------------------------
# 1. Derivatives of F(z) = z/|z|^3 and their norm polynomials (J3).
# ---------------------------------------------------------------------------


@theorem
def first_derivative_operator_norm_is_two():
    """DF(z) = (Id - 3 n n^T)/rho^3 has eigenvalues 1, 1, -2 over rho^3, so its operator norm is
    2/rho^3: the squared singular values are 1, 1, 4 and the largest is 4 = 2^2."""
    return show(4 == 2**2) and show(1 <= 4) and show(1 <= 4)


@theorem
def second_derivative_norm_squared_is_at_most_36():
    """With |z| = rho, |h| = 1, c = z.h/rho: |D^2F(z)[h,h]|^2 = 45c^4 - 18c^2 + 9 <= 36 on |c| <= 1,
    so |D^2F(z)[h,h]| <= 6/rho^4; homogeneity gives <= 6 |h|^2/rho^4."""
    with given(c * c <= 1, c * c >= 0):
        return show(45 * c**4 - 18 * c**2 + 9 <= 36)


@theorem
def second_derivative_norm_identity():
    """36 - (45c^4 - 18c^2 + 9) = 9 (1 - c^2)(5 c^2 + 3); the right side is >= 0 on |c| <= 1."""
    with given(c * c <= 1):
        return show(36 - (45 * c**4 - 18 * c**2 + 9) == 9 * (1 - c**2) * (5 * c**2 + 3))


@theorem
def third_derivative_norm_squared_is_at_most_16():
    """With C2 = (15c^2 - 3)/2 and C3 = (15c - 35c^3)/2 the t^2, t^3 coefficients of
    (1 + 2ct + t^2)^(-3/2): (|D^3F(z)[h,h,h]|/6)^2 = C3^2 + 2c C3 C2 + C2^2 <= 16 on |c| <= 1,
    so |D^3F(z)[h,h,h]| <= 24/rho^5 (unit h)."""
    c2 = (15 * c**2 - 3) / 2
    c3 = (15 * c - 35 * c**3) / 2
    with given(c * c <= 1, c * c >= 0):
        return show(c3**2 + 2 * c * c3 * c2 + c2**2 <= 16)


@theorem
def third_derivative_norm_identity():
    """16 - (C3^2 + 2c C3 C2 + C2^2) = (5/4)(1 - c^2)(35c^4 + 2c^2 + 11); the right side is >= 0."""
    c2 = (15 * c**2 - 3) / 2
    c3 = (15 * c - 35 * c**3) / 2
    with given(c * c <= 1):
        return show(
            16 - (c3**2 + 2 * c * c3 * c2 + c2**2)
            == exact("5/4") * (1 - c**2) * (35 * c**4 + 2 * c**2 + 11)
        )


# ---------------------------------------------------------------------------
# 2. Segment geometry and Taylor-remainder coefficients (J1, J2).
# ---------------------------------------------------------------------------


@theorem
def segment_floor():
    """On Y + t q with |t| <= 1: |Y + t q| >= R - |t| r >= R - r >= (1 - theta) R, so
    rho >= (1 - theta) R. (The first step is the triangle inequality; the rest is arithmetic.)"""
    t = unknown("t")  # t stands for |t|
    with given(t >= 0, t <= 1, rho >= R - t * r, r >= 0, r <= th * R, th < 1):
        return show(rho >= (1 - th) * R)


@theorem
def segment_parameter_is_below_one():
    """l1, l2 > 0, l1 + l2 = 1, so each is < 1 and -each is > -1: the segment parameter in
    [-l2, l1] has |t| < 1."""
    with given(l1 > 0, l2 > 0, l1 + l2 == 1):
        return show(l1 < 1) and show(l2 < 1) and show(-l1 > -1) and show(-l2 > -1)


@theorem
def taylor_remainder_coefficients():
    """int_0^1 (1-t) dt = 1/2 and int_0^1 (1-t)^2 dt = 1/3; with the norms 6 and 24 of D^2F, D^3F
    these give 1/2 * 6 = 3 and 1/2 * 1/3 * 24 = 4 for the two remainder bounds (A) and (B)."""
    return show(exact("1/2") * 6 == 3) and show(exact("1/2") * exact("1/3") * 24 == 4)


# ---------------------------------------------------------------------------
# 3. Mass-fraction facts (J5).
# ---------------------------------------------------------------------------


@theorem
def mass_fraction_facts():
    """l1, l2 > 0, l1 + l2 = 1 give l1 l2 <= 1/4, l1^2 + l2^2 <= 1, l1^3 + l2^3 <= 1,
    l2^2 - l1^2 = l2 - l1 = delta, and |delta| < 1."""
    with given(l1 > 0, l2 > 0, l1 + l2 == 1):
        a = show(l1 * l2 <= exact("1/4"))
        b = show(l1**2 + l2**2 <= 1)
        d = show(l1**3 + l2**3 <= 1)
        e = show(l2**2 - l1**2 == l2 - l1)
        g = show(l2 - l1 < 1)
        h = show(l1 - l2 < 1)
    return a and b and d and e and g and h


@theorem
def combined_remainder_coefficient():
    """The outer-remainder combination of step 3: l2 * l1^2 + l1 * l2^2 = l1 l2 (l1 + l2) = l1 l2,
    so the surviving coefficient 3 l2 l1^2 + 3 l1 l2^2 is 3 l1 l2."""
    with given(l1 > 0, l2 > 0, l1 + l2 == 1):
        return show(3 * l2 * l1**2 + 3 * l1 * l2**2 == 3 * l1 * l2)


# ---------------------------------------------------------------------------
# 4. The drift bounds, general theta: the l-factor reductions.
# ---------------------------------------------------------------------------


@theorem
def tidal_force_bound_general():
    """|T| <= m3 (2/rho^3) r <= (2 m3/(1-theta)^3) r/R^3 = C1(theta) r/R^3, with
    rho >= (1-theta)R."""
    with given(rho >= (1 - th) * R, R > 0, th < 1, r >= 0, m3 > 0):
        return show(m3 * 2 * r / rho**3 <= m3 * 2 * r / ((1 - th) * R) ** 3)


@theorem
def second_order_lfactor():
    """3(l1^2 + l2^2) <= 3: |T - T0| <= 3 m3 (l1^2 + l2^2) r^2/rho^4 <= 3 m3 r^2/rho^4."""
    with given(l1 > 0, l2 > 0, l1 + l2 == 1, rho > 0, m3 > 0, r >= 0):
        return show(m3 * 3 * r**2 * (l1**2 + l2**2) / rho**4 <= m3 * 3 * r**2 / rho**4)


@theorem
def octupole_lfactor():
    """4(l1^3 + l2^3) <= 4: |T - T0 - (m3 delta/2) D^2F(Y)[q,q]| <= 4 m3 (l1^3 + l2^3) r^3/rho^5
    <= 4 m3 r^3/rho^5."""
    with given(l1 > 0, l2 > 0, l1 + l2 == 1, rho > 0, m3 > 0, r >= 0):
        return show(m3 * 4 * r**3 * (l1**3 + l2**3) / rho**5 <= m3 * 4 * r**3 / rho**5)


@theorem
def outer_remainder_lfactor():
    """3 l1 l2 <= 3/4: |Y'' + m_tot N/R^2| <= 3 m_tot l1 l2 r^2/rho^4 <= (3/4) m_tot r^2/rho^4."""
    with given(l1 > 0, l2 > 0, l1 + l2 == 1, rho > 0, m_tot > 0, r >= 0):
        return show(m_tot * 3 * l1 * l2 * r**2 / rho**4 <= exact("3/4") * m_tot * r**2 / rho**4)


# ---------------------------------------------------------------------------
# 5. The drift bounds, general theta: the rho -> R reciprocal reductions.
#    (The power inequalities are given to the prover as hints; each is degree <= 4.)
# ---------------------------------------------------------------------------


@theorem
def reciprocal_degree_four():
    """rho >= (1-theta)R: 3 m3 r^2/rho^4 <= 3 m3 r^2/((1-theta)R)^4."""
    with given(rho >= (1 - th) * R, R > 0, th < 1, r >= 0, m3 > 0):
        return show(
            m3 * 3 * r**2 / rho**4 <= m3 * 3 * r**2 / ((1 - th) * R) ** 4,
            using=[rho**4 >= ((1 - th) * R) ** 4],
        )


@theorem
def reciprocal_degree_five():
    """rho >= (1-theta)R: 4 m3 r^3/rho^5 <= 4 m3 r^3/((1-theta)R)^5."""
    with given(rho >= (1 - th) * R, R > 0, th < 1, r >= 0, m3 > 0):
        return show(
            m3 * 4 * r**3 / rho**5 <= m3 * 4 * r**3 / ((1 - th) * R) ** 5,
            using=[rho**4 >= ((1 - th) * R) ** 4],
        )


@theorem
def outer_reciprocal_degree_four():
    """rho >= (1-theta)R: (3/4) m_tot r^2/rho^4 <= (3/4) m_tot r^2/((1-theta)R)^4."""
    with given(rho >= (1 - th) * R, R > 0, th < 1, r >= 0, m_tot > 0):
        return show(
            exact("3/4") * m_tot * r**2 / rho**4
            <= exact("3/4") * m_tot * r**2 / ((1 - th) * R) ** 4,
            using=[rho**4 >= ((1 - th) * R) ** 4],
        )


# ---------------------------------------------------------------------------
# 6. The constants at theta = 1/2 (the task's explicit numbers).
# ---------------------------------------------------------------------------


@theorem
def constants_at_theta_one_half():
    """At theta = 1/2, s = 1 - theta = 1/2: C1 = 2/s^3 = 16, C2 = 3/s^4 = 48, C2' = 4/s^5 = 128,
    C3 <= (3/4)/s^4 = 12 -- all times m3 or m_tot."""
    s = 1 - exact("1/2")
    return (
        show(2 / s**3 == 16)
        and show(3 / s**4 == 48)
        and show(4 / s**5 == 128)
        and show(exact("3/4") / s**4 == 12)
    )


@theorem
def tidal_bounds_theta_half():
    """At theta = 1/2 (so rho >= R/2): |T| <= 16 m3 r/R^3, |T - T0| <= 48 m3 r^2/R^4,
    |T - T0 - (m3 delta/2) D^2F(Y)[q,q]| <= 128 m3 r^3/R^5, |Y'' + m_tot N/R^2| <= 12 m_tot r^2/R^4
    (the last three with the l-factors bounded by 1 and 1/4, sections 3 and 4)."""
    with given(rho >= exact("1/2") * R, R > 0, r >= 0, m3 > 0, m_tot > 0):
        return (
            show(m3 * 2 * r / rho**3 <= 16 * m3 * r / R**3)
            and show(
                m3 * 3 * r**2 / rho**4 <= 48 * m3 * r**2 / R**4,
                using=[rho**4 >= (exact("1/2") * R) ** 4],
            )
            and show(
                m3 * 4 * r**3 / rho**5 <= 128 * m3 * r**3 / R**5,
                using=[rho**4 >= (exact("1/2") * R) ** 4],
            )
            and show(
                exact("3/4") * m_tot * r**2 / rho**4 <= 12 * m_tot * r**2 / R**4,
                using=[rho**4 >= (exact("1/2") * R) ** 4],
            )
        )


# Prints:
#
#     scalar algebra of b4-s1-excursions-b4-drift-taylor-remainder checked
#
@main
def show_it():
    print("scalar algebra of b4-s1-excursions-b4-drift-taylor-remainder checked")
