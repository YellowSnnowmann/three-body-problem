"""Exact scalar bookkeeping for h4-k2-graph-cmp-lambda-row.

The hand proof in the .md bounds the lambda row e1 of the return-map error in the relative chart
(lambda, j = t/d) by C p^-3 d^-5/2 ||Rhat_n||_C5, hence by K exp(-(c0-6a)/p^3), WITHOUT a complex
tube for the comparison: the C^5 norm comes from differentiating the comparison integral on the real
band.  It proves the loss d^-5/2 sharp (section 5 of the .md), proves the exponential input
necessary (section 8), removes the previous attempt's unnecessary p^-3 fold (section 7), and
cross-checks the tau clock (section 9).  This program checks only exact exponent arithmetic.  It
uses no float run.  The one named input AVG-REAL is the single `sorry` below.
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
def the_j_derivative_is_free():
    """d/dj = d d/dt: m t-derivatives cost d^(-5/2-m); m j-derivatives multiply by d^m."""
    m = unknown("m")
    with given(m >= 0, example=[m == 4]):
        return show(m + (-exact("5/2") - m) == -exact("5/2"))


@theorem
def the_lambda_derivative_is_free():
    """d/dlambda_0 brings no power of d at order a: D^a h (xi_lambda)^a weighs u^-2-a eps^a,
    integrating to d^-3/2-a eps^a, and eps^a = eps * eps^(a-1) <= C eps d^(a-1) by eps <= C d,
    giving d^-5/2 eps.  The exponent is independent of a."""
    a = unknown("a")
    with given(a >= 1, example=[a == 5]):
        return show(-exact("3/2") - a + (a - 1) == -exact("5/2"))


@theorem
def the_mixed_index_condition_holds_at_every_vertex():
    """A multi-index (a lambda, b j), a+b<=5, needs eps^(a+b-1) <= C d^(a-1).  With M=log eps <=
    L=log d < 0 this is (a+b-1)M <= (a-1)L.  Checked at the six vertices a+b=5 and on the axis."""
    M, L = unknown("M"), unknown("L")
    with given(M <= L, L < 0, example=[M == -3, L == -1]):
        v50 = show(4 * M <= 4 * L)  # (a,b)=(5,0)
        v41 = show(4 * M <= 3 * L)  # (4,1)
        v32 = show(4 * M <= 2 * L)  # (3,2)
        v23 = show(4 * M <= 1 * L)  # (2,3)
        v14 = show(4 * M <= 0 * L)  # (1,4)
        v05 = show(4 * M <= -1 * L)  # (0,5)
        v40 = show(3 * M <= 3 * L)  # (4,0)
        v04 = show(3 * M <= -1 * L)  # (0,4)
        return v50 and v41 and v32 and v23 and v14 and v05 and v40 and v04


@theorem
def the_c5_loss_is_uniform_in_the_mixed_order():
    """After the absorption eps^(a+b-1) <= C d^(a-1) (which is M<=L), the d-power of a mixed
    (a,b) term is d^(-3/2-a) * d^(a-1) = d^-5/2, independent of a and b (b>=0)."""
    a = unknown("a")
    with given(a >= 0, example=[a == 2]):
        return show(-exact("3/2") - a + (a - 1) == -exact("5/2"))


# ------------------------------------------------------------------------------------------------
# 3.  The sharpness of the loss (section 5 of the .md).
# ------------------------------------------------------------------------------------------------


@theorem
def the_apocentre_integral_is_attained_to_order():
    """u = 1-e+O(psi^2) with 1-e ~ c d gives int u^-k >= c_k d^(1/2-k): the bound is attained."""
    k = unknown("k")
    with given(k >= 1, example=[k == 3]):
        return show(exact("1/2") - k == -(k - exact("1/2")))


@theorem
def the_sharp_lambda_row_loss_is_minus_five_halves():
    """One j-derivative reimburses one d against d^-7/2, so |d_j e1| ~ d^-5/2: the loss is sharp."""
    return show(-exact("7/2") + 1 == -exact("5/2"))


# ------------------------------------------------------------------------------------------------
# 4.  The conservative fallback if z-derivatives are charged.
# ------------------------------------------------------------------------------------------------


@theorem
def the_z_derivative_loses_one_power_each():
    """Five charged z-derivatives give d^(-5/2-5) = d^-15/2."""
    return show(exact("1/2") - 3 - 5 == -exact("15/2"))


@theorem
def the_true_loss_is_below_the_assigned_loss():
    """For 0<d<1, d^-5/2 <= d^-15/2 <= d^-17/2; the assigned loss is the weakest."""
    ld = unknown("logd")
    with given(ld < 0):
        return show(-exact("5/2") * ld <= -exact("17/2") * ld)


# ------------------------------------------------------------------------------------------------
# 5.  Exponent arithmetic and the thresholds.  The p^-3 prefactor is d-free and is NOT folded.
# ------------------------------------------------------------------------------------------------


@theorem
def beta_above_six_a_is_a_below_two_c0_over_seventeen():
    """c0 - 5a/2 > 6a iff a < 2c0/17 (the sharp d^-5/2 form).  No p^-3 fold is used: K = C p^-3 is
    d-free and the parent allows any power of 1/p."""
    c0, a = unknown("c0"), unknown("a")
    with given(a > 0, c0 - exact("5/2") * a > 6 * a):
        return show(2 * c0 / 17 > a)


@theorem
def the_conservative_loss_threshold_is_a_below_two_c0_over_twenty_seven():
    """The d^-15/2 form has net exponent c0 - 15a/2 > 6a iff a < 2c0/27."""
    c0, a = unknown("c0"), unknown("a")
    with given(a > 0, c0 - exact("15/2") * a > 6 * a):
        return show(2 * c0 / 27 > a)


@theorem
def the_parent_condition_is_a_below_two_c0_over_twenty_nine():
    """The parent's beta > 6a, beta = c0 - 17a/2, is a < 2c0/29; it is weaker than a < 2c0/17."""
    c0, a = unknown("c0"), unknown("a")
    with given(a > 0, c0 - exact("17/2") * a > 6 * a):
        return show(2 * c0 / 29 > a)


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
# 7.  The tau clock agrees (section 9 of the .md).
# ------------------------------------------------------------------------------------------------


@theorem
def the_tau_clock_gives_the_same_loss():
    """In the tau clock (d tau = f d lambda) the C^k lambda-row loss is d^(-5/2-k) (r2-g2 s6); the
    j-reimbursement d^k gives d^-5/2, the same exponent as the theta clock."""
    k = unknown("k")
    with given(k >= 0, example=[k == 3]):
        return show((-(exact("5/2") + k)) + k == -exact("5/2"))


# ------------------------------------------------------------------------------------------------
# The one named input.
# ------------------------------------------------------------------------------------------------


@theorem
def joins_of_the_named_input():
    """The one step this leaf does not show: AVG-REAL."""
    return sorry(
        "AVG-REAL: for every small p there is an integer n ~ p^-3 and a chart in which the "
        "lambda-clock field is lambda' = 1, x' = f (Fhat_n + Rhat_n), with f, Fhat_n, Rhat_n real "
        "analytic on a d-free neighbourhood of the REAL BAND, real on the band, 2 pi-periodic in "
        "lambda, f lambda-free, |f| <= C_f p^3, Fhat_n^theta in [1/2, 3/2], and eps = "
        "||Rhat_n||_C5(real band) <= C exp(-c0/p^3) with c0 free of d; together with F-TAME (the "
        "real-band bounds |1/f| <= C p^-3 u^-2, |D^k h_n| <= C_k p^-3 u^-2-k, and d-free Lipschitz "
        "constants for the slow fields) and the lambda-freeness of the normal field.  This is the "
        "REAL-BAND part of Theorem A of r3-k2-graph-nf-chart-bounds, or Theorem C of "
        "h4-k2-graph-return-comparison.  It is strictly weaker than NF-LAMBDA/CH-lambda, which "
        "demand bounds on a COMPLEX polydisc; the comparison of this leaf uses no such polydisc."
    )


# Prints:
#
#     h4-k2-graph-cmp-lambda-row: real-band lambda-row exponent bookkeeping checked
#
@main
def report():
    print("h4-k2-graph-cmp-lambda-row: real-band lambda-row exponent bookkeeping checked")
