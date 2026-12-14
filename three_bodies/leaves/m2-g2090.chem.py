"""Micro-obligation g2090 for consumer H72-04 (child H72 under H7).

The exact claim of the micro-implication, and nothing else:

    S > 0,   x = S^(-1/2),   c > 0   ==>   1/(c*S) = x^2/c.

The single step is the one named in the obligation: x = S^(-1/2) squares to x^2 = 1/S,
and substituting 1/S = x^2 in 1/(c*S) = (1/c)*(1/S) writes the left side as x^2/c.

The antecedents here are exactly S > 0, x = S^(-1/2) and c > 0. chemlean has no
fractional power of an unknown (Unknown.__pow__ takes only a whole number), so
x = S^(-1/2) is written in the one exact way the language offers: root = sqrt(S)
inside given(S > 0), then given(x == 1 / root). For S > 0 the square root is the
nonnegative one, and 1/sqrt(S) is S^(-1/2). The inner given is only that defining
relation; no sign and no product is assumed, and the conclusion is derived from the
three antecedents, not read off one of them.

Joins made by reading: none. This file has no sorry, no hand join, no cited source,
no A06 integral, no A15 trigonometry, no wave-integral composition, no float, and no
hidden desired conclusion in the givens. A float run is not used; every step is exact.
"""

from chemlean import *


@theorem
def g2090_substitution_one_over_S_is_x_squared():
    """S > 0, x = S^(-1/2) and c > 0 give 1/(c*S) = x^2/c.

    Squaring x = 1/sqrt(S) gives x^2 = 1/S. With c > 0 and S > 0,
    1/(c*S) = (1/c)*(1/S) = x^2/c.
    """
    S = unknown("S")
    x = unknown("x")
    c = unknown("c")
    with given(S > 0, c > 0):
        root = sqrt(S)
        with given(x == 1 / root):
            return show(1 / (c * S) == x**2 / c)
