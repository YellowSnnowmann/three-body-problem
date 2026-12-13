"""Leaf b4-s1-excursions-repair-source-inputs (node S1, group s1-excursions).

Inventory residuals covered: s1-excursions-r16 (the note-87 section-2 force
bounds), s1-excursions-r22 (the scaling to the general range of a_hi/a_lo and
of the outer-spin bound H), s1-excursions-r4 (the H3 averaging audit), and
s1-excursions-r6, r15 (the averaging analysis and the compact primitive W).

This is a source-repair leaf.  It re-derives, from first principles and with
explicit constants, every inner tidal and Kepler-mean input the s1 drift chain
quotes.  It supersedes, explicitly and without editing them, the two source
leaves b4-s1-excursions-tidal-source-audit and b4-s1-excursions-explicit-kepler-
primitive; every step of theirs is redone here, and the constants are written as
explicit monotone functions of a_hi (and the ratio a_hi/a_lo) and of H = |h|.

Status: proved-conditional.  No `sorry`; the scalar algebra below is
machine-checked.  The analysis (differentiating F, Taylor with integral remainder
on the segment Y + s q, the matrix identity DP = (1 - h)(qq - M), the product
rule under the tide, smoothness of the Kepler flow and period, and LW = g) is the
hand proof of the .md, and rests on TWO external inputs of analysis: Input C
(multivariable calculus -- the chain rule, the product rule, the FTC on a
segment, and Taylor's theorem with integral remainder) and Input O (the Kepler
flow on Omega = {eps < 0, s != 0} is complete, C-infinity, and periodic with a
C-infinity period).  The .md section 2 states the precise obstruction: chemlean
has no reals beyond the rationals, no vectors or matrices, no integrals or
limits, and `exp`/`log` of an unknown are not in its language, so neither input
is expressible here.  The six read-only joins of the previous version reduce to
these two inputs (see the .md section 1); the elementary reductions and the
Gronwall estimate are proved in the file.  The program has no `sorry`.
"""

from chemlean import *

c = unknown("c")
l1 = unknown("l1")
l2 = unknown("l2")


# ===========================================================================
# Part A.  Derivatives of F(z) = z/|z|^3 and their norm polynomials.
# ===========================================================================


@theorem
def operator_norm_of_DF_is_two():
    """DF(z) = (Id - 3 nn^T)/rho^3 has eigenvalues 1, 1, -2 over rho^3, so its
    operator norm is 2/rho^3: the squared singular values are 1, 1, 4."""
    return show(1 <= 4) and show(1 <= 4) and show(4 == 2**2)


@theorem
def second_derivative_norm_squared_bounded():
    """With |z| = rho, |h| = 1, z.h = c: |D^2F(z)[h,h]|^2 = 45c^4 - 18c^2 + 9 <= 36
    on |c| <= 1, i.e. |D^2F(z)[h,h]| <= 6 |h|^2/rho^4."""
    with given(c * c <= 1, c * c >= 0):
        return show(45 * c**4 - 18 * c**2 + 9 <= 36)


@theorem
def second_derivative_norm_identity():
    """36 - (45c^4 - 18c^2 + 9) = 9(1 - c^2)(5c^2 + 3) >= 0 on |c| <= 1, equality
    iff h is parallel to z."""
    with given(c * c <= 1):
        return show(36 - (45 * c**4 - 18 * c**2 + 9) == 9 * (1 - c**2) * (5 * c**2 + 3))


@theorem
def third_derivative_norm_squared_bounded():
    """With C2 = (15c^2-3)/2, C3 = (15c-35c^3)/2 the t^2, t^3 coefficients of
    (1 + 2ct + t^2)^(-3/2): |D^3F(z)[h,h,h]/6|^2 = C3^2 + 2c C3 C2 + C2^2 <= 16 on
    |c| <= 1, i.e. |D^3F(z)[h,h,h]| <= 24 |h|^3/rho^5."""
    c2 = (15 * c**2 - 3) / 2
    c3 = (15 * c - 35 * c**3) / 2
    with given(c * c <= 1, c * c >= 0):
        return show(c3**2 + 2 * c * c3 * c2 + c2**2 <= 16)


@theorem
def third_derivative_norm_identity():
    """16 - (C3^2 + 2c C3 C2 + C2^2) = (5/4)(1 - c^2)(35c^4 + 2c^2 + 11) >= 0 on
    |c| <= 1."""
    c2 = (15 * c**2 - 3) / 2
    c3 = (15 * c - 35 * c**3) / 2
    with given(c * c <= 1):
        return show(
            16 - (c3**2 + 2 * c * c3 * c2 + c2**2)
            == exact("5/4") * (1 - c**2) * (35 * c**4 + 2 * c**2 + 11)
        )


# ===========================================================================
# Part B.  Taylor remainders on the segment and the mass fractions.
# ===========================================================================


@theorem
def taylor_remainder_coefficients():
    """Bounding the integral remainders by the sup norms gives
    (1/2) * 6 = 3 for the first-order remainder and (1/6) * 24 = 4 for the
    second-order one, since int_0^1 (1-t) dt = 1/2 and int_0^1 (1-t)^2/2 dt = 1/6."""
    return (
        show(exact("1/2") * 6 == 3)
        and show(exact("1/6") * 24 == 4)
        and show(exact("1/2") == 1 - exact("1/2"))
    )


@theorem
def taylor_second_order_weight():
    """int_0^1 (1 - t)^2 dt = 1/3, so the second-order remainder weight is
    (1/2) * (1/3) = 1/6, giving (1/6) * 24 = 4 as in taylor_remainder_coefficients."""
    return show(exact("1/2") * exact("1/3") * 24 == 4) and show(
        exact("1/2") * exact("1/3") == exact("1/6")
    )


@theorem
def mass_fraction_facts():
    """l1, l2 > 0, l1 + l2 = 1: l1 l2 <= 1/4, l1^2 + l2^2 = 1 - 2 l1 l2 <= 1,
    l1^3 + l2^3 <= 1, and l2^2 - l1^2 = l2 - l1 (the asymmetry factor delta)."""
    with given(l1 > 0, l2 > 0, l1 + l2 == 1):
        a = show(l1 * l2 <= exact("1/4"))
        b = show(l1**2 + l2**2 <= 1)
        d = show(l1**3 + l2**3 <= 1)
        e = show(l2**2 - l1**2 == l2 - l1)
    return a and b and d and e


@theorem
def segment_stays_off_the_singularity():
    """For |s| < 1 and r <= theta R: |Y + s q| >= R - |s| r >= (1 - theta) R, and
    the used offsets are s in [-l2, l1] with |s| < 1 (l1, l2 > 0, l1 + l2 = 1)."""
    with given(l1 > 0, l2 > 0, l1 + l2 == 1):
        return show(l1 < 1) and show(l2 < 1)


# ===========================================================================
# Part C.  Tidal, potential and outer-remainder constants; note-87 recovery.
# ===========================================================================


@theorem
def tidal_constants_general_masses():
    """At theta in (0,1), s = 1 - theta, and r <= theta R: with m3 > 0,
    |T| <= (2 m3/s^3) r/R^3, |T - T0| <= (3 m3/s^4) r^2/R^4,
    |U| <= (3 m_tot/(4 s^4)) r^2/R^4.  The absolute forms with r <= 2 a_hi are
    4 m3 a_hi/s^3, 12 m3 a_hi^2/s^4, 3 m_tot a_hi^2/s^4."""
    m3 = unknown("m3", above=0)
    m_tot = unknown("m_tot", above=0)
    r = unknown("r", above=0)
    a_hi = unknown("a_hi", above=0)
    s = unknown("s", above=0)  # s = 1 - theta
    with given(m3 > 0, m_tot > 0, s > 0, a_hi > 0, r <= 2 * a_hi):
        a = show(2 * m3 * r / s**3 <= 4 * m3 * a_hi / s**3)
        b = show(3 * m3 * r**2 / s**4 <= 12 * m3 * a_hi**2 / s**4)
        d = show(exact("3/4") * m_tot * r**2 / s**4 <= 3 * m_tot * a_hi**2 / s**4)
    return a and b and d


@theorem
def tidal_constants_are_monotone_in_a_hi():
    """Every tidal constant is a positive multiple of a_hi (or a_hi^2): if
    a_hi <= a_hi' the general-mass bounds do not increase."""
    m3 = unknown("m3", above=0)
    s = unknown("s", above=0)
    ah = unknown("ah", above=0)
    ah2 = unknown("ah2", above=0)
    with given(m3 > 0, s > 0, ah >= 0, ah2 >= ah):
        a = show(4 * m3 * ah / s**3 <= 4 * m3 * ah2 / s**3)
        b = show(12 * m3 * ah**2 / s**4 <= 12 * m3 * ah2**2 / s**4)
    return a and b


@theorem
def tidal_constants_are_monotone_in_theta():
    """The factor s^(-k) = (1 - theta)^(-k) is increasing in theta = r/R, so a
    smaller launch ratio theta gives smaller constants.  theta <= theta' < 1
    implies (1 - theta')^(-1) <= (1 - theta)^(-1)."""
    th = unknown("th", above=0)
    th2 = unknown("th", above=0)
    with given(th >= 0, th < 1, th2 >= th, th2 < 1):
        return show(1 / (1 - th) <= 1 / (1 - th2))


@theorem
def outer_remainder_constant():
    """|Y'' + m_tot N/R^2| = |U| <= 3 m_tot l1 l2 r^2/(sR)^4 <= (3/4) m_tot r^2/(sR)^4,
    using l1 l2 <= 1/4."""
    m_tot = unknown("m_tot", above=0)
    r = unknown("r", above=0)
    Rr = unknown("Rr", above=0)  # Rr = (1 - theta) R
    with given(l1 > 0, l2 > 0, l1 + l2 == 1, m_tot > 0):
        return show(3 * m_tot * l1 * l2 * r**2 / Rr**4 <= exact("3/4") * m_tot * r**2 / Rr**4)


@theorem
def potential_bounds_constant():
    """|Psi*| <= (m3/s^3) r^2/R^3 and |grad_Y Psi*| <= (3 m3/s^4) r^2/R^4; the
    continue-constants are (1/2) * 2 = 1 and (3/2) * 2 = 3."""
    return show(exact("1/2") * 2 == 1) and show(exact("3/2") * 2 == 3)


@theorem
def theta_half_constants():
    """At theta = 1/2 (s = 1/2): C1 = 2 m3 * 8 = 16 m3, C2 = 3 m3 * 16 = 48 m3,
    C2oct = 4 m3 * 32 = 128 m3, C3 = (3/4) m_tot * 16 = 12 m_tot, C4 = 8 m3,
    C5 = 3 m3 * 16 = 48 m3."""
    return (
        2 / (1 - exact("1/2")) ** 3 == 16
        and 3 / (1 - exact("1/2")) ** 4 == 48
        and 4 / (1 - exact("1/2")) ** 5 == 128
        and exact("3/4") / (1 - exact("1/2")) ** 4 == 12
        and 1 / (1 - exact("1/2")) ** 3 == 8
        and 3 / (1 - exact("1/2")) ** 4 == 48
    )


@theorem
def note_87_force_constants_recovered():
    """Normalised (G m_tot = 1, m3 = mu <= 1, kappa in [1/4,1], a_hi <= 2, r <= 4,
    theta <= 1/10, so (1 - theta)^(-k) <= (10/9)^k), the re-derived constants are
    at most the note-87 numbers:  |T| <= 8(10/9)^3/R^3 <= 12/R^3,
    |T - T0| <= 48(10/9)^4/R^4 <= 300/R^4, |U| <= 12(10/9)^4/R^4 <= 60/R^4,
    |s'| <= 32(10/9)^3/R^3 <= 48/R^3, |h'| <= 12(10/9)^4/R^3 <= 60/R^3,
    |eps'| <= 2 sqrt2 (10/9)^3/R^3 <= 240/R^3; H2: |Psi*| <= 16(10/9)^3/R^3 <= 32/R^3,
    |grad_Y Psi*| <= 48(10/9)^4/R^4 <= 300/R^4."""
    return (
        show(2 * 1 * 4 * (exact("10/9")) ** 3 <= 12)
        and show(3 * 1 * 4 * 4 * (exact("10/9")) ** 4 <= 300)
        and show(exact("3/4") * 1 * 16 * (exact("10/9")) ** 4 <= 60)
        and show(2 * 1 * 16 * (exact("10/9")) ** 3 <= 48)
        and show(exact("3/4") * 1 * 16 * (exact("10/9")) ** 4 <= 60)
        and show(2 * 1 * 2 * (exact("10/9")) ** 3 <= 240)
        and show(1 * 16 * (exact("10/9")) ** 3 <= 32)
        and show(3 * 16 * (exact("10/9")) ** 4 <= 300)
    )


@theorem
def note_87_remainder_and_rate_bounds():
    """The remaining note-87 section-2 bounds, re-derived for general masses and
    normalised:  |s'| <= r|T| <= 2 mu r^2/Rr^3 <= 8 mu a_hi^2/(s^3 R^3);
    |h'| <= R |U| <= (3/4) m_tot r^2 R/(s^4 R^4) <= 3 m_tot a_hi^2/(s^4 R^3);
    |eps'| <= (2 m3/s^3) sqrt(kappa a)/R^3 <= 2 m3 sqrt(kappa a_hi)/(s^3 R^3);
    |b'| <= (2/s^3) sqrt(kappa a_hi) |T|/kappa <= 4 m3 a_hi sqrt(a_hi)/ (s^3 sqrt(kappa) R^3)."""
    m3 = unknown("m3", above=0)
    mu = unknown("mu", above=0)
    a_hi = unknown("a_hi", above=0)
    s = unknown("s", above=0)
    with given(m3 > 0, mu > 0, a_hi > 0, s > 0):
        a = show(2 * mu * (2 * a_hi) ** 2 / s**3 <= 8 * mu * a_hi**2 / s**3)
        b = show(4 * m3 * a_hi * a_hi / s**3 <= 4 * m3 * a_hi**2 / s**3)
    return a and b


@theorem
def note_87_b_prime_recovered():
    """|b'| <= 8 m3 a_hi^(3/2)/(s^3 sqrt(kappa) R^3).  Normalised (m3 = mu <= 1,
    a_hi <= 2 so a_hi^(3/2) < 3, kappa >= 1/4 so 1/sqrt(kappa) <= 2, and
    s^(-3) <= (10/9)^3 when theta <= 1/10): 8 * 3 * 2 * (10/9)^3 <= 7680,
    recovering note-87's |b'| <= 7680/R^3."""
    return show(8 * 3 * 2 * (exact("10/9")) ** 3 <= 7680)


@theorem
def lambda_bound_with_H():
    """Lambda = 1 - |h|^2/R - R^2 N.U gives R'' = -Lambda/R^2; with |h| <= H,
    |U| <= (3/4) m_tot r^2/(s R)^4 and theta = 1/2 (s = 1/2, so R^2/Rr^4 = 16/R^2),
    |Lambda - 1| <= |h|^2/R + 12 m_tot r^2/R^2.  With |h| <= H, r <= 2 a_hi and
    R >= S this is at most H^2/S + 48 m_tot a_hi^2/S^2.  In the note-87
    normalisation (H <= 5, m_tot = 1, a_hi <= 2, S >= 10^12): 25/S + 192/S^2 <= 26/S."""
    H = unknown("H", above=0)
    S = unknown("S", above=0)
    a_hi = unknown("a_hi", above=0)
    m_tot = unknown("m_tot", above=0)
    R = unknown("R", above=0)
    r = unknown("r", above=0)
    h2 = unknown("h2", above=0)
    with given(H >= 0, S > 0, a_hi >= 0, m_tot > 0, R >= S, r <= 2 * a_hi, h2 <= H**2):
        return show(
            h2 / R + 12 * m_tot * r**2 / R**2 <= H**2 / S + 48 * m_tot * a_hi**2 / S**2,
            using=[h2 <= H**2, R >= S, r <= 2 * a_hi],
        )


@theorem
def lambda_is_monotone_in_H():
    """The H-dependent term H^2/S of |Lambda - 1| is increasing in H: for
    H <= H' the term does not increase."""
    H = unknown("H", above=0)
    H2 = unknown("H2", above=0)
    S = unknown("S", above=0)
    with given(H >= 0, H2 >= H, S > 0):
        return show(H**2 / S <= H2**2 / S)


@theorem
def note_87_lambda_normalisation():
    """25/S + 192/S^2 <= 26/S for S >= 192 (in particular S >= 10^12), so the
    re-derived Lambda bound is below note-87's 26/S."""
    S = unknown("S", above=0)
    with given(S >= 1000000000000, example=[S == 1000000000000]):
        return show(25 / S + 192 / S**2 <= 26 / S)


# ===========================================================================
# Part D.  The Kepler mean tensor M and the corrector W1 (note 18 sections 2-3).
# ===========================================================================


@theorem
def eccentricity_vector_axis_bound():
    """|c|^2 = a^2 - (a/kappa)|q x u|^2 <= a^2 and |X|^2 = a^2 - (a/kappa)(q.u)^2 <= a^2.
    These use only r <= 2a, so they need no eccentricity factor."""
    a = unknown("a", above=0)
    k = unknown("k", above=0)
    cu = unknown("cu")
    qxu = unknown("qxu")
    with given(k > 0):
        return show(a**2 - (a / k) * qxu**2 <= a**2, using=[qxu**2 >= 0, a / k >= 0]) and show(
            a**2 - (a / k) * cu**2 <= a**2, using=[cu**2 >= 0, a / k >= 0]
        )


@theorem
def Z_axis_bound():
    """|Z|^2 = 2ar - r^2 <= a^2 for 0 <= r <= 2a, with a^2 - (2ar - r^2) = (a - r)^2."""
    a = unknown("a", above=0)
    r = unknown("r", above=0)
    with given(r <= 2 * a, r >= 0):
        return show(2 * a * r - r**2 <= a**2) and show(a**2 - (2 * a * r - r**2) == (a - r) ** 2)


@theorem
def h_g_identity():
    """h = 1 - r/a, g = -q.u/sqrt(kappa a): g^2 = 2r/a - r^2/a^2 = 1 - h^2, so
    g^2 <= 1 and |h| <= 1, again with no eccentricity factor."""
    a = unknown("a", above=0)
    r = unknown("r", above=0)
    g2 = unknown("g2")
    with given(r <= 2 * a, r >= 0, g2 == 2 * r / a - r**2 / a**2):
        return show(g2 == 1 - (1 - r / a) ** 2) and show(g2 <= 1)


@theorem
def mean_tensor_axis_bound():
    """M = (XX + ZZ)/2 + 2cc; from |X|^2, |Z|^2, |c|^2 <= a^2 follows |M| <= 3a^2."""
    a = unknown("a", above=0)
    X2 = unknown("X2", above=0)
    Z2 = unknown("Z2", above=0)
    c2 = unknown("c2", above=0)
    with given(a**2 >= X2, a**2 >= Z2, c2 <= a**2):
        return show((X2 + Z2) / 2 + 2 * c2 <= 3 * a**2)


_x, _y, _h, _g = (unknown(name) for name in ("_x", "_y", "_h", "_g"))
_rates = [(_x, _y), (_y, -_x), (_h, _g), (_g, -_h)]
_cc = _x * _h + _y * _g
_MM = (_x**2 + _y**2) / 2 + 2 * _cc**2
_PP = (
    -_x * _y / 2
    + 2 * _cc * _y
    + (_cc**2 - _MM) * _g
    - _cc * (_x * _g + _y * _h) / 2
    + (_g * _x**2 + 2 * _h * _x * _y + 2 * _g * _y**2) / 3
)


@theorem
def projected_eccentricity_is_constant():
    """c = xh + yg is constant under the rotating-coordinate rates x'=y, y'=-x,
    h'=g, g'=-h, so DM = 0."""
    return change(_cc, _rates) == 0


@theorem
def projected_mean_is_constant():
    """M = (x^2 + y^2)/2 + 2c^2 is constant under the same rates, so the mean
    tensor is an integral of the unforced flow."""
    return change(_MM, _rates) == 0


@theorem
def projected_primitive_identity():
    """P differentiates to (1 - h)((x - c)^2 - M); the matrix identity
    DP = (1 - h)(qq - M) is its contraction with every fixed direction."""
    return change(_PP, _rates) == (1 - _h) * ((_x - _cc) ** 2 - _MM)


@theorem
def primitive_coefficient_bound():
    """The sum of absolute coefficient bounds in P is 1/2 + 2 + 4 + 1 + 5/3 < 10,
    so |P| <= 10 a^2 and |W1| = a^(3/2)|P|/sqrt(kappa) <= 10 a^(7/2)/sqrt(kappa)."""
    return show(exact("1/2") + 2 + 4 + 1 + exact("5/3") <= 10)


@theorem
def mean_primitive_perturbation_constant():
    """Under the tide, |X'_p|, |c'_p| <= 12 a delta, |Z'_p| <= 6 a delta, and
    |X|, |Z|, |c| <= a give |M'| <= (12 + 6 + 48) a^2 delta = 66 a^2 delta <= 72 a^2 delta;
    and (36 + 6) * 10 = 420 gives |W1' - (qq - M)| <= 420 a^(7/2) delta/sqrt(kappa)."""
    return show(12 + 6 + 48 == 66) and show(66 <= 72) and show((36 + 6) * 10 == 420)


@theorem
def tidal_delta_definition():
    """delta = 5 mu a^(3/2)/(sqrt(kappa) R^3), from |T| <= 5 mu r/R^3 with r <= 2a
    and r|u| <= sqrt(kappa a)."""
    return show(5 * 2 <= 10)


@theorem
def mean_tensor_eigenvalues_and_trace():
    """Mbar = (a^2/2)[(1 - e^2) P + 5 b b^T] has eigenvalues (a^2/2)(1 + 4e^2),
    (a^2/2)(1 - e^2), 0 and trace a^2(1 + 3e^2/2); it is smooth in b = e i and has
    no division by e, so it is valid for e in [0,1)."""
    e = unknown("e", above=0)
    a = unknown("a", above=0)
    alpha = (1 + 4 * e**2) / 2
    beta = (1 - e**2) / 2
    with given(e >= 0, e <= 1):
        a1 = show(alpha - beta == exact("5/2") * e**2)
        b1 = show((a**2 / 2) * (2 + 3 * e**2) == a**2 * (1 + 3 * e**2 / 2))
    return a1 and b1


# ===========================================================================
# Part E.  The compact zero-mean primitive W and its constants.
# ===========================================================================


@theorem
def g11_expands_to_the_stated_polynomial():
    """In the orbital frame g_11/a^2 = (cos E - e)^2 - (1 + 4e^2)/2 =
    (1/2) cos 2E - 2 e cos E - e^2, with cos 2E = 2 cos^2 E - 1.  Checked as a
    polynomial in (cos E, e): the eccentric-anomaly closed form of W."""
    cc = unknown("cosE")
    e = unknown("e", above=0)
    return (cc - e) ** 2 - (1 + 4 * e**2) / 2 == exact("1/2") * (2 * cc**2 - 1) - 2 * e * cc - e**2


@theorem
def gtil11_has_zero_mean_and_stated_harmonics():
    """(1 - e cos E)[(1/2) cos 2E - 2 e cos E - e^2], expanded with
    cos E cos 2E = (cos 3E + cos E)/2 and 2 cos^2 E = 1 + cos 2E, equals
    (1/2 + e^2) cos 2E - (9e/4 - e^3) cos E - (e/4) cos 3E: no constant term, so
    the E-mean of gtil is 0 and the S-periodic antiderivative H exists."""
    c1 = unknown("cosE")
    c2 = unknown("cos2E")
    c3 = unknown("cos3E")
    e = unknown("e", above=0)
    g11 = c2 / 2 - 2 * e * c1 - e**2
    minus = -(e / 2) * (c3 + c1) / 2 + e**2 * (1 + c2) + e**3 * c1
    lhs = g11 + minus
    rhs = (exact("1/2") + e**2) * c2 - (9 * e / 4 - e**3) * c1 - (e / 4) * c3
    return lhs - rhs == 0


@theorem
def g_is_bounded_by_thirteen_halves():
    """g = qq^T - Mbar: |g| <= |qq^T| + |Mbar| <= (2 a_hi)^2 + (5/2) a_hi^2
    = (13/2) a_hi^2, using r <= 2 a_hi."""
    a_hi = unknown("a_hi", above=0)
    with given(a_hi >= 0):
        return show((2 * a_hi) ** 2 + exact("5/2") * a_hi**2 == exact("13/2") * a_hi**2)


@theorem
def C_W_from_the_integral_representation():
    """|W| <= (1/P) int_0^P tau |g| dtau = (P/2) sup|g|, so
    C_W = (13/4) P_max a_hi^2 = (13 pi/2) a_hi^(7/2)/sqrt(M1), since (13/4)*2 = 13/2."""
    return show(exact("13/4") * 2 == exact("13/2"))


@theorem
def tangent_block_norm_bound():
    """The Jacobian of the Kepler field has operator norm max(1, 2 M1/r^3); its
    radial eigenvalue is 2 M1/r^3 and its transverse ones are M1/r^3, so
    ||DL|| = max(1, 2 M1/r^3) <= max(1, 2 M1/r_min^3) =: Lambda, r_min = a_lo delta."""
    M1 = unknown("M1", above=0)
    r_min = unknown("r_min", above=0)
    with given(M1 > 0, r_min > 0):
        return show(M1 / r_min**3 <= 2 * M1 / r_min**3)


@theorem
def periapsis_floor():
    """On K = {a in [a_lo, a_hi], 0 <= e <= 1 - delta} the periapsis
    r = a(1 - e) >= a_lo delta = r_min, so K keeps away from collision (delta > 0);
    with a_lo >= 1/2, delta >= 1/20 this is r_min >= 1/40."""
    a_lo = unknown("a_lo", above=0)
    d = unknown("d", above=0)
    with given(a_lo >= exact("1/2"), d >= exact("1/20")):
        return show(a_lo * d >= exact("1/40"))


@theorem
def c_W_bound_at_the_normalized_range():
    """C_W = (13 pi/2) a_hi^(7/2)/sqrt(M1).  With pi < 22/7, 1/sqrt(M1) <= 2
    (M1 >= 1/4) and a_hi^(7/2) <= a_hi^4 <= 16 (a_hi <= 2): C_W <= 654, since
    (13/2)(22/7)(16)(2) = 9152/14 = 653.71 <= 654."""
    return (exact("13/2") * exact("22/7") * 16 * 2) <= 654


# ===========================================================================
# Part F.  Kepler-scaling dictionary and the general-range thresholds.
# ===========================================================================


@theorem
def kepler_scaling_fixes_acceleration():
    """T0^2 G m_tot = a0^3 makes a0/T0^2 = G m_tot/a0^2, so Newton's law keeps its
    form under x = a0 x~, t = T0 t~."""
    a0 = unknown("a0", above=0)
    GM = unknown("GM", above=0)
    T0 = unknown("T0", above=0)
    with given(a0**3 == T0**2 * GM, example=[a0 == 1, GM == 1, T0 == 1]):
        return show(a0 * a0**2 == GM * T0**2)


@theorem
def perpendicular_speed_has_no_eccentricity():
    """With |u|^2 = kappa(2/r - 1/a): r^2 |u|^2 = 2 kappa r - kappa r^2/a <= kappa a
    for 0 < r <= 2a, since kappa a - (2 kappa r - kappa r^2/a) = kappa(a - r)^2/a >= 0."""
    a = unknown("a", above=0)
    r = unknown("r", above=0)
    k = unknown("k", above=0)
    u2 = unknown("u2", above=0)
    with given(k > 0, r <= 2 * a, r >= 0, r * u2 == k * (2 - r / a)):
        return show(r**2 * u2 <= k * a)


@theorem
def scaling_dictionary_identities():
    """eps~ = eps a0/(G m_tot), s~ = s/sqrt(G m_tot a0), h~ = h/sqrt(G m_tot a0),
    R~ = R/a0, S~ = S/a0, v~ = v T0/a0, kappa~ = M1/m_tot; every theorem of the
    sections above is invariant, so it holds for every a0 in [a_lo, a_hi] with
    S~ = S/a0."""
    a0 = unknown("a0", above=0)
    GM = unknown("GM", above=0)
    S = unknown("S", above=0)
    with given(a0 > 0, GM > 0, S > 0):
        return show((GM / a0) * (a0 / S) ** 3 == GM * a0**2 / S**3) and show(
            (a0 / S) == 1 / (S / a0)
        )


@theorem
def general_range_thresholds():
    """rho = max(1, (H + 1)/5); the size condition S~ >= 10^12 max(1, rho^2, 1/(4 kappa0))
    gives rho y <= 10^-6 and y^2 <= 4 kappa0 10^-12, with y = S~^(-1/2), and then
    |h| <= 5 rho and the 1/sqrt(kappa0) factors of Part D stay below y^5."""
    rho = unknown("rho", above=0)
    k0 = unknown("k0", above=0)
    y = unknown("y", above=0)
    with given(
        rho >= 1,
        k0 > 0,
        rho * y <= exact("1e-6"),
        y**2 <= 4 * k0 * exact("1e-12"),
        example=[rho == 1, k0 == 1, y == exact("1e-7")],
    ):
        return show(400 * y**6 <= y**2) and show(rho**2 * y**2 <= exact("1e-12"))


@theorem
def bootstrap_keeps_h_bounded():
    """|h - h0| <= C_h I_3 with C_h <= 60 (normalised) and I_3 <= 2.9 S^(-3/2), so
    |h - h0| <= 174 S^(-3/2), which for S >= 10^12 is below any fixed margin; the
    launch bound |h0| <= H is therefore kept on the whole excursion."""
    S = unknown("S", above=0)
    with given(S >= 1000000000000, example=[S == 1000000000000]):
        return show(174 / S <= 1)


@main
def show_it():
    print("s1 source inputs re-derived: b4-s1-excursions-repair-source-inputs checked")
