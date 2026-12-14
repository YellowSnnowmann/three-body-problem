"""Micro-obligation g2223 for the child h43-herman-normal-form (consumer H43NF-21).

Canonical micro-obligation g2223, serving the child h43-herman-normal-form (a leaf under parent
H in LEAF_B.md).  Exact hypotheses: q >= 1, u > 0, v > 0, v <= u + 3, u v q^2 >= 1.
Exact conclusion: q^2 u >= 1/4.

Read the conclusion as the row it serves.  In the golden-ratio core step of the Herman normal
form the integer q is at least 1, u and v are the two distances |gamma - a/q| and
|gamma' - a/q|, and u v q^2 is a nonzero integer, so it is at least 1.  This file checks only
the scalar step: those five hypotheses give q^2 u >= 1/4.  It takes both branches of the
underlying argument, u >= 1/4 and u < 1/4, so no hypothesis u < 1 is needed and none is used.

What this program checks, exactly, under the stated assumptions:
  * `g2223`: under q >= 1, u > 0, v > 0, v <= u + 3, u v q^2 >= 1,  q^2 u >= 1/4.
    Case u >= 1/4: q >= 1 gives q^2 >= 1, so q^2 u >= u >= 1/4.
    Case u < 1/4: v < 1/4 + 3 = 13/4 < 4, so 1/v > 1/4; and u v q^2 >= 1 divided by v > 0
    gives q^2 u >= 1/v > 1/4.
  * `the_two_cases_cover_every_case`: with no assumption, u >= 1/4 or u < 1/4.  This records
    that the split in `g2223` leaves no case out.

What this program does NOT claim:
  * It does not prove that u v q^2 is an integer, that u = |gamma - a/q|, or any dynamical or
    Diophantine fact of the Herman normal form.  Those are the hand joins of the child; none is
    used here.
  * No `sorry`, no cited source, no definite integral (A06), no trigonometry (A15), no
    wave-integral composition, and no float.  Every quantity is a real unknown.

Joins by reading: none beyond the statement of the micro-obligation.
"""

from chemlean import *


@theorem
def the_two_cases_cover_every_case():
    """With no assumption: u >= 1/4 or u < 1/4.

    The split of `g2223` into u >= 1/4 and u < 1/4 is exhaustive; this records it for every
    real u, so no case is left out of the proof.
    """
    u = unknown("u")
    if u >= exact("1/4"):
        return show(u >= exact("1/4"))
    return show(u < exact("1/4"))


@theorem
def g2223():
    """q >= 1, u > 0, v > 0, v <= u + 3, u v q^2 >= 1  ==>  q^2 u >= 1/4.

    Case u >= 1/4: q^2 >= 1 since q >= 1, so q^2 u >= u >= 1/4.
    Case u < 1/4: v <= u + 3 < 1/4 + 3 < 4, so 1/v > 1/4; dividing the product bound
    u v q^2 >= 1 by v > 0 gives q^2 u >= 1/v > 1/4.  Either way q^2 u >= 1/4.
    """
    q, u, v = unknown("q"), unknown("u"), unknown("v")
    with given(q >= 1, u > 0, v > 0, v <= u + 3, u * v * q**2 >= 1):
        if u >= exact("1/4"):
            return show(q**2 * u >= exact("1/4"))
        return show(v < 4) and show(q**2 * u >= exact("1/4"))
