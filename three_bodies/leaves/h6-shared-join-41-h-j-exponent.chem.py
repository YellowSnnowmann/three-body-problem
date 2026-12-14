"""Exact checks for the shared join h6-shared-join-41-h-j-exponent (see the .md beside it).

The cluster: for 0 < p < 1 and real M > 12, the comparison slack p^5 is larger than the tube
radius p^M.  The written proof reduces this to the monotonicity of x -> p^x for 0 < p < 1:

    p^M <= p^12 < p^5      for every real M >= 12,

and the sharp threshold is M > 5.  This program checks, in exact arithmetic with whole-number
exponents, the algebra that the reduction uses and the representative instances:

  * p^12 = p^5 * p^7 and 0 < p^7 < 1, hence p^12 < p^5: the exponent gap 5 < 12 is seven;
  * p^13 < p^12 < p^5: the M = 13 instance the consumer checks, and it sits under p^12;
  * p^6 < p^5, p^7 < p^5, p^12 < p^5, p^13 < p^5: the sharp threshold M > 5 at its first
    whole-number cases;
  * the exponent arithmetic 5 - M < 0 for M > 5, and 5 - 12 < 0, which is the whole scalar
    content of the monotonicity step.

It does NOT check the real-exponent step p^M <= p^12 itself: chemlean takes only whole-number
powers of an unknown, and it cannot reason about exp/log symbolically.  That step is the
standard analysis base proved in the .md (monotonicity of the real exponential); it is not a
read join, and no `sorry` stands for it here.  There is no sorry anywhere in this file and no
open reduction.

Floats are not used.  This program checks scalar algebra only and proves no dynamics.
"""

from chemlean import *


@theorem
def the_exponent_gap_between_five_and_twelve_is_seven():
    """p^12 = p^5 * p^7.  For 0 < p < 1, 0 < p^7 < 1, so p^12 < p^5.  The gap in the
    exponents is 12 - 5 = 7, a positive whole number, and the factor p^7 it contributes is
    strictly between 0 and 1."""
    p = unknown("p")
    with given(p > 0, p < 1):
        return (
            show(p**12 == p**5 * p**7)
            and show(p**7 > 0)
            and show(p**7 < 1)
            and show(p**5 * p**7 < p**5)
            and show(p**12 < p**5)
        )


@theorem
def the_p12_radius_lies_below_the_p5_slack():
    """The M = 12 endpoint: p^12 < p^5 for 0 < p < 1, and the ratio p^5 / p^12 = p^-7 > 1.
    This is the second half of p^M <= p^12 < p^5."""
    p = unknown("p")
    with given(p > 0, p < 1):
        return show(p**12 < p**5) and show(p**5 / p**12 > 1)


@theorem
def the_p13_tube_lies_below_the_p12_radius():
    """The M = 13 instance of the consumer: p^13 = p^12 * p < p^12, because 0 < p < 1.  So
    the M = 13 tube is under the p^12 radius, which is itself under the p^5 slack."""
    p = unknown("p")
    with given(p > 0, p < 1):
        return (
            show(p**13 == p**12 * p)
            and show(p**13 < p**12)
            and show(p**12 < p**5)
            and show(p**13 < p**5)
            and show(p**5 / p**13 > 1)
        )


@theorem
def the_sharp_threshold_is_five():
    """The inequality p^M < p^5 holds for every real M > 5, not merely M > 12; the consumer's
    parenthetical (section 10b) states the sharp threshold M > 5.  Its first whole-number
    cases are checked here: p^6, p^7, p^12, p^13 are each below p^5 for 0 < p < 1."""
    p = unknown("p")
    with given(p > 0, p < 1):
        return show(p**6 < p**5) and show(p**7 < p**5) and show(p**12 < p**5) and show(p**13 < p**5)


@theorem
def the_shifted_exponent_is_negative_above_five():
    """The scalar content of the monotonicity step.  Write p^M = p^5 * p^(M-5).  For p^M < p^5
    it is enough that the shifted exponent is negative, M - 5 > 0, i.e. 5 - M < 0.  With
    M > 12 this holds a fortiori, because 12 > 5.  Checked for the symbolic M and at the
    integer witnesses 12 and 13."""
    M = unknown("M")
    with given(M > 12):
        return (
            show(5 - M < 0)
            and show(12 > 5)
            and show(5 - 12 == -7)
            and show(5 - 12 < 0)
            and show(5 - 13 < 0)
        )


@theorem
def the_pm_tube_is_below_the_p5_slack_for_m_above_twelve():
    """Collect the shared statement.  For 0 < p < 1 and real M > 12:

        p^M <= p^12 < p^5.

    The first inequality is the real-exponent monotonicity proved in the .md; the second is
    checked in exact arithmetic here (`the_exponent_gap_between_five_and_twelve_is_seven`).
    The M = 13 instance, which the consumer's program checks directly, is
    `the_p13_tube_lies_below_the_p12_radius`.  This theorem records the conjunction of the
    checked integer facts; it does not re-check the real-exponent step."""
    p = unknown("p")
    with given(p > 0, p < 1):
        return show(p**13 < p**12) and show(p**12 < p**5) and show(p**13 < p**5)


# Prints:
#
#     Shared join 41 (exponent): for 0 < p < 1, p^12 < p^5 and p^13 < p^12 < p^5, so a p^M
#     tube with M > 12 lies below the p^5 comparison slack; the sharp threshold is M > 5.
#
@main
def report():
    print("Shared join 41 (exponent): for 0 < p < 1, p^12 < p^5 and p^13 < p^12 < p^5, so a p^M")
    print("tube with M > 12 lies below the p^5 comparison slack; the sharp threshold is M > 5.")
