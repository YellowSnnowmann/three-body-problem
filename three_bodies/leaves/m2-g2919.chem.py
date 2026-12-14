"""Micro-obligation g2919 for consumer H61-07.

Consumer: H61 (note 185 section 2, "One exponentially accurate coordinate") under parent
H6 (note 185 section 1). Single step: exponent addition.

With symbols e and t and no other hypothesis, the two products

    e * e^6  and  t^2 * t^3

are e^7 and t^5. The single step is exponent addition, 1 + 6 = 7 and 2 + 3 = 5,
the step the H61 xi displacement exponent uses: one eps*t^2 weight on the
eps^6*t^3 generator.

Joins made by reading (no program checks them): none. Every step is exact
rational algebra on the two unconstrained symbols below. No source is used, no
float is used, and no antecedent beyond the symbols is assumed.
"""

from chemlean import *


@theorem
def the_e_weight_adds_its_exponents():
    """For every e: e * e^6 = e^7 (exponent addition 1 + 6 = 7)."""
    e = unknown("e")
    return show(e * e**6 == e**7)


@theorem
def the_t_weight_adds_its_exponents():
    """For every t: t^2 * t^3 = t^5 (exponent addition 2 + 3 = 5)."""
    t = unknown("t")
    return show(t**2 * t**3 == t**5)


@theorem
def the_eps_and_t_weights_add_their_exponents():
    """The obligation as stated, for every e and t together:
    e * e^6 = e^7 and t^2 * t^3 = t^5."""
    e, t = unknown("e"), unknown("t")
    return show(e * e**6 == e**7) and show(t**2 * t**3 == t**5)
