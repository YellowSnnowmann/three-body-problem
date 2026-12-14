"""Micro-obligation g2350 for child h43-herman-normal-form (consumer H43NF-03).

Canonical micro-obligation g2350, serving the child h43-herman-normal-form (a leaf under
H43 in LEAF_B.md), ledger row H43NF-03.  Supplies C02, C25.  Route:
r_derivative_in_t_has_the_size_of_the_period_gradient.  Exact hypotheses: w > 0,
|a1 - w| <= w/4, |bt| <= w/4.  Exact conclusion: w/2 <= a1 + bt <= 3w/2.  Single step:
from |a1 - w| <= w/4 get 3w/4 <= a1 <= 5w/4; add -w/4 <= bt <= w/4.

Read the conclusion as the row it serves.  Row H43NF-03 of the child's extract says that a
radial coefficient a1 within w/4 of w and a transverse term bt within w/4 of zero keep the
sum a1 + bt inside the band [w/2, 3w/2]: the distance of a1 from w is at most w/4, the
distance of bt from zero is at most w/4, so the sum is at most 5w/4 + w/4 = 3w/2 and at
least 3w/4 - w/4 = w/2.  This file checks only that scalar interval step.  It does not
prove that a1 is the radial coefficient, that bt is the transverse term, or any dynamical
or analytic fact of the child; those are the read-only joins of the child (dropped), and no
source is used here.

What this program checks, exactly, under the stated assumptions:
  * `the_distance_from_w_gives_the_bounds_on_a1`: under w > 0 and |a1 - w| <= w/4, both
    3 w/4 <= a1 and a1 <= 5 w/4.  This is the first half of the single step: expanding the
    absolute-value bound around w.
  * `the_distance_from_zero_gives_the_bounds_on_bt`: under |bt| <= w/4, both
    -w/4 <= bt and bt <= w/4.  This is the second half: expanding the absolute-value bound
    around zero.
  * `g2350`: under w > 0, |a1 - w| <= w/4, |bt| <= w/4, the conclusion
    w/2 <= a1 + bt <= 3w/2.  This is the two interval bounds added.

The arithmetic is chemlean's exact rule for real formulas, not a float.  Every quantity is a
real unknown.  What this program does NOT claim:
  * It does not prove that a1 is the radial coefficient, that bt is the transverse term, or
    that the band [w/2, 3w/2] bounds the period-gradient derivative in any analytic sense.
    Those are the read-only joins of the child; none is used here.
  * No `sorry`, no cited source, no definite integral (A06), no trigonometry (A15), no
    wave-integral composition, and no float.

Joins by reading: none beyond the statement of the micro-obligation.  The antecedents are
exactly w > 0, |a1 - w| <= w/4, |bt| <= w/4; nothing else is assumed.
"""

from chemlean import *


@theorem
def the_distance_from_w_gives_the_bounds_on_a1():
    """w > 0 and |a1 - w| <= w/4 give 3 w/4 <= a1 and a1 <= 5 w/4.

    The absolute-value bound around w expands to -w/4 <= a1 - w <= w/4; adding w to both
    sides gives 3 w/4 <= a1 and a1 <= 5 w/4.  This is the first half of the single step.
    """
    w = unknown("w")
    a1 = unknown("a1")
    with given(w > 0, abs(a1 - w) <= w / 4):
        return show(a1 >= 3 * w / 4) and show(a1 <= 5 * w / 4)


@theorem
def the_distance_from_zero_gives_the_bounds_on_bt():
    """|bt| <= w/4 gives -w/4 <= bt and bt <= w/4.

    The absolute-value bound around zero expands to -w/4 <= bt <= w/4.  This is the second
    half of the single step.
    """
    w = unknown("w")
    bt = unknown("bt")
    with given(abs(bt) <= w / 4):
        return show(bt >= -(w / 4)) and show(bt <= w / 4)


@theorem
def g2350():
    """w > 0, |a1 - w| <= w/4, |bt| <= w/4  ==>  w/2 <= a1 + bt <= 3w/2.

    Add the two interval bounds: 3 w/4 <= a1 <= 5 w/4 and -w/4 <= bt <= w/4 give
    3 w/4 - w/4 = w/2 <= a1 + bt <= 5 w/4 + w/4 = 3 w/2.  This is the exact conclusion of
    g2350, the interval step that keeps the radial coefficient plus transverse term in the
    band (ledger row H43NF-03, supplies C02, C25).
    """
    w = unknown("w")
    a1 = unknown("a1")
    bt = unknown("bt")
    with given(w > 0, abs(a1 - w) <= w / 4, abs(bt) <= w / 4):
        return show(
            a1 + bt >= w / 2,
            using=[a1 >= 3 * w / 4, bt >= -(w / 4)],
        ) and show(
            a1 + bt <= 3 * w / 2,
            using=[a1 <= 5 * w / 4, bt <= w / 4],
        )
