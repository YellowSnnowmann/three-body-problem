"""Algebra behind r2-g5-p2-ivt-criterion-for-later-preimages.md.

Checked here, in exact algebra:
  - the local model of the start of a shot: R(t) = S + v t + (1/2) c t^2 with c < 0 has the zero
    t = 0 and exactly one more zero tau = -2 v / c > 0 when v > 0, and R'(tau) = -v < 0
    (the inward crossing is transversal and unique);
  - for v = 0 there is no zero at t > 0;
  - the crossing time of a transversal outward crossing moves continuously: the linear
    model (R - S)(t, x) = a + r (t - T0) with r > 0 has the zero T0 - a / r, a continuous
    function of a;
  - the jump at a grazing: with a quadratic model touching R = S from below, the first
    outward crossing time jumps from about T_g to a far time, and Delta at the near crossing
    is negative, so a sign change of Delta*P across a jump needs no zero.
Joins by reading: everything about the flow (continuous dependence, H16 (a), Theorem B), the
intermediate value theorem, and the existence of two states of opposite sign. See the markdown
file. A float run is not used. No outside source was read.
"""

from chemlean import *


@theorem
def the_start_leg_has_one_more_zero_and_it_is_inward():
    """R = S + v t + c t^2 / 2, c < 0, v > 0: zero tau = -2 v / c, and R'(tau) = v + c tau = -v."""
    v, c = unknown("v"), unknown("c")
    with given(v > 0, c < 0):
        tau = -2 * v / c
        return show(tau > 0) and show(v * tau + c * tau**2 / 2 == 0) and show(v + c * tau == -v)


@theorem
def a_start_with_zero_radial_speed_has_no_later_zero_on_the_start_leg():
    """v = 0, c < 0: R - S = c t^2 / 2 < 0 for t > 0."""
    c, t = unknown("c"), unknown("t")
    with given(c < 0, t > 0):
        return show(c * t**2 / 2 < 0)


@theorem
def a_transversal_crossing_time_is_a_continuous_function_of_the_offset():
    """Linear model near T0: g(t) = a + r (t - T0), r > 0.  Zero: t = T0 - a / r, and g(zero) = 0."""
    a, r, t0 = unknown("a"), unknown("r"), unknown("T0")
    with given(r > 0):
        zero = t0 - a / r
        return show(a + r * (zero - t0) == 0) and show(zero - t0 == -a / r)


@theorem
def a_grazing_touch_gives_two_different_first_crossing_regimes():
    """Model R - S = -(t - tg)^2 + e near a touch at tg, e the offset.  For e > 0 there are two
    zeros tg -+ sqrt(e) and the first outward one is tg - sqrt(e), with slope R' = 2 sqrt(e) > 0 there.
    For e < 0 there is no zero.  At e = 0 the touch has R' = 0 and is not an outward crossing.
    So the first outward crossing time is not continuous at e = 0."""
    s = unknown("s")  # s = sqrt(e) > 0
    with given(s > 0):
        t_minus = -s  # tg = 0
        height = -(t_minus**2) + s**2
        slope = -2 * t_minus
        return show(height == 0) and show(slope == 2 * s) and show(slope > 0)


@theorem
def a_state_with_small_outward_speed_is_a_turn_not_a_parabolic_escape():
    """Delta = v - vstar.  If 0 <= v < vstar then Delta < 0.  Near a grazing, v = 2 sqrt(e) is
    small and vstar is bounded below on the family (H16 (e), compactness), so Delta < 0 there."""
    v, vs = unknown("v"), unknown("vstar")
    with given(v >= 0, vs > v):
        return show(v - vs < 0)


@theorem
def a_connected_set_with_no_zero_of_a_continuous_function_has_one_sign():
    """The converse half of the criterion.  Not shown: connected image in R minus {0}."""
    return sorry("textbook: the continuous image of a connected set is connected (an interval)")


@theorem
def the_intermediate_value_theorem_on_a_path():
    """The forward half of the criterion: f = Delta * P * gamma continuous on [0, 1], f(0) < 0 < f(1)."""
    return sorry("textbook: intermediate value theorem")


@theorem
def the_flow_depends_continuously_on_the_state_on_a_compact_time_interval():
    """Used for P continuous.  The vector field is C^1 away from collisions."""
    return sorry("textbook: continuous dependence for ODE (Picard-Lindelof)")


@theorem
def two_states_of_opposite_sign_on_a_connected_set_exist():
    """GL itself.  The criterion reduces GL to this; it does not prove it."""
    return sorry("existence of a connected set in the graze-free domain on which Delta * P takes both signs")
