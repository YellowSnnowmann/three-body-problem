"""What the answers of `settled_by.chem.py` rest on: a motion is there, and a yes is for ever.

A part of `settled_by.chem.py`. That file has two theorems of the same names on `sorry`. Here is
what is shown of them. It is a file of its own, as these proofs take minutes, and `any_start` loads
`settled_by`.

**The tree.** T: shown in the file that is named.

- `the_motion_goes_on_until_two_bodies_meet`
  - three directions or fewer: T, `fact_the_motion_goes_on`.
  - four directions or more: T, `fact_a_motion_in_four_directions`.
- `b_is_for_ever_as_the_test_says`
  - a yes of the test lasts, given three facts of gravity: T,
    `tree_escapes_sooner.a_yes_of_leaves_sooner_lasts`.
  - the three facts, three directions: T, `for_ever_after`.
  - the three facts, four directions: T, `fact_a_leaver_in_four_directions`.
  - the motion goes on until two meet: the theorem before.
  - the bounds of the solver hold the true state: by reading for three directions or fewer, from
    `for_ever_step`; a `sorry` for four or more.

**Joined by reading.**

1. "Two bodies meet" is meant as `for_ever_after.only_a_collision_can_end_the_motion` means it:
   they come as near as one likes. The program asks for less: the motion is there until two are
   within `near`.
2. The pull of `interacting_bodies` is the law that the program follows.
3. A start in more than four directions is one in four, after a turn of the axes (top of
   `fact_a_motion_in_four_directions`).
4. `leaves_sooner` is called with bounds that hold the true state. `for_ever_step` shows them for
   the formulas of the program, and that the program computes these was checked by reading.
5. The R, r, e, G, masses, and E of the theorems that are named are the same.

    uv run chemlean --sorries three_bodies/fact_what_settled_by_rests_on.chem.py
"""

from chemlean import *

_goes = use("fact_the_motion_goes_on")
_more = use("fact_a_motion_in_four_directions")
_sooner = use("tree_escapes_sooner")
_after = use("for_ever_after")
_leaver = use("fact_a_leaver_in_four_directions")


@theorem
def the_motion_goes_on_until_two_bodies_meet():
    """The equations of three bodies have one solution for as long as none meet.

    `_one` and every other step of `settled_by` take it that a motion with the start that was given
    exists, and that the bounds speak of it. So A, B, and C all rest on it. This is Picard and
    Lindelof, shown by polygons in `fact_a_motion_exists`.
    """
    return (
        _goes.the_motion_goes_on_while_it_stays_apart()
        and _more.the_motion_goes_on_in_four_directions()
    )


@theorem
def b_is_for_ever_as_the_test_says():
    """A body for which `leaves_sooner` says yes leaves for good, until the other two hit.

    This program asks the test, and does not add to it. The speed that it gives is `w`, and the size
    A of the pair that the test used is not given back: only that there is one. The parts join as
    the top of this file says.

    The `sorry` is about the solver, not about gravity: `proof_of_the_ellipsoid` and
    `for_ever_step` show its bounds with places of three parts.
    """
    return (
        _sooner.a_yes_of_leaves_sooner_lasts()
        and _after.the_energy_stays_the_same()
        and _after.the_pull_on_the_leaver_is_bounded()
        and _after.the_pair_is_bound_by_at_least_this()
        and _after.the_leaver_stays_away_from_both()
        and _after.the_nearer_one_is_at_least_so_far()
        and _more.the_energy_stays_the_same_in_four_directions()
        and _leaver.the_pull_on_the_leaver_in_four_is_bounded()
        and _leaver.the_pair_in_four_is_bound_by_at_least_this()
        and _leaver.the_leaver_in_four_stays_away_from_both()
        and the_motion_goes_on_until_two_bodies_meet()
        and sorry(
            "for starts in four directions or more: that the bounds of `three_body_ellipsoid`"
            " hold the true state, which `for_ever_step` and `proof_of_the_ellipsoid` show with"
            " places of three parts"
        )
    )
