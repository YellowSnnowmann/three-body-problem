"""Leaf m2-g1315: taking positive reciprocals reverses R >= c*S.

Canonical micro-obligation g1315, consumer H72-03
(child `H72`, parent H7; ledger entry m1-extract-h72.md, gid g1315).

Exact hypotheses: R > 0; c > 0; S > 0; R >= c*S.
Exact conclusion: R^(-1) <= 1/(c*S).
Single step: take positive reciprocals; R >= c*S > 0 reverses to 1/R <= 1/(c*S).

The four antecedents written in the `given` are exactly those of the
micro-implication.  Nothing else is assumed.

Joins made by reading (no program checks them): none.  Every step is exact
rational arithmetic on the unknowns below.  No source is used, no float is
used, and no other leaf is composed in.  In particular there is no use of
A06, A15 or any wave-composition dependency.
"""

from chemlean import *


@theorem
def taking_positive_reciprocals_reverses_the_order():
    """Given R > 0, c > 0, S > 0 and R >= c*S, then R^(-1) <= 1/(c*S).

    The single step of the obligation.  R > 0 makes R^(-1) defined; c > 0 and
    S > 0 make c*S > 0 and 1/(c*S) defined.  The reciprocal reverses the order
    on positive numbers, so R >= c*S > 0 gives 1/R <= 1/(c*S).  It holds for
    every choice of the three reals under these bounds; no case is split off
    and none is dropped.
    """
    R = unknown("R")
    c = unknown("c")
    S = unknown("S")

    with given(R > 0, c > 0, S > 0, R >= c * S):  # noqa: SIM300 (keep the obligation's exact order)
        return show(R**-1 <= 1 / (c * S))  # noqa: SIM300 (keep the obligation's exact conclusion)


@theorem
def the_reciprocal_gap_is_the_scaled_order_gap():
    """Given R > 0, c > 0, S > 0, the algebra of the step, as an identity.

    1/(c*S) - R^(-1) equals (R - c*S) / (R*c*S).  The single-step reason is
    visible here: the right side is nonnegative exactly when R - c*S >= 0,
    because R*c*S > 0, and this is 1/(c*S) >= R^(-1).  It records why taking
    reciprocals reverses the order; it is the same claim re-arranged, not a
    weaker or differently bounded one.
    """
    R = unknown("R_")
    c = unknown("c_")
    S = unknown("S_")

    with given(R > 0, c > 0, S > 0):
        return show(1 / (c * S) - R**-1 == (R - c * S) / (R * c * S))


@theorem
def the_reversed_reading_is_the_same_implication():
    """The same implication with the conclusion written the other way round.

    The four antecedents are carried exactly as stated, and `1/(c*S) >=
    R^(-1)` is the same relation as `R^(-1) <= 1/(c*S)`; this is a cross-check
    on the encoding, not a different case.
    """
    R = unknown("R__")
    c = unknown("c__")
    S = unknown("S__")

    with given(R > 0, c > 0, S > 0, R >= c * S):  # noqa: SIM300 (keep the obligation's exact order)
        return show(1 / (c * S) >= R**-1)
