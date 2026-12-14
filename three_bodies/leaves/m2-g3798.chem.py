"""Micro-obligation g3798 for WLO-02 (child what_is_left_is_open, under parent D).

The exact claim of the micro-implication, and nothing else:

    b > 0, d > 0   ==>   (a/b <= c/d  if and only if  a*d <= b*c),

for exact numbers a, b, c, d. The single step is multiplying the inequality by the positive
product b*d, which preserves order:

    a/b <= c/d   iff   (a/b) * (b*d) <= (c/d) * (b*d)   iff   a*d <= b*c.

Chemlean has no separate implication or iff object, so the iff is proved as the two directions,
one theorem each, under the two antecedents b > 0 and d > 0. A direction assumes its own left
side (the implication hypothesis) and shows its right side; it never assumes the side it shows.
Together the two theorems give the iff.

Joins made by reading: none. This file has no sorry, no hand join, no cited source, no A06 or A15
route, no wave-integral composition, no float, and no hidden desired conclusion in the givens. The
antecedents are exactly b > 0 and d > 0. The direction hypotheses are the structure of the iff,
not extra antecedents. A float run is not used; every number is exact.
"""

from chemlean import *


@theorem
def g3798_forward():
    """b > 0 and d > 0: a/b <= c/d implies a*d <= b*c.

    Multiply a/b <= c/d by b*d > 0, which preserves order. On the left, (a/b)*b*d = a*d; on
    the right, (c/d)*b*d = b*c.
    """
    a, b, c, d = unknown("a"), unknown("b"), unknown("c"), unknown("d")
    with given(b > 0, d > 0), given(a / b <= c / d):
        return show(a * d <= b * c)


@theorem
def g3798_backward():
    """b > 0 and d > 0: a*d <= b*c implies a/b <= c/d.

    Divide a*d <= b*c by b*d > 0, which preserves order. On the left, (a*d)/(b*d) = a/b; on
    the right, (b*c)/(b*d) = c/d.
    """
    a, b, c, d = unknown("a"), unknown("b"), unknown("c"), unknown("d")
    with given(b > 0, d > 0), given(a * d <= b * c):
        return show(a / b <= c / d)
