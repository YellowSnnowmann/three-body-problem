"""Scalar steps of leaf h4-k2-graph-absolute-graph-error (d-uniform graph and return error).

Joins by reading, not checked here (listed in the .md): the drift bound with its d-power loss
(note 185 s3 for the C^0 rate and s4 (6) for the loss eps^-B = (pd)^-B; E1+E3 of
r3-k2-graph-exp-small-drift-in-nf-chart); CH-lambda (r3-k2-graph-nf-chart-bounds, open); the
fast/slow normal form of note 184 s3; J-area and J-flux on |r| <= 2. Checked here: the unit
identity e2 = delta_t / d; that a d-power loss d^-q on the drift turns the floor d >= exp(-a y)
into the exponent q a - c0; the threshold c0 > q a for the C^0 (q = 1), C^5 (q = 17/2) and H6
(q = B+J+10) cases; the exact p- and d-exponents of the T-chart cross term at order k; that the
T-chart cross term beats p^9 with a d-power at every order; that note 185's rescaled chart (T =
j eps^-12, eps = pd) makes the twist derivative d-uniform; that the shear-chart cross term is a
fixed one; and that the chart-change derivatives are bounded by one. Two sorries: exp beats every
power (textbook), and the choice of p0 from eps0. No float is used and no float is proved.

``uv run chemlean --sorries`` lists the two named sorries and the assumptions. Nothing here is a
proof about the real map; the program checks exponent arithmetic only.
"""

from chemlean import *


@theorem
def a_the_j_drift_is_the_t_drift_over_d():
    """delta_j = delta_t / d. In t-units delta_t = P5 Eb (P5 = p^-5, Eb = exp(-b0 y)).

    Dividing by d = exp(-a y) multiplies by Ea = exp(a y), so the j-drift has exponent a - b0.
    """
    a, b0, ex = (unknown(x) for x in ("a", "b0", "ex"))
    with given(ex == a - b0):
        return show(ex == -(b0 - a))


@theorem
def a_a_d_power_loss_turns_the_floor_into_an_exponent():
    """On d >= exp(-a y), d^(-q) <= exp(q a y).

    So a drift bounded by C p^-m d^(-q) exp(-c0 y) is bounded by C p^-m exp(-(c0 - q a) y):
    the d-power loss q adds q a to the exponent.
    """
    q, a, c0, ex = (unknown(x) for x in ("q", "a", "c0", "ex"))
    with given(ex == q * a - c0):
        return show(ex == -(c0 - q * a))


@theorem
def a_the_drift_rate_must_beat_the_loss_times_a():
    """The j-drift is small for small p exactly when c0 > q a (its exponent c0 - q a > 0)."""
    q, a, c0 = (unknown("q"), unknown("a"), unknown("c0"))
    with given(c0 > q * a):
        return show(q * a - c0 < 0)


@theorem
def a_the_c0_reading_q_equal_one_gives_c0_above_a():
    """Units alone (q = 1) give the C^0 threshold c0 > a. This is the weakest reading."""
    a, c0 = unknown("a"), unknown("c0")
    with given(c0 > 1 * a):
        return show(1 * a - c0 < 0)


@theorem
def a_the_c5_reading_q_equal_seventeen_halves():
    """At C^5 the comparison error loses d^(-17/2) (E3, J-loss: 1 + 15/2).

    The threshold is c0 > 17 a / 2, that is a < 2 c0 / 17. This is stronger than c0 > a.
    """
    a, c0 = unknown("a"), unknown("c0")
    with given(c0 > 17 * a / 2):
        return show(17 / 2 * a - c0 < 0) and show(a < 2 * c0 / 17)


@theorem
def a_the_h6_cutoff_covers_the_c5_loss():
    """Note 185 s5: a = b0/N with N = B+J+10. The loss q = 17/2 is covered iff q < N.

    B, J >= 2 suffice (17/2 < 14 <= B+J+10); then a = b0/N gives c0 = N a > q a, so the C^5
    threshold holds. So the H6 cutoff and the C^5 loss are compatible.
    """
    b, j = unknown("B"), unknown("J")
    with given(b >= 2, j >= 2):
        return show(b + j + 10 > 17 / 2)


@theorem
def b_no_d_free_power_of_p_bounds_the_drift_exponent():
    """p^N / d = p^N exp(a y) >= (a^(N+1)/(N+1)!) p^(N - 3(N+1)) by exp(z) >= z^(N+1)/(N+1)!.

    Take z = a y = a/p^3. The exponent is N - 3(N+1) = -2N-3, negative for every N >= 0. So a
    d-free power bound p^N on the t-drift never bounds the j-drift; the d-power loss is genuine.
    """
    n = unknown("N")
    with given(n >= 0):
        return show(n - 3 * (n + 1) == -2 * n - 3) and show(-2 * n - 3 < 0)


@theorem
def b_exp_beats_every_fixed_power():
    return sorry(
        "exp(z) >= z^(N+1)/(N+1)! at z = a/p^3 (textbook, series of exp): with it, p^N/d grows "
        "like p^(-(2N+3)) for every fixed N, so no d-free power bound on the t-drift makes the "
        "j-drift small; an exponential rate c0 above q a is needed."
    )


@theorem
def c_the_t_chart_cross_term_exponent_at_order_k():
    """omega0 = p^-3 A (d j)^(-3/2) = A p^-21 T^(-3/2) with T = t/p^12, T = d j / p^12.

    At order k the p-exponent is -21 + 12(3/2+k) = 12k - 3 = 9 + 12(k-1), the d-exponent is
    -(3/2+k).
    """
    k, ep, ed = (unknown(x) for x in ("k", "ep", "ed"))
    with given(ep == -21 + 12 * (3 / 2 + k), ed == -(3 / 2 + k)):
        return show(ep == 12 * k - 3) and show(ep == 9 + 12 * (k - 1))


@theorem
def c_the_t_chart_cross_term_beats_p9_at_every_order():
    """For k >= 1 the p-exponent 12k-3 is at least 9 and the d-exponent -(3/2+k) is negative.

    With d <= 1, d^(-(3/2+k)) >= 1, so the order-k derivative is at least c p^9 d^(-(3/2+k)).
    Hypothesis (A2) of h41 (a d-free C p^9) fails in the T = t/p^12 chart by that factor.
    """
    k = unknown("k")
    with given(k >= 1):
        return show(12 * k - 3 >= 9) and show(-(3 / 2 + k) < 0)


@theorem
def c_the_note185_chart_makes_the_twist_derivative_d_uniform():
    """Note 185 s5 rescales the base by eps^-12, T' = j / eps^12, eps = pd.

    Then d^k/dT'^k omega0 = eps^(12k) d^k/dj^k omega0 has p-exponent 12k-3 and d-exponent
    12k - 3/2 - k = 11k - 3/2. For k >= 1 this d-exponent is at least 19/2 > 0, so the twist
    derivative is O(p^(12k-3) d^(11k-3/2)) <= p^9 d^(19/2) = O(eps^9): d-uniform.
    """
    k, ep, ed = (unknown(x) for x in ("k", "ep", "ed"))
    with given(k >= 1, ep == 12 * k - 3, ed == 12 * k - 3 / 2 - k):
        return show(ep >= 9) and show(ed == 11 * k - 3 / 2) and show(11 * k - 3 / 2 > 0)


@theorem
def d_the_shear_chart_cross_term_is_one():
    """r = lambda_+ - lambda - n - gamma0 defines r, so lambda_+ = lambda + n + gamma0 + r.

    The coefficient of r in lambda_+ is exactly one, independent of d.
    """
    lam, n, g, r, out = (unknown(x) for x in ("lambda", "n", "gamma0", "r", "lambdaplus"))
    with given(out == lam + n + g + r):
        return show(out - lam - n - g - r == 0)


@theorem
def d_the_chart_change_derivatives_are_bounded():
    """r_j ~ p^-3 d^(-3/2). Then D^m j has p-exponent 3(m-1) and d-exponent (3/2)(m-1).

    With r_t ~ p^-3 d^(-5/2), D^m t(r) has d-exponent (5/2)(m-1). For m >= 1 both exponents are
    nonnegative, so every derivative is at most one for p, d < 1.
    """
    m, ep, ed, ep5 = (unknown(x) for x in ("m", "ep", "ed", "ep5"))
    with given(m >= 1, ep == 3 * (m - 1), ed == 3 / 2 * (m - 1), ep5 == 5 / 2 * (m - 1)):
        return show(ep >= 0) and show(ed >= 0) and show(ep5 >= 0)


@theorem
def e_the_relative_route_exponent_is_worse_by_the_twist_loss():
    """M ~ p^-3 d^(-3/2) = p^-3 exp((3/2) a y); times e2 ~ p^-m exp(-(c0 - q a) y).

    The net exponent is (3/2) a + q a - c0 = (q + 3/2) a - c0, needing c0 > (q + 3/2) a. For
    q = 1 this is c0 > (5/2) a, the number 2 b0/5 of the obstruction leaf.
    """
    q, a, c0, ex = (unknown(x) for x in ("q", "a", "c0", "ex"))
    with given(ex == 3 / 2 * a + q * a - c0):
        return show(ex == (q + 3 / 2) * a - c0)


@theorem
def e_the_absolute_route_drops_the_twist_but_keeps_the_loss():
    """Without M the exponent is q a - c0, needing c0 > q a, not c0 > (q + 3/2) a.

    So the absolute route is weaker by exactly the twist factor 3/2 a, and no more.
    """
    q, a, c0 = (unknown("q"), unknown("a"), unknown("c0"))
    with given(c0 > q * a, a > 0, q > 0):
        return show(q * a - c0 < 0) and show(q * a < (q + 3 / 2) * a)


@theorem
def f_the_e1_row_also_needs_an_exponential_rate():
    """The lambda row e1 has no 1/d from the unit, but its C^5 norm loses d^-(3/2+5) = d^-13/2.

    So c0 > 13 a / 2 is needed for e1 at C^5; this is at most the e2 threshold 17 a / 2.
    """
    a, c0 = unknown("a"), unknown("c0")
    with given(c0 > 13 * a / 2, a > 0):
        return show(13 / 2 * a - c0 < 0) and show(13 / 2 * a <= 17 / 2 * a)


@theorem
def g_the_error_is_below_epsilon_for_small_p():
    return sorry(
        "C p^-m exp(-(c0 - q a) y) < eps0 for p < p0 once c0 > q a (exp beats every power). "
        "The threshold p0 depends on C, c0 - q a, eps0 and the masses, not on d, because the "
        "bound carries no d after the loss q is put into the exponent."
    )


@theorem
def g_the_shear_route_cross_term_is_d_free():
    """In the shear chart the cross term is the fixed one, so the d-exponent is zero.

    The twist-cross-term rate requirement is vacuous there (0 a), unlike the T = t/p^12 chart,
    where it is (3/2+k) a. The remaining d-dependence is the drift loss q, handled above.
    """
    k = unknown("k")
    return show(0 * k == 0)
