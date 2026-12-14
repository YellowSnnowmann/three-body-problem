"""Micro-obligation g3037 for h41-averaged-closeness-c8 (see m2-g3037.md).

The claim is the section 7 order instance of the ledger
m1-extract-h41-averaged-closeness-c8.md, row H41C-12: with kappa = 6, N' = M + 7 and
n = N' + kappa + 24 + 12, the two cases M = 10 and M = 20 give n = 59 and n = 69. The step is to
collect the whole numbers.

Joins made by reading: none. The whole claim is whole-number addition. There is no flow, no join,
no cited source, no integral (A06), no trigonometry (A15) and no wave composition. No float run is
used.
"""

from chemlean import *


@theorem
def g3037_at_m_ten_the_order_is_fifty_nine():
    """M = 10, kappa = 6, N' = 10 + 7 = 17: n = 10 + 7 + 6 + 24 + 12 = 59."""
    return show(10 + 7 + 6 + 24 + 12 == 59)


@theorem
def g3037_at_m_twenty_the_order_is_sixty_nine():
    """M = 20, kappa = 6, N' = 20 + 7 = 27: n = 20 + 7 + 6 + 24 + 12 = 69."""
    return show(20 + 7 + 6 + 24 + 12 == 69)
