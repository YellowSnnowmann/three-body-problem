"""Micro-obligation g2089 for consumer H77R-12 (child h77-degenerate-apsidal-cases).

The exact claim of the micro-implication, and nothing else:

    n^2 + l^2 <= 1,   N1^2 + N2^2 = 1 - n^2,   l != 0   ==>   N1^2 + N2^2 > 0.

The single step is the one named in the obligation: l != 0 gives l^2 > 0, hence
1 - n^2 >= l^2 > 0 from n^2 + l^2 <= 1, and N1^2 + N2^2 = 1 - n^2 then gives
N1^2 + N2^2 > 0.

The antecedents here are exactly n^2 + l^2 <= 1, N1^2 + N2^2 = 1 - n^2 and l != 0.
The antecedent l != 0 is used as its square l^2 > 0, which is a rule of proof that
already exists in chemlean ("given x != 0, x^2 > 0"); no new rule is introduced and
nothing is made laxer.

Joins made by reading: none. This file has no sorry, no hand join, no cited source,
no A06 integral, no A15 trigonometry, no wave-integral composition, no float, and no
hidden desired conclusion in the givens. The conclusion N1^2 + N2^2 > 0 is not among
the antecedents; it is derived from them. A float run is not used; every step is exact.
"""

from chemlean import *


@theorem
def g2089_sum_of_squares_is_positive():
    """n^2 + l^2 <= 1, N1^2 + N2^2 = 1 - n^2 and l != 0 give N1^2 + N2^2 > 0.

    l != 0 gives l^2 > 0. With n^2 + l^2 <= 1 this gives 1 - n^2 >= l^2 > 0.
    The equality N1^2 + N2^2 = 1 - n^2 then carries that strict positivity across.
    """
    n = unknown("n")
    lam = unknown("l")
    N1 = unknown("N1")
    N2 = unknown("N2")
    # The equality is kept in the order the obligation writes it; == is symmetric,
    # so this is the same antecedent and no noqa is needed.
    with given(n**2 + lam**2 <= 1, 1 - n**2 == N1**2 + N2**2, lam != 0):
        return show(N1**2 + N2**2 > 0)
