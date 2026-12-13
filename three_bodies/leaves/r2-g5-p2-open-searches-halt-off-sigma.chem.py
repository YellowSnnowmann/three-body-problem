"""Exact algebra behind r2-g5-p2-open-searches-halt-off-sigma.md.

Checked here, as exact identities and inequalities:
  - f = R'^2 - 4/R has f' = 2 R' (R'' + 2/R^2), so with R'' >= -2/R^2 and R' > 0, f' >= 0;
  - at R' = 0, f = -4/R < 0, so a fast-escape value f > 0 cannot reach R' = 0 while the
    bounds are kept (the disjointness of TURN and FAST);
  - after the bound R'' <= -1/(2 R^2) < 0, R' is strictly decreasing, so a later R' > 0
    cannot follow an earlier R' < 0 (the other half of disjointness);
  - at speed 0 and at the top speed vmax = 3/sqrt(S), the strict tests hold at time 0.
Joins by reading: the topology and continuity steps, and the three named sorries below.
A float run is not used. No outside source was read.
"""

from chemlean import *


@theorem
def the_fast_escape_quantity_is_nondecreasing_while_the_radius_rises():
    """f = R'^2 - 4/R.  df/dt = 2 R' R'' + 4 R'/R^2 = 2 R' (R'' + 2/R^2)."""
    r, rd, rdd = unknown("R"), unknown("Rd"), unknown("Rdd")
    with given(r > 0, rd > 0, rdd * r**2 + 2 >= 0):
        dfdt = 2 * rd * rdd + 4 * rd / r**2
        return show(dfdt == 2 * rd * (rdd + 2 / r**2)) and show(dfdt >= 0)


@theorem
def the_fast_escape_quantity_is_negative_at_a_turning_point():
    """At R' = 0, f = -4/R < 0.  So f > 0 earlier plus f nondecreasing on ascent
    forbids reaching R' = 0, i.e. forbids a turn after a fast escape."""
    r = unknown("R")
    with given(r > 0):
        return show(0 - 4 / r < 0)


@theorem
def a_turn_cannot_come_before_a_fast_escape_while_the_upper_bound_holds():
    """R'' <= -1/(2R^2) < 0 on [t2, t1].  Over a step of length dt > 0, R'(t1) = R'(t2) + int R''
    <= R'(t2) - dt/(2 R^2) < R'(t2) < 0, so R'(t1) > 0 is impossible.  Checked: the bound is negative."""
    r, dt, rd2 = unknown("R"), unknown("dt"), unknown("Rd2")
    with given(r > 0, dt > 0, rd2 < 0):
        decrement = 0 - dt / (2 * r**2)
        return show(decrement < 0) and show(rd2 + decrement < 0)


@theorem
def the_two_end_speeds_pass_the_strict_tests_at_time_zero():
    """(Review: v = 0 is NOT a TURN start, since R < S just after on the section R = S; see md 1a.
    Only the vmax half below is used for the end speeds.)
    v = 0: R' = 0, and R'' <= -1/(2S^2) < 0 gives R' < 0 just after, with R < S.
    v = vmax = 3/sqrt(S): R'^2 = 9/S > 4/S = 4/R (strict fast escape at t = 0)."""
    s, w = unknown("S"), unknown("w")
    with given(s > 0, w > 0, w * w == s):
        vmax = 3 / w
        return show(vmax**2 == 9 / s) and show(vmax**2 - 4 / s == 5 / s) and show(5 / s > 0)


# ------------------------------------------------------------------ steps that are not shown


@theorem
def h16a_holds_with_strict_slack_on_an_unresolved_ascent():
    """H16(a+).  On an unresolved ascent the inner state, |h| and R'' stay in the interior of the
    constants used to define TURN and FAST.  Note 16 states the bounds, not the slack."""
    return sorry("H16(a+): the family bounds of note 16 hold with strict slack, on every unresolved ascent")


@theorem
def finite_time_flow_depends_continuously_on_the_section_state():
    """J1.  For the finite time t and a noncollision compact family, the flow map is continuous in
    (d, v).  Textbook, here used only to make strict finite-time tests open."""
    return sorry("continuous dependence on data of a finite-time noncollision orbit")


@theorem
def validated_enclosures_converge_so_a_strict_finite_certificate_is_found():
    """J3 = a7 reading (b).  A validated integrator, run with enough precision, proves any strict
    finite-time inequality that is true on a compact noncollision stretch."""
    return sorry("convergence of validated enclosures (a7, reading b)")
