"""Micro-obligation g3036 for h41-averaged-closeness-c8 (see m2-g3036.md).

The claim is the interface-budget instance of the ledger m1-extract-h41-averaged-closeness-c8.md,
row H41C-09: with kappa = 6 and the losses 24 on the slow rows and 12 on the y scale, r(x, 0)
carries the loss 6 + 24 + 12 = 42. At M = 10 and M = 20 the order is n = M + 7 + 6 + 24 + 12, so
n = 59 and n = 69; dividing out p^6, p^24 and p^12 leaves p^17 and p^27.

Joins made by reading: none. The whole claim is exponent arithmetic over the reals with p > 0.
There is no flow, no join, no cited source, no integral (A06), no trigonometry (A15) and no wave
composition. No float run is used. kappa and M are fixed whole numbers, not antecedents; the only
explicit antecedent is p > 0, which is needed to divide by the powers of p.
"""

from chemlean import *


@theorem
def the_exponents_subtract_to_seventeen_and_twenty_seven():
    """59 - 6 - 24 - 12 = 17 and 69 - 6 - 24 - 12 = 27, the single arithmetic step.

    This is the whole-number subtraction of the obligation.
    """
    return show(59 - 6 - 24 - 12 == 17) and show(69 - 6 - 24 - 12 == 27)


@theorem
def g3036_h41_interface_budget_at_m_ten_and_m_twenty():
    """With p > 0: p^59 / p^6 / p^24 / p^12 = p^17 and p^69 / p^6 / p^24 / p^12 = p^27.

    eps = p^(n - kappa) = p^(59 - 6) at M = 10, p^(69 - 6) at M = 20. The y scale adds the loss
    24 + 12 = 36, so eps p^-24 p^-12 = p^(n - 6 - 24 - 12). Cancelling the powers of p > 0 leaves
    p^17 and p^27.
    """
    p = unknown("p")
    with given(p > 0):
        return show(p**59 / p**6 / p**24 / p**12 == p**17) and show(
            p**69 / p**6 / p**24 / p**12 == p**27
        )
