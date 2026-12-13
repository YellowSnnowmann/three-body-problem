"""Exact scalar bookkeeping for h4-k2-graph-cmp-lambda-row.

The hand proof in the .md bounds the lambda row e1 of the return-map error in the relative
chart (lambda, j = t/d) by C p^-3 d^-5/2 ||Rhat_n||_C5, hence by K exp(-(b0-6a)/p^3), WITHOUT a
complex tube for the comparison: the C^5 norm comes from differentiating the comparison integral
on the real band.  It also proves the loss d^-5/2 sharp (section 4 of the .md) and proves the
exponential input necessary (section 8).  This program checks only exact exponent arithmetic.  It
uses no float run.  The one named input NF-LAMBDA is the single `sorry` below; nothing dynamical
is proved here.
"""

from chemlean import *

# ------------------------------------------------------------------------------------------------
# 1.  The apocentre integral and the two-piece losses.
# ------------------------------------------------------------------------------------------------


@theorem
def the_u_squared_integral_has_exponent_minus_three_halves():
    """int u^-2 ~ int (d+psi^2)^-2 dpsi scales as d^(1/2-2) = d^-3/2 (the Rhat^theta piece)."""
    return show(exact("1/2") - 2 == -exact("3/2"))


@theorem
def the_u_cubed_integral_has_exponent_minus_five_halves():
    """int u^-3 scales as d^(1/2-3) = d^-5/2 (the deltax piece; the total loss)."""
    return show(exact("1/2") - 3 == -exact("5/2"))


@theorem
def the_u_fourth_integral_has_exponent_minus_seven_halves():
    """int u^-4 scales as d^(1/2-4) = d^-7/2 (one t-derivative of the deltax piece)."""
    return show(exact("1/2") - 4 == -exact("7/2"))


@theorem
def the_first_piece_is_below_the_second():
    """For 0<d<1, d^-3/2 <= d^-5/2, so the u^-3 term dominates the total loss."""
    ld = unknown("logd")
    with given(ld < 0):
        return show(-exact("3/2") * ld <= -exact("5/2") * ld)


# ------------------------------------------------------------------------------------------------
# 2.  The C^5 norm by real-band differentiation: the free lambda- and j-derivatives.
# ------------------------------------------------------------------------------------------------


@theorem
def the_lambda_derivative_is_free():
    """d/dlambda_0 brings no power of d: the leading D^2 h . xi^0 . deltax term vanishes because
    the normal orbit is lambda-independent (xi_lambda^0 = 0), so the derivative weighs u^-3, i.e.
    the same d^-5/2 as e1 itself."""
    k = unknown("k")
    with given(k == 0, example=[k == 0]):
        return show(-exact("5/2") - k == -exact("5/2"))


@theorem
def the_t_derivative_loses_one_power_each():
    """One t-derivative of the deltax piece weighs u^-4 = d^-7/2; k of them weigh d^(-5/2-k)."""
    k = unknown("k")
    with given(k >= 0, example=[k == 4]):
        return show(-exact("5/2") - k == -(exact("5/2") + k))


@theorem
def the_j_derivative_is_free():
    """d/dj = d d/dt: m t-derivatives cost d^(-5/2-m); m j-derivatives multiply by d^m."""
    m = unknown("m")
    with given(m >= 0, example=[m == 4]):
        return show(m + (-exact("5/2") - m) == -exact("5/2"))


@theorem
def the_c5_loss_is_uniform_in_the_mixed_order():
    """A multi-index (a lambda, b j) with a+b<=5 keeps the loss d^-5/2: a is free, b gives
    d^b d^(-5/2-b)."""
    a, b = unknown("a"), unknown("b")
    with given(a >= 0, b >= 0, a + b == 5, example=[a == 2, b == 3]):
        return show(b + (-exact("5/2") - b) == -exact("5/2"))


# ------------------------------------------------------------------------------------------------
# 3.  The sharpness of the loss (section 4 of the .md).
# ------------------------------------------------------------------------------------------------


@theorem
def the_apocentre_integral_is_attained_to_order():
    """u = 1-e+O(psi^2) with 1-e ~ c d gives int u^-k >= c_k d^(1/2-k): the bound is attained."""
    k = unknown("k")
    with given(k >= 1, example=[k == 3]):
        return show(exact("1/2") - k == -(k - exact("1/2")))


@theorem
def the_t_derivative_of_the_intensity_has_order_minus_seven_halves():
    """d_t of the deltax piece is (d_t D h_n)(x-xbar): p^-3 u^-4 times eps, integrates to d^-7/2."""
    return show(exact("1/2") - 4 == -exact("7/2"))


@theorem
def the_sharp_lambda_row_loss_is_minus_five_halves():
    """One j-derivative reimburses one d against d^-7/2, so |d_j e1| ~ d^-5/2: the loss is sharp."""
    return show(-exact("7/2") + 1 == -exact("5/2"))


# ------------------------------------------------------------------------------------------------
# 4.  The conservative fallback if z-derivatives are charged.
# ------------------------------------------------------------------------------------------------


@theorem
def the_z_derivative_loses_one_power_each():
    """The difference sensitivity U_z = O(eps) multiplies Dh = O(u^-3); the u^-4 term dominates,
    so five charged derivatives give d^(-5/2-5) = d^-15/2."""
    return show(exact("1/2") - 3 - 5 == -exact("15/2"))


@theorem
def the_true_loss_is_below_the_assigned_loss():
    """For 0<d<1, d^-5/2 <= d^-15/2 <= d^-17/2; the assigned loss is the weakest."""
    ld = unknown("logd")
    with given(ld < 0):
        return show(-exact("5/2") * ld <= -exact("17/2") * ld)


# ------------------------------------------------------------------------------------------------
# 5.  Exponent arithmetic and the thresholds.
# ------------------------------------------------------------------------------------------------


@theorem
def the_p_cube_prefactor_is_absorbed_by_an_arbitrarily_small_margin():
    """p^-3 <= exp(eta y) for small p, any eta>0.  Taking eta = a/4 leaves power 5a/2 + a/4."""
    return show(exact("5/2") + exact("1/4") == exact("11/4"))


@theorem
def eleven_a_over_four_is_at_most_six_a():
    """11a/4 <= 6a, so the absorbed bound is still K exp(-(c0-6a)/p^3)."""
    a = unknown("a")
    with given(a > 0, example=[a == 1]):
        return show(exact("11/4") * a <= 6 * a)


@theorem
def beta_above_six_a_is_a_below_two_c0_over_seventeen():
    """c0 - 5a/2 > 6a iff a < 2c0/17 (the sharp d^-5/2 form)."""
    c0, a = unknown("c0"), unknown("a")
    with given(a > 0, c0 - exact("5/2") * a > 6 * a):
        return show(2 * c0 / 17 > a)


@theorem
def the_parent_condition_is_a_below_two_c0_over_twenty_nine():
    """The parent's beta > 6a, beta = c0 - 17a/2, is a < 2c0/29; it is weaker than a < 2c0/17."""
    c0, a = unknown("c0"), unknown("a")
    with given(a > 0, c0 - exact("17/2") * a > 6 * a):
        return show(2 * c0 / 29 > a)


@theorem
def the_conservative_loss_threshold_is_a_below_two_c0_over_twenty_seven():
    """The d^-15/2 form has net exponent c0 - 15a/2 > 6a iff a < 2c0/27."""
    c0, a = unknown("c0"), unknown("a")
    with given(a > 0, c0 - exact("15/2") * a > 6 * a):
        return show(2 * c0 / 27 > a)


@theorem
def the_h6_cutoff_meets_all_thresholds():
    """a = c0/N_H with N_H >= 18: 1/18 < 2/29 < 2/27 < 2/17, so all thresholds hold."""
    c0, a, NH = unknown("c0"), unknown("a"), unknown("NH")
    with given(c0 > 0, NH >= 18, a * NH == c0, example=[c0 == 18, NH == 18, a == 1]):
        return show(2 * c0 / 29 > a) and show(2 * c0 / 27 > a) and show(2 * c0 / 17 > a)


# ------------------------------------------------------------------------------------------------
# 6.  Obstruction 2: the exponential input is necessary (section 8 of the .md).
# ------------------------------------------------------------------------------------------------


@theorem
def a_power_small_remainder_cannot_reach_the_floor():
    """M_tw <= C0 p^-3 exp(3a/(2p^3)), so M_tw^4 e1 carries exp((5a/2 + 6a)/p^3) = exp(17a/(2p^3)),
    which beats every fixed power of p: the rate c0 must be free of d and exceed 17a/2."""
    return show(exact("5/2") + 6 == exact("17/2"))


@theorem
def the_twist_fourth_power_carries_exponent_six_a():
    """M_tw^4 <= C0^4 p^-12 exp(6a/p^3): four times the apocentre exponent 3/2."""
    return show(4 * exact("3/2") == 6)


# ------------------------------------------------------------------------------------------------
# The one named input.
# ------------------------------------------------------------------------------------------------


@theorem
def joins_of_the_named_input():
    """The one step this leaf does not show: NF-LAMBDA."""
    return sorry(
        "NF-LAMBDA: for every small p there is an integer n ~ p^-3, a d-free tube U around the "
        "real band and a chart in which the lambda-clock field is lambda' = 1, x' = f (Fhat_n + "
        "Rhat_n), with f, Fhat_n, Rhat_n holomorphic and d-free on U, real on the band, 2 pi-"
        "periodic in lambda, f lambda-free, |f| <= C_f p^3, Fhat_n^theta in [1/2, 3/2], and "
        "eps = ||Rhat_n||_C5(U) <= C exp(-c0/p^3) with c0 free of d; together with F-TAME (the "
        "real-band bounds |1/f| <= C p^-3 u^-2, |D^k h_n| <= C_k p^-3 u^-2-k, and d-free "
        "Lipschitz constants for the slow fields) and the lambda-freeness of the normal field. "
        "This is Theorem A of r3-k2-graph-nf-chart-bounds, or Theorem C of "
        "h4-k2-graph-return-comparison, or the symplectic-Lie form of "
        "h4-k2-graph-exponential-assembly.  Its own proof uses Cauchy on a full polydisc "
        "(CH-lambda); the comparison of THIS leaf uses none of that polydisc, only the real-band "
        "F-TAME bounds."
    )


# Prints:
#
#     h4-k2-graph-cmp-lambda-row: real-band lambda-row exponent bookkeeping checked
#
@main
def report():
    print("h4-k2-graph-cmp-lambda-row: real-band lambda-row exponent bookkeeping checked")
