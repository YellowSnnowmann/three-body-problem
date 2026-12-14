"""Leaf m2-g2760: the epsilon and t weights add their exponents.

Micro-obligation g2760, consumer H61-06: child H61 (note 185 section 2, "One
exponentially accurate coordinate") under parent H6 (note 185 section 1).

With symbols e and t and no other hypothesis, the two products

    e * e^6  and  t * t^3

are e^7 and t^4.  The single step is exponent addition, 1 + 6 = 7 and
1 + 3 = 4, the same step the H61 displacement exponents use: one eps*t
weight on the eps^6*t^3 generator.

Joins made by reading (no program checks them): none.  Every step is exact
rational algebra on the two unconstrained symbols below.  No source is used,
no float is used, and no antecedent beyond the symbols is assumed.
"""

from chemlean import *


@theorem
def the_e_weight_adds_its_exponents():
    """For every e: e * e^6 = e^7 (exponent addition 1 + 6 = 7)."""
    e = unknown("e")
    return show(e * e**6 == e**7)


@theorem
def the_t_weight_adds_its_exponents():
    """For every t: t * t^3 = t^4 (exponent addition 1 + 3 = 4)."""
    t = unknown("t")
    return show(t * t**3 == t**4)


@theorem
def the_eps_and_t_weights_add_their_exponents():
    """The obligation as stated, for every e and t together:
    e * e^6 = e^7 and t * t^3 = t^4."""
    e, t = unknown("e"), unknown("t")
    return show(e * e**6 == e**7) and show(t * t**3 == t**4)
