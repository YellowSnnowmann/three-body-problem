"""Leaf m2-g2219: a non-negative offset leaves S at most four thirds.

Canonical micro-obligation g2219, serving consumer H61-09
(child H61 "One exponentially accurate coordinate", section 2 of note 185,
under parent H6, section 1 of note 185).
Ledger entry: undefined.

Exact hypotheses: S*(1 - 1/4) = 1 - qN, qN >= 0.
Exact conclusion: S <= 4/3.
Single step: S = (1 - qN)/(3/4) <= 1/(3/4) = 4/3.

Joins made by reading (no program checks them): none.  Every step is exact
rational arithmetic on the two unknowns below.  No source is used, no float is
used, no other leaf is composed in, and neither A06 nor A15 is used.  The two
antecedents written in the `given` are exactly those of the micro-implication;
nothing else is assumed.  In particular S is an unrestricted real, and qN is
bounded below by zero and by nothing else.
"""

from chemlean import *


@theorem
def the_left_side_is_three_quarters_of_S():
    """With S*(1 - 1/4) = 1 - qN, the product is S*(3/4).

    This names one quarter subtracted from one, which is the arithmetic inside
    the single step; it is not a new hypothesis.
    """
    S = unknown("S")
    qN = unknown("qN")
    with given(
        S * (1 - 1 / 4) == 1 - qN  # noqa: SIM300 (the obligation states this orientation)
    ):
        return show(S * (3 / 4) == 1 - qN)  # noqa: SIM300 (same orientation as the given)


@theorem
def a_nonnegative_offset_bounds_S_by_four_thirds():
    """Given S*(1 - 1/4) = 1 - qN and qN >= 0, then S <= 4/3.

    The single step of the obligation.  The left side is S*(3/4).  From qN >= 0
    we get 1 - qN <= 1, hence S*(3/4) <= 1.  Since 3/4 > 0, dividing by it
    keeps the order and gives S <= 4/3.  This holds for every real S and every
    real qN >= 0 with that product; no case is split off and none is dropped.
    """
    S = unknown("S")
    qN = unknown("qN")
    with given(
        S * (1 - 1 / 4) == 1 - qN,  # noqa: SIM300 (the obligation states this orientation)
        qN >= 0,
    ):
        return show(S <= 4 / 3)


@theorem
def a_nonnegative_offset_bounds_S_by_four_thirds_in_domains():
    """The same implication with qN >= 0 carried as a domain.

    A cross-check on the encoding, not a different or weaker claim.  `qN` is
    declared `above=0`, so `qN >= 0` lives in its domain and only the product
    equality sits in the `given`.  S is still unrestricted and the conclusion
    is unchanged.
    """
    S = unknown("S_")
    qN = unknown("qN_", above=0)
    with given(
        S * (1 - 1 / 4) == 1 - qN  # noqa: SIM300 (the obligation states this orientation)
    ):
        return show(S <= 4 / 3)
