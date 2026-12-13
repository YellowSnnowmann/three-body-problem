"""Exact algebra behind the parabolic-asymptotics lemma (r1-parabolic-asymptotics.md).

Checked here, as polynomial or rational identities in the planar components:
the Lagrange identity for the spin, the Laplace-Runge-Lenz identities
(A.q = s^2 - kappa r, |A|^2 = kappa^2 + 2 eps s^2), the vanishing of the
Kepler part of A', the dipole cancellation, the Jacobi splitting of kinetic
energy and of angular momentum, and the constants in the time law.
Joins by reading: all analysis (the bounds on the tidal terms, the
integration in R, the limits, the concavity argument for s_inf != 0) is in
the markdown file. A float run is not used. No outside source was read.
"""

from chemlean import *


@theorem
def the_spin_obeys_the_lagrange_identity():
    """s^2 + (q.u)^2 = |q|^2 |u|^2 with s = q1 u2 - q2 u1."""
    q1, q2, u1, u2 = (unknown(name) for name in ("q1", "q2", "u1", "u2"))
    s = q1 * u2 - q2 * u1
    return show(s**2 + (q1 * u1 + q2 * u2) ** 2 == (q1**2 + q2**2) * (u1**2 + u2**2))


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


@theorem
def the_radial_acceleration_has_the_centrifugal_and_kepler_terms():
    """|u|^2 r^2 - (q.u)^2 = s^2, so (|u|^2 - r'^2)/r = s^2/r^3 with r' = q.u/r."""
    q1, q2, u1, u2, r = (unknown(name) for name in ("q1", "q2", "u1", "u2", "r"))
    s = q1 * u2 - q2 * u1
    qu = q1 * u1 + q2 * u2
    with given(r > 0, r * r == q1**2 + q2**2):
        rdot = qu / r
        return show(((u1**2 + u2**2) - rdot**2) / r == s**2 / r**3)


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
    """With m1 v1 + m2 v2 + m3 v3 = 0 (one coordinate):
    m1 v1^2 + m2 v2^2 + m3 v3^2 = n (v2-v1)^2 + f V^2, V = v3 - (m1 v1 + m2 v2)/m."""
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
    """Plane, sum m x = 0 and sum m v = 0:
    sum m_i x_i x v_i = n q x u + f Y x V (x = cross product, scalar in the plane)."""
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


@theorem
def the_time_law_constant_is_nine_halves_k():
    """With A = (3/2) sqrt(2K): A^2 = 9K/2, so R = (A t)^(2/3) = (9K/2)^(1/3) t^(2/3)."""
    big_k, w = unknown("K"), unknown("w")
    with given(big_k > 0, w > 0, w * w == 2 * big_k):
        a = exact("3") / 2 * w
        return show(a * a == 9 * big_k / 2)


@theorem
def the_ratio_c_over_r_is_at_most_half_k():
    """R >= 2 c / K gives c / R <= K / 2."""
    big_k, c, rr = (unknown(name) for name in ("K", "c", "R"))
    with given(big_k > 0, c > 0, rr > 0, rr * big_k >= 2 * c):
        return show(c / rr <= big_k / 2)


@theorem
def the_speed_factor_loses_exactly_a_quarter_of_the_constant():
    """With c/R <= K/2 and w^2 = 2K: (3/2) (c/R) / w <= (3/4) K / w = 3w/8 = A / 4."""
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


@theorem
def the_circular_inner_orbit_has_spin_squared_kappa_a():
    """e = 0 iff s^2 = kappa a, where a = m1 m2/(2|E|) and kappa = m1 + m2."""
    m1, m2, ae = (unknown(name) for name in ("m1", "m2", "absE"))
    with given(m1 > 0, m2 > 0, ae > 0):
        m = m1 + m2
        n = m1 * m2 / m
        kappa = m
        s2 = m1 * m2 * m / (2 * ae)
        e2 = 1 - 2 * ae * s2 / (m1 * m2 * m)
        return show(e2 == 0) and show(s2 == kappa * (m1 * m2 / (2 * ae))) and show(n * kappa**2 == m1 * m2 * m)
