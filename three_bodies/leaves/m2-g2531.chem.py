"""Micro-obligation g2531 for consumer H773-07 (see m2-g2531.md).

The task: for arbitrary reals x, y, a1, a2, c1 and c2, show

    (x*a2 + y*a1 + x*c2 - y*c1) - (x*a2 - y*a1 + x*c2 + y*c1) = 2*y*(a1 - c1).

There are no antecedents. The single step is to subtract the two bracketed sums and collect
like terms: the terms x*a2 and x*c2 cancel, while y*a1 - (-y*a1) = 2*y*a1 and
-y*c1 - y*c1 = -2*y*c1, giving 2*y*a1 - 2*y*c1 = 2*y*(a1 - c1).

This is the elementary collection step used by the consumer leaf
`h773-fifth-pole-determinant-independence` (node H773-07), where a difference of two
determinant rows has to be reduced to twice the y-times-(a1 - c1) term.

Joins made by reading: none. The whole claim is ring arithmetic over the reals, which chemlean
proves from its own rules. There is no flow, no join, no cited source, no integral (A06), no
trigonometry (A15) and no wave composition. No float run is used; every step is exact.
"""

from chemlean import *

x, y = unknown("x"), unknown("y")
a1, a2 = unknown("a1"), unknown("a2")
c1, c2 = unknown("c1"), unknown("c2")


@theorem
def the_x_terms_cancel():
    """For every real x, a2 and c2: (x*a2 + x*c2) - (x*a2 + x*c2) = 0."""
    return show((x * a2 + x * c2) - (x * a2 + x * c2) == 0)


@theorem
def y_a1_minus_negative_y_a1_is_two_y_a1():
    """For every real y and a1: y*a1 - (-y*a1) = 2*y*a1."""
    return show(y * a1 - (-y * a1) == 2 * y * a1)


@theorem
def minus_y_c1_minus_y_c1_is_minus_two_y_c1():
    """For every real y and c1: -y*c1 - y*c1 = -2*y*c1."""
    return show(-y * c1 - y * c1 == -2 * y * c1)


@theorem
def g2531_row_difference_is_two_y_times_a1_minus_c1():
    """The micro-obligation under its exact antecedents, which are none:

    (x*a2 + y*a1 + x*c2 - y*c1) - (x*a2 - y*a1 + x*c2 + y*c1) = 2*y*(a1 - c1).

    The two bracketed sums are subtracted term by term. The x*a2 and x*c2 terms cancel, and
    the y*a1 and y*c1 terms collect by the two preceding identities, leaving
    2*y*a1 - 2*y*c1 = 2*y*(a1 - c1).
    """
    return show(
        (x * a2 + y * a1 + x * c2 - y * c1) - (x * a2 - y * a1 + x * c2 + y * c1)
        == 2 * y * (a1 - c1),
        using=[
            the_x_terms_cancel(),
            y_a1_minus_negative_y_a1_is_two_y_a1(),
            minus_y_c1_minus_y_c1_is_minus_two_y_c1(),
        ],
    )
