"""Leaf m0-dichotomy-last-trip: after the last turn, a far body goes out for ever or never goes far again.

The logic of the trichotomy is in `m0-dichotomy-last-trip.md` (by hand). What is checked here is the
one piece of arithmetic: with finitely many turns the margin e exists, with e = B / (4 S) for the
largest turn radius S and B the least of the three values of G m_far (m1 + m2). The facts about the radius R that the hand proof uses are named `sorry`s.

Joins made by reading (no program here checks them):
- the S in `at_a_turn_the_pair_keeps_back` of `what_staying_rests_on` is the S here, and `held`,
  `lost`, `both` stand for -E_pair(n), -E, and B = G m_far (m1 + m2) at turn n.
- "for all n" over the finitely many turns is a maximum of finitely many numbers, each finite.
Sources: `the_end_state.chem.py` and `fact_what_is_left.chem.py`, read (docstrings and statements,
not every proof).
"""

from chemlean import *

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


@theorem
def the_trip_facts():
    """What the hand proof uses about R on a trip, none of it re-proved here.

    On a maximal interval of R > S1, R is C^2 with R'' < 0 (`the_far_body_is_pulled_between_two_
    bounds_beyond_an_explicit_size`, proved), so R has at most one critical point, a turn. A trip
    that ends at R = S1 after starting at R = S1 has a turn (Rolle). A trip that never ends has
    R' >= 0 for ever, so no turn, and R goes to infinity (`a_far_body_goes_out_or_turns_back`).
    """
    return sorry(
        "Rolle, strict concavity from R'' < 0, and that R is continuous across R = S1 (the nearest"
        " pair is unique for R >= S1 / 2): hand joins, not checked by a program here"
    )


@theorem
def the_last_trip_dichotomy():
    """The three cases, given the trip facts and the margin for finitely many turns."""
    return the_trip_facts() and finitely_many_turns_give_a_margin()
