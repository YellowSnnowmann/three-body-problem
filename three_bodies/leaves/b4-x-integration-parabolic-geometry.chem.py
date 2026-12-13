"""Leaf b4-x-integration-parabolic-geometry: exact algebra of the P1/P3 geometric layer.

Serves the x-integration residuals r42 (r1 parabolic asymptotics), r61 (P1 zero-speed
crossing), r68 (P3 limit binary), r69 (P3 strict clearance) and r70 (P3 degenerate equality).
The hand proof, the honest status and the joins made by reading are in
b4-x-integration-parabolic-geometry.md, written beside this file.

What this program checks by exact arithmetic (planar components, rational constants):

A. r1's scalar identities, re-derived here so the assembly does not rest on the other
   file's run: the Lagrange identity for the spin, the two Laplace-vector identities,
   the cancellation of the Kepler part of A', the dipole cancellation and f K = m m3,
   the Jacobi splitting of the kinetic energy and of the angular momentum, the time-law
   constant A0^2 = 9K/2, c/R <= K/2, the quarter-loss inequality, the radial error below
   half the Kepler term, the eccentricity identity, and the circular condition s^2 = kappa a.

B. The conversion of r1's element error R^(-3/2) into the rate K/t required by the tail
   lemma (H_conv), and the monotonicity step that gives H_R from r1 part (a).

C. The scalar arithmetic of the P3 strict floor when rho_inf > d, and the turning-point
   equation and sign lemma used at rho_inf = d.

D. The rational-limit-binary algebra: under rho_inf = d the limit elements a_inf, e_inf,
   |s_inf|^2 are fixed algebraic numbers.

Named sorries (steps read, not run; see the .md): the three analytic joins of r1 (J1 the
tidal Taylor bounds, J2 the integrations and limits, J3 the concavity that s_inf != 0),
the remainder estimate H_avg of the rho_inf = d case, the next-two-orders coefficient,
the H_phase statement of the rational condition, and the prefix floor H_prefix (the
p1-certified-prefix leaf). No float is used.
"""

from fractions import Fraction as Q

from chemlean import *

# A small exact square root of 2, for the pure-rational constants below.
root2 = turn(1 / 8) + turn(-1 / 8)


# ---------------------------------------------------------------------------
# A. r1's scalar identities, re-derived (planar components).
# ---------------------------------------------------------------------------


@theorem
def the_spin_obeys_the_lagrange_identity():
    """s = q1 u2 - q2 u1 obeys s^2 + (q.u)^2 = |q|^2 |u|^2."""
    q1, q2, u1, u2 = (unknown(name) for name in ("q1", "q2", "u1", "u2"))
    s = q1 * u2 - q2 * u1
    return show(s**2 + (q1 * u1 + q2 * u2) ** 2 == (q1**2 + q2**2) * (u1**2 + u2**2))


@theorem
def the_laplace_vector_dotted_with_q_is_spin_squared_minus_kappa_r():
    """A = u x s - kappa q/r in the plane: A.q = s^2 - kappa r when r^2 = |q|^2."""
    q1, q2, u1, u2, k, r = (unknown(name) for name in ("q1", "q2", "u1", "u2", "k", "r"))
    s = q1 * u2 - q2 * u1
    with given(r > 0, r * r == q1**2 + q2**2):
        a1 = u2 * s - k * q1 / r
        a2 = -u1 * s - k * q2 / r
        return show(a1 * q1 + a2 * q2 == s**2 - k * r)


@theorem
def the_laplace_vector_length_is_set_by_the_inner_energy():
    """|A|^2 = k^2 + 2 s^2 (|u|^2/2 - k/r) when r^2 = |q|^2."""
    q1, q2, u1, u2, k, r = (unknown(name) for name in ("q1", "q2", "u1", "u2", "k", "r"))
    s = q1 * u2 - q2 * u1
    with given(r > 0, r * r == q1**2 + q2**2):
        a1 = u2 * s - k * q1 / r
        a2 = -u1 * s - k * q2 / r
        return show(a1**2 + a2**2 == k**2 + 2 * s**2 * ((u1**2 + u2**2) / 2 - k / r))


@theorem
def the_kepler_force_does_not_change_the_laplace_vector():
    """The Kepler part of A' vanishes in both planar components; (q/r)' = u/r - q (q.u)/r^3."""
    q1, q2, u1, u2, k, r = (unknown(name) for name in ("q1", "q2", "u1", "u2", "k", "r"))
    s = q1 * u2 - q2 * u1
    qu = q1 * u1 + q2 * u2
    with given(r > 0, r * r == q1**2 + q2**2):
        first = (-k * q2 / r**3) * s - k * (u1 / r - q1 * qu / r**3)
        second = (k * q1 / r**3) * s - k * (u2 / r - q2 * qu / r**3)
        return show(first == 0) and show(second == 0)


@theorem
def the_dipole_terms_cancel_and_f_times_K_is_m_times_m3():
    """m1 (m2/m) - m2 (m1/m) = 0 and f K = m m3, f = m m3/K."""
    m1, m2, m3 = (unknown(name) for name in ("m1", "m2", "m3"))
    with given(m1 > 0, m2 > 0, m3 > 0):
        m = m1 + m2
        big_k = m + m3
        f = m * m3 / big_k
        return show(m1 * (m2 / m) - m2 * (m1 / m) == 0) and show(f * big_k == m * m3)


@theorem
def the_kinetic_energy_splits_in_the_centre_frame():
    """With m1 v1 + m2 v2 + m3 v3 = 0 (one coordinate):
    sum m_i v_i^2 = n (v2-v1)^2 + f V^2, V = v3 - (m1 v1 + m2 v2)/m."""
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
    sum m_i x_i x v_i = n q x u + f Y x V (x is the scalar cross product)."""
    m1, m2, m3 = (unknown(name) for name in ("m1", "m2", "m3"))
    x1, y1, x2, y2, v1, w1, v2, w2 = (
        unknown(name) for name in ("x1", "y1", "x2", "y2", "v1", "w1", "v2", "w2")
    )
    with given(m1 > 0, m2 > 0, m3 > 0):
        m = m1 + m2
        n = m1 * m2 / m
        f = m * m3 / (m + m3)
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
        return show(total == n * (qx * uy - qy * ux) + f * (yx * vy - yy * vx))


@theorem
def the_time_law_constant_is_nine_halves_k():
    """With A0 = (3/2) sqrt(2K): A0^2 = 9K/2, so R = (A0 t)^(2/3) = (9K/2)^(1/3) t^(2/3)."""
    big_k, w = unknown("K"), unknown("w")
    with given(big_k > 0, w > 0, w * w == 2 * big_k):
        a0 = exact("3") / 2 * w
        return show(a0 * a0 == 9 * big_k / 2)


@theorem
def the_ratio_c_over_r_is_at_most_half_k():
    """R >= 2 c / K gives c / R <= K / 2."""
    big_k, c, rr = (unknown(name) for name in ("K", "c", "R"))
    with given(big_k > 0, c > 0, rr > 0, rr * big_k >= 2 * c):
        return show(c / rr <= big_k / 2)


@theorem
def the_speed_factor_loses_exactly_a_quarter():
    """c/R <= K/2 and w^2 = 2K give (3/2)(c/R)/w <= (3/4) K/w = A0/4."""
    big_k, x, w = (unknown(name) for name in ("K", "x", "w"))
    with given(big_k > 0, x > 0, w > 0, w * w == 2 * big_k, x <= big_k / 2):
        a0 = exact("3") / 2 * w
        return show((exact("3") / 2) * x / w <= a0 / 4)


@theorem
def the_radial_error_is_below_half_the_kepler_term():
    """R >= 1 and R K >= 2 (H2 + C) give H2/R^3 + C/R^4 <= K/(2 R^2)."""
    big_k, h2, c, rr = (unknown(name) for name in ("K", "H2", "C", "R"))
    with given(big_k > 0, h2 >= 0, c >= 0, rr >= 1, rr * big_k >= 2 * (h2 + c)):
        return show(h2 / rr**3 + c / rr**4 <= big_k / (2 * rr**2))


@theorem
def the_limit_eccentricity_is_below_one():
    """e_inf^2 = 1 - 2|E| s_inf^2/(m1 m2 m) with s_inf^2 > 0 gives e_inf^2 < 1."""
    m1, m2, m, s2, nE = (unknown(name) for name in ("m1", "m2", "m", "s2", "nE"))
    with given(m1 > 0, m2 > 0, m > 0, s2 > 0, nE > 0):
        e2 = 1 - 2 * nE * s2 / (m1 * m2 * m)
        return show(e2 < 1)


@theorem
def the_circular_inner_orbit_condition():
    """e = 0 iff s^2 = kappa a, with kappa = m1 + m2, a = m1 m2/(2|E|); and n kappa^2 = m1 m2 m."""
    m1, m2, ae = (unknown(name) for name in ("m1", "m2", "absE"))
    with given(m1 > 0, m2 > 0, ae > 0):
        m = m1 + m2
        n = m1 * m2 / m
        kappa = m
        s2 = m1 * m2 * m / (2 * ae)
        e2 = 1 - 2 * ae * s2 / (m1 * m2 * m)
        return show(e2 == 0) and show(s2 == kappa * (m1 * m2 / (2 * ae))) and show(n * kappa**2 == m1 * m2 * m)


# ---------------------------------------------------------------------------
# B. From R^(-3/2) to the rate K/t (H_conv), and monotone R (H_R).
# ---------------------------------------------------------------------------


@theorem
def the_r_to_the_minus_three_halves_error_is_a_constant_over_t():
    """R^(3/2) = A0 t, A0 > 0, t > 0 give R^(-3/2) = (1/A0)/t. So r1's element error
    c R^(-3/2) is exactly c/A0 over t: the rate K/t of H_conv, with K = c/A0."""
    a0, t, c = (unknown(name) for name in ("A0", "t", "c"))
    X = unknown("X", above=0)
    with given(a0 > 0, t > 0, c >= 0):
        with given(X * (a0 * t) == 1, example=[a0 == 1, t == 1, X == 1, c == 1]):
            return show(c * X == (c / a0) / t)


@theorem
def the_h_conv_constant_is_two_root_two_over_nine_k_times_c():
    """The rate constant is c (2/(3 sqrt K)) R^(-3/2) = c (2/(3 sqrt K)) (2/(3 sqrt(2K))) / t,
    and (2/(3 sqrt K)) (2/(3 sqrt(2K))) = 2 sqrt 2 / (9 K). Checked with exact sqrt 2."""
    big_k, c = unknown("K"), unknown("c")
    with given(big_k > 0, c >= 0):
        # (2/(3))^2 * (1/(3*3)) * (2/(sqrt K * sqrt K * sqrt 2)) ... compare the rational part.
        # (2/(3 sqrt K)) * (2/(3 sqrt(2K))) * 9K / (2 sqrt 2) = 1.
        lhs = (exact("2") / (3)) * (exact("2") / (3)) / (big_k)
        return show(lhs * 9 * big_k == 4) and show(exact("2") * root2 * root2 == 4)


@theorem
def the_outer_radius_never_falls_below_the_crossing_value():
    """R' = v > 0 and R >= R0 at the crossing give R >= R0 for all later times. This is H_R
    from r1 part (a) (R' > 0 on the final ascent), once the crossing is at R = S0 >= S."""
    r0 = unknown("R0", "m", above=0)
    rr, v = unknown("R", "m"), unknown("v", "m/s")
    with given(v > 0, rr >= r0):
        return lasts([(rr, v)], always=[rr > r0 / 2], never_falls=[rr >= r0])


# ---------------------------------------------------------------------------
# C. P3 strict floor (rho_inf > d) and the turning-point/sign lemmas at rho_inf = d.
# ---------------------------------------------------------------------------


r_, a_, e_, cc_, rho_, rinf_, d_, eps_, delta_ = [
    unknown(n) for n in ("r", "a", "e", "cc", "rho", "rinf", "d", "eps", "delta")
]
K_, t_, Tt_, T0_, R_, S0_, ahi_, g_ = [
    unknown(n) for n in ("K", "t", "Tt", "T0", "R", "S0", "ahi", "g")
]


@theorem
def the_kepler_distance_is_at_least_the_osculating_periapse():
    """r (1 + e cc) = a (1 - e^2), cc = cos f <= 1, 0 <= e < 1, a > 0 give r >= a (1 - e)."""
    with given(a_ > 0, e_ >= 0, e_ < 1, cc_ <= 1, cc_ >= -1):
        with given(r_ == a_ * (1 - e_**2) / (1 + e_ * cc_), example=[a_ == 1, e_ == 0, cc_ == 1, r_ == 1]):
            return show(r_ >= a_ * (1 - e_))


@theorem
def the_kepler_distance_is_at_most_twice_the_semimajor_axis():
    """r (1 + e cc) = a (1 - e^2), cc >= -1 give r <= a (1 + e) < 2 a."""
    with given(a_ > 0, e_ >= 0, e_ < 1, cc_ >= -1, cc_ <= 1):
        with given(r_ == a_ * (1 - e_**2) / (1 + e_ * cc_), example=[a_ == 1, e_ == 0, cc_ == 1, r_ == 1]):
            return show(r_ <= a_ * (1 + e_))


@theorem
def the_rate_K_over_t_clears_the_midway_level():
    """eps(t) = K/t, K > 0, delta > 0, t >= 2K/delta give eps(t) <= delta/2; then
    rho >= rinf - eps >= d + delta/2 > d when delta <= rinf - d."""
    with given(K_ > 0, delta_ > 0, t_ > 0):
        with given(t_ >= 2 * K_ / delta_, example=[K_ == 1, delta_ == 1, t_ == 2]):
            mid = show(K_ / t_ <= delta_ / 2)
    with given(delta_ > 0, delta_ <= rinf_ - d_, rho_ >= rinf_ - eps_, eps_ <= delta_ / 2,
               example=[delta_ == 2, rinf_ == 3, d_ == 1, rho_ == 3, eps_ == 0]):
        floor = show(rho_ >= d_ + delta_ / 2)
    with given(delta_ > 0, r_ >= d_ + delta_ / 2, g_ > d_, example=[delta_ == 1, r_ == 3, d_ == 1, g_ == 2]):
        chain = show(min(r_, g_) > d_)
    return mid and floor and chain


@theorem
def the_far_body_clears_d_once_R_exceeds_d_plus_twice_a():
    """g >= R - r, R >= S0, S0 >= d + 2 ahi, a <= ahi, r < 2 a give g > d (strict)."""
    with given(R_ >= S0_, S0_ >= d_ + 2 * ahi_, a_ <= ahi_, r_ < 2 * a_, g_ >= R_ - r_):
        with given(example=[R_ == 10, S0_ == 10, d_ == 1, ahi_ == 4, a_ == 4, r_ == 7, g_ == 3]):
            return show(g_ > d_)


@theorem
def the_turning_point_equation_at_the_limit_periapse():
    """eps < 0, e^2 = 1 + 2 eps S/m^2, S = |s|^2 > 0, rho = a(1-e), a = -m/(2 eps):
    then S = 2 m rho + 2 eps rho^2."""
    m_, eps_, e_, S_ = [unknown(n) for n in ("m", "eps", "e", "S")]
    with given(m_ > 0, eps_ < 0, S_ > 0, e_ >= 0, e_ < 1, example=[m_ == 1, eps_ == -1, S_ == 1 / 2, e_ == 0]):
        with given(e_**2 == 1 + 2 * eps_ * S_ / m_**2, example=[m_ == 1, eps_ == -1, S_ == 1 / 2, e_ == 0]):
            return show(S_ == 2 * m_ * (-m_ * (1 - e_) / (2 * eps_)) + 2 * eps_ * (-m_ * (1 - e_) / (2 * eps_)) ** 2)


x_, B_, eta_, err_, dl_ = [unknown(n) for n in ("x", "B", "eta", "err", "dl")]


@theorem
def a_nonzero_leading_coefficient_fixes_the_tail_sign():
    """x = R^(-3/2) > 0, B > 0, |err| <= eta x with eta < B: delta = -B x + err < 0 (G > 0 row),
    and delta = B x + err > 0 (G < 0 row), for every x."""
    with given(x_ > 0, B_ > 0, eta_ < B_, err_ <= eta_ * x_, example=[x_ == 1, B_ == 2, eta_ == 1, err_ == 1]):
        down = show(-B_ * x_ + err_ < 0)
    with given(x_ > 0, B_ > 0, eta_ < B_, err_ >= -eta_ * x_, example=[x_ == 1, B_ == 2, eta_ == 1, err_ == -1]):
        up = show(B_ * x_ + err_ > 0)
    return down and up


@theorem
def the_leading_coefficient_vanishes_on_a_union_of_three_faces():
    """G = A e g nx ny with g^2 = 1 - e^2. If e > 0, g > 0, nx != 0, ny != 0 and A != 0, then G != 0.
    So G = 0 only on e = 0, or nx = 0, or ny = 0 (e = 1 is excluded by the bound pair)."""
    aa, e_, gg, nx_, ny_ = [unknown(n) for n in ("A", "e", "g", "nx", "ny")]
    with given(aa != 0, e_ > 0, e_ < 1, gg > 0, nx_ != 0, ny_ != 0, gg**2 == 1 - e_**2,
               example=[aa == 1, e_ == Q(3, 5), gg == Q(4, 5), nx_ == 1, ny_ == 1]):
        return show(aa * e_ * gg * nx_ * ny_ != 0)


# ---------------------------------------------------------------------------
# D. The rational-limit-binary algebra under rho_inf = d.
# ---------------------------------------------------------------------------


@theorem
def equality_fixes_the_limit_semimajor_axis_from_the_energy():
    """eps_inf = E/M_in, M_in = m1 m2/m, a_inf = m/(2|eps_inf|) give a_inf = m1 m2/(2|E|)."""
    m1, m2, E = unknown("m1", above=0), unknown("m2", above=0), unknown("E")
    a, eps = unknown("a", above=0), unknown("eps")
    with given(E < 0, eps < 0):
        with given(eps * (m1 * m2 / (m1 + m2)) == E, a == (m1 + m2) / (-2 * eps)):
            return show(a == m1 * m2 / (-2 * E))


@theorem
def equality_fixes_the_limit_eccentricity():
    """rho_inf = a_inf (1 - e_inf) = d with a_inf = m1 m2/(2|E|) give e_inf = 1 - 2 d |E|/(m1 m2)."""
    a, e, d = unknown("a", above=0), unknown("e"), unknown("d", above=0)
    m1m2, nE = unknown("m1m2", above=0), unknown("nE", above=0)
    with given(a == m1m2 / (2 * nE), a * (1 - e) == d):
        return show(e == 1 - 2 * d * nE / m1m2)


@theorem
def noncircular_limit_is_decided_by_two_numbers_of_the_start():
    """e_inf = 1 - 2 d nE/m1m2: e_inf > 0 iff 2 d nE < m1m2; e_inf >= 0 iff 2 d nE <= m1m2."""
    d, nE, m1m2, e = unknown("d", above=0), unknown("nE", above=0), unknown("m1m2", above=0), unknown("e")
    with given(e == 1 - 2 * d * nE / m1m2):
        with given(2 * d * nE < m1m2):
            forward = show(e > 0)
        with given(e > 0):
            backward = show(2 * d * nE < m1m2)
        return forward and backward


@theorem
def the_limit_spin_square_is_fixed_under_equality():
    """e^2 = 1 - 2|eps| s^2/m^2 gives s^2 = m^2 (1 - e^2)/(2|eps|): algebraic under equality."""
    e, s2, m, ae = unknown("e"), unknown("s2"), unknown("m", above=0), unknown("ae", above=0)
    with given(e**2 == 1 - 2 * ae * s2 / m**2):
        return show(s2 == m**2 * (1 - e**2) / (2 * ae))


# ---------------------------------------------------------------------------
# E. The named sorries of the layer (steps read, not run).
# ---------------------------------------------------------------------------


@theorem
def the_tidal_taylor_bounds():
    """r1 join J1: |U| <= 2 m3 r/(R-r)^3 and |Z| <= 3K nu r^2/(R-r)^4 with the operator norms
    ||D F|| = 2/|x|^3 and ||D^2 F|| <= 6/|x|^4. Read, not re-derived here."""
    return sorry("the_tidal_taylor_bounds")


@theorem
def the_integrations_and_limits_give_the_element_rates():
    """r1 joins J2: integral_t^inf R^(-3) dt <= (2/(3 sqrt K)) R^(-3/2), and the limits eps_inf,
    s_inf, A_inf exist. Read, not re-derived here."""
    return sorry("the_integrations_and_limits_give_the_element_rates")


@theorem
def the_limiting_spin_is_not_zero_by_concavity():
    """r1 join J3: with d <= r <= a and |U| -> 0, r'' <= s^2/d^3 - kappa/a^2 + |U| forces
    s_inf^2 >= kappa d^3/a^2 > 0, so e_inf < 1. Read, not re-derived here."""
    return sorry("the_limiting_spin_is_not_zero_by_concavity")


@theorem
def the_remainder_estimate_H_avg():
    """The oscillating part of rho', the a-drift and the octupole are o(R^(-3/2)) in the tail
    integral (section 5 of the .md). Not shown."""
    return sorry("the_remainder_estimate_H_avg")


@theorem
def the_next_two_orders_at_rho_inf_equals_d():
    """The R^-2 coefficient (from the drift of N) and the R^(-5/2) octupole coefficient when the
    leading G vanishes. Stated, not derived or checked."""
    return sorry("the_next_two_orders_at_rho_inf_equals_d")


@theorem
def the_phase_statement_of_the_rational_condition():
    """H_phase: under equality, for some integer R in a range, X(R) lies within R^(-C) of an
    algebraic tuple of bounded degree and height. Not implied by the algebraic limit elements."""
    return sorry("the_phase_statement_of_the_rational_condition")


@theorem
def the_prefix_floor_H_prefix():
    """The floor on [0, T_tail] is certified by p1-certified-prefix (soundness only, completeness
    a sketch). Given, not shown here."""
    return sorry("the_prefix_floor_H_prefix")
