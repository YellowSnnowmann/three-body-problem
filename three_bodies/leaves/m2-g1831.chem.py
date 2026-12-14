"""Leaf m2-g1831: substituting c = -1 in W = 1 + e*c gives W = 1 - e.

Micro-obligation g1831, consumer H71-E08 under child H71 ("W = 1 + e*c", "c = -1").
The single step is the substitution of the scalar antecedent c = -1 in W = 1 + e*c,
followed by the exact simplification e*(-1) = -e.

The trig identity cos pi = -1 (A15, D-H71-06) is not used and is not proved here:
this row takes c = -1 as an explicit scalar antecedent and derives only W = 1 - e.

Joins made by reading (no program checks them): none.  Every step is exact rational
algebra on the three scalar unknowns W, e and c.  No source is used, no float is used,
and there is no integral (A06), trigonometry (A15), or composition with another leaf.
"""

from chemlean import *

W = unknown("W")
e = unknown("e")
c = unknown("c")


@theorem
def one_times_negative_one_is_minus_one():
    """e*(-1) = -e, by exact algebra."""
    return show(e * (-1) == -e)


@theorem
def g1831_substituting_c_equals_minus_one():
    """From W = 1 + e*c and c = -1: W = 1 - e.

    Substitute c = -1 into the equation W = 1 + e*c to get W = 1 + e*(-1), then
    simplify e*(-1) to -e.  Both steps are exact algebra.
    """
    with given(1 + e * c == W, c == -1):
        return show(1 - e == W, using=[e * (-1) == -e])


@theorem
def g1831():
    """The micro-implication: W = 1 + e*c and c = -1 give W = 1 - e."""
    with given(1 + e * c == W, c == -1):
        return show(1 - e == W, using=[e * (-1) == -e])
