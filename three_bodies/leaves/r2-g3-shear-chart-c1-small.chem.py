"""Scalar steps of leaf r2-g3-shear-chart-c1-small (Z4 of h5, J6 of h42; notes 184 s4, 185 s4).

Joins by reading, not checked here (listed in the .md file): that the return map on the
graph is a shear plus an error of C^5 size eps (J5 of h42), that the shear twist has
C^5 size M <= p^-c with c independent of the order J (J7), and formula (5) of note 185.
Checked here: only the arithmetic of the chart, of the C^0 and C^1 bounds, of the exponent
count, and of the d-range. The Faa di Bruno step for the C^4 norm is by hand (the .md,
section 5).
"""

from chemlean import *


@theorem
def the_slope_of_r_in_j_stays_at_least_ten():
    """|omega'| >= 11 and |e1_j| <= eps <= 1/100 give |r_j| >= 10."""
    m0, eps, rj = (unknown(n) for n in ("m0", "eps", "rj"))
    with given(m0 >= 11, eps >= 0, eps <= 1 / 100, rj >= m0 - eps):
        return show(rj >= 10)


@theorem
def the_box_ends_are_beyond_two_in_r():
    """r(7/2) >= -s, s <= 51/100 (offset 1/2 plus eps), slope >= 10, half width 26/100 give r >= 2."""
    s, rr = (unknown(n) for n in ("s", "r"))
    with given(s <= 51 / 100, rr >= 10 * (26 / 100) - s):
        return show(rr >= 2)


@theorem
def the_preimage_of_abs_r_at_most_two_is_within_0_251():
    """r >= 10 h - s, r <= 2, s <= 51/100 give h <= 251/1000, which is below 26/100."""
    s, h, rr = (unknown(n) for n in ("s", "h", "r"))
    with given(h >= 0, s <= 51 / 100, rr >= 10 * h - s, rr <= 2):
        return show(h <= 251 / 1000) and show(h <= 26 / 100)


@theorem
def the_preimage_is_within_0_21_when_the_offset_is_free():
    """With gamma_0 free, s <= 1/100: r <= 2 and slope >= 10 give h <= 0.201 <= 0.21."""
    s, h, rr = (unknown(n) for n in ("s", "h", "r"))
    with given(h >= 0, s <= 1 / 100, rr >= 10 * h - s, rr <= 2):
        return show(h <= 21 / 100)


@theorem
def the_image_of_the_chart_stays_in_the_domain():
    """h <= 251/1000 and a drift |e2| <= 1/100 give a new distance <= 0.261 < 0.4."""
    h, e = (unknown(n) for n in ("h", "e"))
    with given(h <= 251 / 1000, e <= 1 / 100):
        return show(h + e <= 261 / 1000) and show(h + e < 4 / 10)


@theorem
def the_c0_bound_is_at_most_a_quarter():
    """|phi| <= (M + 2) eps, M >= 11, M eps <= 1/12 give |phi| <= 13/132 <= 1/4."""
    m, eps, ph = (unknown(n) for n in ("M", "eps", "phi"))
    with given(m >= 11, eps >= 0, m * eps <= 1 / 12, ph <= (m + 2) * eps):
        return show(ph <= 1 / 4)


@theorem
def the_c1_total_is_at_most_a_quarter():
    """Sum of C^0 (M+2) eps and the partials 0.32 M eps and 1.21 M eps, M >= 11, M eps <= 1/12: below 1/4."""
    m, eps, tot = (unknown(n) for n in ("M", "eps", "tot"))
    with given(m >= 11, eps >= 0, m * eps <= 1 / 12, tot <= (m + 2) * eps + 32 / 100 * m * eps + 121 / 100 * m * eps):
        return show(tot <= 1 / 4)


@theorem
def the_partial_in_j_is_below_three_point_two_m_eps():
    """2 M eps + eps (M + 11/10) + eps <= 3.2 M eps when M >= 11 (so 2.2 eps <= 0.2 M eps)."""
    m, eps = unknown("M"), unknown("eps")
    with given(m >= 11, eps >= 0):
        return show(2 * m * eps + eps * (m + 11 / 10) + eps <= 32 / 10 * m * eps)


@theorem
def the_partial_in_lambda_is_below_one_point_two_one_m_eps():
    """M eps + 1.02 eps + eps + (3.2 M eps)(eps/10) <= 1.21 M eps for M >= 11, eps <= 1/100."""
    m, eps = unknown("M"), unknown("eps")
    with given(m >= 11, eps >= 0, eps <= 1 / 100):
        return show(m * eps + 102 / 100 * eps + eps + (32 / 10 * m * eps) * (eps / 10) <= 121 / 100 * m * eps)


@theorem
def the_inverse_derivative_degree_grows_by_two_each_order():
    """degree d_k = 2k - 1 satisfies d_1 = 1 and d_(k+1) = d_k + 2."""
    k = unknown("k")
    return show(2 * (k + 1) - 1 == (2 * k - 1) + 2) and show(2 * 1 - 1 == 1)


@theorem
def the_c4_exponent_is_thirty_two():
    """F in C^4 costs M^4; the inverse chart costs (M^(2k-1))^k at k = 4, that is M^28; total exponent 4 + 28."""
    k = unknown("k")
    return show(4 + 4 * (2 * 4 - 1) == 32) and show(k + k * (2 * k - 1) == 2 * k * k)


@theorem
def j0_for_c1_is_c_plus_b_s_plus_one():
    """K0 d^-b p^J M with d >= p^s, M <= p^-c is <= K0 p^(J - c - b s); J >= c + b s + 1 leaves one power of p."""
    c, b, s, j = (unknown(n) for n in ("c", "b", "s", "J"))
    with given(c >= 0, b >= 0, s >= 0, j >= c + b * s + 1):
        return show(j - c - b * s >= 1)


@theorem
def the_d_floor_gives_c_equal_three_plus_three_s_over_two():
    """M ~ p^-3 d^(-3/2) with d >= p^s is at most p^-(3 + 3s/2)."""
    s = unknown("s")
    with given(s >= 0):
        return show(3 + 3 * s / 2 >= 3)


@theorem
def a_drift_of_size_eps_moves_r_by_the_twist_times_eps():
    """omega'(j) >= (3/10) omega and omega >= W give a shift omega' eps >= (3/10) W eps; it is >= 1/4 once W eps >= 5/6."""
    w, eps, shift = (unknown(n) for n in ("W", "eps", "shift"))
    with given(w > 0, eps >= 0, w * eps >= 5 / 6, shift >= 3 / 10 * w * eps):
        return show(shift >= 1 / 4)


@theorem
def the_twist_at_the_exponential_floor_is_not_beaten_by_a_power_of_p():
    """W = p^-3 d^(-3/2) with d = exp(-a/p^3) has W = exp(3a/(2 p^3)) p^-3, and W eps < 5/6 for eps <= K p^J needs exp(-x) < p^(J+3): false for x = 3a/(2p^3) large."""
    return sorry("exp(x) beats every power of 1/x: textbook; shown in words in the .md, section 7")
