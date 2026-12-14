"""Leaf m2-g0002: the gravitational potential U is positive.

Lives under parent D, step `what_is_left_is_open`
(three_bodies/general_theorem.chem.py:322-332, sorry at line 328), consumer WLO-03.

The micro-obligation g0002 is the arithmetic core of that step. With

    U = G * (m1*m2/r12 + m1*m3/r13 + m2*m3/r23)

and positive masses, positive separations and positive G, the potential is positive.

Joins made by reading (no program checks them): none.  Every step is exact
rational algebra on the unknowns below.  No source is used, no float is used.
"""

from chemlean import *

# The seven antecedents as domains: exactly G, m1, m2, m3, r12, r13, r23 > 0.
# Nothing else is assumed.  `above=0` is chemlean's way of saying "a number above 0".
G = unknown("G", above=0)
m1 = unknown("m1", above=0)
m2 = unknown("m2", above=0)
m3 = unknown("m3", above=0)
r12 = unknown("r12", above=0)
r13 = unknown("r13", above=0)
r23 = unknown("r23", above=0)


@theorem
def the_potential_is_positive():
    """U = G (m1 m2 / r12 + m1 m3 / r13 + m2 m3 / r23) > 0.

    Quantified over every G, m1, m2, m3, r12, r13, r23 > 0, and U defined by
    the bracket above.  Each quotient has a positive numerator and a positive
    denominator, so it is positive; a sum of three positive numbers is positive;
    and G > 0 times that positive sum is positive.
    """
    U = G * (m1 * m2 / r12 + m1 * m3 / r13 + m2 * m3 / r23)
    return show(U > 0)


# The same claim written as the literal implication, with the seven antecedents
# in a `given` rather than in the domains.  This is a cross-check on the encoding,
# not a different claim.
G_ = unknown("G_")
m1_ = unknown("m1_")
m2_ = unknown("m2_")
m3_ = unknown("m3_")
r12_ = unknown("r12_")
r13_ = unknown("r13_")
r23_ = unknown("r23_")


@theorem
def the_potential_is_positive_under_the_stated_hypotheses():
    """The same claim as an implication: the seven positive hypotheses imply U > 0."""
    with given(
        G_ > 0,
        m1_ > 0,
        m2_ > 0,
        m3_ > 0,
        r12_ > 0,
        r13_ > 0,
        r23_ > 0,
    ):
        U_ = G_ * (m1_ * m2_ / r12_ + m1_ * m3_ / r13_ + m2_ * m3_ / r23_)
        return show(U_ > 0)
