"""Leaf m0-dichotomy-last-trip: after the last turn, a far body goes out for ever or never goes far again.

The logic of the trichotomy is in `m0-dichotomy-last-trip.md` (by hand). What is checked here is the
one piece of arithmetic: with finitely many turns the margin e exists, with e = B / (4 S) for the
largest turn radius S and B the least of the three values of G m_far (m1 + m2). The facts about the
radius R that the hand proof uses (Rolle, the falling slope, R continuous across R = S1) rest since
2026-12-18 on the mean value and intermediate value theorems (J4, J5 of
b4-f-foundations-validated-tracking, named sorries there) and on checked steps (`the_trip_facts`).

Joins made by reading (no program here checks them):
- the S in `at_a_turn_the_pair_keeps_back` of `what_staying_rests_on` is the S here, and `held`,
  `lost`, `both` stand for -E_pair(n), -E, and B = G m_far (m1 + m2) at turn n.
- "for all n" over the finitely many turns is a maximum of finitely many numbers, each finite.
- J-a (Rolle). On a trip with ends a < b, R(a) = R(b) = S1 (J-c), and R is C^1 on [a, b] (R is
  R_ab of one pair there, J-c, smooth where the gaps are above 0); J4 at g = R, u = a, v = b gives
  xi in (a, b) with R'(xi) (b - a) = R(b) - R(a) = 0, and `a_zero_change_over_a_trip_gives_a_turn`
  gives R'(xi) = 0: a turn.
- J-b (the slope falls). On a trip R is C^2 with R'' <= -K / (2 R^2) < 0 (the md's J1,
  `the_far_body_is_pulled_between_two_bounds_beyond_an_explicit_size`); J4 at g = R' and u < v
  gives R'(v) - R'(u) = R''(xi) (v - u), and `a_negative_second_rate_makes_the_slope_fall` gives
  R'(v) < R'(u). So R' strictly falls, and has at most one zero.
- J-c (R continuous across R = S1). For a fixed pair ab, the gaps and R_ab (the far body's distance
  from the centre of ab) are continuous in time: the motion is continuous, and they are continuous
  functions of the positions (as in h11-diameter-from-spin's J3). At a tie of the two least gaps,
  of size g: g <= rho0 (`the_nearest_pair_is_at_most_this_far`, `r_is_at_most_s_over_w`), the
  third gap is at most 2 g (`gaps_obey_the_triangle_inequality`, `two_small_gaps_cap_the_diameter`),
  so R_ab <= 2 g for each tied pair ab (`pair_centre_lies_inside_the_diameter`,
  `a_bounded_square_gives_a_bounded_length`, D = 2 g), and 2 R_ab < S1
  (`at_a_tie_the_far_body_is_below_half_S1`, with S1 of `fact_what_is_left`). Let ab be a nearest
  pair at a time t with R_ab(t) >= S1 / 2. Then there is no tie at t, so ab is the only nearest
  pair, and R_ab > S1 / 2 on an open interval around t (continuity). If at a time t1 there some
  other pair were nearest, J5 for min(g_ac, g_bc) - g_ab, above 0 at t, would give a tie between
  t and t1, where 2 R_ab < S1: impossible. So R = R_ab there, and R is continuous at t. The same
  argument keeps the nearest pair of a trip up to its ends, where R_ab >= S1 by continuity, so a
  trip that ends has R = S1 at its ends.
Sources: `the_end_state.totum.py` and `fact_what_is_left.totum.py`, read (docstrings and statements,
not every proof); b4-f-foundations-validated-tracking (J4, J5) and h11-diameter-from-spin (called).
"""

from totum import *

_vt = use("b4-f-foundations-validated-tracking")
_h11 = use("h11-diameter-from-spin")
_left = use("../fact_what_is_left")
_J = "kg m^2 s^-2"
_held = unknown("minus E_pair n", _J)
_lost = unknown("W equals minus E", _J, above=0)
_both = unknown("B equals G m_far m1 plus m2", "kg m^3 s^-2", above=0)
_Rn = unknown("R at turn n", "m", above=0)
_S = unknown("S comma the largest turn radius", "m", above=0)


@theorem
def finitely_many_turns_give_a_margin():
    """If each of the finitely many turns has R_n <= S, then E_pair(n) >= E + B / (4 S) for each n.

    The step at one turn is `at_a_turn_the_pair_keeps_back`; here it is only stated with the S that
    a finite maximum gives. S is finite and above 0 as there are finitely many turns, each at a
    finite R. So e = B / (4 S) > 0 and no margin has to be looked for.
    """
    with given(_held <= _lost - _both / (4 * _Rn), _Rn <= _S):
        step = show(_held <= _lost - _both / (4 * _S), using=[_both / (4 * _Rn) >= _both / (4 * _S)])
    return step and show(_both / (4 * _S) > 0 * _both / _S)


_slope, _left_end, _right_end = unknown("x", "m/s"), unknown("a", "s"), unknown("b", "s")


@theorem
def a_zero_change_over_a_trip_gives_a_turn():
    """Rolle from the mean value theorem: x (b - a) = R(b) - R(a) = 0 with b > a gives x = 0."""
    with given(
        _right_end > _left_end, _slope * (_right_end - _left_end) == 0 * _slope * _right_end
    ):
        return show(_slope == 0 * _slope)


_bend = unknown("c", "m s^-2")
_early, _late = unknown("u", "s"), unknown("v", "s")
_rate_early, _rate_late = unknown("R' at u", "m/s"), unknown("R' at v", "m/s")


@theorem
def a_negative_second_rate_makes_the_slope_fall():
    """The slope falls: R'(v) - R'(u) = c (v - u) with c = R''(xi) < 0 and v > u gives
    R'(v) < R'(u)."""
    with given(
        _late > _early, _bend < 0 * _bend, _rate_late - _rate_early == _bend * (_late - _early)
    ):
        return show(_rate_late < _rate_early)


_far = unknown("R", "m", above=0)
_tie = unknown("g", "m", above=0)
_near = unknown("rho0", "m", above=0)
_width = unknown("rho", "m", above=0)
_size = unknown("S1", "m", above=0)
_pull = unknown("K", "m^3 s^-2", above=0)
_spin_top = unknown("jm^2", "m^4 s^-2", above=0)
_tie_example = [
    *(_far == quantity("1 m"), _tie == quantity("1 m"), _near == quantity("1 m")),
    *(_width == quantity("2 m"), _size == quantity("100 m"), _pull == quantity("1 m^3 s^-2")),
    _spin_top == quantity("1 m^4 s^-2"),
]


@theorem
def at_a_tie_the_far_body_is_below_half_S1():
    """At a tie of the two least gaps, of size g: R <= 2 g and g <= rho0, with
    S1 = max(8 rho, 2 C / K), C = 6 K rho + jm^2 and rho = 2 rho0 (`fact_what_is_left`), give
    2 R < S1, as S1 >= 24 rho0."""
    with given(
        _far <= 2 * _tie,
        _tie <= _near,
        _width == 2 * _near,
        _size * _pull >= 2 * (6 * _pull * _width + _spin_top),
        example=_tie_example,
    ):
        return show(2 * _far < _size, using=[_size * _pull >= 24 * _pull * _near])


@theorem
def the_trip_facts():
    """What the hand proof uses about R on a trip.

    On a maximal interval of R > S1, R is C^2 with R'' < 0 (`the_far_body_is_pulled_between_two_
    bounds_beyond_an_explicit_size`, proved), so R has at most one critical point, a turn. A trip
    that ends at R = S1 after starting at R = S1 has a turn (Rolle). A trip that never ends has
    R' >= 0 for ever, so no turn, and R goes to infinity (`a_far_body_goes_out_or_turns_back`).

    Since 2026-12-18: Rolle and the falling slope are the mean value theorem (J4 of
    b4-f-foundations-validated-tracking, joins J-a, J-b) with the two checked steps above; R is
    continuous across R = S1 by the intermediate value theorem (J5 there) and the checked bound at
    a tie (join J-c)."""
    return (
        _vt.mean_value_theorem_for_a_C1_crossing()
        and _vt.intermediate_value_theorem_for_a_continuous_crossing()
        and a_zero_change_over_a_trip_gives_a_turn()
        and a_negative_second_rate_makes_the_slope_fall()
        and _left.the_far_body_is_pulled_between_two_bounds_beyond_an_explicit_size()
        and _left.the_nearest_pair_is_at_most_this_far()
        and _left.r_is_at_most_s_over_w()
        and _h11.gaps_obey_the_triangle_inequality()
        and _h11.two_small_gaps_cap_the_diameter()
        and _h11.pair_centre_lies_inside_the_diameter()
        and _h11.a_bounded_square_gives_a_bounded_length()
        and at_a_tie_the_far_body_is_below_half_S1()
    )


@theorem
def the_last_trip_dichotomy():
    """The three cases, given the trip facts and the margin for finitely many turns."""
    return the_trip_facts() and finitely_many_turns_give_a_margin()
