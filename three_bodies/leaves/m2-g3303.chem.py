"""Micro-obligation g3303 for consumer H72-07, child H72 (see m2-g3303.md).

The task: with x > 0 and l = 5, show

    x**2 * x = x**3 = x**(l - 2).

The single step is exponent addition: 2 + 1 = 3 = l - 2.  The constant l = 5 is a fixed whole
number of the instance, so l - 2 = 3 is not an extra antecedent; it is the arithmetic of the
obligation.  The only variable antecedent is x > 0, exactly as the row states.

Joins made by reading: none.  The claim is the power law for whole-number exponents, which
chemlean proves from its own rules.  There is no flow, no hand join, no cited source, no integral
(A06), no trigonometry (A15) and no wave composition.  No float run is used; every number is exact
(a symbolic unknown and whole-number exponents).
"""

from chemlean import *

L = 5


@theorem
def the_constants_give_the_stated_exponents():
    """l = 5: 2 + 1 = 3 and l - 2 = 3, the two exponents the obligation names."""
    return show(2 + 1 == 3) and show(L - 2 == 3)


@theorem
def a_square_times_the_base_is_the_cube():
    """For every real x: x**2 * x = x**3, since 2 + 1 = 3."""
    x = unknown("x")
    return show(x**2 * x == x**3)


@theorem
def g3303_square_times_base_is_the_l_minus_two_power():
    """The micro-obligation under its exact antecedents: x > 0 gives x**2 * x = x**3 = x**(l - 2).

    The first equality is the exponent law 2 + 1 = 3; the second is l - 2 = 3 at l = 5.  No
    positivity is needed by the power law itself, but x > 0 is carried as the exact antecedent the
    micro-implication states.
    """
    x = unknown("x")
    with given(x > 0):
        return show(x**2 * x == x**3) and show(x**3 == x ** (L - 2))
