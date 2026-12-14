"""Leaf m1-f-f1-10: enough steps pass the goal (child F, F1 finite tracking).

This is the micro-obligation F1-10 from the extraction ledger
`three_bodies/leaves/m1-extract-f.md` (section F1): the arithmetic that turns a
count of passed steps into a lower bound on the goal. It is the only obligation
this file proves.

Hypotheses (exactly the micro-implication antecedents):
    passed >= steps * least
    steps >= goal / least
    least > 0

Conclusion:
    passed >= goal

Single step supplied: passed >= steps * least >= (goal / least) * least = goal.
The middle inequality multiplies `steps >= goal / least` by `least > 0`; the
last is cancellation of a nonzero factor.

JOINS BY READING (no program here checks them): none. The two `show`s below are
each the prover's own ordered-field step on the rationals, and the second uses
the first. Nothing is assumed beyond the three hypotheses.
Sources: none needed; the ledger F1-10 is the only reference, and it is read,
not quoted from any outside text.
"""

from chemlean import *

passed = unknown("passed comma the number of steps that passed the test")
steps = unknown("steps comma the number of steps offered")
goal = unknown("goal comma the distance the test must cover")
least = unknown("least comma the positive floor on one step")


@theorem
def steps_times_the_step_floor_reaches_the_goal():
    """Given steps >= goal / least and least > 0: steps * least >= goal.

    The step is multiplication of the first hypothesis by the positive `least`,
    then cancellation of `least` on the right of `goal / least * least`.
    """
    with given(least > 0):
        with given(steps >= goal / least):
            return show(steps * least >= goal)


@theorem
def enough_steps_pass_the_goal():
    """Given passed >= steps * least, steps >= goal / least and least > 0:
    passed >= goal.

    The step is F1-10: chain the passed-step hypothesis with the lemma above.
    """
    with given(least > 0):
        with given(passed >= steps * least, steps >= goal / least):
            return show(passed >= goal, using=[steps_times_the_step_floor_reaches_the_goal()])


# Two exact instances, to show the arithmetic on numbers as well as on names.
# These are facts about the fractions, not evidence for the general claim.
assert 100 * 3 >= 250  # passed = 300, steps = 100, least = 3, goal = 250
assert exact("7/2") * 2 >= 6  # passed = 7, steps = 7/2, goal = 6, least = 2
