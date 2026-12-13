"""Scalar and order checks for lemma h4-k3-twist-physical-shift-sharpness.

See h4-k3-twist-physical-shift-sharpness.md.  The program checks the exact algebra of the
physical-chart shift, the quadrupole means (re-derived here, not quoted), the (1+x)^(3/2)
squeeze, the comparability of x with p^4/d, the attained coefficient, the band geometry and
the monotonicity / conjugation bookkeeping.  It proves no dynamics and uses no float.

Joins made only by reading (named sorries below):
  U-A    weighted normal form: U = xi^3 u + O(p^12 xi^3), u C^8-bounded on a fixed domain, the
         source of "no averaging operation sends xi^3 to a negative power of xi".  Read from
         note 185 (1) / note 52 through the r3-k3 leaves.
  CHG    note 185 section 2: the changes of N, zeta, xi between the physical and transformed
         charts are O(p^7 xi^4), O(p^7 xi^4), O(p^7 xi^5), with derivatives.
  N185-3 note 185 section 3: the slow field in the psi clock is C^8-bounded through W = 0, the
         q0, phi and d psi/d chi parts of size p^4.  Read.
  N185-4 note 185 (4): W = W0 (1 + p^4 W0^2 k), k C^8-bounded.  Read.
Named sorries listed by --sorries: U-A, CHG, N185-3, N185-4.
"""

from chemlean import *


# ---------------------------------------------------------------------------
# 1. The Legendre expansion of Psi (re-derived, not quoted)
# ---------------------------------------------------------------------------


@theorem
def the_dipole_cancels_and_the_quadrupole_coefficient_is_nu():
    """Psi = lambda [alpha/|Y + beta q| + beta/|Y - alpha q| - 1/R].  With
    1/|Y + s q| = iR - s n iR^2 + s^2 P iR^3 + s^3 Oc iR^4 + ... (n = N.q, P = r^2 P2,
    Oc = r^3 P3, iR = 1/R) and alpha + beta = 1, the monopole and dipole cancel, the
    quadrupole coefficient is alpha beta = nu, and the octupole one is alpha beta (beta - alpha).
    So Psi = gamma r^2 P2/R^3 + gamma (beta - alpha) r^3 P3/R^4 + ... with lambda nu = gamma."""
    a, b, iR, n, P, Oc = (unknown(v) for v in ("a", "b", "iR", "n", "P", "Oc"))
    with given(
        a + b == 1,
        example=[a == exact("1/2"), b == exact("1/2"), iR == 1, n == 0, P == 0, Oc == 0],
    ):
        s1, s2 = b, -a
        sum_ = a * (iR - s1 * n * iR**2 + s1**2 * P * iR**3 + s1**3 * Oc * iR**4) + b * (
            iR - s2 * n * iR**2 + s2**2 * P * iR**3 + s2**3 * Oc * iR**4
        )
        return show(sum_ - iR == a * b * P * iR**3 + a * b * (b - a) * Oc * iR**4)


# ---------------------------------------------------------------------------
# 2. The circular quadrupole mean (re-derived from the elementary circle moments)
# ---------------------------------------------------------------------------


@theorem
def the_circular_quadrupole_mean_from_the_circle_moments():
    """q = a (cos L e1 + sin L e2) with (e1, e2, k) orthonormal, N unit.  Then
    q.N = a (cos L (e1.N) + sin L (e2.N)) and, with the circle moments
    <cos^2> = <sin^2> = 1/2, <sin cos> = 0, and (e1.N)^2 + (e2.N)^2 = 1 - (k.N)^2,
    <(q.N)^2> = (a^2/2) ((e1.N)^2 + (e2.N)^2) = (a^2/2) (1 - (k.N)^2).
    c2, s2, cs stand for the three circle moments; M for the mean of (q.N)^2; n1, n2, n3
    for the three components of N in the (e1, e2, k) frame."""
    a, n1, n2, n3, c2, s2, cs, M = (
        unknown(v) for v in ("a", "n1", "n2", "n3", "c2", "s2", "cs", "M")
    )
    with given(
        n1 * n1 + n2 * n2 + n3 * n3 == 1,
        c2 == exact("1/2"),
        s2 == exact("1/2"),
        cs == 0,
        M == a * a * (c2 * n1 * n1 + 2 * cs * n1 * n2 + s2 * n2 * n2),
        example=[
            a == 1,
            n1 == 1,
            n2 == 0,
            n3 == 0,
            c2 == exact("1/2"),
            s2 == exact("1/2"),
            cs == 0,
            M == exact("1/2"),
        ],
    ):
        return show(M == a * a / 2 * (n1 * n1 + n2 * n2))


@theorem
def the_circular_mean_of_the_quadrupole_legendre():
    """With P2(x) = (3 x^2 - 1)/2 and <(q.N)^2> = (a^2/2)(n1^2 + n2^2), n1^2 + n2^2 + n3^2 = 1:
    <r^2 P2(N.q/r)> = (3/2) <(q.N)^2> - a^2/2 = (a^2/4)(1 - 3 n3^2)."""
    a2, n1, n2, n3, m = (unknown(v) for v in ("a2", "n1", "n2", "n3", "m"))
    with given(
        n1 * n1 + n2 * n2 + n3 * n3 == 1,
        m == a2 / 2 * (n1 * n1 + n2 * n2),
        example=[n1 == 1, n2 == 0, n3 == 0, a2 == 1, m == exact("1/2")],
    ):
        return show(exact("3/2") * m - a2 / 2 == a2 / 4 * (1 - 3 * n3 * n3))


@theorem
def the_eccentric_correction_is_even_in_b_hence_order_p4():
    """The eccentric correction to <r^2 P2(N.q/r)> is even in the inner eccentricity vector b.
    A half turn of the inner plane sends q -> -q and b -> -b while q q is fixed, so the linear
    term in b vanishes; the correction is O(|b|^2).  With |b| = O(p^2) (note 183) it is O(p^4).
    Scalar content: a correction C(b) = c1 b + c2 b^2 with C even has c1 = 0, so C = c2 b^2."""
    b, c1, c2, C, Cm = (unknown(v) for v in ("b", "c1", "c2", "C", "Cm"))
    with given(
        b != 0,
        C == c1 * b + c2 * b * b,
        Cm == c1 * (-b) + c2 * (-b) * (-b),
        C == Cm,
        example=[b == 2, c2 == 1, C == 4, Cm == 4, c1 == 0],
    ):
        return show(c1 * b == 0) and show(c1 == 0) and show(C == c2 * b * b)


@theorem
def at_the_section_minus_the_mean_quadrupole_is_gamma_a2_two_minus_three_c2_over_four():
    """At the section x = cos theta = +-1 (theta = 0 or pi), k.N = ell x with ell^2 = 1 - c^2
    (note 183 section 2).  So U_lead = -<Psi>_quad = gamma a^2 (3 (k.N)^2 - 1)/4 iR^3
    = gamma a^2 (2 - 3 c^2)/4 iR^3."""
    g, a2, ell, x, c, iR = (unknown(v) for v in ("g", "a2", "ell", "x", "c", "iR"))
    with given(
        x * x == 1,
        ell * ell == 1 - c * c,
        example=[x == 1, ell == 1, c == 0, g == 1, a2 == 1, iR == 1],
    ):
        return show(
            -g * a2 / 4 * (1 - 3 * (ell * x) ** 2) * iR**3 == g * a2 * (2 - 3 * c * c) / 4 * iR**3
        )


@theorem
def theta_leading_term_is_gamma_a2_two_minus_three_c2_w_cubed_over_four_q0_cubed():
    """iR = p^2 xi = p^2 W/q0.  U_lead = g a2 (2 - 3 c^2)/4 p^6 W^3/q0^3 =: p^6 Th, so
    Th = g a2 (2 - 3 c^2) W^3/(4 q0^3).  Written division-free: with U = p^6 Th and
    4 q0^3 Th = g a2 (2 - 3 c^2) W^3, the identity 4 q0^3 U = g a2 (2 - 3 c^2) W^3 p^6 holds."""
    g, a2, c, p2, W, q0, Th, U = (unknown(v) for v in ("g", "a2", "c", "p2", "W", "q0", "Th", "U"))
    with given(
        q0 > 0,
        p2 > 0,
        U == p2**3 * Th,
        4 * q0**3 * Th == g * a2 * (2 - 3 * c * c) * W**3,
        example=[
            g == 1,
            a2 == 1,
            c == 0,
            p2 == 1,
            W == 1,
            q0 == 1,
            Th == exact("1/2"),
            U == exact("1/2"),
        ],
    ):
        return show(4 * q0**3 * U == g * a2 * (2 - 3 * c * c) * W**3 * p2**3)


# ---------------------------------------------------------------------------
# 3. The exact shift identity and the positivity of Theta
# ---------------------------------------------------------------------------


@theorem
def the_chart_shift_is_exactly_the_mean_quadrupole_plus_the_outer_change():
    """Exact identity.  p^2 D = -1/(2 I^2) - E (definition of D, note 185 section 1),
    E = -1/(2 I^2) + rho B + U + F (note 185 (1), transformed chart), p^2 D_B = -rho B_phys
    (definition).  Then p^2 (D_B - D) = U + F + rho (B - B_phys)."""
    E, k, rB, rBp, U, F, p2, D, DB = (
        unknown(v) for v in ("E", "k", "rB", "rBp", "U", "F", "p2", "D", "DB")
    )
    with given(
        p2 > 0,
        p2 * D == -k - E,
        E == -k + rB + U + F,
        p2 * DB == -rBp,
        example=[p2 == 1, D == 0, DB == 0, E == 0, k == 0, rB == 0, U == 0, F == 0, rBp == 0],
    ):
        return show(p2 * (DB - D) == U + F + (rB - rBp))


@theorem
def theta_is_bounded_below_near_periapsis():
    """Near periapsis cos psi >= 0, 0 <= e <= 1, so W = 1 + e cos psi >= 1.  With c^2 <= 1/3
    (c = O(p)), a2 > 0, g > 0, q0 > 0:  4 q0^3 Th = g a2 (2 - 3 c^2) W^3 >= g a2.  So
    Th >= g a2/(4 q0^3) =: theta_m > 0, at both periapsis sections (theta = 0 and theta = pi)."""
    e, cp, W, g, a2, c, q0, Th = (unknown(v) for v in ("e", "cp", "W", "g", "a2", "c", "q0", "Th"))
    with given(
        e >= 0,
        e <= 1,
        cp >= 0,
        cp <= 1,
        W == 1 + e * cp,
        g > 0,
        a2 > 0,
        q0 > 0,
        3 * c * c <= 1,
        4 * q0**3 * Th == g * a2 * (2 - 3 * c * c) * W**3,
        example=[e == 0, cp == 0, W == 1, g == 1, a2 == 1, c == 0, q0 == 1, Th == exact("1/2")],
    ):
        return (
            show(W >= 1)
            and show(W**3 >= 1)
            and show(2 - 3 * c * c >= 1)
            and show(4 * q0**3 * Th >= g * a2)
        )


# ---------------------------------------------------------------------------
# 4. The exact twist factor (1 + x)^(3/2), the comparability of x with p^4/d, the coefficient
# ---------------------------------------------------------------------------


@theorem
def the_ratio_of_the_twists_is_squeezed_by_three_halves_x():
    """x = p^4 Th/D >= 0, R = (D_B/D)^(3/2) = (1 + x)^(3/2).  Squared:
    (1 + 3x/2)^2 <= (1 + x)^3 <= (1 + 3x/2 + 3x^2/8)^2 for x >= 0."""
    x = unknown("x")
    with given(x >= 0):
        lo = 1 + exact("3/2") * x
        hi = 1 + exact("3/2") * x + exact("3/8") * x**2
        return show(lo**2 <= (1 + x) ** 3) and show((1 + x) ** 3 <= hi**2)


@theorem
def the_exact_twist_factor_equals_one_plus_x_to_the_three_halves():
    """D_B = D + p^4 Th, x = p^4 Th/D, so D_B/D = 1 + x exactly.  The twist is
    P(D_B) (D_B/D)^(3/2) = P(D_B)(1 + x)^(3/2), and P(D) = P(D_B)(D_B/D)^(3/2)."""
    D, p4, Th, x = (unknown(v) for v in ("D", "p4", "Th", "x"))
    with given(
        D > 0,
        x * D == p4 * Th,
        example=[D == 1, p4 == 6, Th == exact("1/3"), x == 2],
    ):
        return show(D + p4 * Th == D * (1 + x))


@theorem
def the_physical_shift_x_is_comparable_to_p4_over_d():
    """D = d g with g in [g_, g_+] (g_ > 0) and Th in [th_m, th_M].  With x = p^4 Th/D:
    p^4 th_m/(d g_+) <= x <= p^4 th_M/(d g_).  So x is comparable to p^4/d from above and
    below, with constants c1 = th_m/g_+ and c2 = th_M/g_ free of p and d."""
    p4, d, g, gp, gm, th, thm, thM, x = (
        unknown(v) for v in ("p4", "d", "g", "gp", "gm", "th", "thm", "thM", "x")
    )
    with given(
        p4 > 0,
        d > 0,
        gp > 0,
        gm > 0,
        thm > 0,
        g >= gm,
        g <= gp,
        th >= thm,
        th <= thM,
        x * d * g == p4 * th,
        example=[
            p4 == 1,
            d == 1,
            g == 1,
            gp == 1,
            gm == 1,
            th == exact("1/2"),
            thm == exact("1/4"),
            thM == exact("1/2"),
            x == exact("1/2"),
        ],
    ):
        return show(x * d * gp >= p4 * thm) and show(x * d * gm <= p4 * thM)


@theorem
def x_equals_nu_a2_two_minus_three_c2_p4_w_cubed_over_two_q0_squared_one_minus_e0_squared():
    """1 - e0^2 = 2 q0 D/(rho K) (note 185 (3), U omitted).  With 4 q0^3 Th = g a2 (2-3c^2) W^3
    and rho K nu = g:  x = p^4 Th/D = nu a2 (2 - 3 c^2) p^4 W^3/(2 q0^2 (1 - e0^2)).
    Shown as the cleared cross-identity 2 q0^2 u2 x D rK = nu a2 (2 - 3 c^2) p^4 W^3 D rK."""
    g, a2, cc, W, q0, Th, rK, nu, u2, D, p4, x = (
        unknown(v) for v in ("g", "a2", "cc", "W", "q0", "Th", "rK", "nu", "u2", "D", "p4", "x")
    )
    with given(
        q0 > 0,
        rK > 0,
        rK * nu == g,
        u2 * rK == 2 * q0 * D,
        x * D == p4 * Th,
        4 * q0**3 * Th == g * a2 * (2 - 3 * cc * cc) * W**3,
        example=[
            g == 1,
            a2 == 1,
            cc == 0,
            W == 1,
            q0 == 1,
            Th == exact("1/2"),
            rK == 1,
            nu == 1,
            u2 == 1,
            D == exact("1/2"),
            p4 == 1,
            x == 1,
        ],
    ):
        return show(2 * q0**2 * u2 * x * D * rK == nu * a2 * (2 - 3 * cc * cc) * p4 * W**3 * D * rK)


@theorem
def the_attained_coefficient_is_the_derivative_of_the_secular_period():
    """Cross-check with scaled-secular E1: the leading relative term (3/2) x, at a2 = 1, c = 0,
    q0 = 1, is (3/2) nu p^4 W0^3 u^-2 (u^2 = 1 - e^2).  Multiplying by J_2 = 2 pi u^-3 gives
    3 pi nu p^4 W0^3 u^-5 (term A of E1).  Scalar part: (3/2) W0^3 w^2 * 2 w^3 = 3 W0^3 w^5,
    w = 1/u."""
    w, u, W0 = (unknown(v) for v in ("w", "u", "W0"))
    with given(u > 0, w * u == 1, example=[u == 1, w == 1, W0 == 1]):
        return show(exact("3/2") * W0**3 * w**2 * 2 * w**3 == 3 * W0**3 * w**5)


# ---------------------------------------------------------------------------
# 5. Band geometry: nesting, disjointness, monotonicity, conjugation
# ---------------------------------------------------------------------------


@theorem
def the_chart_shift_in_t_is_comparable_to_the_shift_in_d():
    """D' in [1/2, 2] on the band and D' (t_B' - t) = D_B - D = p^4 Th >= 0 (mean value
    theorem).  Then 0 <= t_B' - t <= 2 p^4 Th."""
    Dp, tb, t, S = (unknown(v) for v in ("Dp", "tb", "t", "S"))
    with given(
        Dp >= exact("1/2"),
        Dp <= 2,
        S >= 0,
        Dp * (tb - t) == S,
        example=[Dp == 1, tb == 0, t == 0, S == 0],
    ):
        return show(tb - t <= 2 * S) and show(tb - t >= 0)


@theorem
def the_two_bands_nest_when_the_shift_is_at_most_half_d():
    """With t <= t_B <= t + 2S and 4S <= d:  d <= t_B <= 6d gives d/2 <= t <= 6d, and
    d <= t <= 6d gives d <= t_B <= 13d/2.  (Band nesting when 4 p^4 Th_max <= d.)"""
    t, tb, S, d = (unknown(v) for v in ("t", "tb", "S", "d"))
    with given(
        d > 0,
        S >= 0,
        t <= tb,
        tb <= t + 2 * S,
        4 * S <= d,
        example=[d == 1, S == 0, t == 1, tb == 1],
    ):
        with given(d <= tb, tb <= 6 * d):
            first = show(t >= d / 2) and show(t <= 6 * d)
        with given(d <= t, t <= 6 * d):
            second = show(tb >= d) and show(2 * tb <= 13 * d)
        return first and second


@theorem
def below_the_floor_the_physical_band_has_negative_centred_t():
    """S-SPLIT: t_B = t + p^4 Th + p^7 Th1, with Th >= th_m > 0 and |Th1| <= M.  If
    t_B <= 6d and 6d + M p^7 < p^4 th_m then t = t_B - p^4 Th - p^7 Th1 < 0.  So below the
    floor d < p^4 th_m/12 the physical band lies at centred t < 0, disjoint from t > 0."""
    tb, t, p4, Th, p7, Th1, d, M, thm = (
        unknown(v) for v in ("tb", "t", "p4", "Th", "p7", "Th1", "d", "M", "thm")
    )
    with given(
        p4 > 0,
        p7 >= 0,
        thm > 0,
        Th >= thm,
        Th1 >= -M,
        Th1 <= M,
        tb <= 6 * d,
        6 * d + M * p7 < p4 * thm,
        t == tb - p4 * Th - p7 * Th1,
        example=[
            tb == 6,
            t == -94,
            p4 == 1,
            Th == 100,
            p7 == exact("1/100"),
            Th1 == 0,
            d == 1,
            M == 0,
            thm == 100,
        ],
    ):
        return show(t < 0)


@theorem
def the_floor_condition_holds_for_d_below_a_fixed_multiple_of_p4():
    """6d + M p^7 < p^4 th_m holds for every d < p^4 th_m/12 once M p^3 <= th_m/2.
    Write q = M p^3; then M p^7 = p^4 q and, with 6d < p^4 th_m/2 and q <= th_m/2,
    6d + p^4 q < p^4 th_m."""
    p4, d, q, thm = (unknown(v) for v in ("p4", "d", "q", "thm"))
    with given(
        p4 > 0,
        thm > 0,
        12 * d < p4 * thm,
        q <= thm / 2,
        example=[p4 == 1, d == 0, q == 0, thm == 1],
    ):
        return show(6 * d + p4 * q < p4 * thm)


@theorem
def the_slope_perturbation_has_no_one_over_d():
    """S-SPLIT: t_B = t + p^4 Th(t, z) + p^7 Th1(lambda, t, z) with |d_t Th| <= M,
    |d_t Th1| <= M.  Then d s_B/d s = 1 + p^4 Th_t(ds, z) + p^7 Th1_t, and with 4 M p^4 <= 1
    it lies in [1/2, 3/2] whatever d is.  No 1/d is formed."""
    p4, p7, M, sl = (unknown(v) for v in ("p4", "p7", "M", "sl"))
    with given(
        p4 > 0,
        M > 0,
        p7 >= 0,
        p7 <= p4,
        4 * M * p4 <= 1,
        sl == 1 + p4 * M + p7 * M,
        example=[p4 == exact("1/4"), p7 == exact("1/16"), M == 1, sl == exact("21/16")],
    ):
        return show(sl <= exact("3/2")) and show(sl >= exact("1/2"))


@theorem
def the_inverse_slope_is_within_four_m_q_of_one():
    """Conjugation by Phi = translation in t fixes (lambda, z).  At fixed (lambda, z) the
    new slope is g_s = 1/(1 + x) with |x| <= 2M p^4 <= 1/2.  Then |g_s - 1| <= 4 M p^4: the
    fixed-z twist changes by a relative O(p^4), with no 1/d."""
    x, M, p4 = (unknown(v) for v in ("x", "M", "p4"))
    with given(
        M > 0,
        p4 > 0,
        x >= -2 * M * p4,
        x <= 2 * M * p4,
        2 * M * p4 <= exact("1/2"),
        example=[x == 0, M == 1, p4 == exact("1/8")],
    ):
        return show(1 / (1 + x) - 1 <= 4 * M * p4) and show(1 - 1 / (1 + x) <= 4 * M * p4)


# ---------------------------------------------------------------------------
# 6. The pivot: no operation manufactures a negative power of xi
# ---------------------------------------------------------------------------


@theorem
def the_weighted_operations_do_not_lower_the_xi_power():
    """Weighted normal form (U-A): U = xi^3 u with u C^8-bounded.  On the frozen band the
    operations of the shift act on xi powers as: division by rho K p^2 (definition of D) leaves
    the power unchanged; the inner mean of the quadrupole keeps xi^3; division by D = d g with
    g bounded above and below gives xi^3/d; the power (1+x)^(3/2) is a function of x alone.
    None introduces xi^-1.  Scalar content: the xi^3 factor extracts cleanly, s/xi^3 = u, and
    dividing by D = d g leaves a denominator d alone, D (s/D) = xi^3 u."""
    xi, u, s, d, g, D = (unknown(v) for v in ("xi", "u", "s", "d", "g", "D"))
    with given(
        xi != 0,
        d > 0,
        g > 0,
        s == xi**3 * u,
        D == d * g,
        example=[xi == 2, u == 1, s == 8, d == 1, g == 1, D == 1],
    ):
        return show(s / xi**3 == u) and show(D * s == xi**3 * u * D)


@theorem
def a_negative_xi_power_would_flip_the_split():
    """Negative control.  If U carried a xi^-1 factor, U/p^6 = xi^-1 u/p^6 would be of size
    1/W ~ 1/d, so Th = Th_lead + O(1/d) and the physical shift x = p^4 Th/D would be
    O(p^4/d^2), not O(p^4/d).  Scalar failure mode: Th d = C, D = d, so x d^2 = C p^4."""
    C, d, D, p4, x, Th = (unknown(v) for v in ("C", "d", "D", "p4", "x", "Th"))
    with given(
        d > 0,
        D == d,
        Th * d == C,
        x * D == p4 * Th,
        example=[C == 1, d == 2, D == 2, p4 == 1, x == exact("1/4"), Th == exact("1/2")],
    ):
        return show(x * d * d == C * p4)


@theorem
def the_named_sorries_are_the_only_open_steps():
    """The four read joins, named so --sorries lists them.  They are the only steps the
    program does not show.  U-A is the pivot (the weighted normal form and its xi^3
    divisibility); CHG, N185-3 and N185-4 are the chart change and the two slow-field reads."""
    return (
        sorry(
            "U-A: weighted normal form (note 185 (1), note 52, read): U = xi^3 u + O(p^12 xi^3) "
            "with u C^8-bounded on a fixed domain, and no averaging operation sends xi^3 to a "
            "negative power of xi.  This is the pivot; the sharp split rests on it."
        )
        and sorry(
            "CHG: note 185 section 2, read not rederived: the changes of N, zeta, xi between the "
            "physical and transformed charts are O(p^7 xi^4), O(p^7 xi^4), O(p^7 xi^5), with "
            "derivatives"
        )
        and sorry(
            "N185-3: note 185 section 3, read not rederived: the slow field in the psi clock is "
            "C^8-bounded through W = 0, with the q0, phi and d psi/d chi parts of size p^4"
        )
        and sorry(
            "N185-4: note 185 (4), read not rederived: W = W0 (1 + p^4 W0^2 k), k C^8-bounded"
        )
    )


# Prints:
#
#     h4-k3-twist-physical-shift-sharpness checks done
@main
def checks():
    print("h4-k3-twist-physical-shift-sharpness checks done")
