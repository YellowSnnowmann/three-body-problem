"""Micro-obligation g3023 for consumer H16-18 (see m2-g3023.md).

The exact claim:

    H: rho > 0;  K > 0;  0 < d;  48 d < rho K.
    C: 24 d/rho < K/2.
    Step: multiply 48 d < rho K by 1/(2 rho) > 0.

How the claim is carried.  d, rho and K are three reals.  The antecedents are given
literally: rho > 0, K > 0, d > 0, and 48 d < rho K.  The single step multiplies the strict
inequality 48 d < rho K by the positive number 1/(2 rho), which preserves the direction of
the inequality and turns the two sides into 24 d/rho and K/2.

JOINS MADE BY READING: none.  Every step is exact rational algebra and order on the reals
below.  No source is used, no float is used, there is no definite integral (A06), no
trigonometry (A15), no wave-integral or other composition, and no `sorry`.
"""

from chemlean import *


@theorem
def half_the_gap_is_below_half_the_width():
    """From rho > 0 and 48 d < rho K: 24 d/rho < K/2.

    Multiply 48 d < rho K by 1/(2 rho) > 0.  The left side becomes 24 d/rho, the right
    side becomes K/2, and the direction is preserved because 2 rho > 0.
    """
    d, rho, K = unknown("d"), unknown("rho"), unknown("K")
    with given(rho > 0, 48 * d < rho * K):
        return show(24 * d / rho < K / 2)


@theorem
def g3023():
    """g3023 exactly, as the literal implication.

    Given rho > 0, K > 0, d > 0 and 48 d < rho K, show 24 d/rho < K/2.  The one step is
    the multiplication of 48 d < rho K by 1/(2 rho) > 0.
    """
    d, rho, K = unknown("d"), unknown("rho"), unknown("K")
    with given(rho > 0, K > 0, 0 < d, 48 * d < rho * K):  # noqa: SIM300
        return show(24 * d / rho < K / 2)
