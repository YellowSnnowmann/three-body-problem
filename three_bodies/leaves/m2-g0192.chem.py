"""Micro-obligation g0192 for child m2-frozen-reduces-to-M1 (consumer M2FR-04).

Canonical micro-obligation g0192, serving the child m2-frozen-reduces-to-M1 (a leaf under
parent M2 in LEAF_B.md).  Exact hypotheses: b > 0, R > 2 b.  Exact conclusion: R - b > b.
Single step: subtract b from both sides of R > 2 b.

Read the conclusion as the row it serves.  The row M2FR-04 of
m1-extract-m2-frozen-reduces-to-M1.md is the arithmetic half of the F2 fact: when the
section size R is above twice the inner width b, the distance R - b from the pair is still
above b.  This file checks only that scalar step, R > 2 b ==> R - b > b.  It does not show
that the nearest pair is {i,j}; that conclusion needs the triangle inequality and the
centre geometry, and is dropped in the ledger (M2FR-D02).

What this program checks, exactly, under the stated assumptions:
  * `g0192`: under b > 0 and R > 2 b,  R - b > b.
    Subtracting b from both sides of R > 2 b gives R - b > 2 b - b = b.
  * `the_subtraction_of_b_is_the_single_step`: with no assumption, (R - 2 b) = (R - b) - b.
    This records that the step is exactly the subtraction of b from both sides; the left
    identity is what the inequality step moves along.

What this program does NOT claim:
  * It does not prove that {i,j} is the nearest pair, nor any geometric or dynamical fact
    of F2.  Those are the read-only join M2FR-D02 and the hand analysis of the child; none
    is used here.
  * No `sorry`, no cited source, no definite integral (A06), no trigonometry (A15), no
    wave-integral composition, and no float.  Every quantity is a real unknown.
  * No join is made by reading: the only antecedents are b > 0 and R > 2 b.

Joins by reading: none beyond the statement of the micro-obligation.
"""

from chemlean import *


@theorem
def the_subtraction_of_b_is_the_single_step():
    """With no assumption: R - 2 b = (R - b) - b.

    This is the algebra of "subtract b from both sides": taking b from each side of
    R > 2 b is moving the same difference, R - 2 b = (R - b) - b.
    """
    R = unknown("R")
    b = unknown("b")
    return show(R - 2 * b == (R - b) - b)


@theorem
def g0192():
    """b > 0, R > 2 b  ==>  R - b > b.

    Subtract b from both sides of R > 2 b: R - b > 2 b - b = b.  This is the exact
    conclusion of g0192, the arithmetic half of the F2 row M2FR-04.
    """
    R = unknown("R")
    b = unknown("b")
    with given(b > 0, R > 2 * b):  # noqa: SIM300 (chemlean needs the unknown on the left)
        return show(R - b > b)
