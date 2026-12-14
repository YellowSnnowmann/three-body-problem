"""Leaf m2-g2765: the positive atom h is ordered against its 5 and 6 multiples.

Canonical micro-obligation g2765, consumer H71-E02: child H71 (under parent H7).
Exact hypothesis: h > 0, where h abbreviates h_* = exp(-a/p^3) and is taken as a
positive atom.  Exact conclusion:

    -5 h < -h < 0 < 5 h < 6 h.

The single step is: multiply h > 0 by 5 and by 6, add signs, and use order
transitivity.  This orders the endpoints of (3).

Joins made by reading (no program checks them): none.  Every step is exact order
arithmetic on the one positive atom h below.  No source is used, no float is used,
and the only explicit antecedent is h > 0; h itself is a free unknown above that
bound, not a second hypothesis.
"""

from chemlean import *

# h stands for h_* = exp(-a/p^3), taken as a positive atom.  It enters as one
# unknown; the positivity is the explicit antecedent of the implication below.
h = unknown("h")


@theorem
def minus_five_h_is_below_minus_h():
    """h > 0  ==>  -5 h < -h.  Multiplying h > 0 by 5 and adding signs."""
    with given(h > 0):
        return show(-5 * h < -h)


@theorem
def minus_h_is_below_zero():
    """h > 0  ==>  -h < 0.  Multiplying h > 0 by -1, which turns the order."""
    with given(h > 0):
        return show(-h < 0)


@theorem
def zero_is_below_five_h():
    """h > 0  ==>  0 < 5 h.  Multiplying h > 0 by 5, which keeps the order."""
    with given(h > 0):
        return show(5 * h > 0)


@theorem
def five_h_is_below_six_h():
    """h > 0  ==>  5 h < 6 h.  Multiplying h > 0 by 6 and by 5; the gap is h."""
    with given(h > 0):
        return show(5 * h < 6 * h)


@theorem
def g2765():
    """h > 0  ==>  -5 h < -h < 0 < 5 h < 6 h.

    The exact obligation.  The four adjacent strict comparisons are shown one by
    one, so no half of the chain is dropped.  Order transitivity then orders the
    endpoints: -5 h < 0 from -5 h < -h < 0, and 0 < 6 h from 0 < 5 h < 6 h.
    """
    with given(h > 0):
        return (
            show(-5 * h < -h)
            and show(-h < 0)
            and show(5 * h > 0)
            and show(5 * h < 6 * h)
            and show(-5 * h < 0, using=[-5 * h < -h, -h < 0])
            and show(6 * h > 0, using=[5 * h > 0, 5 * h < 6 * h])
        )
