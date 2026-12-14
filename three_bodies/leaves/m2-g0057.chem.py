"""Micro-obligation g0057 for consumer MS-08 (see m2-g0057.md).

The task: given

    u = u_0 - C s,    C > 0,    s >= u_0 / C,

show

    u <= 0.

The single step is that C > 0 turns s >= u_0 / C into C s >= u_0, and then
u = u_0 - C s <= 0.

This is the crossing arithmetic used by the consumer leaf
`m1o-no-summable-shortcut` (its extraction `m1-extract-m1o-no-summable-shortcut`,
micro-obligation MS-08): once the running sum s of the per-trip cumulative loss
passes u_0 / C, the margin u is at most zero.

Joins made by reading: none. The claim is order arithmetic over the reals with a
positive multiplier, which chemlean proves from its own rules. There is no flow,
no join, no cited source, no integral, no trigonometry and no composition. No
float run is used; every step is exact.
"""

from chemlean import *

u_0 = unknown("u_0")
C = unknown("C")
s = unknown("s")
u = unknown("u")


@theorem
def the_crossing_product_is_at_least_u_0():
    """C > 0 and s >= u_0 / C give C s >= u_0: multiply by the positive C.

    C > 0 is stated first so that u_0 / C is written only where C is known not
    to be zero.
    """
    with given(C > 0), given(s >= u_0 / C):
        return show(C * s >= u_0)


@theorem
def g0057_u_is_at_most_zero():
    """u = u_0 - C s, C > 0, s >= u_0 / C give u <= 0.

    The product C s is at least u_0, so subtracting it from u_0 leaves at most
    zero; u is exactly that difference.
    """
    with given(C > 0), given(u == u_0 - C * s, s >= u_0 / C):
        return show(u <= 0, using=[the_crossing_product_is_at_least_u_0()])
