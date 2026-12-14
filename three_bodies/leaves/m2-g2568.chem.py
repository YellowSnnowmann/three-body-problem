"""Micro-obligation g2568 for consumer S2C-01 (see m2-g2568.md).

Exact hypotheses: h <= hg, g > 0.
Exact conclusion: h*g <= hg*g.

Single step: multiply the inequality h <= hg by the positive number g > 0. Multiplication by a
positive quantity preserves a weak order, so h <= hg gives h*g <= hg*g.

The ledger row is
[m1-extract-s2-switch-certificate-carry.md](m1-extract-s2-switch-certificate-carry.md) line 76
(S2C-01), serving child `s2-switch-certificate-carry` under parent S2. It is the scalar step that
turns the band comparison into a product comparison, and it also serves the choice of `h` in
`(1, hg]` for the dwell time.

Joins made by reading (no program checks them): none. The whole claim is order arithmetic over
the reals, obtained by multiplying an order by a positive number, which chemlean proves from its
own rules. There is no flow, no join, no cited source, no integral (A06), no trigonometry (A15)
and no wave composition. No float run is used; every step is exact.
"""

from chemlean import *

h, hg, g = unknown("h"), unknown("hg"), unknown("g")


@theorem
def multiplying_an_order_by_a_positive_number():
    """For all reals h, hg and g: h <= hg and g > 0 give h*g <= hg*g.

    This is the single step of the obligation in isolation: a weak inequality is multiplied on
    the right by the positive number g, which preserves its direction.
    """
    with given(h <= hg, g > 0):
        return show(h * g <= hg * g)


@theorem
def g2568_h_times_g_is_at_most_hg_times_g():
    """The micro-obligation under its exact antecedents: h <= hg and g > 0 imply h*g <= hg*g.

    The conclusion is exactly the ledger row's conclusion, obtained from exactly its two
    hypotheses. Nothing else is assumed, and no case is dropped: the single multiplication by a
    positive number holds for every real triple h, hg, g with g > 0.
    """
    with given(h <= hg, g > 0):
        return show(h * g <= hg * g, using=[multiplying_an_order_by_a_positive_number()])
