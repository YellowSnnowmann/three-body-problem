"""Micro-obligation g2511: |rstar| <= 11/10 from 0 <= r0 < 1 and |rstar - r0| <= 1/10.

Consumer H43NF-10 of child `h43-herman-normal-form`.  The exact hypotheses are
0 <= r0 < 1 and |rstar - r0| <= 1/10; the exact conclusion is |rstar| <= 11/10.
The single step is the triangle inequality
|rstar| <= |r0| + |rstar - r0| < 1 + 1/10.

Joins made by reading (no program checks them): none.  Every step is exact rational
arithmetic over the two reals r0 and rstar.  No source is used, no float is used, there
is no definite integral (A06), no trigonometry (A15), and no wave-integral composition.
No `sorry`.
"""

from fractions import Fraction

from chemlean import *


@theorem
def the_triangle_inequality():
    """|a + b| <= |a| + |b| for every pair of reals a, b."""
    a, b = unknown("a"), unknown("b")
    return show(abs(a + b) <= abs(a) + abs(b))


@theorem
def the_star_stays_inside_the_bound():
    """The micro-obligation g2511, exactly.

    For every pair of reals r0, rstar with 0 <= r0 < 1 and |rstar - r0| <= 1/10:

        |rstar| <= 11/10.
    """
    r0, rstar = unknown("r0"), unknown("rstar")
    with given(r0 >= 0, r0 < 1, abs(rstar - r0) <= Fraction(1, 10)):
        return show(abs(rstar) <= Fraction(11, 10))
