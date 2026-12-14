"""Leaf m2-g2571: three bodies in the plane have six position coordinates.

Micro-obligation g2571, consumer R7-E01 (child r7-soft-exclusion-impossible of
parent R).  Ledger entry: undefined.

Exact hypotheses: three bodies; planar motion; each body has 2 position
coordinates.  Exact conclusion: position coordinate count = 3*2 = 6.
Single step: multiply 3 by 2.

The two counts are the antecedents.  `n_bodies` is the number of bodies, three.
`coordinates_per_body` is the number of position coordinates a single body
carries; planar motion is what makes it two.  The number of position
coordinates in the whole state is their product, and the obligation is that
product being six.

Joins made by reading (no program checks them): none.  Every step is exact
arithmetic on the two unknowns below.  No source is used, no float is used, and
no earlier theorem, A06 integral, A15 trigonometry, wave composition or other
leaf enters.
"""

from fractions import Fraction

from chemlean import *

# The two antecedents, as unknowns fixed by `given` in the theorem below.
# Nothing else is assumed: the domains are all reals and the only hypotheses
# are the two equalities that state the counts.
n_bodies = unknown("n_bodies")
coordinates_per_body = unknown("coordinates_per_body")


@theorem
def g2571():
    """Three bodies, each with 2 position coordinates  ==>  count 3*2 = 6.

    The position of one body in the plane is a pair, one coordinate on each
    axis, so a body carries 2 position coordinates.  Three bodies carry that
    many copies, 3 * 2.  Multiplying gives 6.  This is the exact conclusion of
    g2571 and the whole of its single step.
    """
    with given(n_bodies == 3, coordinates_per_body == 2):
        return show(n_bodies * coordinates_per_body == 6)


@theorem
def the_single_multiplication_is_six():
    """With no assumption: 3 * 2 = 6.

    This records the single arithmetic step on its own, so a reader sees that
    the conclusion is the product of the two counts and nothing else.
    """
    return show(Fraction(3) * Fraction(2) == 6)
