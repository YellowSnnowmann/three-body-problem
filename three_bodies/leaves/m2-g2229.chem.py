"""Micro-obligation g2229 for consumer H72-08, child H72 (see m2-g2229.md).

The task: with x > 0 and l = 7, show

    x**4 * x = x**5 = x**(l-2).

The single step is exponent arithmetic: 4 + 1 = 5 = l - 2.

This is the elementary exponent identity the consumer leaf H72-08 needs to recognise x**5 as the
fourth power times x and as the (l - 2)-th power for l = 7. The constant l = 7 is a fixed whole
number, so l - 2 = 5 is a whole number and x**(l - 2) is a well-formed power; it is not an extra
antecedent. The base x is an arbitrary positive real.

Joins made by reading: none. The claim is exponent arithmetic on whole numbers and the power law
x**(a + b) = x**a * x**b for a real base and whole exponents, which chemlean proves from its own
rules. There is no flow, no hand join, no cited source, no integral (A06), no trigonometry (A15)
and no wave composition. No float run is used; every number is exact.
"""

from chemlean import *

L = 7


@theorem
def the_constants_give_the_stated_exponents():
    """4 + 1 = 5 and l - 2 = 5 for the fixed whole number l = 7."""
    return show(4 + 1 == 5) and show(L - 2 == 5)


@theorem
def the_fourth_power_times_x_is_the_fifth_power():
    """For every real x: x**4 * x = x**5, since 4 + 1 = 5."""
    x = unknown("x")
    return show(x**4 * x == x**5)


@theorem
def the_fifth_power_is_the_l_minus_two_power():
    """For every real x: x**5 = x**(L - 2), since L = 7 gives L - 2 = 5."""
    x = unknown("x")
    return show(x**5 == x ** (L - 2))


@theorem
def g2229_fourth_power_times_x_is_the_l_minus_two_power():
    """The micro-obligation under its exact antecedents: x > 0 gives
    x**4 * x = x**5 = x**(l-2) with l = 7."""
    x = unknown("x")
    with given(x > 0, L == 7):
        return (
            show(x**4 * x == x**5) and show(x**5 == x ** (L - 2)) and show(x**4 * x == x ** (L - 2))
        )


@theorem
def an_exact_instance_satisfies_the_antecedents_and_conclusion():
    """x = 2, l = 7: 2**4 * 2 = 32 = 2**5 = 2**(7-2), all antecedents and the conclusion hold."""
    return (
        show(2 > 0)
        and show(L == 7)
        and show(2**4 * 2 == 32)
        and show(2**4 * 2 == 2**5)
        and show(2 ** (L - 2) == 2**5)
    )
