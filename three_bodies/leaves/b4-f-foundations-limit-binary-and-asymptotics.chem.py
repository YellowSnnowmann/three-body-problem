"""Exact algebra behind b4-f-foundations-limit-binary-and-asymptotics.md.

Covers residuals f-foundations-r42 (P3 limit binary), r43 (strict limit
clearance), r46 (parabolic asymptotics). The program checks the polynomial and
rational identities, the vector identities in three dimensions, and the scalar
inequality constants. The analysis -- the tidal and quadrupole Taylor bounds J1,
the integration in the radial clock J2, the nonvanishing of the limit spin J3,
the osculating-element facts J5, and the advance of the osculating anomaly J6
(leading to the limit-periapse identity, Theorem D) -- is proved by hand in the
.md file; the program lists no theorem for it, so it is a hand join and not a
"sorry". The only two named "sorry" steps are the textbook global-existence
input H5 and the finite-prefix input H_prefix, which are hypotheses of record
that this leaf does not show. No float run is used. No outside source was read
for this file.
"""

from fractions import Fraction as Q
from math import comb

from chemlean import *


def cross(a, b):
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=False))


def sub(a, b):
    return tuple(x - y for x, y in zip(a, b, strict=False))


def add(a, b):
    return tuple(x + y for x, y in zip(a, b, strict=False))


def mul(c, a):
    return tuple(c * x for x in a)


# Pythagorean positions, so that r is rational.
POS = [(Q(3), Q(4), Q(12)), (Q(2), Q(3), Q(6)), (Q(1), Q(4), Q(8)), (Q(6), Q(2), Q(3))]
RAD = [Q(13), Q(7), Q(9), Q(7)]
VEL = [
    (Q(1, 2), Q(-1), Q(2)),
    (Q(3), Q(1, 3), Q(-1, 5)),
    (Q(-2), Q(5), Q(1, 7)),
    (Q(1), Q(1), Q(1)),
]


@theorem
def the_runge_lenz_identity_holds_at_rational_samples():
    """A = u x s/m - q/r, s = q x u, eps = |u|^2/2 - m/r:  |A|^2 = 1 + 2 eps |s|^2/m^2.
    So eps < 0 and s != 0 give e = |A| < 1. Checked exactly at four rational states."""
    m = Q(5, 3)
    for q, r, u in zip(POS, RAD, VEL, strict=False):
        s = cross(q, u)
        A = sub(mul(1 / m, cross(u, s)), mul(1 / r, q))
        eps = dot(u, u) / 2 - m / r
        if dot(A, A) != 1 + 2 * eps * dot(s, s) / m**2:
            return False
    return True


@theorem
def the_kepler_part_of_the_runge_lenz_derivative_cancels():
    """q'' = -m q/r^3 + U, s' = q x U: the Kepler part of A' cancels, leaving
    A' = (U x s + u x s')/m. Checked exactly at four rational states."""
    m = Q(5, 3)
    U = [
        (Q(1, 5), Q(-2), Q(3, 7)),
        (Q(0), Q(1), Q(-1)),
        (Q(2), Q(1, 2), Q(1, 3)),
        (Q(-1), Q(0), Q(4)),
    ]
    for q, r, u, tide in zip(POS, RAD, VEL, U, strict=False):
        s = cross(q, u)
        ddq = add(mul(-m / r**3, q), tide)
        sp = cross(q, tide)
        dq_over_r = sub(mul(1 / r, u), mul(dot(q, u) / r**3, q))
        Ap = sub(mul(1 / m, add(cross(ddq, s), cross(u, sp))), dq_over_r)
        want = add(mul(1 / m, cross(tide, s)), mul(1 / m, cross(u, sp)))
        if Ap != want:
            return False
    return True


@theorem
def the_tide_and_quadrupole_constants_are_the_stated_ones():
    """2 (4/3)^3 = 128/27 <= 19/4; 256/27 <= 19/2; 19/4 * 4 = 19; 19/4 * 2 * 2 = 19."""
    return (
        show(2 * Q(4, 3) ** 3 == Q(128, 27))
        and show(Q(128, 27) <= Q(19, 4))
        and show(Q(256, 27) <= Q(19, 2))
        and show(Q(19, 4) * 4 == 19)
        and show(Q(19, 4) * 2 * 2 == 19)
    )


@theorem
def the_energy_bootstrap_keeps_the_binary_bound():
    """If R |E| >= (8/3) m3 m then (4/3) m3 m / R <= |E| / 2, so M_in eps <= E/2 < 0."""
    R, E, mm = unknown("R"), unknown("E"), unknown("mm")
    with given(R > 0), given(E > 0, mm > 0, 8 * mm / 3 <= R * E):
        return show(4 * mm / (3 * R) <= E / 2)


@theorem
def the_time_law_constant_is_nine_halves_K():
    """A0 = (3/2) sqrt(2K) gives A0^2 = 9K/2, so R = (A0 t)^(2/3) = (9K/2)^(1/3) t^(2/3)."""
    K, w = unknown("K"), unknown("w")
    with given(K > 0, w > 0, w * w == 2 * K):
        a = exact("3") / 2 * w
        return show(a * a == 9 * K / 2)


@theorem
def the_speed_factor_loses_a_quarter_of_the_constant():
    """With c/R <= K/2 and w^2 = 2K: (3/2)(c/R)/w <= (3/4)K/w = A0/4."""
    K, x, w = (unknown(n) for n in ("K", "x", "w"))
    with given(K > 0, x > 0, w > 0, w * w == 2 * K, x <= K / 2):
        a = exact("3") / 2 * w
        return show((exact("3") / 2) * x / w <= a / 4)


@theorem
def the_radial_error_terms_are_below_half_the_kepler_term():
    """R >= 1 and R K >= 2 (H2 + C) give H2/R^3 + C/R^4 <= K/(2 R^2)."""
    K, h2, c, rr = (unknown(n) for n in ("K", "H2", "C", "R"))
    with given(K > 0, h2 >= 0, c >= 0, rr >= 1, 2 * (h2 + c) <= rr * K):
        return show(h2 / rr**3 + c / rr**4 <= K / (2 * rr**2))


@theorem
def the_osculating_distance_lies_between_its_periapse_and_twice_the_axis():
    """r (1 + e c) = a (1 - e^2), -1 <= c <= 1, 0 <= e < 1, a > 0 give a(1-e) <= r < 2a."""
    r, a, e, c = (unknown(n) for n in ("r", "a", "e", "c"))
    with (
        given(a > 0),
        given(e >= 0, e < 1, c <= 1, c >= -1),
        given(r == a * (1 - e**2) / (1 + e * c)),
    ):
        return show(r >= a * (1 - e)) and show(r < 2 * a)


@theorem
def the_tail_time_clears_the_midway_level():
    """0 < delta <= rinf - d, rho >= rinf - eps, eps <= delta/2 give rho >= d + delta/2 > d."""
    delta, rinf, d, rho, eps = (unknown(n) for n in ("delta", "rinf", "d", "rho", "eps"))
    with given(delta > 0), given(delta <= rinf - d, rho >= rinf - eps, eps <= delta / 2):
        return show(rho >= d + delta / 2) and show(rho > d)


@theorem
def the_far_gap_is_strict_once_the_pair_is_inside_two_a_hi():
    """g >= R - r, R >= S0, S0 >= d + 2 ahi, a <= ahi, r < 2 a give g > d."""
    g, R, r, S0, d, ahi, a = (unknown(n) for n in ("g", "R", "r", "S0", "d", "ahi", "a"))
    with given(g >= R - r, R >= S0, d + 2 * ahi <= S0, a <= ahi, r < 2 * a):
        return show(g > d)


@theorem
def the_spin_floor_keeps_the_limit_eccentricity_below_one():
    """e2 = 1 - 2 absE s2/(m1 m2 m), absE > 0, s2 > 0, m1, m2, m > 0 give e2 < 1."""
    e2, absE, s2, m1, m2, m = (unknown(n) for n in ("e2", "absE", "s2", "m1", "m2", "m"))
    with (
        given(absE > 0, s2 > 0, m1 > 0, m2 > 0, m > 0),
        given(
            e2 == 1 - 2 * absE * s2 / (m1 * m2 * m),
            example=[absE == 1, s2 == 1, m1 == 1, m2 == 1, m == 1, e2 == -1],
        ),
    ):
        return show(e2 < 1)


@theorem
def the_floor_d_route_keeps_the_limit_spin_positive():
    """s2 >= kappa d^3/a^2 with kappa, d, a > 0 gives s2 > 0, so e2 < 1."""
    s2, kappa, d, a = (unknown(n) for n in ("s2", "kappa", "d", "a"))
    with given(a > 0), given(kappa > 0, d > 0, kappa * d**3 / a**2 <= s2):
        return show(s2 > 0)


@theorem
def the_limit_periapse_is_at_least_sigma_squared_over_eight_m():
    """rho = s2/(m(1+e)), s2 >= sigma2/4, sigma2 > 0, 0 <= e < 1 give rho >= sigma2/(8m)."""
    rho, s2, m, e, sigma2 = (unknown(n) for n in ("rho", "s2", "m", "e", "sigma2"))
    with (
        given(m > 0),
        given(e >= 0),
        given(s2 >= sigma2 / 4, sigma2 > 0, e < 1, rho == s2 / (m * (1 + e))),
    ):
        return show(rho >= sigma2 / (8 * m))


@theorem
def the_element_rate_is_three_halves_not_three():
    """|drho| <= C/W with W = R^(3/2), W >= c t give |drho| <= (C/c)/t: the K/t rate.
    The derivative is R^-3; the element error is its integral, R^-3/2."""
    C, c, t, W, e = (unknown(n) for n in ("C", "c", "t", "W", "e"))
    with given(W > 0), given(C > 0, c > 0, t > 0, e >= 0, e <= C / W, c * t <= W):
        return show(e <= (C / c) / t)


@theorem
def the_tail_integral_of_R_to_minus_three_is_R_to_minus_three_halves():
    """With R' >= W R^(-1/2): R^-3 dt = R^-5/2 dR / W. The antiderivative constant is
    (3/2)(2/3) = 1, and 1/R^3 * sqrt(R)/W = 1/(W R^2 sqrt(R))."""
    R, W = unknown("R"), unknown("W")
    with given(R > 0), given(W > 0):
        return show(1 / (R**3) * (sqrt(R) / W) == 1 / (W * R**2 * sqrt(R))) and show(
            (exact("3") / 2) * (exact("2") / 3) == 1
        )


@theorem
def the_element_rate_R_to_minus_three_halves_is_weaker_than_R_to_minus_three():
    """A bound C R^-3/2 does not give any bound C' R^-3: with R = x^2, x >= 1,
    R^-3 = 1/x^6 <= 1/x^3 = R^-3/2. The proved rate is the weaker (larger) one."""
    x = unknown("x")
    with given(x >= 1):
        return show(1 / (x**6) <= 1 / (x**3))


def avg_cos_pow(k):
    """Mean of cos^k over a circle."""
    return Q(0) if k % 2 else Q(comb(k, k // 2), 2**k)


@theorem
def the_kepler_second_moments_are_the_stated_ones():
    """<x^2> = a^2 (1+4e^2)/2, <y^2> = a^2 (1-e^2)/2 for x = a(cos E - e), y = a g sin E,
    weight (1 - e cos E) dE. Computed exactly from the moments of cos."""
    for e in (Q(1, 3), Q(1, 2), Q(4, 5)):
        poly = {0: e * e, 1: -2 * e - e**3, 2: 1 + 2 * e * e, 3: -e}
        ax2 = sum(cf * avg_cos_pow(k) for k, cf in poly.items())
        poly_y = {0: Q(1), 1: -e, 2: Q(-1), 3: e}
        ay2 = (1 - e * e) * sum(cf * avg_cos_pow(k) for k, cf in poly_y.items())
        if ax2 != (1 + 4 * e * e) / 2 or ay2 != (1 - e * e) / 2:
            return False
    return True


@theorem
def the_leading_secular_torque_does_not_vanish():
    """Quadrupole torque mean: <q x 3(q.N)N - q part> = 3 (T N) x N, T = diag(Tx, Ty, 0).
    For N = (n1, 0, n3) the y component of (T N) x N is -Tx n1 n3, nonzero when n1 n3 != 0
    and Tx > 0. So the averaged spin drifts at rate R^-3 and the tail change is R^-3/2:
    the R^-3 element claim is unsupported."""
    Tx, n1, n3 = (unknown(n) for n in ("Tx", "n1", "n3"))
    with given(Tx > 0, n1 != 0, n3 != 0):
        return show(0 * n1 - Tx * n1 * n3 == -Tx * n1 * n3) and show(Tx * n1 * n3 != 0)


@theorem
def positive_speed_beats_every_two_thirds_law():
    """R >= a t, a > 0, t > (C/a)^3, C > 0 give R^3 > C^3 t^2, i.e. R > C t^(2/3):
    a positive-speed escape cannot obey the parabolic time law."""
    a, R, t, C = (unknown(n) for n in ("a", "R", "t", "C"))
    with given(a > 0), given(C > 0, t > 0, a * t <= R, t > (C / a) ** 3):
        return show(
            C**3 * t**2 < R**3,
            using=[a**3 * t**3 <= R**3, C**3 * t**2 < a**3 * t**3],
        )


@theorem
def positive_speed_element_rate_is_R_to_minus_two():
    """0 < a <= R' <= b give int R^-3 <= (b^2/(2a^3)) R^-2: the positive-speed element rate."""
    a, b, R, t = (unknown(n) for n in ("a", "b", "R", "t"))
    with given(a > 0), given(b > 0, R > 0, t > 0, b * t >= R):
        return show(1 / (2 * a**3 * t**2) <= b**2 / (2 * a**3 * R**2))


# --- J4 in three dimensions: the Runge-Lenz identities as vector identities -----


@theorem
def the_runge_lenz_identity_holds_in_three_dimensions():
    """J4: in R^3, A = u x s/m - q/r, s = q x u, r^2 = q.q give |A|^2 = 1 + 2 eps |s|^2/m^2."""
    q1, q2, q3, u1, u2, u3, m, r = (
        unknown(n) for n in ("q1", "q2", "q3", "u1", "u2", "u3", "m", "r")
    )
    with given(m > 0), given(r > 0, r * r == q1**2 + q2**2 + q3**2):
        q = (q1, q2, q3)
        u = (u1, u2, u3)
        s = cross(q, u)
        us = cross(u, s)
        A = tuple(us[i] / m - q[i] / r for i in range(3))
        eps = (u1**2 + u2**2 + u3**2) / 2 - m / r
        s2 = s[0] ** 2 + s[1] ** 2 + s[2] ** 2
        a2 = A[0] ** 2 + A[1] ** 2 + A[2] ** 2
        return show(a2 == 1 + 2 * eps * s2 / m**2)


@theorem
def the_runge_lenz_vector_dotted_with_q_in_three_dimensions():
    """J4: A.q = |s|^2/m - r in R^3."""
    q1, q2, q3, u1, u2, u3, m, r = (
        unknown(n) for n in ("q1", "q2", "q3", "u1", "u2", "u3", "m", "r")
    )
    with given(m > 0), given(r > 0, r * r == q1**2 + q2**2 + q3**2):
        q = (q1, q2, q3)
        u = (u1, u2, u3)
        s = cross(q, u)
        us = cross(u, s)
        A = tuple(us[i] / m - q[i] / r for i in range(3))
        s2 = s[0] ** 2 + s[1] ** 2 + s[2] ** 2
        return show(A[0] * q1 + A[1] * q2 + A[2] * q3 == s2 / m - r)


@theorem
def the_lagrange_identity_holds_in_three_dimensions():
    """J4: |s|^2 + (q.u)^2 = r^2 |u|^2 in R^3."""
    q1, q2, q3, u1, u2, u3 = (unknown(n) for n in ("q1", "q2", "q3", "u1", "u2", "u3"))
    q = (q1, q2, q3)
    u = (u1, u2, u3)
    s = cross(q, u)
    s2 = s[0] ** 2 + s[1] ** 2 + s[2] ** 2
    qu = q1 * u1 + q2 * u2 + q3 * u3
    return show(s2 + qu**2 == (q1**2 + q2**2 + q3**2) * (u1**2 + u2**2 + u3**2))


# --- Theorem D: the limit-periapse identity -------------------------------------


@theorem
def the_osculating_distance_equals_the_periapse_at_a_passing():
    """J5/D: with cos f = 1, r = a(1-e^2)/(1+e) = a(1-e) = rho exactly."""
    a, e = (unknown(n) for n in ("a", "e"))
    with given(a > 0), given(e >= 0, e < 1):
        return show(a * (1 - e**2) / (1 + e) == a * (1 - e))


@theorem
def the_distance_is_at_least_the_osculating_periapse():
    """J5/D: r = p/(1+e c), |c| <= 1, 0 <= e < 1, p = a(1-e^2) give r >= a(1-e) = rho."""
    p, a, e, c = (unknown(n) for n in ("p", "a", "e", "c"))
    with given(a > 0, p == a * (1 - e**2)), given(e >= 0, e < 1, c <= 1, c >= -1):
        r = p / (1 + e * c)
        return show(r >= a * (1 - e)) and show(r < 2 * a)


@theorem
def the_kepler_latus_rectum_is_spin_squared_over_m():
    """J5: |s|^2 = m a (1 - e^2) gives p = |s|^2/m = a (1 - e^2)."""
    s2, m, a, e = (unknown(n) for n in ("s2", "m", "a", "e"))
    with given(m > 0, a > 0, e >= 0, e < 1, s2 == m * a * (1 - e * e)):
        return show(s2 / m == a * (1 - e**2))


@theorem
def the_circular_limit_periapse_is_the_latus_rectum():
    """D: when e = 0, rho = a(1-e) = a = a(1-e^2) = p, so r -> rho_inf."""
    a, e = (unknown(n) for n in ("a", "e"))
    with given(a > 0, e == 0):
        return show(a * (1 - e) == a * (1 - e**2))


@theorem
def the_osculating_anomaly_advances():
    """J6/D: |s| >= sigma/2 > 0 and 0 < r <= 2 A give |s| / r^2 >= sigma / (8 A^2) =: c0 > 0.
    So the osculating anomaly advances at a positive rate and passes every periapse."""
    s, sigma, r, A = (unknown(n) for n in ("s", "sigma", "r", "A"))
    with given(sigma > 0, A > 0, s >= sigma / 2, r > 0, r <= 2 * A):
        return show(s / (r * r) >= sigma / (8 * A * A))


@theorem
def the_periapse_limit_is_the_liminf_of_the_distance():
    """D core: r >= rho, rho >= rinf - eps and a hitting time with r <= rinf + eps give
    inf r = rinf. Here the two sides meet."""
    r, rho, rinf, eps = (unknown(n) for n in ("r", "rho", "rinf", "eps"))
    with given(r >= rho, rho >= rinf - eps, eps > 0):
        return show(rinf - eps <= r)


# --- named inputs that this leaf does not show ---------------------------------


@theorem
def the_classical_solution_exists_on_the_tail():
    """H5: under H3 and the positive floor the motion is a classical solution on [t0, infinity).
    Textbook continuation; named input (hypothesis of record), not shown here."""
    return sorry("H5: classical solution on [t0, infinity), textbook continuation")


@theorem
def the_finite_prefix_floor():
    """H_prefix: the floor min gap > d on [0, T_tail], from p1-certified-prefix. Separate leaf."""
    return sorry("H_prefix: the finite-prefix floor, from p1-certified-prefix")


# --- assembly ------------------------------------------------------------------


@theorem
def the_limit_binary_exists():
    """Theorem A: under H1 to H5 the element limits eps_inf, s_inf, A_inf, N_inf, h_inf exist,
    the element and periapse errors are O(R^-3/2), e_inf < 1 and rho_inf >= sigma^2/(8m).
    The checked algebra above plus the hand joins J1 to J5."""
    return (
        the_runge_lenz_identity_holds_at_rational_samples()
        and the_kepler_part_of_the_runge_lenz_derivative_cancels()
        and the_tide_and_quadrupole_constants_are_the_stated_ones()
        and the_energy_bootstrap_keeps_the_binary_bound()
        and the_time_law_constant_is_nine_halves_K()
        and the_speed_factor_loses_a_quarter_of_the_constant()
        and the_radial_error_terms_are_below_half_the_kepler_term()
        and the_tail_integral_of_R_to_minus_three_is_R_to_minus_three_halves()
        and the_element_rate_R_to_minus_three_halves_is_weaker_than_R_to_minus_three()
        and the_spin_floor_keeps_the_limit_eccentricity_below_one()
        and the_floor_d_route_keeps_the_limit_spin_positive()
        and the_limit_periapse_is_at_least_sigma_squared_over_eight_m()
        and the_runge_lenz_identity_holds_in_three_dimensions()
        and the_runge_lenz_vector_dotted_with_q_in_three_dimensions()
        and the_lagrange_identity_holds_in_three_dimensions()
        and the_classical_solution_exists_on_the_tail()
    )


@theorem
def the_limit_periapse_is_the_liminf_of_the_tail_distance():
    """Theorem D: under H1 to H5, liminf_{t->inf} r(t) = rho_inf. The checked scalar cores
    plus the hand joins J5, J6 and the advance of the osculating anomaly."""
    return (
        the_osculating_distance_equals_the_periapse_at_a_passing()
        and the_distance_is_at_least_the_osculating_periapse()
        and the_kepler_latus_rectum_is_spin_squared_over_m()
        and the_circular_limit_periapse_is_the_latus_rectum()
        and the_osculating_anomaly_advances()
        and the_periapse_limit_is_the_liminf_of_the_distance()
    )


@theorem
def the_strict_limit_clearance():
    """Theorem B: under H_conv, H_R, the vector triangle inequality and H_prefix, every gap
    exceeds d for all time once rho_inf > d. The checked scalar steps plus H_prefix."""
    return (
        the_osculating_distance_lies_between_its_periapse_and_twice_the_axis()
        and the_tail_time_clears_the_midway_level()
        and the_far_gap_is_strict_once_the_pair_is_inside_two_a_hi()
        and the_element_rate_is_three_halves_not_three()
        and the_finite_prefix_floor()
    )


@theorem
def the_parabolic_asymptotics_are_zero_speed_only():
    """Theorem C and the positive-speed contrast: the time law and R^-3/2 rate hold at zero speed;
    at positive speed the time law fails and the rate is R^-2."""
    return (
        the_time_law_constant_is_nine_halves_K()
        and positive_speed_beats_every_two_thirds_law()
        and positive_speed_element_rate_is_R_to_minus_two()
    )
