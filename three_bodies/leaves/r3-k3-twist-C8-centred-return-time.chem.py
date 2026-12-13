"""Scalar steps of the C^8 centred return time (round 3, leaf of k3-twist, second attempt).

Joins by reading (no program checks them); the markdown lists them:
* EXACT_CHI: dchi/dtime = sqrt(K q0) p^3 xi^2 with xi = W/q0 (note 185 section 3, the outer clock);
* CANON: (lambda, I) canonical and only F depends on lambda (note 185 (1));
* ALIGN: the section sits near periapsis, |psi| <= pi/3 at the start (note 185 section 3);
* h63 steps 3a to 3c (W_f >= c d, derivatives of 1/W_f are O(1/W_f)), proved there by hand;
* smooth dependence of an ODE flow on data, with Gronwall bounds (textbook, not looked up).
Named sorries (pointwise statements about the vector field, read from note 185 section 3, 4):
* SLOW, N185_4, ETA_SMOOTH; and G6 = note 185 (6), quoted.
Everything else below is a scalar identity or inequality.
"""

from chemlean import *

# ------------------------------------------------------------ the time integrand is exact up to smooth factors


@theorem
def the_time_per_unit_chi_is_q_to_the_three_halves_over_root_k_p_cubed_w_squared():
    """dtime/dchi = 1/(sqrt(K q) p^3 xi^2) with xi = W/q. Squared: 1/(K q p^6 (W/q)^4) = q^3/(K p^6 W^4),
    the square of q^(3/2)/(sqrt(K) p^3 W^2). Everything is positive, so squaring is exact."""
    q, k, p, w = (unknown(n, above=0) for n in ("q", "K", "p", "W"))
    return show(1 / (k * q * p**6 * (w / q) ** 4) == q**3 / (k * p**6 * w**4))


@theorem
def the_period_main_term_has_no_q_and_no_action():
    """Main term of p^3 T: (q^(3/2)/sqrt K) 2 pi (1 - e^2)^(-3/2) with 1 - e^2 = 2 q D/(rho K).
    Squared and without 2 pi: (q^3/K) (rho K/(2 q D))^3 = K^2 (rho/(2 D))^3. No q, no I."""
    q, k, rho, dd = (unknown(n, above=0) for n in ("q", "K", "rho", "D"))
    one_minus_e2 = 2 * q * dd / (rho * k)
    return show((q**3 / k) / one_minus_e2**3 == k**2 * (rho / (2 * dd)) ** 3)


@theorem
def the_inner_action_cube_cancels_when_turns_are_turned_into_time():
    """T = 2 pi I^3 omega up to the rate correction. If p^3 omega = (K/I^3) M then p^3 T = 2 pi K M."""
    action, k, m = (unknown(n, above=0) for n in ("I", "K", "M"))
    return show(action**3 * (k / action**3) * m == k * m)


@theorem
def the_literal_prefactor_for_the_time_is_off_by_the_cube_of_the_action():
    """Task wording: p^3 T = 2 pi (K/I^3) M. The right one is 2 pi K M. The ratio is I^3.
    With E = -1/2 (Iinf = 1) and x = p^2 t > 0, I^3 = (1 + x)^3 > 1 + 3 x: not 1 + O(p^4) once t > C p^2."""
    x = unknown("x", above=0)
    return show((1 + x) ** 3 > 1 + 3 * x)


# ------------------------------------------------------------ the relative factors have no pole at W = 0


@theorem
def the_eccentricity_shift_over_the_frozen_denominator_is_relative_p4():
    """F2 of the md. g = e0^2 - e_f^2 = 2 (q_f - q0) D/(rho K) has size <= A p4 d (p4 = p^4), s = e0 + e_f >= 1,
    W_f >= c d. Then (W0 - W_f)/W_f = g cos(psi)/(s W_f) is at most A p4/c in size: d cancels."""
    g, s, w = unknown("g"), unknown("s"), unknown("W")
    a, c, d, p4 = (unknown(n, above=0) for n in ("A", "c", "d", "p4"))
    with given(g <= a * p4 * d, g >= -a * p4 * d, s >= 1, w >= c * d):
        return show(g / (s * w) <= a * p4 / c) and show(g / (s * w) >= -a * p4 / c)


@theorem
def the_rate_correction_has_no_pole_in_the_psi_integrand():
    """ETA: the rate correction is p^6 xi^3 times a smooth factor, xi = W/q. Times the time integrand
    q^(3/2)/(sqrt K W^2) it is p^6 W q^(-3/2)/sqrt K times that factor: a positive power of W.
    Squared: (p^6 (W/q)^3)^2 q^3/(K W^4) = p^12 W^2/(q^3 K)."""
    q, k, p, w = (unknown(n, above=0) for n in ("q", "K", "p", "W"))
    return show((p**6 * (w / q) ** 3) ** 2 * q**3 / (k * w**4) == p**12 * w**2 / (q**3 * k))


@theorem
def the_turns_correction_is_below_p4_relative_to_the_period():
    """The turns correction is absolute C p^6; the period is at least c d^(-3/2). Relative: p^6 d^(3/2) <= p^4
    for 0 < p <= 1 and 0 < d^(3/2) <= 1."""
    p, d32 = unknown("p", above=0), unknown("d32", above=0)
    with given(p <= 1, d32 <= 1):
        return show(p**6 * d32 <= p**4)


@theorem
def the_end_of_the_circuit_moves_at_most_twice_as_fast_as_the_apsis():
    """IFT for psi_end + phi(psi_end) = theta_s + 2 pi: d psi_end = -(d phi)/(1 + phi_psi). With |phi_psi| <= 1/2,
    1/(1 + phi_psi) lies in (0, 2]."""
    f = unknown("f")
    with given(f <= 1 / 2, f >= -1 / 2):
        return show(1 / (1 + f) <= 2) and show(1 / (1 + f) > 0)


@theorem
def the_quotient_of_two_relative_errors_is_a_relative_error():
    """(1 + r)/(1 + m) - 1 = (r - m)/(1 + m), and 1 + m >= 1/2 for |m| <= 1/2."""
    r, m = unknown("r"), unknown("m")
    with given(m <= 1 / 2, m >= -1 / 2, r <= 1, r >= -1):
        q = (r - m) / (1 + m)
        return show(q * (1 + m) == r - m) and show(1 + m >= 1 / 2)


# ------------------------------------------------------------ the prefactor in the centred variable


@theorem
def the_log_derivative_of_the_prefactor_scalar_is_small_in_j():
    """c(t) = Iinf^(3/2) (1 + a j)^(-3/2), a = p^2 d/(2 Iinf). Its j-log-derivative is -(3/2) a/(1 + a j),
    at most (3/2) a = (3/4) p^2 d/Iinf in size. No eta term: Iinf^(3/2) is constant in j."""
    a, j = unknown("a", above=0), unknown("j", above=0)
    value = (3 / 2) * a / (1 + a * j)
    return show(value <= (3 / 2) * a) and show(value > 0)


@theorem
def the_log_derivative_of_the_main_term_in_j_is_bounded_on_the_band():
    """log of the main term is -(3/2)(log j + log g(j)) + const: the d-power is a constant. The first
    j-derivative -3/(2j) is at most 3/2 in size for j >= 1."""
    j = unknown("j", above=0)
    with given(j >= 1):
        return show(3 / (2 * j) <= 3 / 2)


# ------------------------------------------------------------ the sign condition of h43, in the centred chart


@theorem
def the_derivative_of_the_remainder_is_below_a_quarter_of_the_shear_with_no_d():
    """Q = K (rho/2)^(3/2) d^(-5/2). |Rem'| <= 4 Q e4 (md section 6); m_d = (3/2) Q 6^(-5/2) >= (3/2) Q/89.
    So |Rem'| <= m_d/4 once e4 <= 3/2848."""
    q, e4 = unknown("Q", above=0), unknown("e4", above=0)
    with given(e4 <= exact("3/2848")):
        return show(4 * q * e4 <= (3 / 2) * q / 89 / 4)


@theorem
def six_to_the_five_halves_is_below_eighty_nine():
    """6^5 = 7776 < 89^2 = 7921, so 6^(5/2) < 89."""
    return show(6**5 < 89**2)


# ------------------------------------------------------------ the exponentially small error against the width


@theorem
def the_power_loss_in_the_width_is_absorbed_by_the_exponential_when_a_b_is_below_b0():
    """eps = p d, L = log d >= -a u, u = 1/p^3, B > 0: -B L - b0 u <= -(b0 - a B) u."""
    big_l, u, a, b, b0 = (unknown(n) for n in ("L", "u", "a", "B", "b0"))
    with given(b > 0, u > 0, big_l >= -a * u):
        return show(-b * big_l - b0 * u <= -(b0 - a * b) * u)


@theorem
def the_twist_scale_makes_the_threshold_a_times_b_minus_three_halves_below_b0():
    """Against the twist scale p^(-3) d^(-3/2): (3/2 - B) L - b0 u <= -(b0 - a (B - 3/2)) u for B > 3/2."""
    big_l, u, a, b, b0 = (unknown(n) for n in ("L", "u", "a", "B", "b0"))
    with given(b > 3 / 2, u > 0, big_l >= -a * u):
        return show((3 / 2 - b) * big_l - b0 * u <= -(b0 - a * (b - 3 / 2)) * u)


@theorem
def eight_t_derivatives_cost_d_to_the_minus_eight_and_the_prefactor_three_halves():
    """t = d j: a C^8(j) bound e4 is a C^8(t) bound e4 d^(-8); with the prefactor d^(-3/2), B_R = 19/2."""
    return show(8 + 3 / 2 == 19 / 2)


# ------------------------------------------------------------ named inputs: pointwise facts about the field


@theorem
def input_slow_the_psi_field_is_smooth_through_w_zero():
    """SLOW (md section 3): with F omitted and psi as clock, the slow state y (z, q0, phi, the outer
    elements) obeys dy/dpsi = G(psi, t, y) with G C^9-bounded uniformly in p, and t in [0, 6 d0] including
    W -> 0; the q0 and phi components and dpsi/dchi - 1 are p^4 times C^9-bounded functions (c = O(p))."""
    return sorry("SLOW: note 185 section 3, read; pointwise smoothness of the slow field, not reproved")


@theorem
def input_n185_4_w_over_w0_is_one_plus_p4_w0_squared_times_smooth():
    """N185_4: W = W0 (1 + p^4 W0^2 k(psi, t, y)), k C^9-bounded (note 185 (4))."""
    return sorry("N185_4: note 185 (4), read; the energy root near e = 1, not reproved")


@theorem
def input_eta_smooth_the_rate_correction_is_p6_xi3_times_smooth():
    """ETA_SMOOTH: the longitude rate in turns is 1/(2 pi I^3) + p^6 xi^3 h(psi, t, y), h C^9-bounded."""
    return sorry("ETA_SMOOTH: note 185 section 4 first lines, read; not reproved")


@theorem
def input_g6_f_is_exponentially_small_in_c8():
    """G6 = note 185 (6): F restored changes the circuit map in C^8(lambda, j, z) by C eps^(-B) exp(-b0/p^3)."""
    return sorry("G6: note 185 (6), read, a Gronwall argument by hand; quoted here, not reproved")
