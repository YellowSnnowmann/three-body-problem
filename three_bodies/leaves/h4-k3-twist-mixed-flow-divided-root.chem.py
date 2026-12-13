"""Scalar checks for h4-k3-twist-mixed-flow-divided-root.

The markdown proves the analytic dynamics by hand.  This program checks only scalar and
polynomial identities and bounds; it proves no dynamics and uses no floats.

One read join remains:
  NF-MAJORANT  fixed complex tubes, uniform inner-Kepler circle-action bounds, and the
  averaging/Lie-pullback constants of note 52 sections 2 and 3, with C^11 bounds after two steps.
The former U-A, CHART, RATES, KIN, FRAME-LON, LOCK, FLOW and h63 joins are derived in the markdown.
"""

from chemlean import *


@theorem
def the_mixed_flow_row_moves_by_its_own_rate():
    """A row with |G1_i| <= pm M moves by at most tp pm M on 0 <= chi <= tp."""
    pm, g, w, chi, tp, M = (unknown(v) for v in ("pm", "g", "w", "chi", "tp", "M"))
    with given(
        pm >= 0, chi >= 0, chi <= tp, tp > 0, M >= 0, g <= M, g >= -M, w == pm * g * chi,
        example=[pm == 1, g == 0, w == 0, chi == 3, tp == 4, M == 1],
    ):
        return show(w <= tp * pm * M) and show(w >= -(tp * pm * M))


@theorem
def the_blown_up_variable_gives_w_equal_w0_times_s():
    """W = W0 S for delta = p4 W0^3 d1 and S = 1 + p4 W0^2 c d1."""
    e0, W0, W, S, p4, c, d1 = (unknown(v) for v in ("e0", "W0", "W", "S", "p4", "c", "d1"))
    with given(
        W0 == 1 + e0 * c,
        W == 1 + (e0 + p4 * W0**3 * d1) * c,
        S == 1 + p4 * W0**2 * c * d1,
        example=[e0 == 0, W0 == 1, W == 1, S == 1, p4 == 0, c == 0, d1 == 0],
    ):
        return show(W == W0 * S)


@theorem
def the_divided_equation_implies_the_original_even_at_w0_zero():
    """Multiplication by p4 W0^3 turns the divided equation into the energy equation."""
    e0, d1, p4, W0, S, v, delta, W = (unknown(v) for v in ("e0", "d1", "p4", "W0", "S", "v", "delta", "W"))
    with given(
        delta == p4 * W0**3 * d1,
        W == W0 * S,
        example=[e0 == 1, d1 == 0, p4 == 0, W0 == 1, S == 1, v == 0, delta == 0, W == 1],
    ):
        G = d1 * (2 * e0 + delta) + S**3 * v
        return show(p4 * W0**3 * G == (e0 + delta) ** 2 - e0**2 + p4 * W**3 * v)


@theorem
def the_two_smallness_conditions_are_separate():
    """The delta and S ball conditions use W0^3 and W0^2 separately; the old proof merged them."""
    p4, W0, d1, R0, delta, S, c = (unknown(v) for v in ("p4", "W0", "d1", "R0", "delta", "S", "c"))
    with given(
        p4 >= 0, W0 >= -exact("9/4"), W0 <= exact("9/4"), d1 >= -R0, d1 <= R0, R0 >= 0,
        p4 * exact("9/4") ** 3 * R0 <= exact("1/16"),
        p4 * exact("9/4") ** 2 * R0 <= exact("1/2"),
        delta == p4 * W0**3 * d1,
        S == 1 + p4 * W0**2 * c * d1,
        c >= -1, c <= 1,
        example=[p4 == 0, W0 == 1, d1 == 0, R0 == 0, delta == 0, S == 1, c == 0],
    ):
        return show(delta <= exact("1/16")) and show(delta >= -exact("1/16")) and show(S >= exact("1/2")) and show(S <= exact("3/2"))


@theorem
def the_slope_of_the_divided_equation_is_at_least_one_half():
    """The divided slope is bounded below, so the implicit induction loses no W power."""
    e0, delta, t3, dG = (unknown(v) for v in ("e0", "delta", "t3", "dG"))
    with given(
        e0 >= exact("1/2"), delta >= -exact("1/16"), delta <= exact("1/16"), t3 >= -exact("3/16"),
        dG == 2 * e0 + 2 * delta + t3,
        example=[e0 == 1, delta == 0, t3 == 0, dG == 2],
    ):
        return show(dG >= exact("1/2"))


@theorem
def the_divided_map_sends_its_ball_into_itself():
    """S in [1/2,3/2] and R0 = 9V/4 make the divided fixed-point map leave the ball invariant."""
    S, v, V, e0, delta, R0 = (unknown(n) for n in ("S", "v", "V", "e0", "delta", "R0"))
    with given(
        S >= exact("1/2"), S <= exact("3/2"), v <= V, v >= -V, V >= 0,
        2 * e0 + delta >= exact("3/2"), R0 == 9 * V / 4,
        example=[S == 1, v == 0, V == 0, e0 == 1, delta == 0, R0 == 0],
    ):
        return show(S**3 * V <= R0 * (2 * e0 + delta)) and show(2 * e0 + delta > 0)


@theorem
def small_negative_time_stays_in_the_xi_disc():
    """For e0 >= 1, W0 >= x = (1-e0^2)/2; this is the signed-tube inclusion in md section 6."""
    e0, c, W0, x = (unknown(v) for v in ("e0", "c", "W0", "x"))
    with given(
        e0 >= 1, c >= -1, c <= 1, W0 == 1 + e0 * c, x == (1 - e0**2) / 2,
        example=[e0 == 1, c == 0, W0 == 1, x == 0],
    ):
        return show(W0 >= 1 - e0) and show(1 - e0 >= x)


@theorem
def the_endpoint_weight_is_at_least_one_when_cos_psi_is_not_negative():
    """At either periapsis-side endpoint W_f >= 1; the scalar weakening W_f >= 1/2 is also checked."""
    ef, cps = (unknown(v) for v in ("ef", "cps"))
    with given(ef >= 0, ef <= 1, cps >= 0, cps <= 1, example=[ef == 1, cps == 1]):
        return show(1 + ef * cps >= 1)


@theorem
def the_psi_range_defect_is_minus_the_apse_increment():
    """Over a theta circuit the psi defect is exactly minus Delta phi."""
    th0, th1, ph0, ph1, tp = (unknown(v) for v in ("th0", "th1", "ph0", "ph1", "tp"))
    with given(th1 == th0 + tp, example=[th0 == 0, th1 == 1, ph0 == 0, ph1 == 0, tp == 1]):
        return show((th1 - ph1) - (th0 - ph0) == tp - (ph1 - ph0))


@theorem
def w_f_is_at_least_a_constant_times_d():
    """W >= 1-e >= (1-e^2)/2 >= cd."""
    e, cps, u2, cd = (unknown(v) for v in ("e", "cps", "u2", "cd"))
    with given(
        e >= exact("1/4"), e <= 1, cps >= -1, cps <= 1,
        u2 == 1 - e * e, u2 >= 2 * cd, cd >= 0,
        example=[e == exact("1/2"), cps == -1, u2 == exact("3/4"), cd == 0],
    ):
        return show(1 + e * cps >= (1 - e * e) / 2) and show(1 + e * cps >= cd)


@theorem
def the_derivatives_of_the_weight_are_bounded_by_the_weight():
    """The order-two reciprocal estimate after clearing W^3."""
    W, Wp, Wpp, C, Y3 = (unknown(v) for v in ("W", "Wp", "Wpp", "C", "Y3"))
    with given(
        W > 0, C >= 0, Wp <= C * W, Wp >= -(C * W), Wpp <= C * W, Wpp >= -(C * W),
        Y3 == -W * Wpp + 2 * Wp**2,
        example=[W == 1, Wp == 0, Wpp == 0, C == 0, Y3 == 0],
    ):
        return show(Y3 <= (C + 2 * C * C) * W**2) and show(Y3 >= -(C + 2 * C * C) * W**2)


@theorem
def the_second_reciprocal_derivative_identity_holds():
    """W^3(1/W)'' = -W W'' + 2(W')^2."""
    W, Wp, Wpp = (unknown(v) for v in ("W", "Wp", "Wpp"))
    with given(W > 0, example=[W == 1, Wp == 0, Wpp == 0]):
        return show(W**3 * (-Wpp / W**2 + 2 * Wp**2 / W**3) == -W * Wpp + 2 * Wp * Wp)


@theorem
def the_frame_term_cancels_in_psi_exactly():
    """theta' = 1-Om+kappa and phi' = a-Om imply psi' = 1-a+kappa."""
    Om, a, k, th, ph = (unknown(v) for v in ("Om", "a", "k", "th", "ph"))
    with given(th == 1 - Om + k, ph == a - Om, example=[Om == 0, a == 0, k == 0, th == 1, ph == 0]):
        return show(th - ph == 1 - a + k)


@theorem
def the_exact_clock_correction_has_weight_two_and_order_p10():
    """The relative clock correction is p^10 xi^2, not a hidden p^4 term."""
    p, xi, deltaH, rel = (unknown(v) for v in ("p", "xi", "deltaH", "rel"))
    with given(
        p > 0, xi > 0, deltaH == p**9 * xi**2, rel == deltaH * p,
        example=[p == 1, xi == 1, deltaH == 1, rel == 1],
    ):
        return show(rel == p**10 * xi**2)


@theorem
def the_orientation_lock_has_coefficient_two_a0_sigma():
    """The common p^4 means cancel because 2 a0 sigma = 3 nu/4."""
    a0, sigma, nu = (unknown(v) for v in ("a0", "sigma", "nu"))
    with given(2 * a0 * sigma == 3 * nu / 4, example=[a0 == 3, sigma == 1, nu == 8]):
        return show(2 * a0 * sigma - 3 * nu / 4 == 0)


@theorem
def the_frozen_eccentricity_shift_is_relative_p4():
    """The numerator is O(p^4 d) and W0 >= c d, so the F2 ratio is O(p^4), with no d loss."""
    num, C, p4, d, c, W0 = (unknown(v) for v in ("num", "C", "p4", "d", "c", "W0"))
    with given(
        C >= 0, p4 >= 0, d > 0, c > 0, W0 >= c * d,
        num <= C * p4 * d, num >= -(C * p4 * d),
        example=[num == 0, C == 1, p4 == 0, d == 1, c == 1, W0 == 1],
    ):
        return show(num <= (C / c) * p4 * W0) and show(num >= -((C / c) * p4 * W0))


@theorem
def the_kepler_period_identity_reduces_the_square_to_the_first_power():
    """(1-e^2)/W^2 = 1/W - e(sin psi/W)'."""
    e, x, y, xp, yp, W = (unknown(v) for v in ("e", "x", "y", "xp", "yp", "W"))
    with given(
        x**2 + y**2 == 1, xp == -y, yp == x, W == 1 + e * x, W > 0,
        example=[e == 0, x == 1, y == 0, xp == 0, yp == 1, W == 1],
    ):
        derivative = (x * W - y * e * xp) / W**2
        return show(1 / W - e * derivative == (1 - e**2) / W**2)


@theorem
def the_turns_rate_correction_has_positive_w_weight():
    """xi^3 q0^(3/2)/W^2 = W q0^(-3/2) when W = q0 xi."""
    W, q0, xi, rate = (unknown(v) for v in ("W", "q0", "xi", "rate"))
    with given(
        W == q0 * xi, q0 > 0, xi > 0, rate == xi**3 * q0**3 / W**2,
        example=[W == 1, q0 == 1, xi == 1, rate == 1],
    ):
        return show(rate == W)


@theorem
def the_ratio_of_the_twists_is_squeezed_by_three_halves_x():
    """(1+x)^3-(1+3x/2)^2 = x^2(3/4+x) >= 0 for x >= 0."""
    xx = unknown("x")
    with given(xx >= 0, example=[xx == 0]):
        return show((1 + xx) ** 3 - (1 + exact("3/2") * xx) ** 2 == xx * xx * (exact("3/4") + xx)) and show(
            xx * xx * (exact("3/4") + xx) >= 0
        )


@theorem
def no_operation_makes_a_negative_xi_power():
    """Clock division changes an M xi^3 rate into an xi-weight-one per-chi rate."""
    M, xi, g, s, p, m, cc = (unknown(v) for v in ("M", "xi", "g", "s", "p", "m", "cc"))
    with given(
        M > 0, xi > 0, s > 0, p > 0, m == M * xi**3 * g, cc * (s * p**3 * xi**2) == m,
        example=[M == 1, xi == 1, g == 1, s == 1, p == 1, m == 1, cc == 1],
    ):
        return show(m == M * xi**3 * g) and show(cc * (s * p**3) == M * g * xi)


@theorem
def the_one_remaining_normal_form_input():
    """Only the fixed-tube analytic majorant remains read; all downstream joins are derived."""
    return sorry(
        "NF-MAJORANT (read, note 52 sections 2 and 3): fixed nested complex exterior tubes, uniform "
        "inner-Kepler circle-action and inverse-frequency bounds, the averaging and Lie-pullback "
        "constants M_a,K with their domain losses, and C^11 bounds after two preparatory steps. "
        "The weighted ideal, U-A, CHG, all rates, both roots and the return integrals are derived "
        "from this input in the markdown"
    )


# Prints, on `uv run chemlean three_bodies/leaves/h4-k3-twist-mixed-flow-divided-root.chem.py`:
#
#     not finished (21 theorems; resting 1 on sorry, 20 on assumptions)
#
# `--sorries` lists exactly NF-MAJORANT.
