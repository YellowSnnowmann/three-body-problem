"""Micro-obligation g2733 for child H4 (consumer H4-65); also consumed by
h43-herman-hypotheses-and-separation (H43H-12).

Canonical micro-obligation g2733.  Exact hypotheses: D > 0, e > 0, e1 > 0, e + e1 < D.
Exact conclusion: D - e - e1 > 0.  Single step: subtract e + e1 from D.

Read as the row it serves, this is the scalar margin step of the Herman-hypothesis bookkeeping:
the gap between the separation D and the sum e + e1 is strictly positive when the sum is
strictly below D.  This file checks only that arithmetic step.

What this program checks, exactly, under the stated assumptions:
  * `g2733`: under D > 0, e > 0, e1 > 0 and e + e1 < D, the difference D - e - e1 is
    strictly positive.  Rearranged, this is the antecedent e + e1 < D read as D - (e + e1) > 0.
  * `an_exact_instance_satisfies_the_hypotheses_and_conclusion`: one exact rational instance,
    D = 3, e = 1, e1 = 1, meets every antecedent and the conclusion.

What this program does NOT claim:
  * It does not prove any geometric, dynamical, analytic or sourced fact of child H4 or of
    H43H.  It only supplies the scalar margin step.
  * No `sorry`, no cited source, no definite integral (A06), no trigonometry (A15), no
    wave-integral composition, and no float.  Every unknown is a real scalar.
  * No join is made by reading.  The only antecedents are the four of the micro-implication;
    the desired conclusion is not placed among the givens.

Joins by reading: none beyond the statement of the micro-obligation.
"""

from fractions import Fraction as Q

from chemlean import *

# --- The micro-implication ---------------------------------------------------------------------


_D = unknown("D")
_e = unknown("e")
_e1 = unknown("e1")


@theorem
def g2733():
    """D > 0, e > 0, e1 > 0, e + e1 < D  ==>  D - e - e1 > 0.

    Subtract e + e1 from both sides of the strict inequality e + e1 < D; the difference
    D - (e + e1) is then strictly positive.  Written as D - e - e1 > 0.
    """
    with given(_D > 0, _e > 0, _e1 > 0, _e + _e1 < _D):
        return show(_D - _e - _e1 > 0)


# --- Non-vacuity: an exact rational instance of the hypotheses and conclusion -------------------

D0, e0, e10 = Q(3), Q(1), Q(1)


@theorem
def an_exact_instance_satisfies_the_hypotheses_and_conclusion():
    """D = 3, e = 1, e1 = 1: the hypotheses hold and D - e - e1 = 1 > 0."""
    return D0 > 0 and e0 > 0 and e10 > 0 and e0 + e10 < D0 and D0 - e0 - e10 > 0


@main
def show_it():
    print("g2733 checked")
