"""Micro-obligation g1946 for h43-herman-hypotheses-and-separation (see m2-g1946.md).

The exact claim is the ledger row H43H-11, and nothing else:

    2 - 1 = 1   and   -1 - (-2) = 1.

The single step is integer arithmetic: subtract the whole numbers on the left. There are no
hypotheses, no unknowns, and no case to split; both sides are exact integers.

Joins made by reading: none. The claim is whole-number subtraction alone. There is no flow, no
join, no cited source, no integral (A06), no trigonometry (A15) and no wave composition. No float
run is used, and no desired conclusion is hidden in the givens, because there are none.
"""

from chemlean import *


@theorem
def g1946_the_two_curves_and_the_region_between_lie_in_the_chart():
    """2 - 1 = 1 and -1 - (-2) = 1, the two integer margins of H43H-11.

    The first is 2 - 1 = 1; the second is -1 + 2 = 1. Both are exact whole-number arithmetic.
    """
    return show(2 - 1 == 1) and show(-1 - (-2) == 1)
