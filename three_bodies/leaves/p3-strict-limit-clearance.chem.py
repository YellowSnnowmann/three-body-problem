"""Lemma p3-strict-limit-clearance: scalar checks of the tail floor when rho_inf > d.

Joins by reading, not checked by this program (see p3-strict-limit-clearance.md):
- The inner pair has osculating Kepler elements (a, e, f) of its relative two-body problem
  (total mass m_i + m_j), so r = a (1 - e^2) / (1 + e cos f) holds at every time with a > 0, 0 <= e < 1.
- The hypothesis H_conv of p3-limit-binary-exists with explicit constants: |a(t) (1 - e(t)) - rho_inf| <= eps(t),
  a(t) <= a_hi, and the pair stays bound (a > 0, 0 <= e < 1), for t >= T0 >= t_c, with eps decreasing and eps(t) -> 0.
- The hypothesis H_R: R(t) >= S0 for all t >= t_c.
- |x_k - x_i| >= R - |x_i - c| and |x_i - c| <= r (vector triangle inequality).
Sources: notes 101 and 103: read first page only. Nothing rests on them.
"""

from chemlean import *

r, a, e, c, rho, rinf, d, eps, delta = [unknown(s) for s in ("r", "a", "e", "c", "rho", "rinf", "d", "eps", "delta")]
K, t, Tt, T0, R, S0, ahi, g = [unknown(s) for s in ("K", "t", "Tt", "T0", "R", "S0", "ahi", "g")]


@theorem
def a_kepler_distance_is_at_least_its_osculating_periapse():
    """r (1 + e c) = a (1 - e^2), c = cos f <= 1, 0 <= e < 1, a > 0 give r >= a (1 - e).
    This holds at every time for the osculating orbit. No averaging is needed."""
    with given(a > 0, e >= 0, e < 1, c <= 1, c >= -1):
        with given(r == a * (1 - e**2) / (1 + e * c), example=[a == 1, e == 0, c == 1, r == 1]):
            return show(r >= a * (1 - e))


@theorem
def a_kepler_distance_is_at_most_twice_the_semimajor_axis():
    """r (1 + e c) = a (1 - e^2), c >= -1, 0 <= e < 1 give r <= a (1 + e) < 2 a."""
    with given(a > 0, e >= 0, e < 1, c >= -1, c <= 1):
        with given(r == a * (1 - e**2) / (1 + e * c), example=[a == 1, e == 0, c == 1, r == 1]):
            return show(r <= a * (1 + e))


@theorem
def the_osculating_periapse_clears_the_midway_level():
    """0 < delta <= rinf - d, rho >= rinf - eps, eps <= delta / 2 give rho >= d + delta / 2 > d."""
    with given(delta > 0, delta <= rinf - d, rho >= rinf - eps, eps <= delta / 2,
               example=[delta == 2, rinf == 3, d == 1, rho == 3, eps == 0]):
        return show(rho >= d + delta / 2)


@theorem
def the_tail_time_for_a_rate_K_over_t_is_two_K_over_delta():
    """eps(t) = K / t, K > 0, delta > 0, t >= 2 K / delta give eps(t) <= delta / 2."""
    with given(K > 0, delta > 0, t > 0):
        with given(t >= 2 * K / delta, example=[K == 1, delta == 1, t == 2]):
            return show(K / t <= delta / 2)


@theorem
def the_far_body_is_at_least_d_from_each_member_once_R_exceeds_d_plus_twice_a():
    """g >= R - r, R >= S0, S0 >= d + 2 ahi, r < 2 a, a <= ahi give g > d. Strict because r < 2 a."""
    with given(R >= S0, S0 >= d + 2 * ahi, a <= ahi, r < 2 * a, g >= R - r):
        with given(example=[R == 10, S0 == 10, d == 1, ahi == 4, a == 4, r == 7, g == 3]):
            return show(g > d)


@theorem
def the_levels_chain_into_one_floor_after_the_tail_time():
    """The inner gap is >= d + delta / 2 and the outer gaps are > d, so the minimum over the tail is > d."""
    with given(delta > 0, r >= d + delta / 2, g > d, example=[delta == 1, r == 3, d == 1, g == 2]):
        return show(min(r, g) > d)


@theorem
def the_osculating_elements_converge_with_explicit_rate():
    """H_conv: a(t) (1 - e(t)) -> rinf with explicit eps(t), a(t) <= ahi. This is p3-limit-binary-exists with
    constants. Not shown here: it is the open input of this lemma."""
    return sorry("the_osculating_elements_converge_with_explicit_rate")


@theorem
def the_far_body_stays_beyond_S0_after_the_crossing():
    """H_R: R(t) >= S0 for all t >= t_c. Radial speed is positive at the crossing but monotone growth is not
    shown. Needs the escape side of P2."""
    return sorry("the_far_body_stays_beyond_S0_after_the_crossing")


@theorem
def the_vector_triangle_inequality_for_the_far_gap():
    """|x_k - x_i| >= |x_k - c| - |x_i - c| and |x_i - c| = m_j r / (m_i + m_j) <= r. Textbook."""
    return sorry("the_vector_triangle_inequality_for_the_far_gap")


@theorem
def the_finite_interval_from_the_crossing_to_the_tail_time():
    """p1-certified-prefix gives the floor on [0, T_tail] as a finite enclosure. Separate leaf."""
    return sorry("the_finite_interval_from_the_crossing_to_the_tail_time")
