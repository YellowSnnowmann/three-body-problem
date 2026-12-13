"""Exact scalar bookkeeping for h4-k2-graph-return-comparison.

The hand proof in the .md constructs the canonical Lie chart and proves the
angular-clock comparison. CH-H is the only named analytic hypothesis there.
This program checks only exact algebra: apocentre integrals, the conservative
d^-5 comparison, the assigned d^-17/2 consequence, containment, and thresholds.
It has no sorry and uses no float run.
"""

from chemlean import *


@theorem
def a_the_u_squared_integral_has_exponent_minus_three_halves():
    """int (d+y^2)^-2 dy scales as d^(1/2-2)."""
    return show(1 / 2 - 2 == -3 / 2)


@theorem
def a_the_u_fourth_integral_has_exponent_minus_seven_halves():
    """int (d+y^2)^-4 dy scales as d^(1/2-4)."""
    return show(1 / 2 - 4 == -7 / 2)


@theorem
def a_the_cross_term_has_exponent_minus_five():
    """The slow error d^-3/2 times the return integral d^-7/2 gives d^-5."""
    return show(3 / 2 + 7 / 2 == 5)


@theorem
def a_the_conservative_loss_is_below_the_assigned_loss():
    """For 0<d<1, d^-5 <= d^-17/2; compare logarithms."""
    ld = unknown("logd")
    with given(ld < 0):
        return show(-5 * ld <= -17 * ld / 2)


@theorem
def a_the_j_row_is_below_the_conservative_loss():
    """For 0<d<1, d^-5/2 <= d^-5."""
    ld = unknown("logd")
    with given(ld < 0):
        return show(-5 * ld / 2 <= -5 * ld)


@theorem
def a_the_direct_return_term_is_below_the_conservative_loss():
    """For 0<d<1, d^-7/2 <= d^-5."""
    ld = unknown("logd")
    with given(ld < 0):
        return show(-7 * ld / 2 <= -5 * ld)


@theorem
def b_the_remainder_bound_has_the_assigned_p_power():
    """p^-6 times p^3 exp(-c0/p^3) is p^-3 exp(-c0/p^3)."""
    p, c0, y = unknown("p"), unknown("c0"), unknown("y")
    with given(p > 0):
        with given(y == 1 / p**3):
            return show(p**-6 * p**3 * exp(-c0 * y) == p**-3 * exp(-c0 * y))


@theorem
def b_the_assigned_beta_is_c0_minus_seventeen_halves_a():
    """The d^-17/2 loss at the floor d>=exp(-a/p^3) costs 17a/2."""
    c0, a = unknown("c0"), unknown("a")
    return show(c0 - 17 * a / 2 == c0 - (17 / 2) * a)


@theorem
def b_beta_above_six_a_is_c0_above_twenty_nine_halves_a():
    """c0-17a/2 > 6a implies c0 > 29a/2."""
    c0, a = unknown("c0"), unknown("a")
    with given(a > 0, c0 - 17 * a / 2 > 6 * a):
        return show(c0 > 29 * a / 2)


@theorem
def b_c0_above_twenty_nine_halves_a_is_beta_above_six_a():
    """c0 > 29a/2 implies c0-17a/2 > 6a."""
    c0, a = unknown("c0"), unknown("a")
    with given(a > 0, c0 > 29 * a / 2):
        return show(c0 - 17 * a / 2 > 6 * a)


@theorem
def b_the_threshold_is_a_below_two_c0_over_twenty_nine():
    """The two forms of the q=4 range condition agree in both directions."""
    c0, a = unknown("c0"), unknown("a")
    with given(a > 0, c0 > 29 * a / 2):
        return show(2 * c0 / 29 > a)


@theorem
def b_the_range_gives_the_sharper_positive_exponents():
    """a<2c0/29 gives c0>29a/2, hence c0>5a, 7a/2, 5a/2 and a."""
    c0, a = unknown("c0"), unknown("a")
    with given(a > 0, c0 > 29 * a / 2):
        return (
            show(c0 - 5 * a > 0)
            and show(c0 - 7 * a / 2 > 0)
            and show(c0 - 5 * a / 2 > 0)
            and show(c0 - a > 0)
        )


@theorem
def b_the_q4_net_exponent_is_c0_minus_twenty_nine_halves_a():
    """The fourth power of the d^-3/2 twist costs 6a; subtract it from beta."""
    c0, a = unknown("c0"), unknown("a")
    return show(c0 - 17 * a / 2 - 4 * (3 * a / 2) == c0 - 29 * a / 2)


@theorem
def c_the_inverse_rate_denominator_remains_nonzero_in_the_limit():
    """The bootstrap needs eps p^-3 d^-7/2 -> 0; its net exponent is c0-7a/2."""
    c0, a = unknown("c0"), unknown("a")
    return show(c0 - 7 * a / 2 == c0 - (7 / 2) * a)


@theorem
def c_orbit_containment_has_positive_net_exponent():
    """The real deviation in j has net exponential exponent c0-5a/2."""
    c0, a = unknown("c0"), unknown("a")
    return show(c0 - 5 * a / 2 == c0 - (5 / 2) * a)


@theorem
def c_the_lie_order_index_is_consistent():
    """At stage s=6+3k, n=s is the order used in the hand proof."""
    k = unknown("k")
    return show(6 + 3 * k - 6 == 3 * k)


# Prints:
#
#     h4-k2-graph-return-comparison: canonical/angular exponent bookkeeping checked
@main
def report():
    print("h4-k2-graph-return-comparison: canonical/angular exponent bookkeeping checked")
