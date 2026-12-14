"""Micro-obligation g2601 for m2-frozen-reduces-to-M1 (see m2-g2601.md).

The claim is one derivative step. With X > 0, w > 0 and s >= 0, the derivative with respect to s
(s' = 1) of the frozen amplitude -1 / (2 w (X + w s)^2) is 1 / (X + w s)^3. The single step is to
differentiate the rational function and cancel one factor (X + w s).

Joins made by reading: none. The whole claim is one formal derivative of a rational function and
one cancellation, with X > 0, w > 0 and s >= 0 keeping every denominator nonzero. There is no flow,
no normal form, no cited source, no integral (A06), no trigonometry (A15) and no wave composition.
No float run is used.
"""

from chemlean import *

X = unknown("X")
w = unknown("w")
s = unknown("s")


@theorem
def g2601_the_derivative_of_minus_one_over_two_w_times_the_square_is_the_cube():
    """With X > 0, w > 0 and s >= 0: d/ds[-1 / (2 w (X + w s)^2)] = 1 / (X + w s)^3.

    Differentiate the rational function with respect to s (s' = 1) and cancel one factor
    (X + w s). The hypotheses are exactly the antecedents of the micro-implication; each keeps a
    denominator it meets away from zero (X + w s > 0 because X > 0, w > 0, s >= 0).
    """
    with given(X > 0, w > 0, s >= 0):
        return show(change(-1 / (2 * w * (X + w * s) ** 2), [(s, 1)]) == 1 / (X + w * s) ** 3)
