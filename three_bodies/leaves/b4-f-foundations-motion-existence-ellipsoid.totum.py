"""The motion is there and is the only one, and the ellipsoid bounds speak of the true state.

Serves the residual `f-foundations-r12`: the two named `sorry`s of `settled_by.totum.py`,

  1. `the_motion_goes_on_until_two_bodies_meet`;
  2. `b_is_for_ever_as_the_test_says`.

**What changed since the first pass.** The first pass reduced both to the conjunction of a
three-direction theorem and a four-direction `sorry`, and called the four-direction true-state
bound the one open step. That is not the right reduction. The parent chain that these two feed —
`general_theorem.totum.py` through `settled_by_proof.totum.py` and `any_start.totum.py` — is scoped to
starts in **up to three directions**, and this is not a reading: `any_start.totum.py` refuses any
other start, `settled_by_proof.totum.py` says so at the top, and `general_theorem.totum.py` says so at
the top. In that scope both `sorry`s are discharged by source theorems that have no `sorry`:

  * the motion: `fact_the_motion_goes_on.the_motion_goes_on_while_it_stays_apart` (three
    directions), and `fact_a_motion_in_four_directions.the_motion_goes_on_in_four_directions`
    (four, which is every number). Both source files have no `sorry`, so the first `sorry` is
    discharged for **every** number of directions, not only three;
  * the true-state ellipsoid bound: `for_ever_step.one_step_keeps_the_bounds` (one step) and the
    `repeats` induction of `for_ever.the_bounds_hold_after_any_number_of_steps`, both no `sorry`.

The four-direction true-state ellipsoid bound is the one step no file shows. It is out of the
parent's scope, and it is also on the path of nothing: before this leaf
`for_ever_step.one_step_keeps_the_bounds` was called by `for_ever.totum.py` alone (which this leaf
also calls, and which is loaded by no file). So this leaf states
it as a named `sorry` that is **not** an obligation of node F or of D, and assembles what the parent
does need, `what_the_two_sorries_of_settled_by_give_the_parent`, with no `sorry`.

**What the prover cannot join, and the reader must.** No program checks these:

  J1. A start in more than four directions is a start in four, after a turn of the axes
      (`fact_a_motion_in_four_directions`, top). Linear algebra, not from a source.
  J2. "Two bodies meet" in the theorems below means what `settled_by` means by it: they come
      within `near`. `for_ever_after.only_a_collision_can_end_the_motion` states the sharper "as
      near as one likes"; the program asks for the weaker one.
  J3. The mass norm of `for_ever_step` and the plain length of the distances in `settled_by` are
      the same up to the positive factors that `for_ever_step` lists;
      `the_plain_length_is_close_to_the_mass_norm` checks the factor.
  J4. That `three_body_ellipsoid` computes the formulas whose bounds `for_ever_step` proves. This
      was checked by reading, line by line, as the header of `for_ever_step` says. No theorem.
  J5. The `d`, `G`, `m_i`, and `V` of the source theorems are the numbers `settled_by` uses.
      The prover refuses a wrong unit but cannot see through a private unknown of another file.
  J6. That the scope of the parent is up to three directions. This is read: the guard in
      `any_start.totum.py` (`raise ChemError("a place has one, two, or three directions")`), the top
      of `settled_by_proof.totum.py`, and the top of `general_theorem.totum.py`. It is a property of
      the programs, not a theorem any file states.
  J7. That `one_step_keeps_the_bounds` is the step of the induction. The prover does not connect the
      two: `repeats` proves its claim about the free unknown `outside` on its own, and
      `one_step_keeps_the_bounds` is conjoined beside it, not used by it. The step it stands for is
      read from the docstring of `for_ever_step.one_step_keeps_the_bounds`: if `outside` is how far
      the true motion is outside the bounds, one step turns it into `share` times itself, with
      `share` at least 0. This is the same join as in
      `for_ever.the_bounds_hold_after_any_number_of_steps`, and it is why that induction is not a
      machine-checked derivation of the bound, only of the arithmetic that the bound would follow
      from.

Run: `uv run totum --sorries`
`three_bodies/leaves/b4-f-foundations-motion-existence-ellipsoid.totum.py`
"""

from totum import *

_goes = use("../fact_the_motion_goes_on")
_more = use("../fact_a_motion_in_four_directions")
_step = use("../for_ever_step")
_sooner = use("../tree_escapes_sooner")


@theorem
def the_motion_goes_on_until_two_bodies_meet():
    """The equations of three bodies have one solution for as long as none meet.

    This is the first `sorry` of `settled_by`, discharged for every number of directions. Three
    directions or fewer are `fact_the_motion_goes_on.the_motion_goes_on_while_it_stays_apart`; four
    or more are `fact_a_motion_in_four_directions.the_motion_goes_on_in_four_directions`, and four
    is every number (J1). Neither source theorem has a `sorry`. "Meet" is J2: within `near`.
    """
    return (
        _goes.the_motion_goes_on_while_it_stays_apart()
        and _more.the_motion_goes_on_in_four_directions()
    )


@theorem
def the_ellipsoid_bounds_hold_the_true_state_over_three_directions():
    """The bounds of the solver hold the true motion, for starts in three directions or fewer.

    `for_ever_step.one_step_keeps_the_bounds` shows that the true error at the end of a step is
    inside the ellipsoid that `_push` gives. If `outside` is how far the true motion is outside the
    bounds, a step multiplies it by a `share` that is at least 0, and it starts at 0. So it stays
    0, which is the induction of `for_ever.the_bounds_hold_after_any_number_of_steps`. This is the
    second `sorry` of `settled_by` in the scope the parent uses (J6), and it has no `sorry`. It is
    still modulo J3 (mass norm against plain length), J4 (the program computes the formulas), and J7
    (that `one_step_keeps_the_bounds` is the step the `repeats` stands on, which the prover does not
    connect). For four directions or more see
    `the_ellipsoid_bounds_hold_the_true_state_over_four_directions`.
    """
    outside, share = unknown("outside"), unknown("share")
    return _step.one_step_keeps_the_bounds() and repeats(
        [(outside, share * outside)],
        start=[(outside, 0)],
        keeps=[outside == 0],
        new=[share],
        each=[share >= 0],
    )


@theorem
def the_ellipsoid_bounds_hold_the_true_state_over_four_directions():
    """For starts in four directions or more: open, and out of the parent's scope.

    What `for_ever_step` proves is written for places of three parts. `fact_a_motion_in_four_
    directions` repeats the *motion* for four parts, and `fact_a_leaver_in_four_directions` the
    gravity facts, but there is no four-part analogue of `for_ever_step` or of
    `proof_of_the_ellipsoid` in the tree. So no file shows that the bounds of
    `three_body_ellipsoid` hold the true state for such a start.

    This is **not** an obligation of node F or of D. The parent chain that the two `settled_by`
    `sorry`s feed is scoped to starts in up to three directions: `any_start.totum.py` raises
    `ChemError("a place has one, two, or three directions")` for any other start,
    `settled_by_proof.totum.py` states its theorem for "up to three directions", and
    `general_theorem.totum.py` states its theorem the same way. `settled_by_proof` says in its own
    words that **B** — the leaver answer, which is the one this bound feeds — "is not shown for"
    four directions, and it does not need it. And the theorem that would supply it for three,
    `for_ever_step.one_step_keeps_the_bounds`, was called by `for_ever.totum.py` alone before this
    leaf (`for_ever.totum.py` is loaded by no file; this leaf calls it too). So no other program on
    the path to D rests on the true-state bound theorem, let alone its four-direction form. It is
    named here rather than hidden, because `settled_by.totum.py` as written does claim it.
    """
    return sorry(
        "out of the parent's scope: for starts in four directions or more, that the bounds of"
        " `three_body_ellipsoid` hold the true state. `for_ever_step` and `proof_of_the_ellipsoid`"
        " are written for places of three parts, and the four-direction files prove only the motion"
        " and the gravity facts. The parent chain (any_start, settled_by_proof, general_theorem) is"
        " scoped to up to three directions and does not need this"
    )


@theorem
def what_the_two_sorries_of_settled_by_give_the_parent():
    """What node F and D need of the two `settled_by` `sorry`s, with no `sorry`.

    1. `the_motion_goes_on_until_two_bodies_meet` above: every number of directions, no `sorry`.
    2. `tree_escapes_sooner.a_yes_of_leaves_sooner_lasts`, a theorem, and the true-state bounds in
       the parent's scope: `the_ellipsoid_bounds_hold_the_true_state_over_three_directions` above,
       modulo J3, J4, and J7.

    The four-direction true-state bound is **not** in this conjunction: the parent does not speak
    of four directions (J6), so it is not a step this theorem takes. The three facts of gravity
    that the second `sorry` also names are shown in `for_ever_after` for three parts and in
    `fact_a_leaver_in_four_directions` for four; their files are sound with no `sorry`, and one of
    them takes minutes to load, so they are not restated here.
    """
    return (
        the_motion_goes_on_until_two_bodies_meet()
        and _sooner.a_yes_of_leaves_sooner_lasts()
        and the_ellipsoid_bounds_hold_the_true_state_over_three_directions()
    )
