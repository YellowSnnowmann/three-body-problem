"""Leaf m2-g0099: the frozen-mean correction is bounded by the product of the two bounds.

Consumers: H23-E17 (`h23-outer-eccentricity-drift`).  Micro-obligation g0099.

Exact hypotheses:

    |S~0 - 1| <= A p^2,
    |M0|       <= B.

Exact conclusion:

    |S~0 M0 - M0| <= A B p^2.

Single step: S~0 M0 - M0 = (S~0 - 1) M0, then multiply the two bounds.

Joins made by reading (no program checks them): none.  The whole claim is order
arithmetic over the reals from the two stated hypotheses.  There is no flow, no
join, no cited source, no integral (A06), no trigonometry (A15) and no wave
composition.  No float is used; every step is exact.
"""

from chemlean import *

# The five names of the micro-obligation, with the spelling of the ledger.
S0 = unknown("S tilde 0")
M0 = unknown("M0")
A = unknown("A")
B = unknown("B")
p = unknown("p")


@theorem
def g0099_the_frozen_mean_correction_is_bounded():
    """|S~0 M0 - M0| <= A B p^2, from |S~0 - 1| <= A p^2 and |M0| <= B.

    The antecedents are exactly the two bounds of the micro-implication.  Writing
    S~0 M0 - M0 = (S~0 - 1) M0 turns the left side into |S~0 - 1| |M0|, a product of
    the two quantities the hypotheses bound, and the product of the two bounds is
    A p^2 B.  A p^2 and B are both at least zero because they dominate absolute
    values, which is what lets the two bounds be multiplied.
    """
    with given(abs(S0 - 1) <= A * p**2, abs(M0) <= B):
        return show(abs(S0 * M0 - M0) <= A * B * p**2)
