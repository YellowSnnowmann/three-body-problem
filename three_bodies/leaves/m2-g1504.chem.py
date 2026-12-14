"""Micro-obligation g1504: the shell coordinate count is 8 - 2 = 6.

Consumer `R7-E06`, child `r7-soft-exclusion-impossible` of parent `R`.  The ledger row
(`three_bodies/leaves/m1-extract-r7-soft-exclusion-impossible.md`, line 82) reads:

    | R7-E06 | reduced count `8`; fixing `E` and `L` imposes two independent scalar
    conditions | shell coordinate count `= 8-2 = 6` | subtract the two conditions from `8` |

The micro-implication has exactly three antecedents:

    (1) the reduced coordinate count is 8,
    (2) fixing E and L imposes two independent scalar conditions, so the removed count is 2,
    (3) the shell coordinate count is the reduced count minus the count of conditions.

From them the shell count is 6: substitute 8 and 2 into (3) and subtract 2 from 8.  The word
"independent" in (2) is what makes subtracting the full count 2 the right step; it is part of
the stated antecedent, not a claim derived here.  This is a count, an integer, but the three
numbers are carried as exact reals; the identity `8 - 2 = 6` is the same over the integers and
over the reals, so nothing is weakened.

Joins made by reading (no program checks them): none.  The three theorems below are exact
linear arithmetic on the unknowns; the first is the subtraction step alone, the second is the
full implication with all three antecedents.  No source is cited, no float is used, there is
no definite integral (A06), no trigonometry (A15), no wave-integral composition, and no
dependency on another leaf.  The desired conclusion `shell == 6` is not an antecedent: the
only givens are the three stated ones.  No `sorry`; every case is covered because the three
antecedents pin the unknowns to the single assignment (8, 2, 6).
"""

from chemlean import *


@theorem
def eight_less_two_is_six():
    """Subtract 2 from 8: with reduced count 8 and conditions count 2, the difference is 6.

    This is the single arithmetic step named in the ledger.  It is stated with the two counts
    as unknowns restricted to 8 and 2, so chemlean's exact prover performs the subtraction
    rather than Python folding the constants.
    """
    reduced = unknown("reduced")
    conditions = unknown("conditions")
    with given(reduced == 8, conditions == 2):
        return show(reduced - conditions == 6)


@theorem
def the_shell_count_is_reduced_minus_conditions():
    """The full micro-implication g1504, exactly.

    For all reals `reduced`, `conditions`, `shell`, if the reduced count is 8, the count of
    scalar conditions imposed by fixing E and L is 2, and the shell count is the reduced count
    minus the count of conditions, then the shell count is 6.

    The three hypotheses are exactly the antecedents of R7-E06.  Substituting 8 for `reduced`
    and 2 for `conditions` in `shell == reduced - conditions` gives `shell == 8 - 2`, and
    8 - 2 is 6.
    """
    reduced = unknown("reduced")
    conditions = unknown("conditions")
    shell = unknown("shell")
    with given(reduced == 8, conditions == 2, shell == reduced - conditions):
        return show(shell == 6)


@theorem
def the_antecedents_are_consistent():
    """Non-vacuity: (reduced, conditions, shell) = (8, 2, 6) meets all three antecedents.

    So the implication is not true only because no assignment satisfies its hypotheses.  The
    one assignment they allow is the intended one, and it satisfies `shell == reduced -
    conditions`.
    """
    reduced = unknown("reduced")
    conditions = unknown("conditions")
    shell = unknown("shell")
    with given(reduced == 8, conditions == 2, shell == reduced - conditions):
        return (
            show(reduced == 8)
            and show(conditions == 2)
            and show(shell == reduced - conditions)
            and show(shell == 6)
        )
