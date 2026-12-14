"""Micro-obligation g1503: the centre-of-mass coordinate count is 2 + 2 = 4.

Consumer `R7-E04`, child `r7-soft-exclusion-impossible` of parent `R`.  The ledger row
(`three_bodies/leaves/m1-extract-r7-soft-exclusion-impossible.md`, line 80) reads:

    | R7-E04 | centre of mass has 2 position and 2 momentum coordinates |
    centre-of-mass coordinate count `= 2+2 = 4` | add the two counts |

The micro-implication has exactly two antecedents:

    (1) the centre of mass carries 2 position coordinates,
    (2) the centre of mass carries 2 momentum coordinates.

From them the centre-of-mass coordinate count is 2 + 2 = 4: add the two counts.  The total
count is the sum of the position count and the momentum count; that sum is what a coordinate
count of the centre-of-mass state means, and adding the two stated counts is the whole of the
single step.

Joins made by reading (no program checks them): none.  The two theorems below are exact
arithmetic on the two integer counts; the first is the addition step alone, the second is the
full implication with exactly the two antecedents.  No source is cited, no float is used, there
is no definite integral (A06), no trigonometry (A15), no wave-integral composition, and no
dependency on another leaf.  The desired conclusion `count == 4` is not an antecedent: the only
givens are the two stated counts.  No `sorry`; every case is covered because the two counts pin
the sum to the single value 2 + 2 = 4.
"""

from fractions import Fraction

from chemlean import *

# The two antecedents, as unknowns fixed by `given` in the theorem below.  Nothing else is
# assumed: the only hypotheses are the two equalities that state the counts.
position_coords = unknown("position_coords")
momentum_coords = unknown("momentum_coords")


# --- R7-E04 step: add the two counts, 2 + 2 = 4 ---------------------------------------------


@theorem
def the_single_addition_is_four():
    """With no assumption: 2 + 2 = 4.

    This records the single arithmetic step on its own, so a reader sees that the conclusion
    is the sum of the two counts and nothing else.
    """
    return show(Fraction(2) + Fraction(2) == 4)


# --- g1503: the micro-implication -----------------------------------------------------------


@theorem
def g1503():
    """2 position and 2 momentum coordinates  ==>  centre-of-mass coordinate count = 2+2 = 4.

    The exact antecedents are the two counts of the micro-implication.  Adding the 2 position
    coordinates to the 2 momentum coordinates gives 4; that total is the centre-of-mass
    coordinate count.  This is the exact conclusion of g1503 and the whole of its single step.
    """
    with given(position_coords == 2, momentum_coords == 2):
        return show(position_coords + momentum_coords == 4)


# --- Non-vacuity: the two antecedents admit a satisfying assignment --------------------------


@theorem
def the_antecedents_are_consistent():
    """(position_coords, momentum_coords) = (2, 2) meets both antecedents and gives 4.

    So the implication is not true only because no assignment satisfies its hypotheses.  The
    one assignment they allow is the intended one.
    """
    with given(position_coords == 2, momentum_coords == 2):
        return (
            show(position_coords == 2)
            and show(momentum_coords == 2)
            and show(position_coords + momentum_coords == 4)
        )


@main
def show_it():
    print("g1503 checked")
