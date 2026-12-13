"""Scalar steps of leaf r3-k2-graph-hyperbolic-m-ends-d-range-check (serves k2-graph, reduction).

Joins by reading, not checked here (listed in the .md file): that S4 uses the shear chart only at
the four places of section 2 (J-cons); the twist size M_tw <= C0 p^-3 d^(-3/2) (J-size); the
Faa di Bruno exponent q = 4 of the sibling leaf (J-q4); the loss exponent 17/2 of E3 (J-loss);
that a C^5 comparison of R/Z-valued maps bounds the small real representative (J-mod1); the
cutoff N_H = B + J + 11 with J >= 7 (J-cut); the existence of a nearest integer (J-int).
Named sorries: exp(x) >= x^N/N! and uniform continuity on a compact set (both textbook), and
E1, E2, E3 of r3-k2-graph-exp-small-drift-in-nf-chart (open there).
Checked here: the offset (H4) is automatic, the short-arc lift is unique and the telescoping lift
stays in the open half arc, the exponent thresholds on the d-range with q = 4, the passage from
E1 to E3 to R, the H6 cutoff, the circle location, and the step bound.
"""

from chemlean import *

# ---------------------------------------------------------------- section 4: degree one


@theorem
def offset_H4_holds_for_a_nearest_integer_n():
    """|x - n| <= 1/2 (n the integer nearest to x = omega0(7/2) - gamma0) and |e1| <= 1/100 give |x + e1 - n| <= 51/100."""
    x, n, e = unknown("x"), unknown("n"), unknown("e1")
    with given(x - n <= 1 / 2, n - x <= 1 / 2, e <= 1 / 100, -e <= 1 / 100):
        return show(x + e - n <= 51 / 100) and show(n - x - e <= 51 / 100)


@theorem
def two_small_real_lifts_of_one_class_differ_by_less_than_one():
    """Two real representatives of one class mod 1, each of absolute value at most 1/100, differ by at most 1/50 < 1, so by the integer 0."""
    a, b = unknown("a"), unknown("b")
    with given(a <= 1 / 100, -a <= 1 / 100, b <= 1 / 100, -b <= 1 / 100):
        return show(a - b < 1) and show(b - a < 1)


@theorem
def a_step_below_a_quarter_stays_inside_the_open_half_arc():
    """A class mod 1 within 1/4 of 0 has its small representative in (-1/2, 1/2), where rho is continuous; a sum of K such steps telescopes."""
    s = unknown("s")
    with given(s <= 1 / 4, -s <= 1 / 4):
        return show(s < 1 / 2) and show(-s < 1 / 2)


@theorem
def the_telescoping_sum_of_steps_is_the_total_difference():
    """(f1 - f0) + (f2 - f1) + (f3 - f2) = f3 - f0: the sum of the step representatives is f(lambda, j) - f(lambda, 7/2) mod 1 (three steps shown; K steps the same)."""
    f0, f1, f2, f3 = unknown("f0"), unknown("f1"), unknown("f2"), unknown("f3")
    return show((f1 - f0) + (f2 - f1) + (f3 - f2) == f3 - f0)


@theorem
def uniform_continuity_on_the_compact_band():
    """f = mu - lambda is continuous on the compact B = S^1 x [2, 5], so there is delta > 0 with dist(f(x), f(x')) < 1/4 in R/Z when |x - x'| < delta."""
    return sorry("Heine-Cantor: a continuous map on a compact metric space is uniformly continuous. Textbook")


@theorem
def the_chart_domain_is_inside_the_band_but_not_all_of_it():
    """U = {|j - 7/2| <= 2/5} is [3.1, 3.9], B = [2, 5]: U is inside B, and B is larger, so one step from U to B is needed."""
    return show(7 / 2 - 2 / 5 > 2) and show(7 / 2 + 2 / 5 < 5)


# ---------------------------------------------------------------- section 3: the d-range


@theorem
def rescaling_j_equals_t_over_d_only_helps_the_j_derivatives():
    """d_j = d * d_t, with 0 < d <= 1: |d_j e| = d |d_t e| <= |d_t e|."""
    d, x = unknown("d"), unknown("x")
    with given(d > 0, d <= 1, x >= 0):
        return show(d * x <= x)


@theorem
def the_required_bound_on_the_c4_error_tightens_as_d_falls():
    """Need ||e||_C5 <= c p^12 d^6 (q = 4). In logs, d >= h* gives 6 log d >= 6 log h*: the requirement at d is weaker than at h*."""
    ld, lh = unknown("logd"), unknown("logh")
    with given(ld >= lh):
        return show(6 * ld >= 6 * lh)


@theorem
def the_c4_exponent_at_the_floor_is_beta_minus_6a():
    """||e|| <= K exp(-beta y), M_tw <= C0 y exp(3a y/2) at d = exp(-a y): net exponent of M_tw^4 ||e|| is beta - 4 (3a/2) = beta - 6a."""
    a, beta = unknown("a"), unknown("beta")
    return show(beta - 4 * (3 * a / 2) == beta - 6 * a)


@theorem
def beta_above_6a_implies_beta_above_three_halves_a():
    """The C^4 condition (q = 4) contains the C^1 condition (a > 0)."""
    a, beta = unknown("a"), unknown("beta")
    with given(a > 0, beta > 6 * a):
        return show(beta > 3 * a / 2)


@theorem
def the_old_exponent_32_asked_for_eight_times_more():
    """With q = 32 the net exponent was beta - 48a. Every beta that passes 48a passes 6a, not the converse (beta = 10a)."""
    a, beta = unknown("a"), unknown("beta")
    with given(a > 0, beta > 48 * a):
        result = show(beta > 6 * a)
    with given(a > 0):
        return result and show(10 * a > 6 * a) and show(10 * a < 48 * a)


@theorem
def a_power_of_one_over_p_is_absorbed_by_the_exponential():
    """exp(delta y) >= (delta y)^N / N! with y = p^-3, so y^k exp(-delta y) -> 0, for delta > 0."""
    return sorry("exp(x) >= x^N/N! for x >= 0: textbook (a series of terms >= 0)")


# ---------------------------------------------------------------- section 5: R from E1, E2, E3


@theorem
def E1_exponential_remainder_with_d_free_rate():
    """E1 of r3-k2-graph-exp-small-drift-in-nf-chart: the normal-form remainder is <= C p^3 exp(-c0/p^3), c0 > 0 free of d."""
    return sorry("E1: open (r3-k2-graph-exp-small-drift-in-nf-chart, given CH and AVG of r2-g2)")


@theorem
def E2_no_drift_in_the_normal_form():
    """E2 of the same leaf: the normal-form return map is (lambda + omega0(j), j), with no j drift."""
    return sorry("E2: open (NF-ham of r2-g2 section 9, or J-flux)")


@theorem
def E3_comparison_with_power_loss_only():
    """E3 of the same leaf: real and normal return maps differ in C^5, (lambda, j), j units, by <= C p^-m d^(-17/2) times the remainder."""
    return sorry("E3: open (MOD-est, CMP-k, the patching of the sections)")


@theorem
def the_rate_of_e_after_the_floor_is_c0_minus_17a_over_2():
    """d >= exp(-a y) gives d^(-17/2) <= exp(17 a y/2): the C^5 bound of e has rate beta = c0 - 17a/2 (log form)."""
    ld, a, y = unknown("logd"), unknown("a"), unknown("y")
    with given(y > 0, ld >= -a * y, example=[y == 1, a == 1, ld == 0]):
        return show(-(17 / 2) * ld <= (17 / 2) * a * y)


@theorem
def beta_equal_c0_minus_17a_over_2_is_above_6a_iff_c0_above_29a_over_2():
    """The C^4 condition of R, in the rate c0 of E1: c0 - 17a/2 > 6a exactly when c0 > 29a/2, that is a < 2 c0/29."""
    a, c0 = unknown("a"), unknown("c0")
    with given(c0 > 29 * a / 2):
        forward = show(c0 - 17 * a / 2 > 6 * a)
    with given(c0 - 17 * a / 2 > 6 * a):
        return forward and show(c0 > 29 * a / 2)


@theorem
def the_c4_condition_contains_the_c1_and_c0_conditions():
    """c0 > 29a/2 and a > 0 give c0 > 10a (C^1: beta > 3a/2) and c0 > 17a/2 (C^0 of e1 mod 1: beta > 0)."""
    a, c0 = unknown("a"), unknown("c0")
    with given(a > 0, c0 > 29 * a / 2):
        return show(c0 - 17 * a / 2 > 3 * a / 2) and show(c0 - 17 * a / 2 > 0)


@theorem
def R_the_real_map_has_an_exp_small_error_in_the_chart_on_the_whole_d_range():
    """R: given E1, E2, E3 and a < 2 c0/29, on exp(-a/p^3) <= d <= d0 the C^5 norm of (e1, e2) is <= K exp(-beta/p^3) with beta = c0 - 17a/2 > 6a, and e1 is small mod 1."""
    E1_exponential_remainder_with_d_free_rate()
    E2_no_drift_in_the_normal_form()
    E3_comparison_with_power_loss_only()
    the_rate_of_e_after_the_floor_is_c0_minus_17a_over_2()
    a_power_of_one_over_p_is_absorbed_by_the_exponential()
    return beta_equal_c0_minus_17a_over_2_is_above_6a_iff_c0_above_29a_over_2() and (
        the_c4_condition_contains_the_c1_and_c0_conditions()
    )


@theorem
def the_h6_cutoff_meets_the_c4_condition():
    """a = c0/N_H with N_H = B + J + 11 >= 18 (J >= 7, B >= 0): then 29a < 2 c0, so a < 2 c0/29."""
    a, c0, n = unknown("a"), unknown("c0"), unknown("N_H")
    with given(a > 0, n >= 18, c0 == a * n, example=[a == 1, n == 18, c0 == 18]):
        return show(29 * a < 2 * c0)


@theorem
def the_cutoff_also_meets_the_variant_with_d_to_the_minus_B():
    """If the drift also carries d^-B: the condition is c0 > (6 + 17/2 + B) a, and c0 = (B + J + 11) a leaves (J - 7/2) a > 0."""
    a, c0, b, j = unknown("a"), unknown("c0"), unknown("B"), unknown("J")
    with given(
        a > 0, b >= 0, j >= 7, c0 == (b + j + 11) * a, example=[a == 1, b == 0, j == 7, c0 == 18]
    ):
        return show(c0 - (6 + 17 / 2 + b) * a > 0)


# ---------------------------------------------------------------- section 2: consumers


@theorem
def the_herman_circle_in_abs_r_at_most_one_lies_within_0_151_of_seven_halves():
    """|r_j| >= 10, |r(.,7/2)| <= 51/100, |r| <= 1: 10 |j - 7/2| <= 1 + 51/100, so |j - 7/2| <= 0.151 < 1/5, inside (3.3, 3.7)."""
    h = unknown("h")
    with given(h >= 0, 10 * h <= 1 + 51 / 100):
        return show(h <= 151 / 1000) and show(151 / 1000 < 1 / 5)


@theorem
def the_step_bound_on_the_edge_circles_is_below_the_barrier_threshold():
    """Z5/Z6 give s <= 1/8; the barrier needs 5 - s > 3.7 and 2 + s < 3.3, sharp s < 13/10."""
    s = unknown("s")
    with given(s >= 0, s <= 1 / 8):
        return show(5 - s > 37 / 10) and show(2 + s < 33 / 10)


@theorem
def the_pushed_area_density_keeps_one_sign():
    """In the chart (lambda, r) the invariant form sigma dlambda dj becomes (sigma / r_j) dlambda dr. sigma > 0 and r_j >= 10 give a > 0 (the sign case of r_j <= -10 is the same)."""
    sg, rj = unknown("sigma"), unknown("r_j")
    with given(sg > 0, rj >= 10):
        return show(sg / rj > 0)
