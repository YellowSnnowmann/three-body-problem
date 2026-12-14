"""Micro-obligation g1236 for r3-grid-approximation (see m2-g1236.md).

With 0 < a <= 1, multiply a <= 1 by 2 and add 9: 2 * a <= 2, so 9 + 2 * a <= 11.

Joins made by reading: none. The claim is one linear inequality step over the reals. There is no
flow, no join, no cited source, no integral (A06), no trigonometry (A15) and no wave composition.
No float run is used; every number is a whole number.
"""

from chemlean import *


@theorem
def g1236_nine_plus_twice_a_is_at_most_eleven():
    """With 0 < a and a <= 1: 9 + 2 * a <= 11.

    Multiply a <= 1 by 2 to get 2 * a <= 2, then add 9. 0 < a is carried so the antecedents are
    exactly those of the micro-implication; no step here needs it.
    """
    a = unknown("a")
    with given(a > 0, a <= 1):
        return show(9 + 2 * a <= 11)
