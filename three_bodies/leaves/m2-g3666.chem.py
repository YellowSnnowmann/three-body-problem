"""Leaf m2-g3666: exponent addition for the canonical micro-obligation g3666.

Canonical micro-obligation g3666, serving consumer child
`H61 (note 185 section 2, "One exponentially accurate coordinate")` under
parent `H6 (note 185 section 1)`, obligation id `H61-10`.

Exact hypotheses (all of them, and nothing else):

    e real;
    t real.

Exact conclusion:

    e^2 * e * e^6 == e^9   and   t * t^3 == t^4.

Single step: exponent addition, 2 + 1 + 6 = 9 and 1 + 3 = 4.

Joins made by reading: none.  Every step is exact integer-exponent algebra on
the unknowns below.  No source is used, no float is used, no `sorry`, no
A06/A15 and no composition with another leaf.  The symbols e and t carry no
constraint, so the antecedents are exactly the (empty) hypotheses of the
micro-implication; no case is split off and none is dropped.
"""

from chemlean import *

e = unknown("e")
t = unknown("t")


@theorem
def g3666():
    """Both exponent sums of the micro-obligation.

    For arbitrary e and t, e^2 * e * e^6 == e^9 and t * t^3 == t^4, because
    multiplying powers of a common base adds their exponents: 2 + 1 + 6 = 9
    and 1 + 3 = 4.
    """
    return show(e**2 * e * e**6 == e**9) and show(t * t**3 == t**4)


@theorem
def g3666_first_sum():
    """The e half on its own: e^2 * e * e^6 == e^9 for arbitrary e."""
    return show(e**2 * e * e**6 == e**9)


@theorem
def g3666_second_sum():
    """The t half on its own: t * t^3 == t^4 for arbitrary t."""
    return show(t * t**3 == t**4)
