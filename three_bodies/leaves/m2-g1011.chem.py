"""Leaf m2-g1011: 1/(1/4) = 4 and 4 >= 0.123.

Micro-obligation g1011, consumed by H4-61 (child H4) and H43H-05
(child h43-herman-hypotheses-and-separation).  Ledger entry for g1011 is in
three_bodies/leaves/m1-extract-h4.md.

Exact hypotheses: none.  Exact conclusion: 1/(1/4) = 4 and 4 >= 0.123.
Single step: exact rational arithmetic.

Joins made by reading (no program checks them): none.  Both claims are closed
numeric facts decided by chemlean's exact rational arithmetic.  `0.123` is
written `exact("0.123")` and the divisor is written `exact("1/4")`; the exact
values are 123/1000 and 1/4.  chemlean already rewrites `/` to exact integer
division when a program runs, but spelling the divisor with `exact("1/4")`
keeps the exactness local to the expression and matches the route theorem.
`show` receives a Python `bool`, so every operand is an exact `Fraction` (or
`int`) for the check to be exact.  No source is used, no float is used, no case
is split or dropped, and no given carries any part of the conclusion.
"""

from chemlean import *

# The decimal in the obligation is an exact rational, 123/1000.  chemlean
# rejects a bare float literal, so it is spelled `exact("0.123")`.
MARGIN = exact("0.123")


@theorem
def one_over_one_quarter_is_four():
    """1 / (1/4) = 4, exactly.

    The divisor is written `exact("1/4")`, so it is the exact fraction one
    quarter, not a Python float.  Exact fractions divide exactly, and one
    divided by one quarter is the whole number four.
    """
    return show(1 / exact("1/4") == 4)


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
    return show(1 / exact("1/4") == 4) and show(4 >= MARGIN)  # noqa: SIM300 - as stated
