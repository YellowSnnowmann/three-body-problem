"""Micro-obligation g0345 for consumer H72-14, child H72 (see m2-g0345.md).

The task: with 0 < x <= 1, l = 7, k = 5 and n = 8, show

    x**(2n) = x**16 <= x**(l-2) = x**5 = x**k.

The single step is that on 0 < x <= 1 a larger exponent gives a smaller power: 16 >= 5.

This is the elementary power comparison the consumer leaf H72-14 needs when a high power has
to be bounded by the fifth power on the unit interval. The constants l = 7, k = 5 and n = 8 are
fixed whole numbers, so 2n = 16 and l - 2 = 5 = k; they are not extra antecedents.

Joins made by reading: none. The claim is order arithmetic over the positives together with the
power rule for a base in (0, 1], which chemlean proves from its own rules. There is no flow, no
hand join, no cited source, no integral (A06), no trigonometry (A15) and no wave composition. No
float run is used; every number is exact (a symbolic unknown and whole-number exponents).
"""

from chemlean import *

L = 7
K = 5
N = 8


@theorem
def the_constants_give_the_stated_exponents():
    """l = 7, k = 5, n = 8: 2n = 16 and l - 2 = 5 = k."""
    return show(2 * N == 16) and show(L - 2 == 5) and show(K == 5)


@theorem
def the_sixteenth_power_is_the_fifth_times_the_eleventh():
    """For every real x: x**16 = x**5 * x**11, since 5 + 11 = 16."""
    x = unknown("x")
    return show(x**16 == x**5 * x**11)


@theorem
def the_eleventh_power_is_at_most_one():
    """With 0 < x <= 1: x**11 <= 1, a larger exponent on a base at most one gives a smaller
    power."""
    x = unknown("x", above=0)
    with given(x <= 1):
        return show(x**11 <= 1)


@theorem
def g0345_sixteenth_power_is_at_most_fifth_power():
    """The micro-obligation under its exact antecedents: 0 < x <= 1 gives x**16 <= x**5.

    Writing x**16 = x**5 * x**11 and using x**11 <= 1 with x**5 > 0 gives the bound; the
    exponents agree with l = 7, k = 5, n = 8 because 2n = 16 and l - 2 = 5 = k.
    """
    x = unknown("x", above=0)
    with given(x <= 1):
        return (
            show(x ** (2 * N) <= x ** (L - 2))
            and show(x ** (L - 2) == x**K)
            and show(
                x**16 <= x**5,
                using=[
                    the_sixteenth_power_is_the_fifth_times_the_eleventh(),
                    the_eleventh_power_is_at_most_one(),
                ],
            )
        )
