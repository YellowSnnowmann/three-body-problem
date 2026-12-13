"""Scalar steps of leaf r3-k2-graph-exp-small-drift-in-nf-chart.

Reduction: the drift lemma follows from (E1) an exponentially small remainder with a d-free rate c0,
(E2) no drift in the normal form, (E3) a power loss d^-q in the comparison, q = 17/2 (1 from j units,
5/2 + 5 from five derivatives). Checked here: the exponent arithmetic, the choice of a and b0, the
agreement with the H6 cutoff, and the two algebraic facts about area preservation (det of the
constant-drift map, the flux identity). Not checked: E1, E2, E3 and the patching (named sorries below).
"""

from chemlean import *


@theorem
def the_floor_in_d_turns_the_power_loss_into_an_exponent():
    """d >= exp(-a y) means log d >= -a y; so -(17/2) log d <= (17/2) a y. Then the log of
    exp(-c0 y) d^(-17/2) is at most -(c0 - 17 a/2) y."""
    ld, a, y, c0 = (unknown(x) for x in ("logd", "a", "y", "c0"))
    with given(a > 0, y > 0, ld >= -a * y):
        return show(-c0 * y - 17 * ld / 2 <= -(c0 - 17 * a / 2) * y)


@theorem
def the_chosen_b0_gives_the_right_rate():
    """With eps = c0/4 given up to the polynomial prefactor and b0 = 3 c0/4 - 15 a/2:
    b0 - a = c0 - 17 a/2 - c0/4."""
    a, c0 = unknown("a"), unknown("c0")
    return show((3 * c0 / 4 - 15 * a / 2) - a == c0 - 17 * a / 2 - c0 / 4)


@theorem
def a_below_three_fortieths_of_c0_gives_a_below_two_fifths_of_b0():
    """a < 3 c0/40 and b0 = 3 c0/4 - 15 a/2 give b0 > 0 and a < 2 b0/5."""
    a, c0 = unknown("a"), unknown("c0")
    with given(a > 0, c0 > 0, a < 3 * c0 / 40):
        return show(3 * c0 / 4 - 15 * a / 2 > 0) and show(a < 2 * (3 * c0 / 4 - 15 * a / 2) / 5)


@theorem
def the_condition_is_exactly_a_below_three_fortieths_of_c0():
    """a < 2 b0/5 with b0 = 3 c0/4 - 15 a/2 is 20 a < 3 c0/2, that is a < 3 c0/40."""
    a, c0 = unknown("a"), unknown("c0")
    with given(a > 0, a < 2 * (3 * c0 / 4 - 15 * a / 2) / 5):
        return show(a < 3 * c0 / 40)


@theorem
def the_twist_times_the_drift_has_net_exponent_three_c0_over_four_minus_ten_a():
    """(b0 - a) - 3a/2 = 3 c0/4 - 10 a, positive iff a < 3 c0/40."""
    a, c0 = unknown("a"), unknown("c0")
    return show(((3 * c0 / 4 - 15 * a / 2) - a) - 3 * a / 2 == 3 * c0 / 4 - 10 * a)


@theorem
def the_h6_cutoff_a_equals_c0_over_N_is_admissible_when_N_is_at_least_14():
    """a = c0/N with N >= 14 means c0 = N a >= 14 a (product of N >= 14 and a > 0, by hand); then
    40 a < 42 a <= 3 c0, so a < 3 c0/40."""
    a, c0 = unknown("a"), unknown("c0")
    with given(a > 0, c0 >= 14 * a):
        return show(40 * a < 3 * c0)


@theorem
def the_e1_row_at_c1_needs_only_c0_above_five_a():
    """M N with N from e1 (loss d^(-7/2) in C^1): d^(-3/2 - 7/2) = d^-5, needs c0 > 5 a, which a < 3 c0/40 gives."""
    a, c0 = unknown("a"), unknown("c0")
    with given(a > 0, a < 3 * c0 / 40):
        return show(c0 - 5 * a > 0)


@theorem
def a_lambda_free_area_preserving_map_has_a_constant_drift():
    """Jacobian of (lam + w(j), j + c(j)) is [[1, w'], [0, 1 + c']], determinant 1 + c'.
    It is 1 exactly when c' = 0; so area preservation allows the constant c, not only c = 0."""
    w1, c1 = unknown("wprime"), unknown("cprime")
    return show(1 * (1 + c1) - w1 * 0 == 1 + c1)


@theorem
def the_flux_integrand_of_the_return_map_expands_as_e2_plus_j_e1_lam_plus_e2_e1_lam():
    """(j0 + e2)(1 + e1l) - j0 = e2 + j0 e1l + e2 e1l: the integrand of G*alpha - alpha, alpha = j dlam,
    along j = j0. Its mean over lam is zero when G is exact; the mean of e1l is 0 (periodic)."""
    j0, e2, e1l = unknown("j0"), unknown("e2"), unknown("e1l")
    return show((j0 + e2) * (1 + e1l) - j0 == e2 + j0 * e1l + e2 * e1l)


@theorem
def the_exponentially_small_remainder_with_a_d_free_rate():
    """E1 (r2-g2 section 4, given CH and AVG): |R_n| <= 2 M 32^-n <= C p^3 exp(-c0/p^3), c0 free of d."""
    return sorry("E1 = r2-g2 AVG and CH: exponentially small remainder in the lambda clock, rate c0 free of d")


@theorem
def the_normal_form_has_no_j_drift():
    """E2: the lambda-free normal form conserves j (NF-ham), or the return map is exact (flux zero) and the
    drift left is quadratic in N."""
    return sorry("E2 = NF-ham of r2-g2 section 9, or exactness of the return map in the chart (EX)")


@theorem
def the_comparison_over_one_arc_loses_at_most_d_to_the_minus_17_halves():
    """E3: C^5 error of the return map in j units, including the j-row, is <= C p^-m d^(-17/2) times
    the remainder (r2-g2 CMP-k, MOD-est; the x rows are stated d-free there, the loss here is the
    conservative reading of the lambda row)."""
    return sorry("E3 = r2-g2 CMP-k and MOD-est, with the C^5 j-derivatives of the return time and the patch")
