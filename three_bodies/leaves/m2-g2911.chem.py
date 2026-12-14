"""Micro-obligation g2911 for h41-averaged-closeness-c8 (see m2-g2911.md).

The claim is the lambda-row instance N = 8 of the order choice in the ledger
m1-extract-h41-averaged-closeness-c8.md, row H41C-05: with n = 41, kappa = 6 and a loss of 27 on the
lambda row, eps = p^(n - kappa) and the error is p^(n - kappa - 27) = p^8.

Joins made by reading: none. The whole claim is exponent arithmetic over the reals with p > 0 and
p <= 1. There is no flow, no join, no cited source, no integral (A06), no trigonometry (A15) and no
wave composition. No float run is used.
"""

from chemlean import *


@theorem
def the_exponents_subtract_to_eight():
    """41 - 6 - 27 = 8, the single arithmetic step of the obligation."""
    return show(41 - 6 - 27 == 8)


@theorem
def g2911_lambda_row_at_order_forty_one_is_p_eight():
    """With p > 0 and p <= 1: p^41 / p^6 / p^27 = p^8.

    eps = p^(n - kappa) = p^(41 - 6) = p^35; the lambda-row loss is 27, so eps p^-27 = p^(41-6-27).
    Cancelling the powers of p > 0 leaves p^8. p <= 1 is carried so the antecedents are exactly
    those of the micro-implication; no step here needs it.
    """
    p = unknown("p")
    with given(p > 0, p <= 1):
        return show(p**41 / p**6 / p**27 == p**8)
