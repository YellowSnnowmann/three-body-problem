"""Leaf m2-g1011: 1/(1/4) = 4 and 4 >= 0.123.

Micro-obligation g1011, consumed by H4-61 (child H4) and H43H-05
(child h43-herman-hypotheses-and-separation).  Ledger entry for g1011 is in
three_bodies/leaves/m1-extract-h4.md.

Exact hypotheses: none.  Exact conclusion: 1/(1/4) = 4 and 4 >= 0.123.
Single step: exact rational arithmetic.

Joins made by reading (no program checks them): none.  Both claims are closed
numeric facts decided by chemlean's exact rational arithmetic.  `0.123` is
written `exact("0.123")` because chemlean rejects float literals; the exact
value is 123/1000.  No source is used, no float is used, no case is split or
dropped, and no given carries any part of the conclusion.
"""

from chemlean import *

# The decimal in the obligation is an exact rational, 123/1000.  chemlean
# rejects a bare float literal, so it is spelled `exact("0.123")`.
MARGIN = exact("0.123")


@theorem
def one_over_one_quarter_is_four():
    """1 / (1/4) = 4, exactly.

    Dividing whole numbers gives an exact fraction in chemlean, so 1/4 is the
    fraction one quarter and 1 divided by it is the whole number four.
    """
    return show(1 / (1 / 4) == 4)


@theorem
def four_is_at_least_the_margin():
    """4 >= 0.123, exactly.

    The right side is the exact rational 123/1000, which is below 4.
    """
    return show(4 >= MARGIN)  # noqa: SIM300 - the obligation states 4 >= 0.123, not the converse


@theorem
def the_regime_delta_over_gamma_is_allowed():
    """Both halves of g1011, exactly, under the route name the ledger gives.

    The same two closed claims, in the order the obligation states them.  There
    is no hypothesis, so there is nothing to assume and every case is the one
    numeric case.
    """
    return show(1 / (1 / 4) == 4) and show(4 >= MARGIN)  # noqa: SIM300 - as stated
