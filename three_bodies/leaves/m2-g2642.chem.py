"""Micro-obligation g2642 for consumer H74-A04 of `h74` under parent H7.

Canonical micro-obligation g2642, consumer H74-A04 (row H74-A04 of
`m1-extract-h74.md`, group A of the eligible ledger), a child of parent H7.
Ledger: undefined in this worktree; the claim is transcribed from the shard task
and from row H74-A04 exactly.

Exact hypotheses: D <= R + 2 r; R <= R_1; r <= r_1; R_1 >= 0; r_1 >= 0.
Exact conclusion: D <= R_1 + 2 r_1.
Single step: R + 2 r <= R_1 + 2 r_1; chain with D <= R + 2 r.

Joins made by reading (no program checks them): none.  Every step is exact order
arithmetic over the five real unknowns below.  There is no flow, no join, no
cited source, no A06 integral, no A15 trigonometry, no wave composition and no
composition dependency on another leaf.  No float is used: the unknowns are
symbolic and the coefficients are whole numbers.  The antecedents are exactly
those of the micro-implication: the five inequalities above, and nothing else.
The conclusion is not among the givens.
"""

from chemlean import *

D = unknown("D")
R = unknown("R")
r = unknown("r")
R_1 = unknown("R_1")
r_1 = unknown("r_1")


@theorem
def the_radius_sum_is_monotone():
    """From R <= R_1 and r <= r_1: R + 2 r <= R_1 + 2 r_1.

    This is the first half of the single step.  Adding the two given
    inequalities gives R + r <= R_1 + r_1, and adding r <= r_1 once more gives
    R + 2 r <= R_1 + 2 r_1.  No sign condition is needed for this half.
    """
    with given(R <= R_1), given(r <= r_1):
        return show(R + 2 * r <= R_1 + 2 * r_1)


@theorem
def the_chain_gives_the_bound():
    """From D <= R + 2 r and R + 2 r <= R_1 + 2 r_1: D <= R_1 + 2 r_1.

    This is the second half of the single step: chaining the two order
    relations.  It is stated with exactly the two relations it consumes, so the
    middle quantity is visible.
    """
    with given(D <= R + 2 * r), given(R + 2 * r <= R_1 + 2 * r_1):  # noqa: SIM300
        return show(D <= R_1 + 2 * r_1)  # noqa: SIM300


@theorem
def g2642_radius_chain():
    """The micro-obligation g2642, with exactly its five antecedents.

    For all reals D, R, r, R_1, r_1 with D <= R + 2 r, R <= R_1, r <= r_1,
    R_1 >= 0 and r_1 >= 0: D <= R_1 + 2 r_1.  The first two antecedents bound
    the middle quantity R + 2 r by R_1 + 2 r_1; the first antecedent bounds D by
    that middle quantity; the chain therefore puts D at or below R_1 + 2 r_1.
    The nonnegativity of R_1 and r_1 is carried as an explicit antecedent and is
    not needed by this order step; it is neither used to hide the conclusion nor
    weakened.  Nothing else is assumed.
    """
    with (
        given(D <= R + 2 * r),  # noqa: SIM300
        given(R <= R_1),
        given(r <= r_1),
        given(R_1 >= 0),
        given(r_1 >= 0),
    ):
        return show(
            D <= R_1 + 2 * r_1,  # noqa: SIM300
            using=[R + 2 * r <= R_1 + 2 * r_1],
        )


@theorem
def the_antecedents_have_a_model():
    """Non-vacuity: D = 0, R = 0, r = 0, R_1 = 0, r_1 = 0 meets every antecedent.

    The program checks that this assignment satisfies the five hypotheses and the
    conclusion, so g2642 is not true only because nothing meets its hypotheses.
    """
    with given(D == 0, R == 0, r == 0, R_1 == 0, r_1 == 0):
        return (
            show(D <= R + 2 * r)  # noqa: SIM300
            and show(R <= R_1)
            and show(r <= r_1)
            and show(R_1 >= 0)
            and show(r_1 >= 0)
            and show(D <= R_1 + 2 * r_1)  # noqa: SIM300
        )
