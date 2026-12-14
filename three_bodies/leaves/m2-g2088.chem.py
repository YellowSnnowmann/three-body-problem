"""Micro-obligation g2088 for consumer H71-E11 (child H71 under H7).

The exact claim of the micro-implication, and nothing else:

    0 < p,   p <= c*x,   x > 0,   c > 0   ==>   p^6 <= c^6 * x^6.

The single step is the one named in the obligation: p <= c*x is a positive inequality
(p > 0, and c*x > 0 from c > 0 and x > 0), so raising it to the sixth power gives
p^6 <= (c*x)^6, and (c*x)^6 = c^6 * x^6.

The antecedents here are exactly 0 < p, p <= c*x, x > 0 and c > 0. The conclusion
p^6 <= c^6 * x^6 is not among the antecedents; it is derived from them. Joins made by
reading: none. This file has no sorry, no hand join, no cited source, no A06 integral,
no A15 trigonometry, no wave-integral composition, no float, and no hidden desired
conclusion in the givens. A float run is not used; every step is exact.
"""

from chemlean import *


@theorem
def g2088_power_six_is_monotone_on_positives():
    """0 < p, p <= c*x, x > 0 and c > 0 give p^6 <= c^6 * x^6.

    p and c*x are both positive, and p <= c*x. Raising the positive inequality to the
    sixth power gives p^6 <= (c*x)^6, and the product power law gives (c*x)^6 = c^6 x^6.
    """
    p = unknown("p")
    c = unknown("c")
    x = unknown("x")
    with given(0 < p, p <= c * x, x > 0, c > 0):  # noqa: SIM300
        return show(p**6 <= c**6 * x**6)
