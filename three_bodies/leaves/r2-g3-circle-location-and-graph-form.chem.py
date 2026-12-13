"""Scalar steps of leaf r2-g3-circle-location-and-graph-form (Z4 of h5, notes 184 s4, 185 s4-s5).

Joins by reading, not checked here (listed in the .md file): formula (5) and its
relative error in the lambda derivative, that G is a degree one twist map (so
lambda_+ - lambda lifts to a function on the cylinder), that r is C^1 on B, and
that the invariant circle lies in |r| <= 1 (Herman type theorem, note 184 s4).
Checked here: only the arithmetic. The intermediate value theorem is `sorry`,
proved in words in the .md file.
"""

from chemlean import *


@theorem
def the_band_abs_r_at_most_one_has_half_width_three_twentieths():
    """r(j) >= m h - s (h = |j - 7/2|), m >= 10, s <= 1/2, r(j) <= 1 give h <= 3/20."""
    m, s, h, rr = (unknown(n) for n in ("m", "s", "h", "r"))
    with given(m >= 10, s <= 1 / 2, h >= 0, rr >= m * h - s, rr <= 1):
        return show(h <= 3 / 20)


@theorem
def the_band_half_width_in_general_is_one_plus_s_over_m():
    """r >= m h - s and r <= 1 give m h <= 1 + s."""
    m, s, h, rr = (unknown(n) for n in ("m", "s", "h", "r"))
    with given(m > 0, h >= 0, rr >= m * h - s, rr <= 1):
        return show(m * h <= 1 + s)


@theorem
def the_ends_of_the_box_are_outside_the_band():
    """At |j - 7/2| = 3/2, m >= 10, |r(7/2)| <= 1/2 give |r| >= 14.5 > 1 (one sign)."""
    m, s, rr = (unknown(n) for n in ("m", "s", "r"))
    with given(m >= 10, s <= 1 / 2, rr >= m * (3 / 2) - s):
        return show(rr >= 29 / 2) and show(rr > 1)


@theorem
def the_zero_of_r_minus_rho_is_within_three_twentieths_of_the_middle():
    """|r(7/2)| <= 1/2, |rho| <= 1, m h <= |r(c) - r(7/2)| = |rho - r(7/2)| <= 3/2 give h <= 3/20."""
    m, h, rho, r0 = (unknown(n) for n in ("m", "h", "rho", "r0"))
    with given(m >= 10, h >= 0, m * h <= rho - r0, rho <= 1, r0 >= -1 / 2):
        return show(h <= 3 / 20)


@theorem
def the_graph_function_is_lipschitz():
    """m u <= k m v + L v (u = |c - c'|, v = |lambda - lambda'|) give u <= (k + L/m) v."""
    m, u, v, k, ell = (unknown(n) for n in ("m", "u", "v", "k", "L"))
    with given(m > 0, u >= 0, v >= 0, m * u <= k * m * v + ell * v):
        return show(u <= (k + ell / m) * v)


@theorem
def the_twist_in_j_is_at_least_ten_when_the_increment_is_large():
    """|d_j r| >= (k - q) w with k = 3/(2j) >= 3/10 on j <= 5, q <= 1/800, w >= 34 gives >= 10 (the error q is included)."""
    w, k, q = (unknown(n) for n in ("w", "k", "q"))
    with given(k >= 3 / 10, q >= 0, q <= 1 / 800, w >= 34):
        return show((k - q) * w >= 10)


@theorem
def the_lambda_to_j_ratio_against_the_smallest_j_slope_needs_a_factor_eleven():
    """a <= 4 q B, B = max |r_j| <= 11 m (m = min |r_j|; (5/2)^(5/2) = 9.88 on [2,5]), q <= 1/10000 give a <= m/200."""
    q, a, bb, m = (unknown(n) for n in ("q", "a", "B", "m"))
    with given(q >= 0, q <= 1 / 10000, m > 0, bb >= 0, bb <= 11 * m, a <= 4 * q * bb):
        return show(a <= m / 200)


@theorem
def one_factor_of_d_turns_the_t_derivative_into_the_j_derivative():
    """With u = d^(1/2): j = t/d, d/dj = d d/dt; t-twist d^(-5/2) = u^-5, j-twist d u^-5 = u^2 u^-5 = u^-3 = d^(-3/2)."""
    u = unknown("u", above=0)
    return show(u**2 * u ** (-5) == u ** (-3))


@theorem
def the_j_twist_exponent_is_three_halves_at_fixed_j():
    """With u = d^(1/2) and v = j^(1/2): (d j)^(-3/2) = (u v)^-3 = u^-3 v^-3, so d enters only as d^(-3/2)."""
    u, v = unknown("u", above=0), unknown("v", above=0)
    return show((u * v) ** (-3) == u ** (-3) * v ** (-3))


@theorem
def the_ratio_of_lambda_to_j_derivative_is_scale_free_and_small():
    """|d_lambda omega| <= q w, |d_j omega| >= (3/10 - q) w, q <= 1/800 give ratio <= 4 q <= 1/200."""
    q, w, a, b = (unknown(n) for n in ("q", "w", "a", "b"))
    with given(q >= 0, q <= 1 / 800, w > 0, a <= q * w, b >= (3 / 10 - q) * w, a >= 0):
        return show(a <= (1 / 200) * b)


@theorem
def a_fixed_bound_on_lambda_derivative_needs_p_d_to_the_minus_three_halves_small():
    """|d_lambda r| <= q w with w = A p^-3 d^(-3/2), q = c p^4: q w = c A p d^(-3/2); it is <= 1/20 iff d^(3/2) >= 20 c A p."""
    c, a, p, u = (unknown(n, above=0) for n in ("c", "A", "p", "u"))
    with given(u**3 >= 20 * c * a * p):
        return show(c * p**4 * (a * p ** (-3) * u ** (-3)) <= 1 / 20)


@theorem
def the_circle_graph_exists_by_the_intermediate_value_theorem():
    """r(., lambda) - rho(lambda) is continuous and changes sign on [2,5]; a zero exists."""
    return sorry("intermediate value theorem on a continuous function of one variable; proved in words in the .md, section 3")
