"""Scalar checks for the spatial wall projections in note 121.

The joins by reading are the projection of the wall derivative to the
transverse coordinate and the identification of two collinear kicks with the
quadratic finite difference. This file checks only those scalar identities.
No outside sources are used.
"""

from chemlean import *


@theorem
def the_quadratic_wall_derivative_has_constant_numerator():
    """Clear the derivative numerator for (b+c*s)/sqrt(q(s))."""
    a, b, c, s = (unknown(name) for name in ("a", "b", "c", "s"))
    q = a + 2 * b * s + c * s**2
    delta = a * c - b**2
    return show(2 * c * q - 2 * (b + c * s) ** 2 == 2 * delta)


@theorem
def the_two_kick_difference_is_bilinear():
    """Take the mixed finite difference of a quadratic polynomial."""
    u, v, w, x, p, q = (unknown(name) for name in ("u", "v", "w", "x", "p", "q"))
    return show(
        (u + v * (x + p + q) + w * (x + p + q) ** 2)
        - (u + v * (x + p) + w * (x + p) ** 2)
        - (u + v * (x + q) + w * (x + q) ** 2)
        + (u + v * x + w * x**2)
        == 2 * w * p * q
    )
