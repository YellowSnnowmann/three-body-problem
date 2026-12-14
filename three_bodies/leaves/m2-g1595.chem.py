"""Leaf m2-g1595: the lower turn sandwich, conditional on the deep-turn bound.

Canonical micro-obligation g1595 for the consumer `R-E10` of child `R` — "Exclude a last
outward leg with no return" — under parent B, "Safe and bounded".  The ledger row is
`three_bodies/leaves/m1-extract-r.md`, section R-E10.

Exact hypotheses (exactly the antecedents of the micro-implication):

    R >= 8 r >= 0;  R > 0;  B_k > 0;  u = pot - T_Y;
    pot >= B_k / (R + r);  T_Y <= B_k / (4 R).

Exact conclusion:

    u >= 23 B_k / (36 R) > 0.

Single step: `R + r <= 9 R / 8` gives `pot >= 8 B_k / (9 R)`; subtract `T_Y <= B_k / (4 R)`;
`8/9 - 1/4 = 23/36`.

Eligible only as a conditional implication: `T_Y <= B_k / (4 R)` is the deep-turn kinetic
bound (K), whose physical instantiation is dropped in D4 of the ledger.  This file checks the
scalar arithmetic of R-E10 and nothing about the orbit.

The extra given `R + r > 0` is not a hypothesis of the obligation: it follows from `R > 0` and
`r >= 0`, and is written because chemlean requires every divisor to be shown nonzero.  It adds
no case and assumes nothing that is not already a consequence of the antecedents.

Joins made by reading (no program checks them): none.  Every step is exact rational algebra on
the unknowns below.  No source is cited, no float is used, there is no definite integral (A06),
no trigonometry (A15), no wave-integral composition, and no dependency on another leaf.  The
desired conclusion `u >= 23 B_k / (36 R)` is not an antecedent: the only givens are the six
stated ones (plus the divisor side condition above).  No `sorry`.
"""

from chemlean import *


@theorem
def the_radius_sum_is_at_most_nine_eighths_of_R():
    """R >= 8 r >= 0 gives R + r <= 9 R / 8.

    From R >= 8 r, divide by 8: r <= R / 8, hence R + r <= R + R / 8 = 9 R / 8.  This is the
    size step of the sandwich: it is what lets the larger denominator R + r be replaced by the
    smaller one 9 R / 8 in the next line.
    """
    R = unknown("R")
    r = unknown("r")
    with given(R >= 8 * r, r >= 0, R > 0):  # noqa: SIM300 (chemlean needs the unknown on the left)
        return show(R + r <= 9 * R / 8)


@theorem
def the_potential_beats_eight_ninths_of_B_over_R():
    """R >= 8 r >= 0, R > 0, B_k > 0, pot >= B_k / (R + r)  give  pot >= 8 B_k / (9 R).

    The bottom R + r is at most 9 R / 8 and positive, so 1 / (R + r) >= 8 / (9 R); multiplying
    by B_k > 0 gives the claim.  This is the quotient step of the sandwich.
    """
    R = unknown("R")
    r = unknown("r")
    Bk = unknown("B_k")
    pot = unknown("pot")
    with (
        given(R >= 8 * r, r >= 0, R > 0, R + r > 0),  # noqa: SIM300
        given(Bk > 0, pot >= Bk / (R + r)),
    ):
        return show(pot >= 8 * Bk / (9 * R))


@theorem
def g1595():
    """The full micro-implication: the six antecedents give u >= 23 B_k / (36 R) > 0.

    Substitute pot - T_Y for u; use pot >= 8 B_k / (9 R) from the quotient step; use
    T_Y <= B_k / (4 R); then 8/9 - 1/4 = (32 - 9)/36 = 23/36.  Positivity is B_k > 0 and
    R > 0.
    """
    R = unknown("R")
    r = unknown("r")
    Bk = unknown("B_k")
    pot = unknown("pot")
    TY = unknown("T_Y")
    u = unknown("u")
    inputs = (
        the_radius_sum_is_at_most_nine_eighths_of_R()
        and the_potential_beats_eight_ninths_of_B_over_R()
    )
    with (
        given(R >= 8 * r, r >= 0, R > 0, R + r > 0, Bk > 0),  # noqa: SIM300
        given(
            u == pot - TY,
            pot >= Bk / (R + r),
            TY <= Bk / (4 * R),  # noqa: SIM300
        ),
    ):
        return inputs and show(u >= 23 * Bk / (36 * R)) and show(23 * Bk / (36 * R) > 0)


@main
def run():
    print("m2-g1595: lower turn sandwich, conditional on the deep-turn bound; checked.")
