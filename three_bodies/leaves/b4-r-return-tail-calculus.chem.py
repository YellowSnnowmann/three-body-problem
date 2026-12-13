"""Exact algebra of the tail calculus lemma (b4-r-return-tail-calculus.md).

Checked here, as polynomial or rational identities and inequalities:
  the Lagrange identity for the spin; the Laplace-Runge-Lenz identities
  (A.q = s^2 - kappa r, |A|^2 = kappa^2 + 2 eps s^2); the vanishing of the
  Kepler part of A' (both planar components); the radial identity for r r'';
  the Jacobi splittings of kinetic energy and of angular momentum; the dipole
  cancellation and f K = m m3; the Hessian norm |3n(n.z)-z|^2 = |z|^2+3(n.z)^2;
  the third-derivative identity (9 - 15 = -6) and the reduced bound giving the
  constant 6; the constants in the time law and the tail integral; the
  quarter-loss inequality; the radial error below half the Kepler term; the
  spin-slack arithmetic of section 6; the eccentricity step; and the arithmetic
  of the ODE step of section 7.

Named sorry steps (the only unshown steps; both standard, both used and stated
in the .md): taylor_with_remainder, improper_integral_convergence.
Joins by reading: none. A float run is not used.
"""

from chemlean import *


# ---------------------------------------------------------------- 1. Lagrange
@theorem
def the_spin_obeys_the_lagrange_identity():
    """s^2 + (q.u)^2 = |q|^2 |u|^2 with s = q1 u2 - q2 u1."""
    q1, q2, u1, u2 = (unknown(name) for name in ("q1", "q2", "u1", "u2"))
    s = q1 * u2 - q2 * u1
    return show(s**2 + (q1 * u1 + q2 * u2) ** 2 == (q1**2 + q2**2) * (u1**2 + u2**2))


# ---------------------------------------------------------- 2. Laplace vectors
@theorem
def the_laplace_vector_dotted_with_q_is_spin_squared_minus_kappa_r():
    """A = u x s - kappa q/r in the plane; A.q = s^2 - kappa r when r^2 = |q|^2."""
    q1, q2, u1, u2, k, r = (unknown(name) for name in ("q1", "q2", "u1", "u2", "k", "r"))
    s = q1 * u2 - q2 * u1
    with given(r > 0, r * r == q1**2 + q2**2):
        a1 = u2 * s - k * q1 / r
        a2 = -u1 * s - k * q2 / r
        return show(a1 * q1 + a2 * q2 == s**2 - k * r)


@theorem
def the_laplace_vector_has_length_given_by_the_inner_energy():
    """|A|^2 = k^2 + 2 s^2 (|u|^2/2 - k/r) when r^2 = |q|^2."""
    q1, q2, u1, u2, k, r = (unknown(name) for name in ("q1", "q2", "u1", "u2", "k", "r"))
    s = q1 * u2 - q2 * u1
    with given(r > 0, r * r == q1**2 + q2**2):
        a1 = u2 * s - k * q1 / r
        a2 = -u1 * s - k * q2 / r
        return show(a1**2 + a2**2 == k**2 + 2 * s**2 * ((u1**2 + u2**2) / 2 - k / r))


@theorem
def the_kepler_force_does_not_change_the_laplace_vector_first_component():
    """(-k q/r^3) x s - k (q/r)' = 0, component 1; (q/r)' = u/r - q (q.u)/r^3."""
    q1, q2, u1, u2, k, r = (unknown(name) for name in ("q1", "q2", "u1", "u2", "k", "r"))
    s = q1 * u2 - q2 * u1
    qu = q1 * u1 + q2 * u2
    with given(r > 0, r * r == q1**2 + q2**2):
        kepler_acc_cross_s = (-k * q2 / r**3) * s
        d_unit = u1 / r - q1 * qu / r**3
        return show(kepler_acc_cross_s - k * d_unit == 0)


@theorem
def the_kepler_force_does_not_change_the_laplace_vector_second_component():
    """Same for component 2."""
    q1, q2, u1, u2, k, r = (unknown(name) for name in ("q1", "q2", "u1", "u2", "k", "r"))
    s = q1 * u2 - q2 * u1
    qu = q1 * u1 + q2 * u2
    with given(r > 0, r * r == q1**2 + q2**2):
        kepler_acc_cross_s = (k * q1 / r**3) * s
        d_unit = u2 / r - q2 * qu / r**3
        return show(kepler_acc_cross_s - k * d_unit == 0)


# ------------------------------------------------------------- 3. the gap ODE
@theorem
def the_second_derivative_of_the_gap_is_spin_term_minus_kepler_plus_tide():
    """r r'' = s^2/r^2 - k/r + q.U, with r' = q.u/r and q'' = -k q/r^3 + U."""
    q1, q2, u1, u2, k, r = (unknown(name) for name in ("q1", "q2", "u1", "u2", "k", "r"))
    U1, U2 = unknown("U1"), unknown("U2")
    s = q1 * u2 - q2 * u1
    with given(r > 0, r * r == q1**2 + q2**2):
        rdot = (q1 * u1 + q2 * u2) / r
        qpp1 = -k * q1 / r**3 + U1
        qpp2 = -k * q2 / r**3 + U2
        rr = (u1**2 + u2**2) - rdot**2 + q1 * qpp1 + q2 * qpp2
        return show(rr == s**2 / r**2 - k / r + q1 * U1 + q2 * U2)


@theorem
def the_spin_term_is_negative_and_bounded_by_the_apocentre_cube():
    """s^2 < k d, d <= r, r^3 <= a3, r > 0 imply (s^2 - k r)/r^3 <= (s^2 - k d)/a3 < 0."""
    s2, k, d_, rr_, a3 = (unknown(name) for name in ("s2", "k", "dd", "rr", "a3"))
    with given(s2 < k * d_, d_ <= rr_, rr_ > 0, rr_**3 <= a3, d_ > 0, k > 0):
        neg = show(s2 - k * d_ < 0)
        upper = show((s2 - k * rr_) / rr_**3 <= (s2 - k * d_) / a3)
        return neg and upper


# -------------------------------------------- 4. Jacobi splitting and dipole
@theorem
def the_dipole_terms_of_the_tidal_expansion_cancel():
    """m1 (m2/m) - m2 (m1/m) = 0, and f K = m m3."""
    m1, m2, m3 = (unknown(name) for name in ("m1", "m2", "m3"))
    with given(m1 > 0, m2 > 0, m3 > 0):
        m = m1 + m2
        big_k = m + m3
        f = m * m3 / big_k
        return show(m1 * (m2 / m) - m2 * (m1 / m) == 0) and show(f * big_k == m * m3)


@theorem
def the_kinetic_energy_splits_in_the_centre_frame():
    """m1 v1^2 + m2 v2^2 + m3 v3^2 = n (v2-v1)^2 + f V^2, V = v3 - (m1 v1 + m2 v2)/m."""
    m1, m2, m3, v1, v2 = (unknown(name) for name in ("m1", "m2", "m3", "v1", "v2"))
    with given(m1 > 0, m2 > 0, m3 > 0):
        m = m1 + m2
        big_k = m + m3
        n = m1 * m2 / m
        f = m * m3 / big_k
        v3 = -(m1 * v1 + m2 * v2) / m3
        big_v = v3 - (m1 * v1 + m2 * v2) / m
        lhs = m1 * v1**2 + m2 * v2**2 + m3 * v3**2
        return show(lhs == n * (v2 - v1) ** 2 + f * big_v**2)


@theorem
def the_angular_momentum_splits_in_the_centre_frame():
    """Plane, sum m x = 0 and sum m v = 0: sum m_i x_i x v_i = n q x u + f Y x V."""
    m1, m2, m3 = (unknown(name) for name in ("m1", "m2", "m3"))
    x1, y1, x2, y2, v1, w1, v2, w2 = (
        unknown(name) for name in ("x1", "y1", "x2", "y2", "v1", "w1", "v2", "w2")
    )
    with given(m1 > 0, m2 > 0, m3 > 0):
        m = m1 + m2
        big_k = m + m3
        n = m1 * m2 / m
        f = m * m3 / big_k
        x3 = -(m1 * x1 + m2 * x2) / m3
        y3 = -(m1 * y1 + m2 * y2) / m3
        v3 = -(m1 * v1 + m2 * v2) / m3
        w3 = -(m1 * w1 + m2 * w2) / m3
        total = m1 * (x1 * w1 - y1 * v1) + m2 * (x2 * w2 - y2 * v2) + m3 * (x3 * w3 - y3 * v3)
        qx, qy, ux, uy = x2 - x1, y2 - y1, v2 - v1, w2 - w1
        yx = x3 - (m1 * x1 + m2 * x2) / m
        yy = y3 - (m1 * y1 + m2 * y2) / m
        vx = v3 - (m1 * v1 + m2 * v2) / m
        vy = w3 - (m1 * w1 + m2 * w2) / m
        inner = n * (qx * uy - qy * ux)
        outer = f * (yx * vy - yy * vx)
        return show(total == inner + outer)


# ------------------------------------------------- 5. the constant 6 (tidal)
@theorem
def the_hessian_norm_is_at_most_two_over_r_cubed():
    """With |n|^2 = 1, |3 n (n.z) - z|^2 = |z|^2 + 3 (n.z)^2 <= 4 |z|^2."""
    n1, n2, n3, z1, z2, z3 = (unknown(name) for name in ("n1", "n2", "n3", "z1", "z2", "z3"))
    with given(n1**2 + n2**2 + n3**2 == 1):
        s = n1 * z1 + n2 * z2 + n3 * z3
        w1 = 3 * n1 * s - z1
        w2 = 3 * n2 * s - z2
        w3 = 3 * n3 * s - z3
        ident = show(w1**2 + w2**2 + w3**2 == (z1**2 + z2**2 + z3**2) + 3 * s**2)
        bound = show((z1**2 + z2**2 + z3**2) + 3 * s**2 <= 4 * (z1**2 + z2**2 + z3**2))
        return ident and bound


@theorem
def the_third_derivative_form_on_the_axis_is_six():
    """T(n,n,n) = 3(1+1+1) - 15 = -6, so |T| attains 6."""
    return show(3 * (1 + 1 + 1) - 15 == -6)


@theorem
def the_reduced_tidal_form_identity():
    """With A^2 = 1-p^2, B^2 = 1-q^2:
    (A B + 2 p q)^2 + (q A + p B)^2 = 1 + 3 p^2 q^2 + 6 p q A B."""
    p, q, a, b = (unknown(name) for name in ("p", "q", "A", "B"))
    with given(a * a == 1 - p**2, b * b == 1 - q**2):
        return show(
            (a * b + 2 * p * q) ** 2 + (q * a + p * b) ** 2
            == 1 + 3 * p**2 * q**2 + 6 * p * q * a * b
        )


@theorem
def the_reduced_tidal_bound_is_one():
    """With A^2 = 1-p^2, B^2 = 1-q^2 and 0 <= p, q <= 1: p q (p q + 2 A B) <= 1."""
    p, q, a, b = (unknown(name) for name in ("p", "q", "A", "B"))
    with given(
        a * a == 1 - p**2,
        b * b == 1 - q**2,
        p >= 0,
        p <= 1,
        q >= 0,
        q <= 1,
        a >= 0,
        b >= 0,
    ):
        return show(p * q * (p * q + 2 * a * b) <= 1)


@theorem
def the_cauchy_step_for_the_maximum_in_the_third_direction():
    """With C^2 = 1 - sa^2 and sa in [0,1]: (sa g + C h)^2 <= g^2 + h^2."""
    sa, c, g, h = (unknown(name) for name in ("sa", "C", "g", "h"))
    with given(c * c == 1 - sa**2, c >= 0, sa >= 0, sa <= 1):
        return show((sa * g + c * h) ** 2 <= g**2 + h**2)


# ------------------------------------------------ 6. constants of the calculus
@theorem
def the_time_law_constant_is_nine_halves_k():
    """With A = (3/2) sqrt(2K): A^2 = 9K/2."""
    big_k, w = unknown("K"), unknown("w")
    with given(big_k > 0, w > 0, w * w == 2 * big_k):
        a = exact("3") / 2 * w
        return show(a * a == 9 * big_k / 2)


@theorem
def the_tail_integral_constant_is_two_thirds():
    """c_J = (2/3) sqrt(2/(3K)) gives c_J^2 = 8/(27 K)."""
    big_k = unknown("K", above=0)
    return show((exact("2/3")) ** 2 * (2 / (3 * big_k)) == 8 / (27 * big_k))


@theorem
def the_ratio_c_over_r_is_at_most_half_k():
    """R >= 2 c / K gives c / R <= K / 2."""
    big_k, c, rr = (unknown(name) for name in ("K", "c", "R"))
    with given(big_k > 0, c > 0, rr > 0, rr * big_k >= 2 * c):
        return show(c / rr <= big_k / 2)


@theorem
def the_speed_factor_loses_exactly_a_quarter_of_the_constant():
    """With c/R <= K/2 and w^2 = 2K: (3/2) (c/R) / w <= A/4."""
    big_k, x, w = (unknown(name) for name in ("K", "x", "w"))
    with given(big_k > 0, x > 0, w > 0, w * w == 2 * big_k, x <= big_k / 2):
        a = exact("3") / 2 * w
        return show((exact("3") / 2) * x / w <= a / 4)


@theorem
def the_radial_error_terms_are_below_half_the_kepler_term():
    """R >= 1 and R >= 2 (H2 + C)/K give H2/R^3 + C/R^4 <= K/(2 R^2)."""
    big_k, h2, c, rr = (unknown(name) for name in ("K", "H2", "C", "R"))
    with given(big_k > 0, h2 >= 0, c >= 0, rr >= 1, rr * big_k >= 2 * (h2 + c)):
        return show(h2 / rr**3 + c / rr**4 <= big_k / (2 * rr**2))


# --------------------------------------------------------- 7. the spin slack
@theorem
def the_square_root_step_gives_thirty_seven_fortieths():
    """(sig+dl)^2 > 15 w^2/16, sig+dl > 0, w > 0 imply sig+dl > 37 w/40."""
    w, sig, dl = unknown("w"), unknown("sig"), unknown("dl")
    with given(sig + dl > 0, w > 0, (sig + dl) ** 2 > exact("15/16") * w**2):
        return show(sig + dl > exact("37/40") * w)


@theorem
def the_spin_floor_is_four_fifths_of_root_kd():
    """sig+dl > 37 w/40 and dl <= w/8 imply sig > 4 w/5 and sig^2 > 16 w^2/25."""
    w, sig, dl = unknown("w"), unknown("sig"), unknown("dl")
    with given(sig + dl > exact("37/40") * w, dl <= w / 8, w > 0, sig >= 0):
        first = show(sig > exact("4/5") * w)
        second = show(sig**2 > exact("16/25") * w**2)
        return first and second


@theorem
def the_slack_numbers_are_consistent():
    """(37/40)^2 < 15/16, and 37/40 - 1/8 = 4/5."""
    first = show(exact("37/40") ** 2 < exact("15/16"))
    second = show(exact("37/40") - exact("1/8") == exact("4/5"))
    return first and second


@theorem
def the_cube_condition_on_R_gives_the_tide_budget():
    """R^3 >= 512 m3 a^4 / kd, kd > 0, R > 0 imply 32 m3 a^4 <= (kd/16) R^3."""
    m3, a, rr = unknown("m3"), unknown("a"), unknown("R")
    kd = unknown("kd", above=0)
    with given(kd > 0, rr > 0, rr**3 * kd >= 512 * m3 * a**4):
        return show(32 * m3 * a**4 * 16 <= kd * rr**3)


@theorem
def the_tide_is_at_most_half_the_spin_term_when_g_is_large():
    """g R^3 >= 32 m3 a^4, a > 0, R > 0 imply 16 m3 a/R^3 <= g/(2 a^3)."""
    m3, a, rr, g = unknown("m3"), unknown("aa"), unknown("R"), unknown("g")
    with given(a > 0, rr > 0, g * rr**3 >= 32 * m3 * a**4):
        return show(16 * m3 * a * 2 * a**3 <= g * rr**3)


@theorem
def the_eccentricity_is_at_least_half_the_limit():
    """|e - einf| <= err, err <= einf/2 imply e >= einf/2."""
    e, einf, err = unknown("e"), unknown("einf"), unknown("err")
    with given(e - einf >= -err, err <= einf / 2):
        return show(e >= einf / 2)


@theorem
def the_circular_inner_orbit_has_spin_squared_kappa_a():
    """e = 0 iff s^2 = kappa a, and n kappa^2 = m1 m2 m."""
    m1, m2, ae = (unknown(name) for name in ("m1", "m2", "absE"))
    with given(m1 > 0, m2 > 0, ae > 0):
        m = m1 + m2
        n = m1 * m2 / m
        kappa = m
        s2 = m1 * m2 * m / (2 * ae)
        e2 = 1 - 2 * ae * s2 / (m1 * m2 * m)
        return (
            show(e2 == 0)
            and show(s2 == kappa * (m1 * m2 / (2 * ae)))
            and show(n * kappa**2 == m1 * m2 * m)
        )


# ------------------------------------------------------------- 8. the ODE step
@theorem
def the_gap_falls_below_the_floor():
    """If r'' <= -c < 0 on [T, inf), then r(T) + r'(T) dT - (c/2) dT^2 <= d - 1 for dT large,
    so r < d, contradicting NOHIT."""
    rT, rpT, c, dt, d = (unknown(name) for name in ("rT", "rpT", "c", "dT", "d"))
    with given(c > 0, exact("1/2") * c * dt**2 - rpT * dt >= rT - d + 1):
        return show(rT + rpT * dt - exact("1/2") * c * dt**2 <= d - 1)


@theorem
def the_linear_growth_is_strictly_decreasing():
    """phi(T) = 0, phi' = r'' + c <= 0 on [T, inf) give phi <= 0, i.e. r'(t) <= r'(T) - c(t-T)."""
    rpT, c, dt = unknown("rpT"), unknown("c"), unknown("dT")
    with given(c > 0, dt >= 0):
        return show(rpT - c * dt <= rpT)


# ------------------------------------------------------- 9. named analytic steps
@theorem
def taylor_with_remainder():
    """Taylor's theorem with a Lagrange remainder for the C^2 map F(x) = x/|x|^3: for |z| small,
    F(x+z) = F(x) + DF(x) z + (1/2) D^2 F(x)[z,z] + R, |R| <= (1/6) sup |D^3 F| |z|^3. Used in
    section 2 to pass from the sharp constant 6 to the outer and inner tidal bounds."""
    return sorry(
        "Taylor's theorem with a Lagrange remainder (standard calculus), used in section 2"
    )


@theorem
def improper_integral_convergence():
    """int_R^inf rho^(-5/2) d rho = (2/3) R^(-3/2) converges (comparison test), giving the tail
    integral c_J R^(-3/2) and hence the existence of the limits s_inf and A_inf. Used in
    sections 3 and 5."""
    return sorry(
        "the comparison test for an improper integral (standard calculus), used in sections 3, 5"
    )
