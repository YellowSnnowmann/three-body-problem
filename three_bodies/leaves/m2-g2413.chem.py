"""Leaf m2-g2413: six shells modulo one rotation condition leave five.

Canonical micro-obligation g2413, consumer R7-E07 of
`r7-soft-exclusion-impossible` (a child of parent R).  Ledger entry: undefined.

Exact hypotheses: the shell count is 6; quotienting by the one-parameter
rotation group imposes one condition.
Exact conclusion: the shell-mod-rotation count is 6 - 1 = 5.
Single step: subtract one.

Joins made by reading (no program checks them): none.  Every step is exact
arithmetic on the whole numbers below.  No source is used, no float is used,
and no other leaf is composed in.  The two antecedents are exactly those of
the micro-implication: `shells == 6` and `conditions == 1` sit in the `given`,
and nothing else is assumed.  The conclusion `shells - conditions == 5` is not
given; the search obtains it by putting `6` for `shells` and `1` for
`conditions` and subtracting.
"""

from chemlean import *

# The single step in numbers: 6 - 1 = 5.  This is the arithmetic the obligation
# names, with no unknowns at all.
assert 6 - 1 == 5

# The same step at the values the antecedents fix.  `shells` is the shell count
# and `conditions` the number of independent conditions the one-parameter
# rotation quotient imposes.  The count after quotienting is `shells - conditions`.
shells = unknown("shells")
conditions = unknown("conditions")


@theorem
def g2413():
    """shells = 6 and conditions = 1  ==>  shells - conditions = 5.

    Put 6 in for `shells` and 1 in for `conditions`; then 6 - 1 = 5.  This is
    the exact conclusion of the obligation.  It holds for every value meeting
    the two equalities, and no case is split off or dropped.
    """
    with given(shells == 6, conditions == 1):
        return show(shells - conditions == 5)


@theorem
def the_antecedents_are_met():
    """Non-vacuity: the model shells = 6, conditions = 1 meets both antecedents.

    It also satisfies the conclusion, so the implication is not vacuous.
    """
    with given(shells == 6, conditions == 1):
        return show(shells == 6) and show(conditions == 1) and show(shells - conditions == 5)


@theorem
def the_quotient_count_is_six_minus_one():
    """Cross-check: with the two antecedents, the quotient count equals 6 - 1.

    The statement `shells - conditions == 6 - 1` keeps the antecedent values
    written as the obligation writes them, rather than evaluating them to 5
    inside the same line.
    """
    with given(shells == 6, conditions == 1):
        return show(shells - conditions == 6 - 1)
