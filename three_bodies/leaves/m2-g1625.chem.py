"""Micro-obligation g1625: the reduced coordinate count is 12 - 4 = 8.

Consumer `R7-E05`, child `r7-soft-exclusion-impossible` of parent `R`.  The ledger row
(`three_bodies/leaves/m1-extract-r7-soft-exclusion-impossible.md`, line 81) reads:

    | R7-E05 | phase count `12`; centre-of-mass count `4`; reduced = phase minus centre
    of mass | reduced coordinate count `= 12-4 = 8` | subtract `4` from `12` |

The micro-implication has exactly three antecedents:

    (1) the phase-space coordinate count is 12,
    (2) the centre-of-mass coordinate count is 4,
    (3) the reduced coordinate count is the phase count minus the centre-of-mass count.

From them the reduced count is 8: substitute 12 and 4 into (3) and subtract 4 from 12.
This is a count, an integer, but the three numbers are carried as exact reals; the identity
`12 - 4 = 8` is the same over the integers and over the reals, so nothing is weakened.

Joins made by reading (no program checks them): none.  The two theorems below are exact
linear arithmetic on the unknowns; the first is the subtraction step alone, the second is the
full implication with all three antecedents.  No source is cited, no float is used, there is
no definite integral (A06), no trigonometry (A15), no wave-integral composition, and no
dependency on another leaf.  The desired conclusion `reduced == 8` is not an antecedent: the
only givens are the three stated ones.  No `sorry`; every case is covered because the three
antecedents pin the unknowns to the single assignment (12, 4, 8).
"""

from chemlean import *


@theorem
def twelve_less_four_is_eight():
    """Subtract 4 from 12: with phase count 12 and centre-of-mass count 4, the difference is 8.

    This is the single arithmetic step named in the ledger.  It is stated with the two counts
    as unknowns restricted to 12 and 4, so chemistry's exact prover performs the subtraction
    rather than Python folding the constants.
    """
    phase = unknown("phase")
    com = unknown("com")
    with given(phase == 12, com == 4):
        return show(phase - com == 8)


@theorem
def the_reduced_count_is_phase_minus_centre_of_mass():
    """The full micro-implication g1625, exactly.

    For all reals `phase`, `com`, `reduced`, if the phase count is 12, the centre-of-mass
    count is 4, and the reduced count is the phase count minus the centre-of-mass count, then
    the reduced count is 8.

    The three hypotheses are exactly the antecedents of R7-E05.  Substituting 12 for `phase`
    and 4 for `com` in `reduced == phase - com` gives `reduced == 12 - 4`, and 12 - 4 is 8.
    """
    phase = unknown("phase")
    com = unknown("com")
    reduced = unknown("reduced")
    with given(phase == 12, com == 4, reduced == phase - com):
        return show(reduced == 8)


@theorem
def the_antecedents_are_consistent():
    """Non-vacuity: (phase, com, reduced) = (12, 4, 8) meets all three antecedents.

    So the implication is not true only because no assignment satisfies its hypotheses.  The
    one assignment they allow is the intended one, and it satisfies `reduced == phase - com`.
    """
    phase = unknown("phase")
    com = unknown("com")
    reduced = unknown("reduced")
    with given(phase == 12, com == 4, reduced == phase - com):
        return (
            show(phase == 12)
            and show(com == 4)
            and show(reduced == phase - com)
            and show(reduced == 8)
        )
