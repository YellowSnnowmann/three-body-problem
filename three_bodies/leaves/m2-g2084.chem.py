"""Leaf m2-g2084: one exponentially accurate coordinate reduces by cancelling p^2.

Under parent H6 (note 185 section 1), consumer H61 (note 185 section 2, "One
exponentially accurate coordinate"), step H61-05.  Micro-obligation g2084.

The micro-obligation is the arithmetic core of that step.  With

    p > 0,   C0 >= 0,   x >= 0,

the fraction

    (C0 * p^6 * x^3) / p^2

equals `C0 * p^4 * x^3`, and is therefore at most `C0 * p^4 * x^3`.

Single step: exponent subtraction 6 - 2 = 4, and the division by p^2 > 0.

Joins made by reading (no program checks them): none.  Every step is exact
rational algebra on the unknowns below.  No source is used, no float is used,
and nothing is composed from another leaf or from A06/A15.
"""

from chemlean import *

# p is above 0 in its domain, which is exactly the hypothesis p > 0.
# C0 >= 0 and x >= 0 are carried in `given`, since chemlean's `above` is strict.
p = unknown("p", above=0)
C0 = unknown("C0")
x = unknown("x")


@theorem
def the_coordinate_reduces():
    """(C0 p^6 x^3)/p^2 = C0 p^4 x^3 and (C0 p^6 x^3)/p^2 <= C0 p^4 x^3.

    Quantified over every p > 0, C0 >= 0, x >= 0.  The p^6 over p^2 cancels to
    p^4 because p > 0, so the two sides are the same number; the inequality then
    holds with equality.
    """
    with given(C0 >= 0, x >= 0):
        reduced = (C0 * p**6 * x**3) / p**2
        return show(reduced == C0 * p**4 * x**3) and show(reduced <= C0 * p**4 * x**3)


# The same claim written as the literal implication, with the three antecedents
# in a `given` rather than one of them in a domain.  This is a cross-check on the
# encoding, not a different claim.
p_ = unknown("p_")
C0_ = unknown("C0_")
x_ = unknown("x_")


@theorem
def the_coordinate_reduces_under_the_stated_hypotheses():
    """The same claim as a plain implication: p > 0, C0 >= 0, x >= 0 imply it."""
    with given(p_ > 0, C0_ >= 0, x_ >= 0):
        reduced_ = (C0_ * p_**6 * x_**3) / p_**2
        return show(reduced_ == C0_ * p_**4 * x_**3) and show(reduced_ <= C0_ * p_**4 * x_**3)
